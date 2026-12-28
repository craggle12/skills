# Review and integration

## Quality and architecture
For standalone `review` assess only. Report findings without fixing, advancing or submitting.

For direct work fold applicable integration checks below into this pass.
Run relevant tests, lint, formatting checks, type checks and repository verification.
Separate passed, failed, unavailable and unexecuted checks. Identify pre-existing
failures with baseline evidence. Disclose gaps and stop for unmet mandatory checks.
Inspect the complete diff against the intended current target, scope, criterion
coverage and actual workflow budget. Invoke the required architecture skill
on the resulting implementation. Resolve relevant findings and explain exceptions.

## Independent review

Where supported and authorised use a fresh independent review context. Supply
requirements, criteria, approved plan, relevant architecture and complete diff.
Otherwise explicitly self-review and disclose the loss of independence.
Check correctness, assumptions, boundaries, failure handling, concurrency, security,
regressions, test effectiveness, architecture and unnecessary complexity.
During delivery fix defects via appropriate TDD. Repeat affected checks and reviews after changes.

## Explain implemented tests

Before requesting approval show the developer a table mapping each scenario to
filename, test function and actual result. Explain significant setup, teardown,
fixtures, mocks, parametrisation, async operations and assertions. Show why a
plausible faulty implementation would fail. Flag deviations, extra tests and gaps.
Use focused extracts where helpful. Keep teaching detail in conversation.

## Submit and follow through

Use [the PR template](../templates/pull-request.md) within repository conventions.
Confirm target and reviewed head. Prepare locally or create/update and link the PR
as authorised. Stay in preparation until opened. Require human review of the current revision at checkpoint 3 or final integration checkpoint 4.
Address comments through the same PR. Return changed expectations to planning and repeat affected verification and human review. AI cannot approve a PR.
Merge only with verified approval, passing required policies and authorisation.
Check Azure completion and target history including squash results. Investigate
unexpected merges or missing approvals before treating a gate as satisfied.
Record verified merge, update the Task when authorised and clean only safe temporary
branches. Start another Task only after merge unless explicitly authorised.
Close the parent in Azure only after direct or final merge and company completion criteria are verified, within permissions. Record outstanding actions.

## Final integration

For `integrate` check eligibility first. Report outstanding Tasks or gates.
After every incremental PR has merged revisit the original Story or Bug and
all PRs. Inspect the whole feature diff for unreviewed changes and resolutions.
Validate compatibility with current integration, cross-component behaviour, regression and applicable end-to-end tests, deployment and rollback.
Route defects through reviewed corrective work on a temporary branch, then repeat integration. Produce the matrix below and run the quality, architecture,
independent review and submission steps above for feature into integration.
Reference prior PRs and focus on combined behaviour, new risks and full coverage.

| Criterion | Task | PR | Verification | Result |
|---|---|---|---|---|
