# Commit messages

The reader scans `git log --oneline`, runs `git blame` on a line in a year, or bisects at 2 a.m. They need what changed and why, findable by a word they would search for.

## Shape

Follow the repository's convention first: Conventional Commits (`fix(auth): ...`), a ticket prefix (`ABC-123: ...`), gitmoji, tense, language, case. Copy what `git log` shows, including whether bodies exist at all.

Without a convention, use [commit-hygiene.md](commit-hygiene.md): subject at most 20 characters, body as bullets of at most 15 characters per line, at most 15 lines. The limits are tight on purpose. Count characters before returning.

- **Subject:** imperative, says what the commit does ("Fix token refresh", "Corrige refresh"). No trailing period. Specific enough to tell it apart from the next ten commits; drop articles and filler before dropping the noun.
- **Body (when the why is not obvious):** bullets with why the change was needed, what it affects, anything surprising. Not a list of every file; the diff has that. When the why does not fit the limits, keep the short bullet and put the full reason in the PR description.
- **Missing why:** leave the body out and tell the author below the draft; never `Why: ?` inside the message.
- **Trailers:** only the ones the repository uses (`Refs: #123`, `BREAKING CHANGE:`). Never AI attribution (`Co-Authored-By` an assistant, "Generated with").

## Tells

| Tell | Example | Fix |
| --- | --- | --- |
| Vague subject | "Update files", "Fix bug", "Improvements", "Refactor code", "Ajustes" | Name the thing and the change. |
| Inflated verbs | "Enhance", "Streamline", "Revamp", "Introduce comprehensive", "Implement robust" | add, fix, remove, rename, move, split, guard. |
| Narrating the diff | Body lists "Updated `a.ts`, modified `b.ts`, changed `c.ts`" | Cut; say why instead, or drop the body. |
| Invented why | "to improve code quality and maintainability" with no source | Ask, or leave the body out. |
| Bundled concerns | "Fix login, add logging, rename helpers" | Suggest splitting (commit-hygiene: one concern per commit). |
| Past tense or "This commit" | "Added X", "This commit adds X" | Follow repo tense; default imperative "Add X". |
| Emoji decoration | "✨ feat: 🚀 add awesome caching layer 🎉" | Drop, unless the repo uses gitmoji, then one code as specified. |
| Bullet body with bold labels | "- **Performance:** improved performance" | Plain short bullets (or the repo's form), only what the subject does not say. |
| Hedged or chatty | "Attempt to maybe fix the issue with...", "Let me know if..." | State what it does; uncertainty goes in one plain line. |

## Examples

> Before: `✨ feat: Implement comprehensive and robust caching mechanism to enhance performance`
> After, repo uses Conventional Commits and no length limit: `feat(api): cache product lookups for 60s`
> After, commit-hygiene defaults: `Cache lookups 60s` (17)

> Before:
> ```
> Updated the authentication service
>
> This commit updates the authentication service to improve reliability
> and maintainability. Modified AuthService.cs and TokenStore.cs.
> ```
> After, commit-hygiene defaults:
> ```
> Refresh token early
>
> - 30s skew
> - Stops 401s
> ```
> (Subject 19 characters, bullets 10 and 12. The "30s" comes from the diff, "401s" from the linked issue; without the issue, drop that bullet and ask.)

> Keep: `Fix empty cart total` (20; already specific, no body needed).
