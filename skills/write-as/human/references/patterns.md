<!-- GENERATED from shared/writing/patterns.md by scripts/sync-shared.mjs. Edit the source, then re-run the script. -->

# Pattern catalog

Each entry gives what to watch for, how to fix it and what to keep. A match is a candidate, not an edit: check the keep conditions, the context profile ([context-and-voice.md](context-and-voice.md)) and the meaning first. Entries marked *weak alone* justify an edit only together with other problems in the same passage. Any of these choices can be deliberate. Severity tags (P0, P1, P2) match [guardrails.md](guardrails.md).

Examples are illustrative. Replacement wording never brings new facts: when a fix needs a detail the source does not give, flag the gap.

Contents: [A. Staging instead of stating](#a-staging-instead-of-stating) · [B. Rhythm by rule](#b-rhythm-by-rule) · [C. Inflation and borrowed authority](#c-inflation-and-borrowed-authority) · [D. Formatting by rule](#d-formatting-by-rule) · [E. Leftovers from the chat and the draft](#e-leftovers-from-the-chat-and-the-draft) · [F. Writing for the wrong reader](#f-writing-for-the-wrong-reader) · [G. Social, launch and marketing tells](#g-social-launch-and-marketing-tells) · [H. Whole-piece tests](#h-whole-piece-tests)

## A. Staging instead of stating

Check these first. When a stock phrase hides a useful point, give that point the space it needs.

### A1. Not X but Y (P1)

Watch for "not just X, but Y", "it's not X, it's Y", "less X, more Y", "rather than simply / merely", "is not simply", a clipped tail ("no guessing"), a denial in one sentence and the correction in the next, and the countdown ("It's not the price. It's not the features. It's the trust.").

Fix: remove the negative half when it invents a position nobody took, and state the positive claim. If the positive half is itself inflated ("a whole new way of working", "uma verdadeira revolução"), keep the writer's stance once in plain words and drop the ornament ("It changes how the team works", "é uma revolução"); never delete the stance outright. Keep a real correction, or a contrast where both halves inform. Spec inventories ("no dependencies, no telemetry") are list content.

> Before: It's not just a new key. It's a milestone. For the first time, I have a place of my own.
> After: This key opens the first place I've ever had to myself.
> Keep: We didn't lose the backups. We lost the encryption keys.

Related, same fix:

- **Negation chains:** "No fluff, no filler, no jargon." / "It didn't ask. It didn't wait." / "Don't call it a pivot. Call it a reset." Say what the thing is. Mid-sentence factual inventories ("takes no arguments, no headers and no body") are fine.
- **Invented contrast pairs:** one half is a real term, the other is a mirror invented for balance ("false precision rather than genuine accuracy"). Use a real opposite or drop the contrast.
- **"Less like X, more like Y" reframes:** "feels less like a report and more like a conversation." Keep one only when the concrete difference follows at once.

### A2. One-line closers and dramatic fragments (P1)

Watch for a verdict that repeats the paragraph ("That is the real win", "Let that sink in", "This matters because...", a closing "Overall" or "Ultimately"), and one event drawn out into tiny sentences with a one-line payoff.

Fix: cut the moral after an example, scene or number; do not write a new moral in its place. Put a repetition count back with the action. Keep a consequence the reader could not infer, a deliberate interruption, a change of mind, and a rhythm the writer established.

> Before: I called my sister to tell her I got the job. She screamed so loudly I had to hold the phone away from my ear. That's the power of family support.
> After: When I called to tell my sister I got the job, she screamed so loudly I had to hold the phone away from my ear.

> Before: The printer jammed. Then it jammed again. And again. All in ten minutes.
> After: The printer jammed three times in ten minutes.

Related:

- **Manufactured punchlines:** runs of clipped fragments where every beat lands like a quote ("No aesthetic prior. No nostalgia. The old rules were gone."). Keep the one fragment that earns its emphasis; fold the rest into sentences.
- **Setup and reversal:** two or more paraprosdokians in one piece ("We planned for every failure mode. Except the one that happened."). Keep one supported reversal.
- **Stranded auxiliary contrast** as a recurring rhythm ("The tool died; the data didn't."). One is style; ration the rest. *Weak alone.*
- **Repeated empty concessions:** "Not always. Not perfectly." staged across a passage without saying where the claim fails.

### A3. Sayings that sound deep (P1)

Watch for "at its core", "what really matters", "the deeper issue", "X is the currency / language / architecture of Y", "X becomes a trap", "not a tool but a mirror". Also persuasive-authority tropes: "the real question is", "fundamentally", "make no mistake", "the truth is".

Fix: if a metaphor makes an unfamiliar idea easier, keep it. If it makes an ordinary claim sound profound, say what happened. Keep quotations and established idioms ("time is money").

> Before: Trust is the currency of remote work. At its core, it's about keeping commitments across time zones.
> After: We work across time zones. I count on you to do what you promised while I'm asleep.

**Mannered prose (P2):** a figure of speech standing in for a plain claim ("Temperature is a dial worth turning here" for "try a few temperatures"). Stock idioms such as "moves the needle", "does the heavy lifting", "earns its keep" can hide the claim. Test: would a literal phrase say it more exactly? Carve-out: essays, columns, fiction, speeches and writers whose voice runs on figures.

### A4. Staged run-up before the point (P1)

Watch for an announcement of the next sentence: "I'm thrilled to announce", "Let's dive in", "Here's the thing", "Here's what you need to know", "Honestly?", "the part nobody tells you", "Here's what caught my eye". Also engagement hooks: "The catch?", "The kicker?", "The best part?", "Plot twist:", "The result?", "Real talk:".

Fix: delete the hook and state the thing. Name what a vague "the part" points to. Keep a real comparison ("the slowest step"), a literal part of a whole, a warning the reader needs. "Look" and "honestly" can be ordinary speech.

> Before: Here's what you need to know. Sharing a build folder saves space. The part nobody tells you about? One checkout can run another checkout's code.
> After: Sharing a build folder saves space, but one checkout can run another checkout's code.

Related: **rhetorical question openers** that stall ("So why should you care?"), **stacked rhetorical questions** ("Do I know how it works? Where it breaks?"). Keep at most one question; never invent its answer. FAQs, interviews and dialogue are fine.

### A5. Arguing with no one (P1)

Watch for an objection nobody raised: "I'm not saying", "don't get me wrong", "some might say", "a tempting approach would be". Also **false concessions** with two vague halves ("While X is impressive, Y remains a challenge") and **dramatized crowds** ("while everyone else was still debating", "the call most leaders won't make").

Fix: cut the strawman and keep the claim. Keep a tradeoff the reader faces, a real objection the writer answers, and literal simultaneity in narrative.

> Before: I'm not saying documentation doesn't matter. You could categorize the problem another way, but the issue is whether the agent can use the instruction when it acts.
> After: Can the agent use the instruction when it acts?
> Keep, in a design note: Restarting the service would drop every active session, so we rotate the tokens in place.

## B. Rhythm by rule

### B1. Forced triads (P2)

Test each item for a distinct idea. Keep three real items, their order and their weight. Cut filler that only makes a list sound complete; never add or drop an item to hit a rhythm. When every item is empty praise ("efficiency, agility and scalability" with nothing behind them), cut the whole list and name it under Changes so the writer can back it with evidence. Watch for the same habit across paragraphs (example, imagined benefit, lesson) and for a **colon into a triple** whose content really has two or four parts.

> Before: The workshop offers connection, collaboration and community. Each person brings a draft and reads a partner's work.
> After: Bring a draft to the workshop. You'll swap with a partner, read what they wrote and get a reader for your own piece.

### B2. Repeated sentence openings (P2)

When consecutive sentences repeat the subject or opener mechanically ("Maybe... Maybe... Maybe..."), combine them or start with the action. Check whole paragraphs for the same sequence of moves. Keep a repetition that carries a deliberate rhythm, and ordinary pronoun runs in narration.

> Before: She checked the address. She checked the number on the door. She knocked.
> After: She checked the address against the number on the door before she knocked.

### B3. Dashes as the universal connector (P2, *weak alone*)

When em dashes (or spaced dashes, or `--`) keep joining clauses, show the relationship with words or punctuation: comma, period, colon, parentheses. Strictness depends on the profile: review each dash in `linkedin` and `investor-email`, flag only clusters in long-form profiles, skip in `casual`. Keep a deliberate pause and leave quotations alone. Keep dashes in code, commands, paths, URLs, ranges and notation (20–25 °C, pp. 12–18), and the separator in `- **Term** — description` list items. Never add a dash during a rewrite.

> Before: The policy — announced without warning — affects thousands of workers — and it takes effect today.
> After: The policy, announced without warning, takes effect today and affects thousands of workers.
> Keep: I was going to say yes — then I saw the deposit.

### B4. Stacked qualifiers (P1 for predictions, else P2, *weak alone*)

Collapse redundant stacks: "could potentially", "may eventually", "might arguably", "it could be argued that... might suggest". Keep the single qualifier that carries the real uncertainty, plus scope, safety notices and legal conditions. "Perhaps" and "tends to" are often precise. If the intended confidence is unclear and it matters, ask.

> Before: It could potentially be argued that the survey might suggest returns are rising. We can't tell whether the policy caused it.
> After: The survey suggests returns may be rising. We can't tell whether the policy caused it.

**Parenthetical hedging:** "(and, increasingly, Z)", "(or, more precisely, Y)". Give the aside its own sentence or cut it.

### B5. Hyphenated pairs everywhere (P2, *weak alone*)

Follow the writer's style guide. Stacked compound modifiers ("a high-quality, well-architected, future-proof solution") cut to the one that matters. "A well-documented process" can become "the process is well documented". Close standard compounds ("code-base" → "codebase", "data-set" → "dataset"); drop attributive hyphens used adverbially ("in real-time" → "in real time", keep "real-time analytics"). Keep compounds that need their hyphens ("third-party", "server-side").

### B6. Passive voice and missing subjects (P2, *weak alone*)

Name the actor when it clarifies responsibility and the source identifies them. Keep the passive when the actor is unknown or irrelevant. Compact labels ("No configuration needed") work in interfaces, README feature lists, changelogs and commit subjects. **False agency** ("The decision emerged after the offsite") hides who chose: name them if the source does, otherwise ask. Never invent "we" or "you".

> Before: An error was made on our end and you were charged twice. A refund was issued today.
> After: We charged you twice. I'm sorry about that. We refunded the extra charge today.

### B7. Synonym cycling (P1)

A paragraph rotating "developers... engineers... practitioners... builders" for the same people. Use the clearest term consistently. Three uses of the right word is fine; forced variety reads as a thesaurus.

## C. Inflation and borrowed authority

### C1. Overused AI words (P1, *weak alone* for Tier 2 and 3)

Clusters of vague judgments and formal connectors: "additionally", "crucial", "delve", "enduring", "intricate", "landscape", "pivotal", "robust", "showcase", "tapestry", "testament", "underscore". Full English tiers and replacements: [word-tiers.md](word-tiers.md). Portuguese: [portuguese.md](portuguese.md).

Replace empty praise with detail from the source. Keep a precise technical term ("robust estimator", "test harness"), a literal use and a word the writer likes. One match proves nothing.

> Before: Additionally, the widespread adoption of pasta is an enduring testament to Italian influence on the Somali culinary landscape.
> After: Pasta dishes such as baasto became common in Somalia under Italian colonial rule.
> Keep: The key was in the lock. I turned it quietly so the dog wouldn't wake up.

**Hollow intensifiers:** "genuinely", "truly", "real" ("a real improvement"), "quite frankly", "actually" used only for emphasis. Delete. Keep "actually" when it marks a stated expectation gap ("We expected a cache hit. It was actually a miss."). **Real/actual inflation** on abstract nouns ("real utility", "true product-market fit") drops the adjective unless the fake version is named ("actual revenue, not grants"). **Moral adjectives** on things that cannot be moral ("honest shape", "faithful number"): state the property if the source gives it.

### C2. Inflated significance (P0 on routine events)

Watch for an ordinary change called a milestone, a watershed or a pivotal moment; a sweeping trend claim; an automatic prediction of success; a routine fact placed "in the wider history of"; a subject said to have "shaped conversations about"; hedge-then-puff ("Though it saw limited use, it contributes to..."). Check stock sections about challenges, awards and future prospects. Also **generic future closers** ("may become one of the most important narratives of the next cycle") and **novelty claims** ("a failure mode nobody talks about", "she coined the term" without support).

Fix: state what happened and let the reader judge. If the sentence still works with the inflation clause deleted, delete it. A tiny imagined scene that dramatizes a result ends on the result. Keep real plans, awards, results, the writer's own judgment and a specific experience they recount.

> Before: Exporting a 2 GB file used to take 14 minutes. Now it takes 11. That's the kind of improvement that changes how teams think about work.
> After: Exporting a 2 GB file now takes 11 minutes, down from 14.
> Keep: On Tuesday I used those three minutes to ring my dad back.

### C3. Vague connection or association (P2)

Name the relationship behind "associated with", "connected to", "linked to", "involved in" when the source tells you. Keep the general wording if that is all you know; an association in a study can be the exact finding.

> Before: I was involved in the family bakery from the age of ten, with responsibility for folding boxes.
> After: At ten, I folded boxes in the family bakery.

### C4. Shallow -ing phrases (P1)

Check what follows ", highlighting / underscoring / reflecting / symbolizing / showcasing / signaling". If the object is an abstract significance claim (commitment, legacy, importance), cut it or replace it with a consequence the source gives. Same move without -ing: "this represents a broader shift", "it speaks to". Keep an actual consequence ("ensuring that two workers never share a key"). Keep the difference between a viewer's reading and the artist's intent.

> Before: The last bus now leaves at 11:15, accommodating workers whose shifts end at 11.
> After: If your shift ends at 11, you have 15 minutes to catch the last bus. It leaves at 11:15.

### C5. Sales language (P1)

"Breathtaking", "nestled in the heart of", "groundbreaking", "must-visit", "vibrant hub", "thriving ecosystem". Replace with what the reader will find. **Tradeoff-free promises** ("ship faster without sacrificing quality") give the reader nothing to check: keep the benefit, cut the cost denial ("ship faster"), and note it under Changes. Keep the clause when its object is concrete ("restart without losing data") or the source backs it. **Formulaic challenges** ("Despite challenges, it continues to thrive") name the challenge or go. **Dev-blog slogans** ("it just works", "zero config", "batteries included") become a concrete behavior only if the source states one. Keep a pitch's enthusiasm, offer and call to action.

> Before: Our charming guesthouse boasts an unbeatable location opposite the ferry terminal.
> After: When you get off the ferry, look across the street from the terminal. That's our guesthouse.

### C6. Borrowed authority (P0 for vague attributions)

"Experts say", "studies show", "research suggests", "independent tests show", a list of outlets standing in for an argument, "featured in national outlets and tech publications", a "robust digital presence", rapid-fire historical analogies ("like the printing press and the internet before it"). Name the source and what it said if the source text gives it. Otherwise: when the appeal is the claim's only support and the claim is generic ("Experts agree visibility is crucial"), cut the whole sentence; when the claim matters to the argument, keep it attributed and flag the missing source. Never strip the attribution and leave the claim as the writer's own assertion. A number does not name its source. Keep relevant credits, audience figures and checkable validation ("SOC 2 Type II, audited by...").

> Before: Experts say the small print on our invoice is a major source of confusion. In our test, seven of ten people missed the due date.
> After: We asked ten people to read our invoice. Seven missed the due date in the small print.
> Keep, in a biography: Her work has appeared in the Financial Times and Wired.

### C7. Avoiding is, are and has (P2)

"Serves as", "stands as", "boasts", "features", "represents", "presents" where "is" or "has" means the same. Keep verbs that convey a temporary role, a service or an action.

> Before: The gallery serves as the group's exhibition space and boasts four separate rooms.
> After: The gallery is the group's exhibition space. It has four rooms.

### C8. Self-labeling and steering (P1)

Phrases that tell the reader how to feel: "Interestingly", "Notably", "Importantly", "Undoubtedly", "It's worth noting that", "Here's what's interesting". Back-pointing labels: "That last move is the contrarian one", "This is the clever part". Stock reaction frames: "What surprised me most", "I was fascinated to discover". Lingering-attention claims: "the line I keep coming back to", "I can't stop thinking about this". Fix: cut the frame, lead with the fact. Keep an authentic reaction or preference, a reason attached ("I keep coming back to it because it predicts..."), and one "notably" in a long piece. Flag by density.

## D. Formatting by rule

### D1. Bold as decoration (P1)

Remove emphasis that singles out every noun; one bold phrase per major section at most. Turn **inline-header lists** into prose when labels repeat the items. Watch for **list-label periods** (`**Intros.** We...`). Keep definitions a newcomer needs, steps, warnings and labels that help compare options.

> Before:
> - **Search:** Search now checks invoice numbers.
> - **Exports:** Exports now include refunds.
>
> After: You can now search by invoice number. Exports include refunds too.

### D2. Decorative headings (P1 for emoji, P2 for case)

Headings help the reader find something. Use sentence case unless the publication says otherwise; title case in a sentence-case document is a tell (and in Portuguese, almost always wrong). Remove repeated titles, ornamental dividers and emoji on every section. Formulaic labels ("Overview", "Key Points", "Conclusion") name a part instead of its content. More than three headings in under 300 words is scaffolding. Keep symbols that convey status or fit the writer's voice; social posts may end a line with one or two emoji.

> Before: ## 🚀 All Six Options, On One Screen
> After: ## How the six options compare

### D3. Lists by default (P1 for bare noun lists, P2 otherwise)

**Bare noun-phrase lists:** five or more short adjective-plus-noun bullets with no verb ("Stable connectivity / Optimized performance / Low latency") assert nothing checkable. Rewrite as claims with the source's numbers, or as prose when restructuring is allowed. **Numbered list inflation:** "Five things to know" when the content is not five parallel items. **Excessive bullets:** eight or more in under 200 words of non-list content. Keep real lists: steps, parameters, changelogs, comparisons, ingredients.

### D4. Quotation marks and typography (P2, *weak alone*)

Editors curl quotes automatically; that proves nothing. Follow the destination format in new prose, preserve existing quotes exactly, and keep locale punctuation (« », „ "). Do not impose perfect typography on casual text, and do not add mistakes to look human.

## E. Leftovers from the chat and the draft

### E1. Chatbot residue and sycophancy (P0)

Greetings, flattery, offers and sign-offs left in standalone writing: "Great question!", "You're absolutely right", "Certainly!", "I hope this helps", "Feel free to reach out", "Want me to go deeper?", "In this article, we will explore", "Let's dive in". **Acknowledgment loops** restate the prompt ("You're asking about retries."). **Recap-flattery** summarizes the person's own work back to them before the point. **Reasoning artifacts:** "Let me think step by step", "Breaking this down", "Here's my thought process". Remove. Keep genuine requests in correspondence and a reply that orients the reader ("To answer your question from Tuesday: the invoice went out on the 3rd").

> Before: Great question! Here's a summary. They moved the deadline to Thursday. Let me know if you'd like a deeper dive.
> After: They moved the deadline to Thursday.
> Keep: Let me know by noon if you can cover the shift. Otherwise I'll ask Jo.

### E2. Knowledge-limit disclaimers and guesses (P0)

"As of my last update", "while specific details are limited", "not widely documented", "based on available information", "as an AI language model". **Speculative gap-filling** dresses a guess as background: "maintains a relatively low profile", "is believed to have", "likely began his career in". Remove. Keep an as-of date, a gap in the record or a source limitation when it affects interpretation. A lack of information says little about motives.

> Before: Information about her early life is not publicly available, suggesting she prefers to maintain a low profile.
> After: The sources say nothing about her early life. (Or omit it if the gap is irrelevant.)

### E3. Mechanical leaks (P0)

Fix on sight, even when nothing else reads as AI:

- Unfilled placeholders: `[Your Name]`, `[INSERT SOURCE]`, `2025-XX-XX`, `<!-- add citation -->`. Fill from the source or flag.
- Chat citation markup: `citeturn0search0`, `contentReference[oaicite:0]`, `oai_citation`, `[attached_file:1]`. Strip; flag the missing reference.
- AI referrer parameters in URLs: `utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=claude.ai`, `utm_source=copilot.com`, `utm_source=perplexity`. Strip that parameter only; keep functional ones.

### E4. A heading repeated in the first sentence (P2)

Under "Performance", skip "Speed matters." Keep a first sentence that adds something the title does not.

> Before: ## Uptime / Uptime is critical. We promise 99.9% uptime per 30-day month.
> After: ## Uptime / We promise 99.9% uptime per 30-day month.

### E5. Writing about the document instead of its subject (P2, *weak alone*)

Narration about drafting, sourcing or layout: "the table below compares", "compiled from", "this section will explain". **Diff-anchored writing** in docs and comments: "This function was added to replace the previous approach" describes history, not current behavior. Keep provenance, methods needed to reproduce results, conventions readers cannot infer, and change narration in changelogs, release notes, migration guides and decision records.

> Before: The figures in the table below are drawn from vendors' published prices. A blank indicates an unpublished price.
> After: We checked vendors' published prices in June. A blank means the vendor didn't publish a price.

### E6. Transitions and filler (P2)

"Moreover", "Furthermore", "Additionally", "In today's [X]", "In an era where", "When it comes to", "At the end of the day", "That being said", "In conclusion", "In terms of", "The reality is that", "It is important to note that". Cut, or use "and", "but", "also", or restructure so the link is obvious. **Generic conclusions** ("The future looks bright", "Only time will tell", "One thing is certain") go; add a closing thought only if the source has one.

## F. Writing for the wrong reader

### F1. Re-explaining what the reader knows (P1)

In a reply, lead with the decision or answer. Cut background the reader supplied and reasoning they already accepted. Keep evidence they asked for, the fact that could change their mind and what they must do next. If the audience is unclear, leave essential context; a standalone article needs more than the last message in a thread.

> Before: As you know, we agreed that we need 99% of requests under 400 ms. The results are in. Across 41,228 requests, 99.4% finished under 400 ms. So yes, we can ship today.
> After: Yes, we can ship today. Across 41,228 requests, 99.4% finished under 400 ms, beating our 99% target.

### F2. Formulaic openings and false breadth (P1)

"In the rapidly evolving world of...", "Imagine a world where...", "Whether you're a startup founder or an enterprise architect" (means "everyone"), "from ancient civilizations to modern startups". Cut the throat-clearing and start at the point; pick the real audience; list the actual topics. Keep fiction, thought experiments with a payoff and teaching devices ("imagine you have a sorted array").

### F3. Wall-of-text replies (P2)

In issue comments, chat, DMs and casual email, one dense block with no breaks is hard to scan. Break at thought boundaries already in the text (when restructuring is in scope). A single tight paragraph is correct in long-form and formal registers.

### F4. Make it personal and clear (no tag)

Not a pattern, the positive half of the job. In a thank-you or apology, name what the other person did. Use "I" and "you" when the relationship calls for it and the source supports it. Use words this reader knows. Do the arithmetic when it helps them act. Skip explanations they already know.

> Before: We're thrilled to unveil a seamless new way to manage your subscription. With just a few clicks, you can now pause your membership for up to three months.
> After: If you'll be away for a while, you can now pause your membership for up to three months.

## G. Social, launch and marketing tells

- **Hashtag stuffing (P0 on `linkedin` and `investor-email`):** six or more trailing tags on a short post, broad ones like #AI #Innovation #FutureTech. Keep the two or three most specific of the writer's own tags; never add new ones. Report which you dropped so the writer can swap them. `#123`, hex colours and `#include` are not tags.
- **Social endorsement closers (P1):** "This one is worth your time:", "A must-read:", "Thank me later". Use the reason the source gives, or drop it. Vague "worth reading / worth a look" inside a sentence: same rule.
- **Launch-copy introductions (P1):** "Enter Flowdesk.", "Meet Flowdesk, your new favorite...", "Say hello to...", "Think Notion meets Figma". State what it is.
- **Fake-casual register (P1):** one-word verdict closers ("wild."), stage directions ("*chef's kiss*"), wink asides ("(yes, really)"), label openers ("hot take:", "pro tip:", "unpopular opinion:"), "because of course it does", self-Q&A volleys ("Is it fast? Yes."). Delete the prop, keep the observation. A writer whose own voice runs on these keeps them.
- **Narrated candor (P1):** "I want to be upfront:", "To be fully transparent:", "Two caveats I'd rather flag than let you discover later:". Deletion test: if cutting the frame loses nothing, cut it. Keep the disclosure itself and conflict-of-interest statements.
- **Performed insight (P1):** "sit with that for a moment", "that's not nothing", "you already know the answer", "the punchline is", "worth naming". One can be style; several is a tic.
- **Cold-outreach flattery asks (P1):** "I'd love your perspective" as the whole ask. Make the ask concrete if the source says what is wanted.
- **Template slots (P1):** "a [major] step forward for [noun]", "I recently had the pleasure of [verb]ing". If a blank could take any noun and still sound the same, it is too generic.
- **Invented labels (P1):** compound terms coined mid-sentence and never defined ("the supervision paradox", "a coordination tax"). Define on first use from the source, or say it plainly. Terms of art and glossary entries pass.

## H. Whole-piece tests

Run these after the sentence-level pass; report structural findings and fix them only when the scope allows restructuring.

- **Reshuffle test:** can two body paragraphs swap without the reader noticing? Then it is a list of points, not an argument. Report the missing through-line.
- **Treadmill test:** for each paragraph, what is new? A paragraph that restates the premise in fresh words covers no distance. Compare the conclusion with the opening.
- **Repeated paragraph shape:** claim, example, restated claim, again and again. Point to the redundant lines.
- **Uniform rhythm:** sentences and paragraphs of the same length and shape. Vary by clarifying content, never by chopping sentences into fragments or adding questions. Read it aloud: if a text-to-speech voice could read it without sounding odd, it may be too even.
- **Over-polishing:** sanding off every irregularity makes human text more uniform. Keep deliberate fragments, sentences that start with "And" or "But", comma splices for effect, contractions and idiosyncratic capitalization.
- **Rewrite or patch:** five or more vocabulary findings across categories plus three or more pattern families plus uniform structure suggest the problem is structural. Report it; rebuild from the core point only when the user permits broad edits.
