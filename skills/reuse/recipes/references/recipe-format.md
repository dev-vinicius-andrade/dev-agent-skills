# Recipe Format

One recipe per file, one task per recipe. The vault's own rules win when they differ.

## File name

`<system>-<verb>-<object>.md`, kebab-case, flat in the recipe folder. Names must be unique across the vault so `[[wikilinks]]` resolve. Illustrative: `hypervisor-create-linux-vm.md`, `web-app-restart-preview-server.md`.

## Frontmatter

```yaml
---
title: "Create a Linux VM on the hypervisor"
tags: [recipe, <system>]
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: draft            # draft | active | archived
type: concept
project: <project>       # project the procedure belongs to
area: personal           # as the vault defines it
system: <system>         # tool or platform, lowercase
action: <verb-object>    # create-vm, restart-server
triggers: ["create a vm", "new machine"]   # phrases a user would type
risk: reversible         # read-only | reversible | destructive (the riskiest step decides)
verified: never          # date of the last end-to-end run that passed Verify, or never
---
```

`triggers` and the title are what a search matches: write the words the user actually uses, in every language they use.

## Sections

In this order. Leave out a section with nothing to say, except Use when, Parameters, Steps and Verify.

| Section | Content |
| --- | --- |
| `## Use when` | The task in one or two lines, then `Do not use when:` for lookalike tasks. |
| `## Parameters` | Table: name, meaning, how to choose or discover it, example. Written as `<name>` in commands. |
| `## Preconditions` | Read-only checks: tools, access, environment variable **names**, free resources. |
| `## Needs approval` | Steps that need a yes in the current session, and why. |
| `## Steps` | Numbered. Each: where to run it (host, directory, shell), command or edit, expected result. |
| `## Verify` | Checks that prove the goal, not just exit code 0. |
| `## Rollback` | How to undo, scoped to what this run created. |
| `## Traps` | Symptom, cause, fix. Only ones really seen or recorded in the vault; link the note. |
| `## Open questions` | Gaps a draft still has. An `active` recipe has none that affect its steps. |
| `## Sources` | Repository, paths and commit or date the steps come from. |
| `## Related` | At least two `[[wikilinks]]`: the recipe index and the project map. |

## Commands

- Fenced block with the shell as language (`bash`, `powershell`).
- Placeholders are `<name>` and listed in Parameters. No unexplained literals.
- Secrets appear only as variable references (`$API_TOKEN`).
- A command that was not run is followed by `(not run)` in the step text.

## Index

The recipe folder has `_moc.md` (or the vault's equivalent) with one line per recipe, grouped by system:

```markdown
## <system>
- [[<system>-<verb>-<object>]]: what it does (status, verified date or never)
```

When the folder or index is missing, create it, link it from the vault's entry point, and document the folder in the vault's rules file. Changing the vault's rules or layout needs the user's yes unless the task asks for it.

## Short example (all names made up)

````markdown
## Use when
Restart the preview server of a web app after a config change.
Do not use when: deploying to production.

## Parameters
| Name | Meaning | How to find it | Example |
| `<app_dir>` | app folder | folder with the package manifest | `apps/store` |
| `<port>` | preview port | preview section of the build config | `4000` |

## Preconditions
- The build output exists in `<app_dir>`.

## Steps
1. In `<app_dir>`, stop the process listening on `<port>`, after confirming it is the preview server. Expect the port to be free.
2. Start it in the background. Expect a line naming `<port>`.
   ```bash
   npm run preview -- --port <port>
   ```

## Verify
- `curl -fsS http://localhost:<port>/` returns the app page.
````
