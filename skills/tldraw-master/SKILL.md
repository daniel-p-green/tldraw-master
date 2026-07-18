---
name: tldraw-master
description: Master tldraw production across tldraw Offline, .tldraw/.tldr documents, live canvas editing, diagrams, storyboards, wireframes, visual maps, document scripts, custom shapes/tools, SDK applications, exports, and visual QA. Use whenever Codex must inspect, create, edit, arrange, connect, lint, automate, validate, or publish work involving tldraw or an infinite canvas.
---

# tldraw master

Produce editable, legible, safe tldraw work. Prefer tldraw's native agent integration and structured canvas records over brittle UI automation or archive surgery.

## Start by choosing the operating mode

1. **Live tldraw Offline document** — use the official `tldraw-offline` skill installed by **Develop → Install Agent Skills**. Target the focused document or an exact filename, inspect records, mutate through the live editor, then capture a screenshot.
2. **Closed `.tldraw` file** — validate or copy it while closed. Open it in Offline before judging appearance. Never externally rewrite a document that Offline currently has open.
3. **Legacy `.tldr` file** — import it as an untitled document and save a sibling `.tldraw`; preserve the original.
4. **Document behavior** — use the official document-script workspace for behavior that must travel with the drawing. Treat scripts as executable code.
5. **tldraw SDK application** — work in the source repository with the public SDK documentation and project conventions. Do not confuse SDK application development with editing an Offline drawing.

If the official Offline skill is missing, ask the user to run **Develop → Install Agent Skills**, restart Codex, and keep the target document open. If its local server metadata exists but the server is unreachable, treat it as stale: save open work, restart tldraw Offline, then begin a fresh Codex task. Do not recreate its private integration in this skill.

## Plan the board before creating shapes

Write a compact board brief:

- outcome and audience;
- one primary reading path;
- required sections and their hierarchy;
- interaction or durability needs;
- target review zoom and export format;
- design constraints or source design system.

Choose pages and frames deliberately:

- Use one page for one coherent canvas or narrative.
- Use frames to organize regions within that page.
- Use separate pages for alternatives, stages, or genuinely separate canvases.
- Avoid using pages merely to hide an overcrowded layout.

For detailed composition rules, read [production-system.md](references/production-system.md). For SDK and durable behavior, read [scripts-and-sdk.md](references/scripts-and-sdk.md).

## Execute the live-canvas workflow

1. Discover open documents and identify the exact target.
2. Read shapes first. Read bindings when connection behavior matters.
3. Capture a baseline screenshot when changing an existing composition.
4. Choose the mutation path:
   - static shape, copy, style, layout, and connection changes → live editor execution;
   - persistent interaction, animation, custom UI, custom shapes, or reactive behavior → document script;
   - application-level behavior outside a drawing → SDK source code.
5. Use stable shape ids for repeatable work.
6. Create meaningful arrows with real endpoint bindings. Reserve unbound arrows for decoration.
7. Use native alignment, distribution, stacking, grouping, and ordering operations. Do not hand-tune every coordinate when a deterministic layout operation exists.
8. Preserve existing shapes and scripts unless the user explicitly asks to replace them.
9. Inspect the resulting records and bindings.
10. Run the official canvas lints and resolve actionable findings.
11. Capture a screenshot at the intended review zoom.
12. Perform one focused polish pass, then stop when the gates below pass.

## Production gates

Do not call a board complete until all applicable gates pass.

### Structural

- The target document and page are correct.
- Sections use frames or clear spatial grouping.
- The primary path is obvious without reading every label.
- Meaningful arrows remain bound when nodes move.
- Z-order, groups, and locks are intentional.

### Typography and copy

- Title, section heading, body, and metadata use visibly different sizes.
- Text is readable at the intended zoom.
- Labels do not clip, collide, or wrap into orphaned words.
- Cards contain one idea and use short, concrete copy.
- Technical implementation details do not replace user-facing concepts unless the board is explicitly technical.

### Visual

- Spacing is systematic; repeated objects share dimensions and padding.
- Arrows use dedicated gutters and do not cross labels.
- Color has a semantic role and is not the only carrier of meaning.
- Empty space supports hierarchy rather than signaling an unfinished layout.
- The screenshot shows no accidental selections, editing cursors, open menus, or tooltips.

### Safety and durability

- No open archive was modified externally.
- Existing scripts were read before extension and were not clobbered.
- Script consent and network behavior are explicit.
- The saved `.tldraw` remains editable; rendered exports are treated as derivatives.
- Public artifacts contain no private paths, tokens, document contents, or screenshots.

## Review and repair loop

When quality is weak, diagnose the highest-impact defect first:

1. reading order;
2. hierarchy and scale;
3. clipping or wrapping;
4. inconsistent geometry or spacing;
5. connection routing;
6. color and decoration.

Repair one class of defect at a time, re-run structural checks, then capture one new screenshot. Do not repeatedly nudge shapes without a stated geometry rule.

## File and export rules

- Treat `.tldraw` as the preferred portable editable document.
- Close a saved document before an external program, sync client, Git operation, or agent replaces its contents.
- Use **Save as** for a safe sibling revision.
- Ordinary copy/paste preserves editable tldraw shapes.
- SVG/PNG export and “Copy as” create rendered derivatives.
- A selection exports only that selection; with no selection, export covers the current page, not every page.
- Use [validate_tldraw_archive.py](scripts/validate_tldraw_archive.py) only for closed-file diagnostics. It validates but never repairs or rewrites.

## Computer Use fallback

Use desktop UI control only for app-shell actions the official live server cannot perform, such as opening a file, choosing a menu command, or reviewing a native warning. Re-read the current UI state immediately before every action; never reuse stale element identifiers. Prefer keyboard shortcuts with deterministic focus. If the target cannot be selected reliably, stop and hand the exact file path to the user instead of guessing through unrelated files.

## Reporting

Report:

- document and page;
- shape or script changes;
- lint result;
- screenshot/visual result;
- save or export state;
- any unverified claim.

Keep the report honest: valid records are not visual proof, and a screenshot is not proof that bindings, scripts, or saved bytes are correct.

## References

- Read [official-foundation.md](references/official-foundation.md) for authoritative sources, licensing boundaries, and installation prerequisites.
- Read [production-system.md](references/production-system.md) for layout, hierarchy, typography, arrow routing, and review heuristics.
- Read [scripts-and-sdk.md](references/scripts-and-sdk.md) for document scripts, custom shapes/tools, SDK work, and security.
