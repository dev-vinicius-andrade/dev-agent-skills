# Issues, bug reports and technical chat

## Issues and bug reports

The reader is whoever picks it up, possibly months later. They need to reproduce it or understand the request without asking you.

Follow the repository's issue template. Without one:

- **Title:** the symptom and where. "Export drops rows after 10,000 in CSV mode", not "Bug in export" or "Issue with functionality".
- **Bug:** what you did (steps), what happened (exact error, log line, screenshot if supplied), what you expected, environment (version, OS, browser) when relevant.
- **Feature request:** the problem first, then the proposed change, then what you would accept instead.
- Paste errors verbatim in code blocks. Never paraphrase a stack trace.

| Tell | Example | Fix |
| --- | --- | --- |
| Hedged symptom | "It seems that there might potentially be an issue with..." | "Export fails with `RangeError` when..." |
| Missing repro | Long description, no steps | Steps the reader can run; flag what is unknown. |
| Inflated urgency | "This critical issue severely impacts the entire user experience" | The actual impact: who, how many, how often, if known. |
| Solution disguised as problem | "We need to migrate to Redis" | The problem it solves, then the proposal. |
| Chatbot frame | "I hope this provides enough context! Feel free to ask..." | Cut. |

## Technical chat and thread replies

Slack, Teams, Discord, issue and PR threads. Use the `casual` profile from [context-and-voice.md](context-and-voice.md): only the worst tells matter, and the team's register wins. Lowercase, abbreviations, "lol", fragments are fine if the team writes that way.

- **Answer first.** "Yes, it's safe to deploy. The migration is backwards compatible." Then the detail if needed.
- **Break at thought boundaries** in anything longer than two sentences; a dense block in a thread reads as pasted.
- **Do not recap** what the other person just said or did.
- **Status updates:** what happened, current state, next step, who you are waiting on.

| Tell | Example | Fix |
| --- | --- | --- |
| Acknowledgment loop | "Great question! You're asking about whether the deploy is safe." | "Yes, safe." |
| Recap-flattery | "Thanks for the detailed investigation into the cache issue and for the great analysis!" | "thanks" plus the answer. |
| Over-structure | Headings and bold bullets in a three-line Slack reply | Plain sentences. |
| Sign-off offers | "Let me know if you need anything else!" | Cut, unless it is a real handoff ("ping me if it fails again, I'm on until 6"). |

## Example

> Before: "Great question! 😊 To answer your question about the deployment: after a thorough investigation, it appears that the deployment should be safe to proceed, as the migration seems to be backwards compatible. Let me know if you have any other questions!"
> After: "yes, safe to deploy. the migration only adds a nullable column, old pods keep working."
> (The nullable-column detail must come from the diff or the thread.)
