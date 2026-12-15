<!-- GENERATED from shared/writing/context-and-voice.md by scripts/sync-shared.mjs. Edit the source, then re-run the script. -->

# Context profiles and voice

Two separate axes. A **context profile** sets how strict to be for an audience. A **voice** sets how the prose should sound. You can write blunt for a blog or warm for docs.

## Context profiles

| Profile | For | Character |
| --- | --- | --- |
| `linkedin` | short social posts | Fragments and visual formatting are the register; promotional language somewhat expected. |
| `blog` | long-form prose (default) | Everything at full strength except dashes (clusters only). |
| `technical-blog` | posts with code, APIs, architecture | Technical terms get a pass; lists and hedges like "may" are often accurate. |
| `investor-email` | high-trust business email | Tighten everything; promotion and inflation are the biggest risk. |
| `docs` | READMEs, guides, reference | Clarity over voice; lists, fragments and fixed skeletons are the format. |
| `casual` | chat, internal notes, quick replies | Catch only P0 patterns plus rows the matrix marks relaxed for `casual`. Everything else is skipped. |

**Pitches in any profile.** Launch posts, landing copy and sales emails are allowed to sell. Cut empty praise, vague attributions and inflation as usual, but keep the writer's enthusiasm, offer and call to action.

### Inferring the profile

| Signal | Profile |
| --- | --- |
| Under 300 words with hashtags or mentions | `linkedin` |
| Code blocks, API references, architecture | `technical-blog` |
| Salutation plus investor or fundraising language | `investor-email` |
| Steps, parameter docs, README structure | `docs` |
| Chat message, DM, Slack, Teams | `casual` |
| No strong signal | `blog`, but keep borderline context-dependent cases as judgment calls |

Say which profile you used when it decided a finding. The user can override it.

### Tolerance matrix

Rules not listed apply at full strength in every profile except `casual`, which audits only P0 patterns and its rows marked relaxed. *Strict* reviews every instance; *relaxed* flags clusters or clear cases; *skip* does not audit the rule; *extra strict* reviews every applicable instance, no repetition needed.

| Rule | linkedin | blog | technical-blog | investor-email | docs | casual |
| --- | --- | --- | --- | --- | --- | --- |
| Em dashes | strict | relaxed | relaxed | strict | relaxed | skip |
| Bold overuse | relaxed (bold hook OK) | strict | strict | strict | relaxed | skip |
| Emoji in headings | relaxed (1-2 at line end) | strict | strict | strict | skip | skip |
| Excessive bullets | skip | strict | relaxed | strict | skip | skip |
| Hedging, hedge stacks | strict | strict | relaxed | extra strict | relaxed | skip |
| Word tiers | strict | strict | partial | strict | relaxed | P0 only |
| Sales language | relaxed | strict | strict | extra strict | strict | skip |
| Tradeoff-free promises | strict | strict | relaxed | extra strict | relaxed | skip |
| Inflated significance | strict | strict | strict | extra strict | relaxed | skip |
| Copula avoidance | skip | strict | relaxed | strict | skip | skip |
| Uniform paragraphs | skip | strict | strict | strict | relaxed | skip |
| Numbered list inflation | relaxed | strict | relaxed | strict | skip | skip |
| Rhetorical questions | relaxed (1 hook OK) | strict | strict | strict | strict | skip |
| Transition phrases | skip | strict | strict | strict | relaxed | skip |
| Generic conclusions, future closers | skip | strict | strict | extra strict | skip | skip |
| Hashtag stuffing | strict | strict | strict | extra strict | skip | skip |
| Bare noun-phrase lists | strict | strict | relaxed | strict | relaxed | skip |
| Social endorsement closers | strict | strict | strict | strict | skip | relaxed |
| Mannered prose | strict | strict | strict | strict | strict | skip |
| Invented labels | strict | strict | strict | strict | strict | relaxed |
| Subjectless fragments, passives | relaxed | strict | relaxed | strict | skip | skip |
| "Less like X, more like Y" | strict | strict | strict | strict | strict | relaxed |
| Structure mode | strict | strict | relaxed | strict | skip | skip |

## Voice

Voice is optional. Without one, keep the source's register; do not impose a persona on text that already has one. Every voice is bounded by **Never add** in `SKILL.md`: it can bring out what the source has, never manufacture what it lacks.

- **`casual`:** contractions and direct conversational sentences; keep the first person and concrete touches the source has; everyday words, but keep jargon the audience needs. No forced fragments.
- **`professional`:** active voice when the actor matters; concrete claims from the source; keep an existing ask explicit; cut empty hedges, keep real uncertainty.
- **`technical`:** plain "X is Y"; imperative for instructions when the source uses it; keep accurate terms; lists and tables where content is list-shaped.
- **`warm`:** address the reader as "you" where the source already does; keep its acknowledgment; cut empty intensifiers; no performative empathy ("I completely understand how you feel").
- **`blunt`:** lead with the claim; cut windups; periods over dashes; no padding to three. Necessary uncertainty survives even here.

Default pairings: casual with `casual`, professional with `linkedin` or `investor-email`, technical with `docs` or `technical-blog`.

**Composition.** Apply the context profile and each pattern's keep conditions first. An inferred voice never re-enables a rule the profile skips. An explicit voice may change how editable prose expresses material already present (for example, recast it out of the first person), but never source facts, protected regions or certainty. When the user asks for a transformation such as "no first person", apply it to the whole editable text, not just the opening.

## Writing samples

When the user gives a sample of their own writing (`--sample`, or pasted and labeled), it outranks the patterns for style.

1. Privately identify up to three recurring habits: sentence length pattern, contraction rate, capitalization, punctuation, how paragraphs open, favorite words.
2. Apply those habits to the draft. If the writer says "stuff" and "things", keep that register; do not upgrade their vocabulary.
3. Under about 150 words of sample, use only habits the draft also shows, and say the evidence is thin. Never infer a ban from something the sample merely lacks.
4. Use the sample for style only. Never copy its anecdotes, signature phrases, opinions, facts or names into the draft; what happened in the sample is a separate story.
5. Check that the rewrite makes sense to someone who never saw the sample.

> Sample: I know how early you get up. It meant a lot that you stayed for the last song.
> Draft: Your presence at my first exhibition meant a great deal to me, particularly given your aversion to galleries.
> Rewrite: I know how much you hate galleries. I'm so glad you came to my first show anyway.

Do not search for samples, save a profile, or send a sample anywhere. If the sample is for another audience or is empty, say so and fall back to the draft's own voice.

## Genre defaults without a sample

Keep technical and reference writing plain. A pitch can be enthusiastic, a request polite, a complaint furious. In chats, comments, rants and angry reviews, keep lowercase, abbreviations, fragments and emphatic stops ("Worst. Service. Ever."). A plain "let me know" in a message is fine. Let the writer's own reactions set the tone.
