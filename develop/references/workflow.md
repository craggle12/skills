# Workflow and execution states

## Choose the route

Discover the actual integration branch, remote, naming rules, hooks, merge methods and branch protections. Verify branch bases against current remote tips.
Explain the simplest suitable route briefly and allow a policy-compatible override.
Reuse verified branches. Never commit implementation on integration or feature branches.

- Direct for a small cohesive Story or Bug. Branch from integration, e.g.
  `bugfix/12345-vlan-validation` or `story/12346-tenant-filtering`. Target integration
  in one PR. Omit feature branches and extra Tasks unless company process requires them.
- Incremental for substantial changes, multiple responsibilities or oversized work.
  Branch `feature/12345-tenant-rate-limiting` from integration for Task PRs.
  Synchronise via permitted updates when drift matters. Review and retest resolutions.
  For each eligible Task branch from the updated feature tip, e.g. `task/12346-redis-counter`.
  Prefer squash into feature and retain Task history in the final PR to integration where allowed.

Reuse or create authorised Azure child Tasks, one per incremental PR. Include objective,
parent criterion IDs, scope, exclusions, Task criteria, testing duties, dependencies
and estimated review size. Cover every parent criterion without adding requirements.
Keep each slice cohesive, independently testable where practical and safe to merge.
Select one unblocked Task at a time. Review criteria at checkpoint 2.
On Task change reset cycle, plan approval and PR fields only for new work. Restore saved work via recovery.
For final review replace Task and PR pointers with the feature context.

## Review budget

| Measure | Target | Reassess above |
|---|---:|---:|
| Production lines | 75 | 150 |
| All lines | 150 | 300 |
| Production files | 2 | 4 |
| Responsibilities | 1 | 1 |
| Review minutes | 5 | 15 |

Estimate in planning. Measure during development and before submission.
Use `git merge-base <target> HEAD`, then `git diff --numstat <base> --` for tracked
net changes including staged and unstaged edits. Check index, worktree and intended
untracked files separately for omissions. Isolate unrelated changes. For the PR verify `git diff --numstat <base> HEAD`. Add insertions and deletions, separating
production, tests, generated files, docs and lockfiles. Flag binaries separately.
No minimum. Reconsider splitting above thresholds. Explain material exceptions
and seek agreement for significant review burden. Preserve cohesion, clarity and coverage.
Exempt only previously reviewed portions of final integration.

## Transitions

Enter the next stage only when its condition holds. Record each transition via recovery.
Stay at pending gates. On rejection revise the affected proposal before seeking approval again.

| Stage | Condition → destination |
|---|---|
| discovery | Item and context identified → specification |
| specification | Criteria and approach drafted → architecture_planning |
| architecture_planning | Findings addressed and route estimated → awaiting_spec_approval |
| awaiting_spec_approval | Checkpoint 1 approved → task_decomposition or direct branch → test_planning |
| task_decomposition | Feature base and coverage allocated → task_selection |
| task_selection | Eligible Task and branch ready → test_planning |
| test_planning | Current criteria and scenarios presented → awaiting_test_approval |
| awaiting_test_approval | Checkpoint 2 approved → tdd_red or justified alternative verification → quality_checks after work |
| tdd_red | Verified failure → awaiting_teaching_continue if teaching, otherwise tdd_green. Proven existing behaviour → tdd_refactor |
| awaiting_teaching_continue | Developer explicitly continues → tdd_green |
| tdd_green | Selected and regression tests pass → tdd_refactor |
| tdd_refactor | Stable → tdd_red for next behaviour or quality_checks when done |
| quality_checks | Checks assessed, blocking failures cleared → architecture_review |
| architecture_review | Architecture gate satisfied → ai_review |
| ai_review | Findings resolved → pr_preparation |
| pr_preparation | Evidence explained and PR opened → awaiting_human_review or final awaiting_integration_review |
| awaiting_human_review | Checkpoint 3 and verified merge → task_merged |
| changes_requested | Reassess scope → specification, test_planning, tdd_red or quality_checks after non-behavioural fixes |
| task_merged | Recorded → task_selection, integration_validation if last, or complete if direct and closure verified |
| integration_validation | All Tasks merged and combined behaviour assessed → quality_checks for final PR |
| awaiting_integration_review | Checkpoint 4, verified merge and closure → complete |
| blocked | Cause resolved → reconcile and restore saved stage |
| paused | Resume requested → reconcile and restore saved stage |
| complete | Terminal for this scope |

Either review gate or failed checks can enter changes_requested. Recheck amended integration via integration_validation. Any live stage can pause or block.
Material changes return to the earliest affected stage. Recover before resuming.
