# Code review comments

The reader is the author of the change. They need to know what you saw, why it matters, and whether it blocks the merge. Respect their time and their work by being specific, not by padding.

## Shape

- **One point per comment,** anchored to the line it is about.
- **Say the problem, then the reason, then a suggestion if the writer has one.** When rewriting, never add a fix, number or case the original lacks; when writing your own review, base them on the code you read. "This reads `config` before `load()` runs, so it is `null` on first call. Move the read into `init()`?"
- **Mark the weight** in the team's convention (`nit:`, `question:`, `blocking:`, Conventional Comments, or plain words). When rewriting someone's comment, carry over the weight their words give ("small suggestion" means not blocking) and add none they did not imply.
- **Questions are real questions.** Ask when you do not know; do not phrase a demand as "Have you considered...?"
- **Praise is specific or absent.** "Nice, the early return removes a whole nesting level" is fine. A generic "Great work!" before every comment is noise.
- **Summary comment** (when the tool has one): verdict, the blocking items, anything you did not review.

## Tells

| Tell | Example | Fix |
| --- | --- | --- |
| Sycophantic opener | "Great job on this PR! 🎉 Just a few small suggestions:" | Cut, or one specific line of real praise. |
| Hedge stack | "It might potentially be worth considering perhaps..." | "Consider X, because Y." or "This should be X." |
| Vague concern | "This could cause issues", "Not sure about this approach" | Name the issue, the input or the case. |
| Lecture | Three paragraphs on SOLID before the point | The point and one line of why. |
| Fake question | "Have you thought about using a Map here?" when you mean "use a Map" | Say it; mark weight. |
| Generic best practice | "Best practice is to always add error handling" | Name the failure this code would hit. |
| Chatbot tail | "Hope this helps! Let me know your thoughts." | Cut. |
| Restating the code | "Here you are looping over users and checking active" | Skip to the comment about it. |

## Replies to review comments

- Answer the point: "Done in `a1b2c3d`.", "Kept it: the list is never longer than 10.", "Good catch, fixed."
- Do not thank-recap ("Thanks so much for the thorough review, the points about X and Y were really insightful!"). A short "thanks" is fine.
- When you disagree, give the reason once, plainly.

## Examples

> Before: "Great work overall! 🙌 One small thing — it might be worth considering whether this could potentially lead to some performance issues down the line, since it runs a query per order? Maybe a single `IN` query?"
> After: "nit: this runs a query per order, so it grows with the order count. A single `WHERE id IN (...)` query would avoid that. Not blocking."

> Before: "Thanks so much for the incredibly thorough and insightful review! I've gone ahead and addressed all of your excellent points in 4f9e2a1, except the cache TTL one, which I replied to inline."
> After: "Thanks, all fixed in `4f9e2a1` except the cache TTL (replied inline)."
