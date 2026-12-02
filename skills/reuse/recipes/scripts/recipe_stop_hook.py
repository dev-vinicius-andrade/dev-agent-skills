#!/usr/bin/env python3
"""Stop hook of the `reuse` plugin: ask the agent to record a recipe after operational work.

Reads the hook input JSON on stdin. It prints a `block` decision when this session ran
operational commands that no recipe covers yet, and prints nothing otherwise. Commands that
failed before they worked are named in the reminder, so the failures are kept as traps. It always
exits 0: a broken hook must never block a session. Standard library only.

It stays silent when no memory vault is configured (VAULT_DIR) or when
VAULT_RECIPE_HOOK is `off`.
"""
import json
import os
import re
import sys
import tempfile

MAX_ASKS = 3  # cap on reminders per session

# Commands that change or start something, so how they were run is worth keeping.
# A match must begin a command (line start, after ; & | or inside `ssh host "..."`),
# so searching for or printing these words does not count.
OPERATIONAL = re.compile(
    r"""(?:^|[;&|\n]|\bssh\s[^;&|\n]*?["'])\s*(?:sudo\s+)?(
        terraform\s+(?:apply|destroy|import)
      | docker(?:\s+compose|\s+stack|-compose)?\s+(?:up|down|restart|run|build|push|deploy)
      | kubectl\s+(?:apply|create|delete|patch|rollout\s+restart|scale)
      | (?:helm|helmfile)\s+(?:install|upgrade|apply|sync|rollback)
      | nixos-(?:rebuild|install|anywhere)
      | systemctl\s+(?:start|restart|enable)
      | pm2\s+(?:start|restart)
      | (?:npm|pnpm|yarn)\s+(?:run\s+)?(?:start|dev|preview|deploy)
      | (?:qm|pct)\s+(?:create|clone|start|restore)
      | pvesh\s+create
      | ansible-playbook
      | (?:winget|apt|apt-get)\s+install
      | gh\s+release\s+create
    )(?![\w-])""",
    re.VERBOSE,
)


def vault_dir():
    """The vault from VAULT_DIR, or '' when none is configured or the folder is missing."""
    value = os.environ.get("VAULT_DIR", "")
    if not value and os.name == "nt":
        # A session started before the variable was set does not inherit it.
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as key:
                value = winreg.QueryValueEx(key, "VAULT_DIR")[0]
        except OSError:
            value = ""
    return value if value and os.path.isdir(value) else ""


def normalized(path):
    return os.path.normcase(os.path.abspath(path))


def operational_work(path, recipes):
    """Return (commands that worked, in order; for each, whether the same command had failed before it;
    whether a recipe was written after the last one that worked)."""
    pending, done, recovered, failed, recorded = {}, [], [], set(), False
    prefix = normalized(recipes) + os.sep
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if entry.get("isSidechain"):
                continue
            content = (entry.get("message") or {}).get("content")
            for block in content if isinstance(content, list) else []:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "tool_use":
                    arguments = block.get("input") or {}
                    if block.get("name") in ("Bash", "PowerShell"):
                        found = OPERATIONAL.findall(str(arguments.get("command", "")))
                        if found:
                            pending[block.get("id")] = [" ".join(match.split()) for match in found]
                    elif block.get("name") in ("Write", "Edit"):
                        target = str(arguments.get("file_path", ""))
                        if target and normalized(target).startswith(prefix):
                            recorded = True
                elif block.get("type") == "tool_result":
                    found = pending.pop(block.get("tool_use_id"), None)
                    if not found:
                        continue
                    if block.get("is_error"):
                        failed.update(found)
                        continue
                    done += found
                    recovered += [kind in failed for kind in found]
                    failed.difference_update(found)  # the first success settles the failure
                    recorded = False
    return done, recovered, recorded


def state_path(session):
    base = os.environ.get("CLAUDE_PLUGIN_DATA") or os.path.join(tempfile.gettempdir(), "recipe-stop-hook")
    return os.path.join(base, "sessions", re.sub(r"[^\w-]", "", session) + ".json")


def load_state(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return {"seen": 0, "asks": 0}


def save_state(path, state):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(state, handle)


def reminder(kinds, retried):
    # Only the matched verbs are repeated, never the arguments or error text: those can hold secrets.
    text = ("Recipe check (reuse plugin Stop hook): this session ran operational commands (%s). "
            "If a task finished successfully and is likely to happen again, record or update its recipe "
            "now with the reuse:recipes skill: what the task was in general, how it was solved and how "
            "to reuse it, with no secret values. If the task is unfinished, failed, one-off or already "
            "recorded, write nothing, say so in one line and stop." % ", ".join(kinds))
    if retried:
        text += (" These commands failed first and worked later (%s): record each failure as a trap with "
                 "the symptom (the exact error line, secrets removed), the cause and the fix, in the recipe "
                 "or, when it applies beyond that task, as a note the vault's rules call for."
                 % ", ".join(retried))
    return text


def stop(data):
    if data.get("stop_hook_active") or os.environ.get("VAULT_RECIPE_HOOK", "").lower() == "off":
        return  # already continuing because of a Stop hook, or switched off
    vault = vault_dir()
    transcript = data.get("transcript_path")
    if not vault or not transcript or not os.path.isfile(transcript):
        return
    done, recovered, recorded = operational_work(transcript, os.path.join(vault, "recipes"))
    path = state_path(str(data.get("session_id") or "unknown"))
    state = load_state(path)
    if len(done) <= state["seen"]:
        return  # nothing new since the last check
    ask = not recorded and state["asks"] < MAX_ASKS
    save_state(path, {"seen": len(done), "asks": state["asks"] + int(ask)})
    if ask:
        fresh = list(zip(done, recovered))[state["seen"]:]
        kinds = sorted({kind for kind, _ in fresh})
        retried = sorted({kind for kind, after_failure in fresh if after_failure})
        print(json.dumps({"decision": "block", "reason": reminder(kinds, retried)}))


def main():
    try:
        raw = sys.stdin.read()
        stop(json.loads(raw) if raw.strip() else {})
    except Exception as error:  # never block a session
        if os.environ.get("RECIPE_HOOK_DEBUG"):
            raise
        sys.stderr.write("recipe_stop_hook: %s\n" % error)
    return 0


if __name__ == "__main__":
    sys.exit(main())
