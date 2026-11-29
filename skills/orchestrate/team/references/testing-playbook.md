# Testing Playbook: the Happy Path and the Mistake-Making User

Apply the categories that fit the feature. For each, ask: what does the user (or caller) get wrong, and does the application fail safely, clearly and recoverably?

## 1. Happy path

- Every acceptance criterion, with realistic data, start to finish.
- The same flow twice in a row (idempotent where it should be; no leftovers from the first run).

## 2. Input mistakes

- Empty, whitespace-only, missing required fields.
- Too long, too short, exactly at each limit, one past it.
- Wrong type or format: letters in numbers, bad dates, invalid email / URL / id, wrong decimal separator, leading / trailing spaces.
- Negative, zero, huge numbers; overflow; precision (money).
- Unicode: accents, emoji, right-to-left text, combining characters; copy-pasted text with hidden characters.
- Injection-shaped input: HTML / script tags, SQL quotes, path traversal (`../`), template braces — must be stored and shown as text, never executed.
- Duplicates: the same item added twice, names differing only by case.

## 3. Flow mistakes

- Steps out of order, skipping a step, deep-linking into the middle of a flow.
- Back button, refresh, closing and reopening mid-flow; two tabs with the same flow.
- Double-click / double-submit; repeated retries.
- Cancelling halfway; leaving a form dirty and navigating away.
- Using the feature with no data at all (empty states) and with a lot of data (pagination, long lists).

## 4. State and data

- Stale data: someone else changed or deleted the item meanwhile (concurrent edit, 404 / 409 handling).
- Referenced items missing (deleted parent, orphaned child).
- Time: time zones, DST changes, end of month / year, leap day, server vs client clock.

## 5. Network and dependencies (frontend and service calls)

- Slow responses (loading state, no double requests), timeouts, offline.
- Server errors (500, 503) and malformed responses: the UI shows a recoverable message, not a blank screen.
- Partial failure: one of several calls fails.
- Retries do not duplicate side effects.

## 6. Permissions and identity

- Not signed in; signed in as a user without the right role; another user's id in the URL or body.
- Expired session mid-flow.
- Error messages do not leak whether a resource exists to users who may not see it.

## 7. Concurrency and load (when relevant)

- The same action from two clients at once (last-write-wins vs conflict detection).
- Many items at once (bulk endpoints, large uploads): limits enforced with clear errors.

## 8. Accessibility and usability (UI)

- Keyboard only: every action reachable, focus visible, focus returns after dialogs.
- Screen-reader names on inputs, buttons and errors; errors announced and linked to their field.
- Error messages say what went wrong and how to fix it, in the user's terms.

## What makes a good finding

- Reproducible steps, expected vs actual, severity (role-tester.md).
- For resilience suggestions: name the failure mode and the cheapest fix (validate earlier, typed error instead of 500, disable button while pending, optimistic UI with rollback, idempotency key, clearer message).
- Never "it works on my machine": state the build / branch tested.
