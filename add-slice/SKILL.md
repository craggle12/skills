---
name: add-slice
description: Append one independently verifiable vertical slice to local kanban.json, directly or from an approved to-slices plan. Use for one functional outcome spanning any number of files. Use to-slices for decomposition and add-task for generic task requests.
---

# Add one working slice

Resolve the target repository from the request or calling plan. Read its project instructions, relevant code, tests and board. Check for duplicates and prerequisites. Keep changes local to the target kanban.json.

## Check the boundary

Describe the starting state, public action and observable result. Keep every necessary layer, test, permission and correctness constraint together. File count has no limit. A wide change should still have one coherent demonstration. If the request combines independently useful outcomes, propose a split through `to-slices` before appending. If it only covers a technical fragment, identify the consuming behaviour and clarify missing scope. Honour an approved, independently verifiable prerequisite from the plan.

## Plan the files

Reuse the caller's architecture review when it covers the current design and paths. Otherwise inspect affected files, planned modules and immediate callers and callees. Use `check-code-architecture-standards` in planning mode, applying every lens in its `references/principles.md` and relevant project rules. Skip the scanner and HTML report. Show findings with principle, severity, file evidence and design decisions. Resolve material scope changes with the user before writing.

## Append and verify

Read the sibling `add-task/SKILL.md` for the board schema, line wrapping and field rules. Use those formatting instructions only. This skill owns the write. Keep the existing task shape for `tdd-from-kanban`.

- Read the latest board before writing. Initialise a missing board with an empty tasks array. Never overwrite malformed JSON. Use the caller's reserved TASK-XX if available and unique, otherwise increment the highest existing number, respecting any pre-cleanup maximum. Start at TASK-01 on a fresh board. Reconcile changed IDs with the caller before publishing dependent slices.
- Use a short kebab-case category. Put the outcome, source, owning story, criterion references and dependencies or blockers in description and steps where applicable. Keep the slice implementable without conversation history.
- List all affected repo-relative paths, including agreed new files and tests. Avoid wildcards. Put design decisions and public contracts in ordered steps. Include the first failing behaviour test, observable assertions and exact focused command in tests. Give falsifiable acceptance criteria and set passes to false.
- Append exactly one object. Preserve prior entries, metadata and progress files. Re-read the JSON and verify unique IDs, schema, preserved content and the new slice's outcome and traceability. Report the ID, outcome and blockers to the user or calling plan.
