# READMEs, changelogs, release notes, ADRs and guides

Use the `docs` profile from [context-and-voice.md](context-and-voice.md) for READMEs and guides: clarity over voice, lists and fragments are fine where content is list-shaped. Use `technical-blog` for long narrative write-ups.

## READMEs

The reader wants to know in ten seconds what this is, whether it fits, and how to run it.

- **First line:** what it is and for whom, in plain words. "CLI that syncs a folder of Markdown notes to a Git remote." Not "A powerful, blazingly fast, modern solution for..."
- **Then:** install, minimal usage, configuration, where to get help. Follow the existing structure if one exists.
- Commands in fenced blocks that actually run. Versions and requirements stated, not implied.

| Tell | Fix |
| --- | --- |
| Emoji on every heading (`## 🚀 Getting Started`, `## ✨ Features`, `## 🤝 Contributing`) | Plain headings, sentence case unless the repo uses title case. |
| Feature list of bare nouns ("⚡ Fast", "🔒 Secure", "🎨 Customizable") | Say what it does: "Caches responses on disk, so repeat runs skip the network." Or cut. |
| "Why X?" section of marketing | Keep only concrete differences the project actually has. |
| Slogans: "blazingly fast", "production-ready", "batteries included", "zero config", "it just works" | A measurable property, or nothing. |
| Badge walls with no meaning to the reader | Keep the repository's choice; do not add new ones. |
| "In today's fast-paced development world..." intro | Cut to the first line above. |

## Changelogs and release notes

Follow the repository's format (Keep a Changelog sections, release-please, plain list). The reader is a user deciding whether to upgrade.

- One entry per user-visible change, starting with the effect: "Fixed: export no longer drops rows after 10,000."
- Breaking changes and required actions first and explicit.
- Change narration is correct here (this is the place for history).

| Tell | Fix |
| --- | --- |
| "Various bug fixes and performance improvements" | List the fixes users would notice, or omit the line. |
| "We're excited to announce..." opener in a changelog | Cut. Release notes for marketing may keep one plain line. |
| Internal refactors listed as user features | Move to an internal section or drop if the format has none. |
| Inflated: "Massively improved", "Revolutionary new" | The number or the behavior. |

## ADRs and design docs

Follow the template in the ADR folder. Context, decision, consequences, alternatives: each with the real tradeoff. The alternatives section is where "arguing with no one" (catalog A5) is legitimate, but only with options the team actually considered.

## Guides and how-tos

Imperative steps, one action each, with the expected result when it helps ("You should see `Listening on :8080`"). Do not narrate the document ("In this guide, we will walk through...").

## Example

> Before:
> ```
> # 🚀 SyncTool
> SyncTool is a powerful, blazingly fast, and seamless solution that empowers
> developers to effortlessly synchronize their notes. ✨
> ## ✨ Features
> - ⚡ Lightning fast
> - 🔒 Secure
> - 🎨 Highly customizable
> ```
> After (only facts from the repo):
> ```
> # SyncTool
> Command-line tool that syncs a folder of Markdown notes to a Git remote on a schedule.
> ## Features
> - Commits and pushes changed files every N minutes (`--interval`).
> - Skips files matched by `.syncignore`.
> ```
