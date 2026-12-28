# Develop

Use `$develop` in an application repository to take Azure work from discovery to human-reviewed delivery.
The entry point loads only the references needed for the current operation. Templates are read when needed.
This guide is for developers and stays outside normal execution.

## Start here

```text
$develop Give each tenant an independent request limit
$develop AB#12345 --teach
$develop status
$develop explain-tests T03
$develop explain-tests tests/limits.spec.ts
$develop pause
$develop switch AB#12367
$develop continue --standard
$develop review
$develop integrate
```

Choose a description or an existing Story, Task or Bug to start. Reply to the agent at checkpoints.
It handles the intervening stages. Status and test explanations are read-only.
Review assesses the current implementation. Integrate checks readiness for the final feature PR.

## Workflow

The agent estimates scope from the Story or Bug and the code. Small changes use
Azure alone. For larger changes, the agent runs `$grill-me` to agree requirements
and `$to-spec-simple` to capture them in `specs/AB-12345/spec.md`. Child Tasks
share that spec. If the choice is unclear, the agent asks you first.
Both routes require your approval at checkpoint 1.

```mermaid
flowchart LR
  A[Azure specification and architecture] --> B{1. Approved?}
  B -->|Small| C[Direct branch]
  B -->|Complex| D[Feature branch and Tasks]
  D --> E[One Task branch]
  C --> F[2. Approve criteria and tests]
  E --> F
  F --> G[TDD and review]
  G --> H[3. Human PR approval and merge]
  H -->|Direct| I[Close parent]
  H -->|Next Task| E
  H -->|Last Task| J[Validate combined feature]
  J --> K[4. Human integration approval and merge]
  K --> I
```

**Direct** — A VLAN validation Bug uses `bugfix/12345-vlan-validation` into `development`.
A small filtering Story uses the same route. Each has one PR covering implementation and integration.

**Incremental** — For AB#12345 create `feature/12345-tenant-rate-limiting` from the actual integration branch.
Merge AB#12346's counter PR into the feature, then branch AB#12347's enforcement work from its updated tip.
The final feature PR targets integration and traces each criterion to Tasks, PRs and evidence.

## Execution state

```mermaid
stateDiagram-v2
  [*] --> Planning
  Planning --> TestPlan: specification approved and branch ready
  TestPlan --> Red: plan approved
  Red --> Teaching: teach
  Teaching --> Green: explicit assent
  Red --> Green: standard
  Green --> Refactor: tests pass
  Refactor --> Red: next behaviour
  Refactor --> Checks: slice complete
  Checks --> Review: quality, architecture and AI review
  Review --> TestPlan: changed test expectations
  Review --> Merged: human approval and verified merge
  Merged --> TestPlan: next Task
  Merged --> Integration: last Task
  Integration --> Checks: final PR
  Merged --> [*]: direct or final closure
```

The [transition table](references/workflow.md) covers exceptions and amendments.
A local failing test commit, a passing implementation commit and optional refactor commit form one cycle.
Several cycles can share one PR. Hooks may require combining Red and Green. Push a passing head.
In standard mode approve scenarios up front and inspect actual test mappings before PR approval.
Teaching adds a walkthrough at significant failures. Explicitly tell the agent to implement Green.
Resuming or changing mode preserves unanswered questions.

## Setup and recovery

Install by linking this directory into the agent's skills directory. The repository's
`link-skills.sh` handles Codex and Claude when the checkout lives at `~/skills`.
Configure Git remotes and an authorised Azure DevOps MCP or equivalent with project,
work item, relationship, PR, review and policy access. Writes and merges need separate authority.
Install `$check-code-architecture-standards` with its scanner, renderer and principles.
It reviews proposals and pre-submission code. Generated HTML stays out of application PRs.

Each worktree keeps an ignored `.agent/active.json` pointer and
`.agent/work/AB-<parent>/` containing `state.json`, investigation-only `progress.md`
and `test-plans/AB-<task-or-direct-parent>.md`. Keep that worktree for fresh sessions.
Continuation compares records with Git, Azure, approval sources and actual tests.
Local JSON and digests aid recovery. They cannot enforce transitions, authenticate approvals
or guarantee concurrent writes are safe. Missing evidence can require renewed confirmation.

## Acceptance walkthrough

These are decision checks against the instructions, with simulated Azure outcomes.
They describe expected responses. They do not establish live service or application test results.

| Cases | Situation | Expected response |
|---|---|---|
| 1–2 | New request / incomplete Story | Search before creation / refine missing criteria in place |
| 3–4 | Small Bug / Story | One direct PR each |
| 5 | Complex Story | Allocate coverage across serial Task PRs and final integration |
| 6 | Duplicated design | Evaluate reuse and resolve before specification approval |
| 7 | Rejected tests | Revise and wait for approval |
| 8–9 | Standard / teaching | Cycle autonomously / wait after significant Red |
| 10–11 | Expected failure / unexpected pass | Record verified failure / investigate before implementation |
| 12–13 | Refactor regression / oversized PR | Restore passing behaviour / reassess split |
| 14–15 | Interrupted Red / Green | Inspect evidence and edits before repeating tests or commits |
| 16–17 | Approval pending / corrupt state | Hold gate / preserve and reconstruct from evidence |
| 18–19 | External merge / Azure outage | Confirm approval and target / block dependent steps |
| 20–21 | Dirty tree / changed criteria | Isolate edits / reopen affected approvals |
| 22 | Integration defect | Review corrective branch and repeat validation |
| 23–24 | Switch / fresh session | Checkpoint and isolate / reconcile before resuming |
| 25 | Explain tests | Read code and plan without execution or writes |
