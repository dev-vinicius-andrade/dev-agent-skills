# Stack Routing

Which skills a developer (and its tester) loads. Pick by the **package's** stack and task type, not the whole project's. Repository conventions and the user's task can add or replace skills.

## Routing table

| Package | Task type | Skills to load |
| --- | --- | --- |
| C# / .NET backend | new feature, endpoint, fix | `develop:dotnet` |
| C# / .NET backend | restructure without behavior change | `refactor:dotnet` |
| C# / .NET backend | move to a newer framework | `migrate:dotnet` |
| React / TypeScript frontend | new component, page, hook, fix | `develop:react` + design guidelines |
| React / TypeScript frontend | restructure without behavior change | `refactor:react` |
| Vue frontend | any | `vue-best-practices` and, for state, `vue-pinia-best-practices` (plus `vue-router-best-practices`, `vue-testing-best-practices` when the package touches routing or tests) + design guidelines |
| Any frontend producing new UI | new page, component, layout | the design guidelines skill (`design-philosophy` where installed) **before** writing markup |
| Self-hosted services, network, media | deploy, configure, debug | `homelab:services`, `homelab:network`, `homelab:media` (from the `homelab-agent-skills` marketplace) |
| Stack with no skill | any | `clean-code.md` + `commit-hygiene.md` from this skill, and the repository's conventions |

## Rules

- Check which skills are actually installed before writing briefs; a missing skill is named in the Team Plan with its fallback (clean-code.md and repository conventions).
- Name skills in the brief exactly as invoked (`develop:react`, not "the React skill"), with the instruction to load them before writing code.
- Design guidelines apply to every package that creates or changes visible UI, whatever the framework.
- Refactor and develop never share a package: a package either changes behavior or preserves it.
- Testers load the same stack skill as the developer they test (for test conventions), plus testing-playbook.md.
- If the repository documents its own skills or instruction files for a stack, they replace the defaults above; say so in the Team Plan.
