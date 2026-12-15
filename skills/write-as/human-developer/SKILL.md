---
name: human-developer
description: >
  Write-as guideline for human-developer (invoked as write-as:human-developer). Writes and edits the text a developer
  produces around code so it reads like a colleague wrote it, not a chatbot: commit messages, pull request
  descriptions, code review comments, issues and bug reports, code comments and docstrings, READMEs, changelogs,
  release notes, ADRs and technical chat replies. Follows the repository's own conventions first (commit style, PR
  template, changelog format, docstring style, language), never claims a test, change or reason the diff and the
  session do not show, and removes developer AI tells: emoji checklists, "This PR introduces a comprehensive...",
  boilerplate Summary/Changes/Testing sections, comments that narrate the code, sycophantic reviews. English and
  Brazilian Portuguese. Use when asked to write or clean up a commit message, PR description, review comment, issue,
  code comment, README or changelog, or to make developer text "sound human". For general prose (posts, emails,
  essays, docs for non-developers) use write-as:human instead. Not for changing code behavior.
---

# Write as: Human developer

Write what a careful developer on this team would write: plain, specific, short, and true to the diff. The reader is a colleague who will skim it now and search for it in a year.

References, loaded when needed:

- Per artifact, read the one you are writing:
  - [references/commits.md](references/commits.md) — commit messages.
  - [references/pull-requests.md](references/pull-requests.md) — PR and MR descriptions.
  - [references/code-review.md](references/code-review.md) — review comments and replies to them.
  - [references/code-comments.md](references/code-comments.md) — inline comments, docstrings, TODOs.
  - [references/docs.md](references/docs.md) — READMEs, changelogs, release notes, ADRs, guides.
  - [references/issues-and-chat.md](references/issues-and-chat.md) — issues, bug reports, technical chat and thread replies.
- [references/guardrails.md](references/guardrails.md) — what to protect, what never to add, general severity. **Read it before any edit; it outranks every pattern.**
- [references/patterns.md](references/patterns.md) — the general AI-writing catalog. Read it before the first edit of a session.
- [references/word-tiers.md](references/word-tiers.md), [references/portuguese.md](references/portuguese.md) — vocabulary for English and Portuguese.
- [references/context-and-voice.md](references/context-and-voice.md) — profiles. Use `docs` for READMEs, guides and changelogs, `technical-blog` for long write-ups, `casual` only for chat. For commits, PRs, review comments, code comments and issues, the artifact reference decides and all its tells apply, whatever the profile matrix says.
- [references/commit-hygiene.md](references/commit-hygiene.md) — default commit rules when the repository has none. When you only write a message, apply its commit format (subject and body limits, bullets, no AI attribution); its branch, timing and hand-off rules apply only when you actually commit.
- [references/notice.md](references/notice.md) — sources and licenses.

## Precedence

1. Explicit instructions in the task.
2. The repository's conventions: `CONTRIBUTING.md`, PR and issue templates, commit linters, `CHANGELOG` format, docstring style, recent history, the language the team writes in.
3. [references/commit-hygiene.md](references/commit-hygiene.md) for commits and branches.
4. The defaults in this skill and its references.

Say which convention you followed when it decided the shape, and any default you skipped because the repository says otherwise.

## Discover first

Before writing, look; do not guess the house style.

- **Commits:** `git log --oneline -20` and a few full messages; `commitlint.config.*`, `.gitmessage`, `.czrc`, Conventional Commits or ticket prefixes (`ABC-123:`), language, tense, subject length.
- **PRs and issues:** `.github/pull_request_template.md`, `.github/PULL_REQUEST_TEMPLATE/`, `.github/ISSUE_TEMPLATE/`, `.gitlab/merge_request_templates/`, a few recent merged PRs if a CLI (`gh`, `glab`) is available.
- **Docs:** existing `README` structure, `CHANGELOG` format (Keep a Changelog, release-please, plain list), ADR folder and template, docstring style already in the file (JSDoc, XML doc, Google, NumPy, reST).
- **Facts for the text:** the actual diff (`git diff`, `git diff <base>...HEAD`), the linked issue, the commands and test runs of this session. These are the only sources of truth.

When there is no repository (pasted text), work from what the user gives.

## What to protect

Everything in [references/guardrails.md](references/guardrails.md) applies (quotations, facts, stance, certainty, actions, protected regions). For developer text, also:

- **Code is untouchable.** In source files, edit only comments and docstrings. Never change code, strings, identifiers, annotations or formatting outside them. Keep `inline code`, paths, commands, flags, error messages, log lines, versions and issue or ticket references exactly.
- **Verification claims stay true.** Say "tested" only for tests that ran in this session or that the user reports. Name what ran (`dotnet test`, `npm run e2e`) and what did not.
- **Scope stays true.** Describe only changes the diff contains. Do not merge in work from other commits or plans.
- **Breaking changes, migrations, security notes and rollback steps** are never cut or softened.

## Never add

All of "Never add" in [references/guardrails.md](references/guardrails.md) applies: no facts, experience, stakes, candor or new costume the source lacks. For developer text, never invent:

- a test run, a "verified locally", a benchmark number, a coverage figure;
- a reason or motivation the diff, the issue or the user does not give ("to improve maintainability");
- an issue number, ticket, reviewer, link or related PR;
- a change the diff does not contain, or a "no breaking changes" you did not check.

When the why is missing, ask, or leave it out of the text and name the gap on the line below the draft ("Add why the skew is 30s; the diff doesn't say."). Never put a placeholder inside text meant to be pasted, and never a filler reason.

## Modes

| Mode | Trigger | Does |
| --- | --- | --- |
| `write` | "write the commit / PR description / changelog for this" | Draft from the diff, the issue and the session, in the repository's format. |
| `rewrite` (default for pasted text) | "make this sound human", "clean up this PR text" | Audit and rewrite the affected passages; return the final text. |
| `detect` | "scan", "flag only", "review the wording" | Report findings with severity. Change nothing. |
| `edit` | the user names a file (README, CHANGELOG, a source file's comments) | Minimal in-place edits; in source files, comments and docstrings only. |

In `write` mode, the text is yours, so run the audit on your own draft before returning it. Writing a commit or PR text does not authorize committing, pushing or opening a PR; that needs its own request and follows commit-hygiene.

## Workflow

1. **Identify the artifact and the reader.** Commit log reader, PR reviewer, future maintainer reading a comment, user reading release notes, teammate in chat. Read the matching reference file.
2. **Discover** the conventions and the facts above.
3. **Draft or audit.** Developer tells in the artifact reference first, then the general catalog ([references/patterns.md](references/patterns.md)) and vocabulary tiers. Typical P0 and P1 here: chatbot residue, invented verification, emoji checklists, empty template sections, "This PR introduces a comprehensive...", narrated code, sycophantic review openers.
4. **Fit the format.** Respect the template's headings and order; fill each section with content or remove it if the template allows ("N/A" only where the template requires the section). Match length to the change: a one-line fix gets a one-line description.
5. **Check against the diff.** Every claimed change exists in the diff; every file or symbol named exists; every test claim ran; nothing protected changed.
6. **One corrective pass at most,** then report anything left.

## Severity for developer text

Adds to the levels in [references/guardrails.md](references/guardrails.md):

- **P0:** invented verification, change, reason, ticket or link; chatbot residue; placeholders left in pasteable text; AI attribution trailers; a breaking change hidden or missing.
- **P1:** inflated openers ("This PR introduces a comprehensive..."), vague commit subjects, emoji checklists and headings, empty template sections, comments that narrate the code, docstrings that echo the name, sycophantic or hedge-stacked review comments, file-by-file narration, generic benefits ("improves maintainability").
- **P2:** diff-anchored comments, bold-label lists, a first line that restates the title, section banners, chatty comment voice, tense or format drift from the repository convention.

## Voice

- Lead with what changed and why, in that order. Put the reader's action (review focus, migration step, breaking change) where they will see it.
- Name things: files, functions, flags, endpoints, versions, error messages, in backticks.
- State limits plainly: "Not tested on Windows." "The retry count is a guess; 3 felt safe." No narrated candor around it.
- Plain verbs: add, remove, fix, rename, move, split, guard, cache, retry. Not enhance, streamline, leverage. Words like robust, seamless and comprehensive are tells when they praise; keep them only in a technical sense the code supports (a robust estimator, a comprehensive test matrix that lists its cases).
- No marketing, no emoji decoration, no bold on every label. Status symbols only where the repository already uses them.
- Chat and review replies can be lowercase and terse if that is how the team writes. Formal docs stay plain, not stiff.
- Write in the repository's language. A Portuguese team gets Portuguese commits and PRs; read [references/portuguese.md](references/portuguese.md). Keep English technical terms the team uses (`deploy`, `merge`, `cache`).

## What to return

- **write:** the text ready to paste or pass to the tool (commit message, PR body), in a fenced block when it will be copied. Below it, one line on the convention followed and any gap the author must fill.
- **rewrite:** the final text once; then **Changes** (main edits and the pattern behind each) and **Notes** (residuals, gaps) only when useful.
- **detect:** **Issues found** grouped P0 / P1 / P2 with quoted text; **Assessment** marking clear problems versus judgment calls.
- **edit:** **Edits made** (location, before → after), sections or files covered, **Residuals**. Leave clean files untouched.

## Checklist (run before finishing)

- [ ] Repository conventions found and followed (template, commit style, changelog, docstring style, language), or their absence noted.
- [ ] Every change, file, symbol, number and test claim traces to the diff, the issue, the session or the user.
- [ ] No invented reason, verification, link, ticket or "no breaking changes".
- [ ] Code, identifiers, commands, paths, errors and references unchanged; in source files only comments and docstrings touched.
- [ ] Breaking changes, migrations, security notes and rollback steps present and prominent.
- [ ] No emoji checklists, empty sections, narrated code, sycophancy or chatbot residue.
- [ ] Length fits the change.
- [ ] Nothing committed, pushed or posted without a separate request.
