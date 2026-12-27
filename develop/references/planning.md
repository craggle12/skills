# Discovery and specification

## Establish context

Inspect applicable instructions, architecture, nearby implementations, tests,
branch and PR conventions, company completion rules and local work in progress.
Use the configured Azure DevOps MCP or another authorised integration. Confirm organisation, project and repo from configuration and remotes.
Discover actual work item types, fields, relationships, states, transition rules and permissions. Inspect available operations before relying on them.
If Azure is unavailable, label local drafts and unknowns, preserve position and
block Azure-dependent steps. Reconcile before publishing or advancing a gate.
After an uncertain write, query for its outcome before retrying.

## Find the requirement

For an ID retrieve the item, acceptance criteria, parent, children, relevant
comments, links and PRs. Resolve a Task to its owning Story or Bug and retain
the requested Task. Clarify missing or ambiguous ownership before linking.
Compare Azure status with branches, commits, worktrees and saved state. For started work enter recovery, filling only genuine planning gaps.
Route a different active item through safe switching before changing context.

For a description draft a short Story or Bug with problem, outcome and scope.
Search Azure for related work and reuse a match. If new, create the draft when authorised, otherwise retain a temporary identity for local discovery.
Refine the Azure item as evidence arrives within write permissions.

## Refine

Investigate code before asking focused questions. Recommend an option and
explain consequential trade-offs. Cover relevant edge cases, failure handling,
security, performance, compatibility, operations and explicit exclusions.
Keep the refined Azure Story or Bug as the primary functional specification.
Give measurable criteria stable IDs such as `AC-001`. Identify high-level proof required for each, including any live or environmental checks.
For complex work add only justified detail under `specs/AB-12345/` in
`spec.md`, `design.md` or `decisions.md` following repository conventions.

## Architecture and checkpoint 1

Use workflow to estimate size and propose a route. Invoke the architecture skill on the relevant existing code with the proposed approach in context.
Distinguish observed evidence from proposed changes. Evaluate reuse, ownership,
boundaries, abstractions and dependencies. Resolve duplication and other relevant findings, explaining significant exceptions before finalising.

Present objective, scope, criteria, approach, architecture findings, risks, exclusions and test strategy together. Request explicit human approval.
Bind evidence to the agreed Azure content and approach version in recovery.
Reuse verified unchanged approvals. Material changes invalidate only affected
approvals, including dependent test plans and reviews. Revisit the earliest affected checkpoint and reconcile the Azure specification first.
