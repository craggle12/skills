---
name: to-slices
description: Turn a plan, issue, spec, PRD or selected stories into working vertical slices for local kanban.json. Use for functional decomposition with flexible file counts and architecture review. For a single known slice use add-slice. Keep explicit to-tasks requests on the original workflow.
---

# Plan working vertical slices

Plan the smallest useful increments that can each be demonstrated through a public interface. Keep the board compatible with `tdd-from-kanban`. This workflow only publishes locally. Leave Azure DevOps and sprint assignments unchanged.

## Establish scope

- Resolve the target repository, board and source from context. Read supplied issues including comments, local specs, project instructions, relevant ADRs, glossary and existing tasks. Identify work already implemented or covered on the board.
- For a standalone plan or spec, cover the requested scope directly. For a story pack or sprint, use the agreed selection. Ask if selection is unclear. Read selected descriptions, acceptance criteria, dependencies and supporting spec sections. Surface contradictions or missing detail that changes the split.
- Keep unselected stories out of scope. Record external prerequisites and mark dependent slices blocked. Preserve real references or stable draft labels such as S1. Never invent tracker IDs.

## Review the design before slicing

Trace the proposed behaviour from entry point to observable result. Identify existing files likely to change, proposed paths for new files and immediate callers and callees. Inspect relevant tests and the project's test commands.

Use `check-code-architecture-standards` in planning mode. Read its `references/principles.md` and apply every lens to these files, their immediate collaborators and the proposed design. Check project rules. Skip the scanner and HTML report. For each relevant finding record the principle, severity, path and decision about responsibility, public interfaces, module depth or dependency direction. Review newly discovered paths before finalising the plan.

Carry each decision into the affected steps and verifiable acceptance criteria. Include essential enabling work in the first slice that uses it. If a blocking change truly must ship separately, justify the prerequisite and show how to verify it independently, including preserved behaviour. Leave unrelated cleanup off the board.

## Find functional boundaries

1. Write a demonstration for each candidate. Given a starting state, what can a caller do and what result can they observe? Begin with the narrowest useful path through all necessary layers, including a failing behaviour test to write first.
2. Try to split each candidate again. If a smaller outcome is useful and verifiable with its prerequisites in place, give it its own slice. Look for independent actions, policies, audiences or workflows. Keep validation, authorisation, data integrity, required failure handling and tests with the behaviour they protect.
3. Merge fragments that only deliver plumbing or leave no working path. Avoid separate schema, service, UI or test tasks for one outcome. There is no file limit. Use a broad change to recheck cohesion and explain why its parts belong together. Split independent outcomes even when they edit the same file.
4. Order slices by dependency. Assign shared work once to its first consumer. Give each selected-story slice one primary owner and trace any additional criteria it serves. Ensure each increment leaves prior behaviour working.

For example, a user can request a retry of one failed check and see its new status. Keep the route, permissions, queue, persistence, UI and tests together if all are needed for that demonstration. Retrying every failed check is a separate increment if requested, even if it only changes the same handler.

## Propose and verify coverage

Present a brief **Architecture review** first, including files reviewed, evidence, decisions, prerequisites and unrelated findings left out. State scope, exclusions, source documents, target board and planned cleanup. Record the highest task ID before any cleanup.

For each proposed ID and category give the owner, source, criteria, dependencies or blockers, affected paths and design constraints. End with “After this slice, …” and a concrete demonstration. Include the focused test command and expected result.

Map every in-scope requirement in the same proposal. Omit the story column for standalone plans.

| Story / criterion | Spec requirement | Slice IDs | Test or check | Observable evidence | Implementation-coupled? |
|---|---|---|---|---|---|

Distinguish proposed, inspected and executed tests. Prefer public results over private calls or mocks. Identify coupled checks and their replacements, genuine gaps and excluded work. Give documentation or structural requirements an appropriate verification.

Ask for approval of the design, split, coverage and board changes together. As in `to-tasks`, propose removing completed entries and clearing an existing root PROGRESS.md, showing what would be affected. Only perform cleanup explicitly covered by approval. For planning-only requests stop at the proposal.

## Publish approved slices

Re-read the board. Reconcile concurrent edits and preserve unfinished tasks and unrelated metadata. Reserve sequential IDs above the pre-cleanup maximum and any newer IDs. Update dependency references consistently. Apply only approved cleanup.

Use `add-slice` for each approved increment in order. Pass the target path, reserved ID, reviewed design, file list, tests and story mapping. Reuse the review for unchanged scope. Verify the final JSON, unique IDs, dependencies, story coverage and independently observable outcomes. Report IDs grouped by owner, cleanup performed and remaining blockers.
