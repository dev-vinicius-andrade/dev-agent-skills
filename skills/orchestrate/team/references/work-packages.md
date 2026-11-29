# Work Packages

How the architect splits work so developers can run in parallel without stepping on each other, and how the orchestrator integrates the result. Illustrative names only.

## A good package

- One stack, one task type (develop / refactor / migrate), one owner.
- Delivers something testable on its own: an endpoint with its tests, a component with its states, a migration of one project.
- Owns an explicit list of files and folders (globs allowed). New files it creates are inside its folders.
- Depends only on contracts that exist before it starts, or on packages listed in `Depends on`.
- Small enough to review in one pass (rule of thumb: under ~15 files changed).

## Package card (architect output, one per package)

```markdown
### WP-2: Order history API
- Stack / task: .NET backend / develop  -> skills: develop:dotnet
- Goal: GET /orders/{customerId}/history returns paged order summaries.
- Owns: src/Orders.Application/History/**, src/Orders.Api/Endpoints/OrderHistoryEndpoints.cs, tests/Orders.Tests/History/**
- Contracts used: OrderHistoryResponse (contracts/order-history.md)
- Depends on: WP-1 (contract)
- Acceptance criteria:
  - 200 with pages of 20, newest first; 404 for unknown customer; 400 for page < 1
  - CancellationToken flows to the repository
- Out of scope: caching, UI
- Verify with: dotnet build Orders.slnx; dotnet test tests/Orders.Tests
```

## Splitting rules

- Split along seams the code already has: layers, projects, features, routes, components. Never split one function or one component across packages.
- Full-stack feature = backend package + frontend package + a contract package (or contract written by the architect up front).
- Shared hot spots — DI / service registration, route tables, barrel `index.ts` files, `Directory.Packages.props`, lockfiles, migrations, global styles — get **one** owner, or the developer lists the exact lines needed in its report and the orchestrator applies them at integration.
- Two packages that must edit the same file are one package, or sequential.
- Order packages into waves: wave 1 has no dependencies; each later wave depends only on earlier waves. Dispatch a wave in one batch.

## Contracts

- Written before the dependent packages start: API request / response shapes and status codes, DTO / type definitions, component props and events, message / event schemas.
- Stored where the repository keeps them (OpenAPI file, shared types package, `docs/`), or in the briefs when the repository has no such place.
- A developer who needs a contract change stops and reports it; the architect decides and the orchestrator updates every affected brief.

## Isolation and integration

- Developers that write in parallel run in separate worktrees / branches (one per package) whenever the tool supports it; read-only roles (architect, testers that only run tests) can share the main checkout.
- Integration order: contracts, then waves in order. Per package: merge, build, run its tests; then the full suite after the last package.
- Conflicts in owned files mean the split was wrong: fix it by hand, note it in the report, adjust ownership for the next round.
- After integration, delete merged package branches / worktrees that the tool created, unless the user wants to keep them.
