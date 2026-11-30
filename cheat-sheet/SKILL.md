---
name: cheat-sheet
description: Create a compact, print-ready cheat sheet (study guide) that gives a solid working understanding of a topic (not exhaustive; go deeper with a separate sheet on a subtopic) as a downloadable A4 PDF (rendered from HTML), with numbered sections, dense concept tables, bullet rules with bold lead-ins, short code snippets, comparisons, worked examples, caveat callouts, a closing quick-reference table and a one-line memory aid. Requires a topic; if none is given, it stops and asks for one. Use when the user says cheat sheet, study guide, revision sheet, crib sheet, quick reference on a topic, or invokes /cheat-sheet <topic>.
---

# Cheat Sheet

Produce a dense technical study guide on one topic. It is a **learning and revision reference**, not a quiz or interview questionnaire.

## 1. Get the topic first

**A topic is required.** If the user hasn't given one, **stop and ask** before doing anything else. Don't infer it from the conversation, open files or recent work. Ask in one line, for example:

> What topic should the cheat sheet cover? Optionally add: scope (e.g. "Day 1, sections 1.1-1.5"), the stack/tools it applies to, and any notes or study plan to cover.

Once there is a topic, use these optional inputs if given; otherwise pick sensible defaults and don't ask:

| Input | Default |
|---|---|
| **Label** (header prefix, e.g. `NSCALE`) | Short upper-case name of the topic or project |
| **Scope** (e.g. `DAY 1`, `MODULE 3`) | Omit, so the header reads `<LABEL> \| CHEAT SHEET` |
| **Section numbering** | `1.1`, `1.2`... (use the user's numbers if a study plan has them) |
| **Stack / context** (e.g. Python / Celery / Redis) | The tools most relevant to the topic |
| **Source material** (notes, plan, docs) | Your own knowledge; check unstable facts (versions, defaults, flags) against docs if you can |

If the user supplies a study plan or notes, **cover every item in them**. Don't silently drop parts; if something is out of scope, say so in your reply.

## 2. Plan the content

**Aim for a solid working understanding, not complete coverage.** After reading the sheet, the reader should understand how the topic works and be able to reason about it. It is not a reference to every feature, option or edge case.

- Choose the core concepts, the distinctions that matter, and the common pitfalls. Leave out niche features, long option lists and rare edge cases.
- To go deeper, make a **separate cheat sheet on a narrower subtopic** (e.g. "Celery" → "Celery retries and acknowledgements") rather than growing this one. At the end of your reply, suggest 2-4 subtopics that would be worth their own sheet.
- If the user gives a subtopic, treat it as the whole topic and go deeper at that narrower scope.
- **4 to 7 numbered sections**, ordered from foundations to advanced/operational. Each heading: `N.x Title - short subtitle` (e.g. `1.3 Capacity and scaling - pools, bottlenecks, backpressure`).
- Aim for roughly **2 to 5 printed A4 pages**. Dense, not padded.
- Favour what a practitioner needs to reason correctly: definitions, **distinctions** ("X is not Y"), failure modes, trade-offs, defaults and their consequences, rules of thumb, and the right tool for each situation.
- Be technically precise. Prefer exact names (flags, settings, status codes, SQL, CLI commands). Add caveats where a simple statement would mislead ("a timeout does not prove failure").

## 2b. Show the outline and wait for approval

**Before writing the HTML or making the PDF, show the planned outline in chat and stop.** Don't write any files until the user approves.

Show:
- The header line and sub-line it will use (label, scope, stack).
- Each numbered section heading (`N.x Title - subtitle`), with one line listing the main points it will cover.
- The kinds of situations the quick-reference table will cover, and the memory aid.
- Anything notable you're leaving out (so the user can ask for it).

End with one line, for example:
> Happy with these topics? Reply "go" to make the PDF, or tell me what to add, remove or change.

If the user asks for changes, revise the outline and show it again. Repeat until they approve, then continue to step 3. Only skip this step if the user has already said not to ask (e.g. "no need to confirm, just make it").

## 3. Build blocks (mix them per section)

Each section uses **two to four** of these, chosen to suit the material. Don't use every type in every section.

1. **Concept table** (3 columns, or 2). Header names fit the content: `Concept | Meaning | When it helps`, `Part | Responsibility`, `Term | Operational meaning`, `Mechanism | What happens / what it protects`. Cells are 1-2 lines. First column is the bold term.
2. **Bullet rules.** Each starts with a **bold lead-in** followed by a colon, then the rule, caveat or distinction. 2-5 bullets per group.
3. **Code snippet.** Short (≤ ~10 lines), real syntax for the stack, with comments explaining intent or the meaning of flags. CLI, config, SQL and pseudo-code are all fine.
4. **Comparison table** (`class="compare"`). Header row names the two (or three) options; each row gives parallel facts (e.g. Redis broker vs RabbitMQ broker).
5. **Worked example** (`class="example"`). Concrete numbers: inputs → calculation → result, plus what it ignores (e.g. `200 tasks / 32 slots → ceil(200/32) × 10s = 70s`).
6. **Callout** (`class="callout"`). A named caveat or gotcha and what to do instead.
7. **Subsection** (`h3`) when a section has distinct sub-topics (e.g. "Fencing tokens - protection from stale lock holders").

## 4. Close the sheet

- **Quick reference table:** `Problem / Failure / Situation | Useful response`, 6-12 rows, covering the most important scenarios across the whole sheet. Heading like `Quick reference - choose the right <thing>`.
- **Memory aid:** one line, usually an arrow chain of the core flow or a mnemonic (e.g. `Accept → Persist intent → Dispatch → Claim → Execute → Verify → Record`).

## 5. Write the file

- Start from `template.html` in this skill's folder. Keep its CSS; replace the placeholder blocks with real content, repeating section patterns as needed. Remove all `{{...}}` placeholders and template comments.
- Header: `<LABEL> | <SCOPE> CHEAT SHEET`; sub-line: `Topic • Section range • Stack`; then the **Purpose** line.
- Escape `<`, `>` and `&` inside code and tables.
- Save the HTML source as `cheat-sheet-<topic-slug>.html` in a temporary/scratch directory (your session scratchpad if you have one, otherwise the system temp dir). It is only an intermediate file.

## 6. Produce the PDF (the deliverable)

The user receives a **PDF**. The HTML is only the source.

- **Default PDF location: the user's Downloads folder**, `~/Downloads/cheat-sheet-<slug>.pdf`, unless the user gives another path. Don't overwrite an existing file without asking; add a suffix instead (e.g. `-2`).
- Render it: `python3 <skill-folder>/render_pdf.py <scratch>/cheat-sheet-<slug>.html ~/Downloads/cheat-sheet-<slug>.pdf`. The PDF gets the footer text and `Page N of M` on every page. It uses Python Playwright if present, otherwise a local Chrome/Chromium/Edge in headless mode (no page numbers then).
- Check the result: the PDF exists, has a sensible page count (2-5 pages), and no `{{` placeholders remain in the HTML. If you can view the PDF, look at the first page.
- If no renderer works, say so plainly and tell the user how to install one (`pip install playwright && playwright install chromium`). As a last resort, they can open the HTML and use Print → Save as PDF.

## 7. Reply

Keep the chat reply short: the full path of the PDF in Downloads (or wherever it was saved), the section list, anything from the user's material that was left out or uncertain, and 2-4 suggested subtopics to cover in more depth next. Don't paste the sheet into chat.

## Style

- Plain, exact technical language. Short sentences. No filler, intros or motivational text.
- British or American spelling to match the user.
- Bold only lead-ins and the key distinction in a line.
- Use `•` in the sub-line and `→` for flows.
