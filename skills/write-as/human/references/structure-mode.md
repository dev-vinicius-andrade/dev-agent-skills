# Structure mode

Audits a piece's order and development: its skeleton. Read-only. No score. Sentence-level patterns are out of scope; a user who wants both runs `detect` too.

## When it applies

Check the profile first ([context-and-voice.md](context-and-voice.md), row "Structure mode"):

- `docs` skips: a README, guide or reference page follows a fixed skeleton on purpose. Release notes, changelogs and migration guides skip under any profile.
- `casual` skips: a chat message has no skeleton worth auditing.
- `technical-blog` is relaxed: tutorial steps or examples that can swap without breaking a dependency are not findings; a missing prerequisite or broken transition still is.
- Everything else is strict.

When it skips, return one line naming the profile and why, and stop. When a piece has both step-by-step docs cues and code cues, choose by purpose: product setup or reference documentation is `docs`; a standalone tutorial or a post that argues is `technical-blog`. Say which.

## Extract the skeleton

Number the beats in order. A beat is one move: a claim, an example, evidence, an objection, a turn, a recap or an ask. Consecutive paragraphs making one move are one beat; one paragraph can hold two. Describe each in a few words from the source's own terms and locate it by heading or paragraph number. Add no claims.

## Run five checks

Report each check, and say so when it finds nothing.

1. **Beat order.** Flag a swappable pair of beats when the piece promises a progression or needs a connection the order fails to make, and transitions the argument needs but lacks. Parallel examples and lists the piece presents as parallel can swap. A conventional order (problem, approach, result) is fine when the content follows it.
2. **Thesis or lesson statements.** Count each statement of the central claim or takeaway, with its beat and form: first statement, restatement in new words, or closing summary. A first statement plus one closing summary passes. Flag any other restatement that adds no fact, example or turn. If no beat states a thesis, say so; that is a finding only when the piece argues.
3. **Threads.** Each question, promise, setup or example the piece opens: resolved (with the beat where it pays off) or open. An open thread is a finding when the piece implied it would return. A question left open on purpose, and labeled as such, passes.
4. **Tangents.** A beat that serves neither the main purpose nor a thread that advances it. Give the count and list them. A labeled aside ("a side note:") is judged the same way and reported as a judgment call.
5. **Named versus vague references.** Each mention of a source, person, organization, study, product or event the piece relies on: named, or vague ("experts", "many teams", "recent research"). A number does not name its source. Give both totals and list the vague ones.

## Return

- **Skeleton:** the numbered beats.
- **Findings:** the five checks, each with beat numbers.
- **Assessment:** for each finding, clear problem or judgment call. If nothing is wrong, say the structure is clean; do not return the source text.

State the profile used and why, that no score is reported, and that no edits were made. Do not propose a new outline unless asked. A request to fix the structure is a `rewrite` or `edit` request with restructuring scope.

A skeleton is a writing signal, not evidence of who wrote the piece.
