# Code comments and docstrings

The reader has the code open. A comment earns its place by saying what the code cannot: why it is this way, what would break, what is not obvious. In source files, edit only comments and docstrings; never touch code.

## Shape

- **Why over what.** "Retry once: the gateway drops the first request after idle" beats "Retry the request".
- **Warnings and constraints:** ordering requirements, thread safety, units, invariants, known bugs worked around (with the link if there is one).
- **Docstrings** follow the style already in the file or the language standard (JSDoc, XML doc, Google, NumPy, reST). Describe contract: parameters, return, errors thrown, side effects. Do not restate the signature.
- **TODO / FIXME** in the repository's format, with an owner or issue if the team does that.
- **Delete** comments that restate the code, when the user's scope is a cleanup. Report them in `detect`.

## Tells

| Tell | Example | Fix |
| --- | --- | --- |
| Narrating the code | `// Increment counter by 1` above `counter++` | Delete. |
| Diff-anchored | `// Updated to use the new API`, `// Changed from forEach to map` | Describe current behavior or delete; history belongs in the commit. |
| Docstring echoing the name | `/** Gets the user. @param id The id. @returns The user. */` on `getUser(id)` | Say what is not obvious (not found returns `null`? throws?), or keep it minimal. |
| Inflated docstring | "This robust utility function seamlessly handles comprehensive validation..." | "Validates X. Throws `ValidationError` when Y." |
| Section banners | `// ===== HELPER FUNCTIONS =====` everywhere | Keep only if the repository uses them. |
| Chatty voice | `// Here we're going to loop through...`, `// Let's handle the edge case` | Plain statement or delete. |
| Emoji and bold | `// 🚀 Fast path!`, `// **IMPORTANT**` | `// Fast path: skips validation for cached keys.` / `// Must run before init().` |
| Obvious "Note:" | `// Note: this function returns a value` | Delete. |
| Invented rationale | `// Using a Map for better performance` with no evidence | Keep only if the reason is known; else delete or ask. |

## Examples

> Before:
> ```ts
> // This function seamlessly handles the retrieval of user data from the database
> // Loop through each user and check if they are active
> for (const user of users) {
> ```
> After:
> ```ts
> // Inactive users stay in the table for 30 days (GDPR export window), so filter here.
> for (const user of users) {
> ```
> (The 30-day reason must come from the code, the issue or the user; otherwise just delete the two comments.)

> Keep: `// Order matters: the auth middleware reads the session that this one sets.`
