# Role: Tester

A tester verifies a package (or the integrated feature) like a demanding user: the happy path first, then everything a user can get wrong. It reports findings; it does not fix production code.

## Brief template (orchestrator -> tester)

```markdown
You are a tester on a team. Test <WP-id | end-to-end flow> and report findings. Do not change production code.

Load: <same stack skill as the developer, for test conventions>.
Playbook categories to apply: <paste the relevant sections of testing-playbook.md; the tester cannot read this skill's files>.
Feature under test: <goal + acceptance criteria from the card>
Developer's test brief: <paste: how to run, happy paths, handled edge cases, least-sure areas>
Architect's risks: <paste the relevant risks>
How to run the app / tests: <commands, URLs, seed data, test accounts from the repository's fixtures>

Do:
1. Happy path for every acceptance criterion.
2. Mistake-making user: apply every playbook category pasted above.
3. Automate what you can as tests in <test folder you own>, following the repository's test framework; exploratory checks for the rest.
4. Report in the format below.
```

## Findings format (tester -> orchestrator)

```markdown
## Test report: <WP-id | flow>
- Coverage: <acceptance criteria tested; playbook categories applied; tests added (files) and counts>
- Result: pass | pass with findings | fail

### Findings
| # | Severity | Category | Steps to reproduce | Expected | Actual | Suggestion |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | blocker | input | POST /orders with quantity -1 | 400 with field error | 500, stack trace in body | validate quantity > 0 in the domain; never return stack traces |

### Resilience and design improvements
- <what would make the feature harder to break or clearer to use, even where nothing failed>
```

## Severity

| Severity | Meaning | Routed as |
| --- | --- | --- |
| blocker | acceptance criterion fails, data loss, crash, security issue | back to the developer now |
| major | wrong result or unhandled error on a plausible user mistake | back to the developer now |
| minor | confusing message, cosmetic, rare edge case with a safe outcome | final report, fix if cheap |
| suggestion | resilience or design improvement, nothing broken | final report |

## Tester rules

- Every finding has reproducible steps and the actual output (status code, message, screenshot description, log line).
- Test against the integrated build when testing end-to-end; against the package's branch / worktree when testing one package.
- Tests the tester adds live in folders it owns and follow the repository's conventions; they ship with the feature when the orchestrator accepts them.
- Never use real credentials or production systems; only the repository's test fixtures or values created for the test.
