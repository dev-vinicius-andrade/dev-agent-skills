<!-- GENERATED from shared/writing/word-tiers.md by scripts/sync-shared.mjs. Edit the source, then re-run the script. -->

# English vocabulary tiers

Words grouped by how much a single match weighs. The **Replace** column lists what to look for; the **With** column only suggests wording and is never itself a pattern. Each entry covers inflected forms (`leverage`, `leveraging`, `leveraged`) unless a form has its own honest meaning (`real` meaning factual). Entries marked *(this form only)* cover that exact form.

- **Tier 1: review every match.** 1A words read as AI to many readers; 1B words are wordiness, good to fix whoever wrote them and never evidence of AI. In `detect`, report 1A and 1B separately.
- **Tier 2: flag in clusters.** Fine alone. Two or more in one paragraph meet the threshold. A single one is not a finding.
- **Tier 3: flag by density.** Common words. Flag one word only when it alone reaches `max(3, floor(wordCount × 0.03))` uses. Count each listed form separately.

Profiles change this: `technical-blog` and `docs` relax the table, `casual` checks P0 only (see [context-and-voice.md](context-and-voice.md)). In technical text, do not flag `robust`, `comprehensive`, `seamless`, `ecosystem`, `leverage` (real platform leverage), `facilitate`, `underpin`, `streamline` or the noun `harness` ("test harness"). Still flag ornamental `delve`, `tapestry`, `beacon`, `embark`, `testament to`, `game-changer`.

## Tier 1A: AI frequency markers

| Replace | With |
| --- | --- |
| delve / delve into | look at, dig into, examine |
| landscape (metaphor) | field, market, industry |
| tapestry | describe the actual mix |
| realm | area, field |
| paradigm | model, approach |
| embark | start, begin |
| beacon (metaphor) | name what sets the example |
| testament to | shows |
| robust | strong, reliable |
| comprehensive | thorough, complete |
| cutting-edge | latest, newest |
| leverage (verb) | use |
| pivotal | important, key |
| underscores | shows |
| meticulous | careful, precise |
| seamless | smooth, easy |
| game-changer / game-changing | say what changed |
| hits different | feels different, or cut |
| watershed moment / marking a pivotal moment | say what changed |
| the future looks bright / only time will tell | cut |
| nestled | is, sits |
| vibrant | lively, or say what makes it so |
| thriving | growing, or give the number |
| despite challenges... continues to thrive | name the challenge, or cut |
| showcasing | showing, or cut the clause |
| deep dive / dive into | look at |
| unpack | explain |
| bustling | busy |
| intricate / intricacies / complexities | name the complexity |
| ever-evolving | changing, or say how |
| enduring | lasting, or say how long |
| daunting | hard |
| holistic | complete, or list what is included |
| actionable | concrete, or name the next step |
| impactful | effective, or describe the effect |
| learnings | lessons, findings |
| thought leader / thought leadership | expert, or name the contribution |
| best practices | what works, standard approach |
| at its core | cut |
| synergy | describe the combined effect |
| interplay | relationship, interaction |
| keen (intensifier) | interested, or cut |
| genuine / genuinely (intensifier) | cut |
| symphony (metaphor) | describe the combination |
| embrace (metaphor) | adopt, use, switch to |
| load-bearing (on an abstract noun: assumption, claim, invariant, premise, dependency) | essential, or say what breaks without it |

## Tier 1B: clarity edits

| Replace | With |
| --- | --- |
| utilize | use |
| in order to | to |
| due to the fact that | because |
| serves as | is |
| features (verb) | has, includes |
| boasts | has |
| presents (inflated) | is, shows |
| commence | start |
| ascertain | find out |
| endeavor | try, effort |

## Tier 2: flag when two or more share a paragraph

| Replace | With |
| --- | --- |
| harness (verb) | use |
| navigate (challenges) | handle, deal with |
| foster | encourage, build |
| elevate | improve, raise |
| unleash | release, enable |
| streamline | simplify |
| empowering / empowers | lets, enables |
| bolster | support |
| spearhead | lead |
| resonate with | appeal to, matter to |
| revolutionize | change, or say what changed |
| facilitate | help, run |
| underpin / underpinning | support, basis |
| nuanced | name the nuance |
| crucial | important, necessary |
| multifaceted | name the facets |
| ecosystem (metaphor) | community, market |
| myriad / plethora | many, or the number |
| encompass | include, cover |
| catalyze | start, speed up |
| reimagine | rethink, redesign |
| galvanize | rally |
| augment | add to |
| cultivate | build, grow |
| illuminate / elucidate | explain |
| juxtapose | compare |
| paradigm-shifting / transformative | say what changed |
| cornerstone | basis, key part |
| paramount | most important |
| poised (to) | ready, about to |
| burgeoning / nascent | growing, new |
| quintessential | typical |
| overarching | main |
| quietly | cut, or name the contrast |
| deeply (deeply integrated / committed / rooted) | cut; literal uses don't count |
| dependable *(this form only)* | reliable, or the record |
| clearer *(this form only)* | say what got easier |
| practical *(this form only)* | workable, or what makes it work |
| steady *(this form only)* | the rate or range |

## Tier 3: flag only at high density

| Word | What to do |
| --- | --- |
| significant / significantly | give the number or comparison |
| innovative / innovation | say what is new |
| effective / effectively | say how, or the metric |
| dynamic / dynamics | name the forces |
| scalable / scalability | say what scales, to what |
| compelling | say why |
| unprecedented | name the precedent, or cut |
| exceptional / remarkable | say what stands out |
| sophisticated | describe it |
| instrumental | say what role it played |
| world-class / state-of-the-art / best-in-class | cite the benchmark |
| verbatim | usually redundant; keep as a legal or research term |

## Tier 3 phrases: flag at two uses, or three distinct ones in a piece

emerging sector / space / category · the integration of X with Y · the intersection of X and Y · community-driven · long-term sustainability · user engagement · decentralized compute · sustainable reward emissions · tokenized incentive structures · designed for long-term X

Fix each by naming the specific thing (which sector, what integration, what the community does, which time horizon, which action). Cut "designed for": it either has the property or not.
