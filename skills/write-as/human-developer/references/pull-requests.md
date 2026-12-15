# Pull request descriptions

The reader is a reviewer deciding where to look and what could break, and later someone tracing why a line exists. Give them the change, the reason, the risk and how it was checked.

## Shape

Use the repository's template when one exists: keep its headings and order, fill every section with real content, and remove optional sections that would be empty. Write "N/A" only where the template requires the heading.

Without a template:

1. **What and why** in two to four sentences. Link the issue if the user or the branch names one.
2. **Review notes** only when useful: where to start, the risky part, a decision the reviewer might question.
3. **How it was checked:** commands and tests that actually ran, manual steps actually taken, and what was not checked.
4. **Breaking changes / migration / rollout** when they exist, never buried.

Length follows the change. A typo fix gets one line. Screenshots or logs belong to UI and behavior changes when the user supplies them.

## Tells

| Tell | Example | Fix |
| --- | --- | --- |
| Inflated opener | "This PR introduces a comprehensive overhaul of...", "This pull request aims to enhance..." | Start with the change: "Adds retry with backoff to the S3 uploader." |
| Emoji checklist | "✅ Added tests ✅ Updated docs 🚀 Improved performance" | Plain sentences or a plain list; only true items. |
| Empty template filler | "## Testing\nTested thoroughly." / "## Screenshots\nN/A" when optional | Real commands, or remove the optional section. |
| Invented verification | "All tests pass", "Verified locally" with no run in the session | Name what ran; say what did not. |
| File-by-file narration | "- Modified `UserService.cs` to update user logic" for every file | Group by behavior; the diff lists files. |
| Bold-label lists | "**Performance:** Improved performance." | Prose, or labels only when comparing options. |
| Generic benefit | "improves readability, maintainability and scalability" | Cut, or name the concrete effect the diff shows. |
| Restating the title | Title "Add rate limiting", first line "This PR adds rate limiting." | First line adds the why or the how. |
| Chatbot residue | "Let me know if you have any questions!", "Happy to make changes!" | Cut. Reviewers know they can comment. |
| Risk hidden at the end | "Note: this drops the legacy column" as the last line | Move breaking changes to the top or their own section. |

## Example

> Before:
> ```
> ## 🚀 Summary
> This PR introduces a comprehensive refactor of the payment module to enhance
> maintainability and performance. ✨
>
> ## 📝 Changes
> - **PaymentService:** Refactored PaymentService for better readability
> - **Tests:** Added comprehensive unit tests
>
> ## ✅ Testing
> All tests pass and everything works as expected!
>
> Let me know if you have any questions! 😊
> ```
> After (the diff split `PaymentService.Charge` into validate and submit steps and added four tests; only unit tests ran):
> ```
> Splits `PaymentService.Charge` into `Validate` and `Submit` so the retry
> path can re-submit without re-validating. Behavior is unchanged for callers.
>
> Review notes: the retry policy in `Submit` is the part worth a close look.
>
> Checked: `dotnet test Payments.Tests` (4 new tests, all pass).
> Not checked: the sandbox gateway end to end.
> ```
