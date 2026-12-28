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

## Choose how to refine the requirement

Inspect the code and use the [workflow](workflow.md) sizing guidance to assess the
whole Story or Bug, including when starting from a child Task. Reuse an agreed
specification on resume or Task changes. Reassess if the scope changes materially.

- **Small** — For a localised, cohesive change with straightforward acceptance
  criteria, refine Azure directly. Skip both skills and do not create a spec file.
- **Larger** — For substantial changes, multiple responsibilities or interacting
  behaviours that need agreement, invoke `$grill-me`. Resolve material questions
  in small batches, summarise the decisions and confirm agreement before saving.
  Then invoke `$to-spec-simple` to write one short spec for the Story or Bug.
  Use `specs/AB-12345/spec.md` with the actual Story or Bug ID,
  following repository conventions. Keep criteria IDs aligned with Azure.
- **Unclear** — Briefly explain the uncertainty, recommend a route and ask the
  user which to take. Wait for their answer before invoking either skill or
  skipping the spec.

## Refine on either route

Ask the user about any remaining material ambiguity, even for small changes.
Reuse answers already given. Recommend an option and
explain consequential trade-offs. Cover relevant edge cases, failure handling,
security, performance, compatibility, operations and explicit exclusions.
Keep the refined Azure Story or Bug as the primary functional specification.
Give measurable criteria stable IDs such as `AC-001`. Identify high-level proof required for each, including any live or environmental checks.
Reconcile any short spec with Azure before approval. Add `design.md` or
`decisions.md` alongside it only when extra detail is justified.

## Architecture and checkpoint 1

Confirm the proposed delivery route using workflow. Invoke the architecture skill on the relevant existing code with the proposed approach in context.
Distinguish observed evidence from proposed changes. Evaluate reuse, ownership,
boundaries, abstractions and dependencies. Resolve duplication and other relevant findings, explaining significant exceptions before finalising.

Present objective, scope, criteria, approach, architecture findings, risks, exclusions and test strategy together. Request explicit human approval.
Bind evidence to the agreed Azure content and approach version in recovery.
Reuse verified unchanged approvals. Material changes invalidate only affected
approvals, including dependent test plans and reviews. Revisit the earliest affected checkpoint and reconcile the Azure specification first.
