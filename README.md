# dev-agent-skills

A marketplace of agent skills: opinionated, project-agnostic guidelines that tell coding agents **how** to do a kind of work (refactor, develop, migrate, operate a homelab) the way I want it done, in any repository.

Every skill is a plain folder with a `SKILL.md`, so it works with Claude Code, the Claude apps, and any other agent that can read Markdown instructions.

## Naming: `<action>:<stack>`

Skills are grouped by **action**; each action is one plugin, each stack-specific skill lives inside it.

| Invoked as | Plugin (action) | Skill (stack) | Folder |
| --- | --- | --- | --- |
| `refactor:dotnet` | `refactor` | `dotnet` | `skills/refactor/dotnet/` |
| `refactor:react` | `refactor` | `react` | `skills/refactor/react/` |
| `develop:dotnet` | `develop` | `dotnet` | `skills/develop/dotnet/` |
| `migrate:dotnet` | `migrate` | `dotnet` | `skills/migrate/dotnet/` |
| `orchestrate:team` | `orchestrate` | `team` | `skills/orchestrate/team/` |
| `develop:react` | `develop` | `react` | `skills/develop/react/` |
| `reuse:recipes` | `reuse` | `recipes` | `skills/reuse/recipes/` |
| `homelab:services` | `homelab` | `services` | `skills/homelab/services/` |
| `homelab:network` | `homelab` | `network` | `skills/homelab/network/` |
| `homelab:media` | `homelab` | `media` | `skills/homelab/media/` |
| `bootstrap:dotnet-api` *(planned)* | `bootstrap` | `dotnet-api` | `skills/bootstrap/dotnet-api/` |
| `bootstrap:dotnet-worker` *(planned)* | `bootstrap` | `dotnet-worker` | `skills/bootstrap/dotnet-worker/` |

## Skills

| Skill | What it guides | Path |
| --- | --- | --- |
| `refactor:dotnet` | Version-agnostic C#/.NET refactoring: decoupling, logging, patterns, phased plan, test safety net | [skills/refactor/dotnet](skills/refactor/dotnet/SKILL.md) |
| `refactor:react` | Behavior-preserving React and TypeScript refactoring, React 19 features when supported | [skills/refactor/react](skills/refactor/react/SKILL.md) |
| `develop:dotnet` | New C#/.NET features and fixes, newest idioms the target allows, same rules and version packs as `refactor:dotnet` | [skills/develop/dotnet](skills/develop/dotnet/SKILL.md) |
| `migrate:dotnet` | Retarget C#/.NET to a newer framework: inventory, crossed version packs, leaf-first upgrade, contract checks, optional modernization | [skills/migrate/dotnet](skills/migrate/dotnet/SKILL.md) |
| `orchestrate:team` | Run a task as a team of subagents: orchestrator, architect, parallel developers on the right stack skills, testers for happy path and user mistakes | [skills/orchestrate/team](skills/orchestrate/team/SKILL.md) |
| `develop:react` | New React/TypeScript components, hooks and features, same references as `refactor:react` | [skills/develop/react](skills/develop/react/SKILL.md) |
| `reuse:recipes` | Find a recipe before a repeatable task and record or fix it after: parameterized steps, checks and traps kept in a private memory vault, no secrets | [skills/reuse/recipes](skills/reuse/recipes/SKILL.md) |
| `homelab:services` | Deploy, upgrade, debug self-hosted services on Docker Compose / Portainer / Kubernetes / Helm: source of truth first, pinned versions, backups, health checks | [skills/homelab/services](skills/homelab/services/SKILL.md) |
| `homelab:network` | DNS, reverse proxy, TLS, VPN, firewall, VLANs: hop-by-hop changes, lockout prevention, no admin exposure | [skills/homelab/network](skills/homelab/network/SKILL.md) |
| `homelab:media` | Media server, *arr stack and Home Assistant: consistent paths, backups before upgrades, no physical device triggered without a yes | [skills/homelab/media](skills/homelab/media/SKILL.md) |

Which one?

- Changing structure without changing behavior: `refactor:*`. Adding or fixing behavior: `develop:*`. Moving to a newer framework version: `migrate:*`. Big or multi-part work to split across parallel agents: `orchestrate:team`, which routes each package to the skills above.
- C#/.NET (any target, layered or not): `*:dotnet`. The skill reads the target framework and C# version and loads the matching version packs.
- React / TypeScript: `*:react`.
- Repeating a task done before, or saving how it was done: `reuse:recipes`, alongside the skill that guides the work itself.
- Operating a self-hosted lab: `homelab:services` (apps and containers), `homelab:network` (reaching them), `homelab:media` (media and home automation).

## Install

### Claude Code (plugin marketplace)

```text
/plugin marketplace add dev-vinicius-andrade/dev-agent-skills
/plugin install refactor@dev-agent-skills
/plugin install develop@dev-agent-skills
/plugin install migrate@dev-agent-skills
/plugin install orchestrate@dev-agent-skills
/plugin install homelab@dev-agent-skills
/plugin install reuse@dev-agent-skills
```

Installing a plugin installs every skill of that action (e.g. all `refactor:*` skills). The `reuse` plugin also adds a Stop hook that asks the agent to record a recipe, with the failures that came before it as traps, after operational work; it needs Python 3 and `VAULT_DIR`, and `VAULT_RECIPE_HOOK=off` switches it off. Invoke `/refactor:dotnet`, `/develop:dotnet`, ..., or let the agent pick a skill from its description.

Update later with `/plugin marketplace update dev-agent-skills`.

### Claude apps

Zip a skill folder (e.g. `skills/refactor/dotnet/`) and upload it under **Settings → Capabilities → Skills**. Each folder is self-contained: shared rules are already copied into its `references/`.

### Other agents

Copy or symlink the skill folder into wherever your agent loads instructions from, or reference its `SKILL.md` from your project's `AGENTS.md`:

```markdown
When refactoring .NET code, follow `path/to/dev-agent-skills/skills/refactor/dotnet/SKILL.md`.
```

## How skills behave in a project

Skills hold defaults, not project facts. Each one starts by discovering the target repository (solution, layers, docs, existing conventions) and applies this precedence:

1. Explicit instructions in the task.
2. Conventions the repository documents (`AGENTS.md`, `CLAUDE.md`, `README`, `docs/`, `.editorconfig`, ...).
3. The skill's defaults.

## Homelab skills and a memory vault

The `homelab:*` skills hold rules only. Your lab's facts (hosts, addresses, VLANs, domains, routes, admin API locations, backup paths, past decisions and traps) belong in a **private** place the skills read before acting and update after:

- **Recommended: a private memory vault.** A private git repository (e.g. an Obsidian vault) with a root `CLAUDE.md` stating its rules, one folder per project (facts, decision notes, session logs) and `/resume`, `/save`, `/memorize` commands or session hooks. Every session then starts from what earlier sessions learned. Point agents at it with `VAULT_DIR` or your global agent instructions.
- Or a private inventory file: `HOMELAB_INVENTORY=/path/to/inventory.md`, `homelab/inventory.md` in your infrastructure repository, or `~/.homelab/inventory.md`.

Never put those facts in this repository or any public one.

## Shared rules

Rules used by more than one skill have one source in `shared/` and are copied into each skill's `references/` by a script, so skills stay portable while rules never drift:

| Source | Used by |
| --- | --- |
| `shared/core/clean-code.md` | every skill: recipe functions, one nesting level, immutability, names, typed errors |
| `shared/core/commit-hygiene.md` | every skill: branches, commit size and format, hand-off |
| `shared/dotnet/test-strategy.md` | all .NET skills |
| `shared/dotnet/*.md` | `refactor:dotnet`, `develop:dotnet`, `migrate:dotnet` (rules, code shape, domain model, mapping and performance, layers, tests) |
| `shared/dotnet/versions.md`, `net8.md` ... `net11.md` | `refactor:dotnet`, `develop:dotnet`, `migrate:dotnet`: version selector and per-version packs (prefer / replace old -> new / traps) |
| `shared/homelab/*.md` | all `homelab:*` skills: inventory and memory vault lookup, change-safety loop |
| `shared/react/*.md` | `refactor:react`, `develop:react` (hooks and state, patterns, React 19 features, anti-patterns) |

`shared/manifest.json` lists which sources go to which skill. Edit the source, never a generated copy, then:

```bash
node scripts/sync-shared.mjs
```

## Repository layout

```text
.claude-plugin/marketplace.json      marketplace catalog (one plugin per action)
skills/<action>/<stack>/SKILL.md     skill entry point (frontmatter + workflow + checklist)
skills/<action>/<stack>/references/  recipes loaded on demand (own files + generated shared copies)
shared/                              single source for rules used by several skills
shared/manifest.json                 which shared files each skill receives
scripts/sync-shared.mjs              copies shared/ into skills (--check to verify)
scripts/check.mjs                    validates catalog, frontmatter, links, README, sync
template/SKILL.md                    starting point for a new skill
AGENTS.md                            rules for adding or editing skills
```

## Contributing

See [AGENTS.md](AGENTS.md). Before committing:

```bash
node scripts/check.mjs
```
