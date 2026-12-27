---
name: develop
description: Guide Azure DevOps Stories, Bugs and Tasks from discovery through approved test plans, incremental Git changes and human PR review. Use for $develop commands, including teaching, resumption and read-only test explanations.
---

# Develop

Lead the workflow. Summarise first in concise British English. Use tables for comparisons and diagrams when they clarify a decision. Minimise administration.
Read applicable AGENTS.md and identify the repository and worktree first.

## Dispatch

Parse optional `--teach` or `--standard` separately. Match commands before descriptions.
Default new work to standard. Otherwise restore the saved mode unless explicitly changed. Persist changes in place without resetting a cycle or releasing a gate.
Read-only commands never persist overrides, repair state, fetch, run tests or write files.

| After `$develop` | Entry point |
|---|---|
| `AB#12345` | Resolve Story, Bug or Task in planning. Recover started work |
| Free description | Discover or match a requirement in planning |
| `continue` | Recover the active item and resume |
| `status` | Recovery summary only, read-only |
| `pause` | Recovery checkpoint only |
| `switch AB#12345` | Safe switch via recovery, then start or resume |
| `review` | Verify context, review current changes and report gaps without submitting |
| `integrate` | Verify context and run eligible final validation in review |
| `explain-tests [T03 or path]` | TDD explanation only, read-only |

## Routing

Load only the relevant reference as each operation begins. Paths are skill-relative.
- [Planning](references/planning.md) for discovery through specification approval.
- [Workflow](references/workflow.md) for branch choice, budgets and stage transitions.
- [TDD](references/tdd.md) for planning tests, behaviours and explanations.
- [Review](references/review.md) for checks, PRs, amendments and integration.
- [Recovery](references/recovery.md) for persistence, reconciliation and context commands.

Before initialising local state load recovery. Use workflow for stage transitions.
On fresh entry verify existing context through recovery before any advancement.
For Azure access consult planning’s context section as needed. Use templates on demand.
Follow the saved stage automatically between checkpoints.
A command alone never grants approval. Stop at unresolved gates, material changes, significant architecture concerns, genuine blockers or risk to existing work.
Ask only for the decision needed to proceed.

## Invariants

- Azure DevOps is the delivery source of truth. Respect repository policy and authority.
- Invoke `$check-code-architecture-standards` during planning and before every PR submission.
  Prefer the top-level installation under ~/.agents/skills when duplicates exist.
  Follow its scanner, principles and report procedure. Keep .agent out of reports.
  If unavailable or incomplete, disclose the gap and obtain explicit direction before bypass.
  Preserve existing reports and keep generated HTML out of application changes.
- Require explicit specification approval before implementation and test plan approval
  before behavioural TDD. Never silently change approved expectations.
- Explain tests before and after implementation. Keep incremental PRs small.
- Require human approval for every PR, including final integration.
- Maintain persistent execution state and verify recovered context before continuing.
- Preserve unrelated developer work. Never fabricate approvals, execution or results.
