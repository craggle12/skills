# Test understanding and incremental implementation

## Explain-tests only

Read relevant test code and production paths. Locate approved scenarios via the active parent and current plan, or use the supplied file or identifier.
Disambiguate reused IDs by Task. Explain actual setup, fixtures, dependencies,
mocking, assertions, behaviour, limitations and gaps against verified expectations.
Label missing evidence and distinguish intended coverage from recorded results.
Stop here without running tests, changing code or updating state.

## Just-in-time planning

Within the Story or Bug, work one PR at a time and one behaviour within it.
Direct work collapses the first two loops. Use Story or Bug criteria directly.
For incremental work take the selected Task's testing responsibilities and linked parent criteria. Defer detailed plans for later Tasks.
Inspect existing coverage, helpers, fixtures and nearby tests first. Use [the test plan](../templates/test-plan.md) for the current slice.
Explain significant scenarios before coding. Group repeated setup or reasoning.
Justify the test level, what faulty implementation could pass and why.
For network automation separate mocked device responses, simulation and live proof.

## Checkpoint 2

Present Task criteria (direct work uses parent criteria) and the plan together.
Invite corrections. Revise rejected scenarios and wait for explicit human approval.
Save the approved version and genuine reference together, then hash the saved plan via recovery.
Return here for material changes. Never weaken assertions to fit implementation.
Add coverage of unchanged behaviour without interrupting. Keep additions distinct from the approved baseline and account for them at review.

## One behaviour

On a new cycle select an agreed ID, clear prior cycle evidence and record the phase.
Use observable outcomes, isolated cases, meaningful assertions, boundaries and failures.
Avoid mirroring implementation logic and excessive mocks. Where supported consider
mutation or representative defect checks without adding unnecessary dependencies.
Coverage and passing tests alone cannot establish correctness. Report proof gaps.

### Red

Write and run the smallest meaningful failing test. Check the actual failure
against the expected missing behaviour. Fix setup or environmental errors first.
If it passes unexpectedly investigate existing behaviour, selection and assertions.
If already satisfied, retain useful coverage, verify regressions and record the
exception. Skip Red and Green for proven behaviour. Never manufacture a failure.
For verified Red record command and failure evidence, make a local Red commit and checkpoint.
If mandatory hooks prohibit Red commits, retain evidence and include the test in Green.

### Teaching detour

In standard mode proceed automatically. With `--teach`, after each significant verified Red enter `awaiting_teaching_continue` before production changes.
Show the test code. Explain the behaviour, unfamiliar syntax, fixtures, mocks, dependencies, assertions, actual failure and what would satisfy the test.
Invite questions. Wait for an explicit signal to continue before Green.
Group familiar repetitive cases. Neither a mode change nor `$develop continue` alone
answers a teaching question. Require explicit assent to implement Green.
After Green explain why it passes and discuss significant design and refactoring choices.

### Green and refactor

Implement the minimum appropriate production change. Run the selected test and relevant regressions. Correct failures before a Green commit and checkpoint.
Improve readability, cohesion and maintainability only where worthwhile.
Rerun relevant tests. On regression isolate and repair the refactor or undo only your own offending edits. Stay in this phase until stable.
Commit meaningful refactoring separately. Checkpoint completion and repeat. After the last agreed behaviour enter review.

## Exceptions and commits

For documentation, configuration, characterisation or behaviour-preserving work
explain why Red may be unsuitable. Agree suitable verification with the plan, perform the change and verify it. Use Red for new behaviour where applicable.
Follow repository commit conventions and hooks. Stage only relevant hunks and
inspect the index for unrelated edits. Never bypass hooks or push a failing Red head.
For example, `test: reject excess requests`, `feat: enforce request limit` and
`refactor: simplify limit evaluation` can all belong to one PR.
