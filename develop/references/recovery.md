# Local context and recovery

## Storage

Use the application worktree root. Keep its pointer and files independent of other worktrees. Check existing ignores or add `/.agent/` once to the local
Git info/exclude via `git rev-parse --git-path info/exclude`. Verify ignored and untracked before writing. Avoid shared ignore edits. Never store secrets.
Initialise only missing files from the linked templates as needed.

- [.agent/active.json](../templates/active.json) points to the active parent.
- Under `.agent/work/AB-12345/` per Story or Bug keep [state.json](../templates/state.json),
  [progress.md](../templates/progress.md) and `test-plans/AB-12346.md` per Task.
  Use the parent ID for direct plans. Retain earlier Tasks' plans and approval
  references with them. Archive superseded versions before edits.
- Until Azure assigns an ID use a unique local key consistently. Reconcile
  and migrate paths and IDs without collisions, updating the pointer last.

## Checkpoint protocol

On first start initialise the parent and set the pointer after safe selection.
Before transitions reread pointer and state. Check identity, branch, version, prerequisites and gates. Stop on competing edits. Back up the last good
copy. Edit JSON directly, updating previous stage, current stage, timestamp (UTC),
HEAD, cycle evidence and pending decisions. Preserve the interrupted stage across
nested pauses or blocks by pushing onto resume_stack and popping on verified resume. Prefer same-directory temporary
files, validate, recheck for concurrent changes, rename atomically then reread.
Link genuine human evidence to the precise item, version and content. Use durable
Azure comments, review records or accessible conversation references. Where practical hash approved files with `git hash-object -- <file>` and compare on recovery.
Editable records and hashes alone cannot prove approval. Verify source evidence.

Use progress.md only for investigation findings costly to rediscover.
Consolidate obsolete entries. Omit delivery status, criteria, architecture decisions, state, routine results and commit history. Skip routine updates.

## Continue or recover

Read instructions, pointer, relevant state, findings, approved plan and supporting specs.
Reload Azure parent, Task, criteria, linked PRs, votes and comments. Inspect actual
worktree, branch, changes, commits and targets. Reconcile developer edits, changed
criteria and external merges. Verify remote status via Azure and Git before closure.
Preserve malformed files. Rebuild missing or inconsistent context from corroborated
evidence. Restore mode, actual cycle phase and all pending human or teaching gates.
Check for already completed edits or commits before repeating actions. Rerun relevant
tests where useful. Never infer approval from code. Seek only missing decisions.
Summarise verified position and discrepancies briefly, then resume at the safe stage.

## Context commands

- Status uses read-only Azure, local records and optional `git --no-optional-locks`
  inspection. Show Done / Active / Waiting / Next with Story, Task, workflow, mode,
  behaviour, PR, decisions, blockers and next action. Include a short completed
  and remaining stage checklist. Mark unknowns and discrepancies without repair.
- Pause checkpoints the phase, pending approvals and useful findings without touching edits.
- Switch checkpoints first, including between Tasks. Check status and worktrees.
  Use separate worktrees for concurrent Tasks so each keeps its own cycle and gates.
  Never mix changes, auto-stash or discard work. Use a separate worktree if needed.
  Verify destination and ownership before updating its pointer. On failure keep
  the original pointer. Resume existing work or return to planning for new work.
