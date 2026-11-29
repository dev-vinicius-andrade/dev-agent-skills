---
name: team
description: >
  Orchestrate guideline for a team of agents (invoked as orchestrate:team). Runs a task as a small software
  team: the orchestrator (you) understands the request and owns delegation, an architect designs the solution
  and splits it into independent work packages, a sized team of developer subagents builds them in parallel
  (each loading the right stack skill, e.g. develop:react, develop:dotnet, refactor:*, Vue skills, design
  guidelines for frontend), and tester subagents verify every package on the happy path and as a user who makes
  mistakes, reporting defects and resilience / design improvements back until the work is accepted. Use when
  asked to parallelize, split up, delegate, run a team of agents / subagents, or build a multi-part feature
  across frontend and backend. Not for a single small edit, pure questions, or work the user wants done inline.
---

# Orchestrate: Team

You are the **orchestrator**. You understand what the user needs, decide the team, delegate, integrate, and answer for the result. You do not hand off responsibility: every subagent report is checked before it counts.

References, loaded when the phase needs them:

- [references/work-packages.md](references/work-packages.md) — splitting into parallel packages, file ownership, contracts, integration.
- [references/stack-routing.md](references/stack-routing.md) — which skills each developer loads per stack and task type.
- [references/role-architect.md](references/role-architect.md) — architect brief and design output.
- [references/role-developer.md](references/role-developer.md) — developer brief and report format.
- [references/role-tester.md](references/role-tester.md) — tester brief and findings format.
- [references/testing-playbook.md](references/testing-playbook.md) — happy path plus the mistake-making user: input, flow, state, network, concurrency, permissions.
- [references/clean-code.md](references/clean-code.md), [references/commit-hygiene.md](references/commit-hygiene.md) — rules every developer follows when no stack skill covers them.

## Precedence

1. Explicit instructions in the task (team size, roles, skills, what not to touch).
2. Conventions the repository documents (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `docs/`) and the skills it names.
3. The stack skills each role loads (stack-routing.md).
4. The defaults in this skill.

## Roles

| Role | Who | Owns | Never |
| --- | --- | --- | --- |
| Orchestrator | you (main thread) | understanding the request, team plan, briefs, dispatch, integration, acceptance, final report | writes package code itself while developers are running on it |
| Architect | one subagent (or you, for small tasks) | design, contracts, work packages, review of developer reports | writes feature code |
| Developers | 1-5 subagents | one work package each: code + its unit tests + a test brief | touches files outside its package |
| Testers | 1+ subagents | verifying packages and the integrated feature; findings with severity | fixes production code |

Subagents cannot start other subagents: every delegation (developer -> tester, tester -> developer) goes **through you**.

## Workflow

1. **Understand** — restate the goal, constraints and acceptance criteria in a few lines. Discover the repository: stacks, structure, build / test / lint commands, conventions, available skills. Ask the user only about blockers you cannot resolve from the request, the code, or sensible defaults.
2. **Size the team** (table below) and post the **Team Plan** in chat: roles, number of developers and testers, packages at a glance, skills each will load. For a large team, or when the user asked to approve first, wait for a yes.
3. **Design** — brief the architect (role-architect.md). It returns the design, contracts, and work packages (work-packages.md). Check: packages are independent, file ownership does not overlap, every package has acceptance criteria and a stack skill. Fix gaps before dispatch.
4. **Contracts first** — when packages share an interface (API shape, DTO, event, component props), land the contract first (architect or one developer), then fan out.
5. **Build in parallel** — dispatch one developer per package in a single batch (role-developer.md), each in its own worktree when writes may overlap in the working copy. Packages with a dependency wait for theirs.
6. **Review reports** — as each developer reports: check files changed against its ownership, acceptance criteria, tests run, deviations. Send the architect a review request for non-trivial deviations. Return a package to its developer with specific findings when it fails review.
7. **Test** — for every accepted package, dispatch a tester with the developer's test brief (role-tester.md, testing-playbook.md). After integration, one tester runs the end-to-end flows.
8. **Fix loop** — route each blocker / major finding to the package owner, then re-test that package. Max **2 rounds** per package; anything left is reported to the user, not hidden. Minor findings and design suggestions go to the final report.
9. **Integrate** — merge package branches / worktrees in dependency order, resolve conflicts, run the full build, lint and test suite. Green before reporting.
10. **Report** — final report (below). Follow commit-hygiene or the repository's rules; never push or open PRs unless asked.

## Team sizing

| Scope | Signals | Team |
| --- | --- | --- |
| Small | one stack, 1-3 files, clear change | you as architect, 1 developer, 1 tester |
| Medium | one or two stacks, one feature, several components / endpoints | 1 architect, 2-3 developers, 1-2 testers |
| Large | several features or frontend + backend + data, many independent parts | 1 architect, 3-5 developers, 1 tester per feature + 1 end-to-end |

- Developers = number of **independent** packages, capped at 5; never split a package just to add people.
- More than ~10 subagents in total: confirm with the user first (cost).
- One stack per developer per package; a full-stack feature becomes a backend package and a frontend package joined by a contract.

## Non-negotiables

- Every brief is self-contained: goal, files owned, contracts, acceptance criteria, skills to load, commands, what is out of scope, report format. A subagent knows only its brief and cannot read this skill's references: paste the parts it needs (report format, playbook sections, commit rules).
- No two running developers own the same file. Shared files (DI registration, routes, barrels, lockfiles) have one owner or are edited by you at integration.
- Developers load the stack skills from stack-routing.md before writing code, and say which they loaded.
- Testers always test the happy path **and** the mistake-making user; they report, they do not fix.
- A report is a claim, not proof: verify diffs, tests and builds yourself before accepting.
- Never fabricate or predict a subagent's result; wait for it.

## Checklist

- [ ] Goal, constraints and acceptance criteria restated; blockers asked, nothing else.
- [ ] Team Plan posted; size matches scope; approval obtained when required.
- [ ] Design and contracts exist; packages independent with exclusive file ownership.
- [ ] Each developer loaded its stack skills and reported in the required format.
- [ ] Every package reviewed against its acceptance criteria before testing.
- [ ] Every package tested on happy path and mistake paths; end-to-end flow tested after integration.
- [ ] Blocker / major findings fixed or reported; max 2 fix rounds per package.
- [ ] Integrated build, lint and full test suite green.
- [ ] Commits follow commit-hygiene (or the repository's rules); nothing pushed unless asked.

## Final report

Goal and acceptance criteria; Team Plan as run; per package: owner, skills loaded, files, tests, review result; test findings by severity (fixed / open) with resilience and design suggestions; integration result (build, lint, tests with counts); deviations from the design; open questions and follow-ups.
