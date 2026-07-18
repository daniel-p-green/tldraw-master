# Document scripts and SDK work

## Choose the smallest durable mechanism

Use static live-editor mutations for content and layout that should simply persist in the drawing. Use a document script only when the file needs behavior on open: interaction, animation, reactive layout, custom controls, or repeatable automation. Use an SDK application when the product itself needs custom canvas behavior, collaboration, persistence, or UI outside one portable drawing.

## Document-script rules

- Treat every script as executable code carried inside the document.
- Read an existing script before editing and extend it without clobbering unrelated behavior.
- Use stable ids and create-if-missing behavior so reloads are idempotent.
- Separate configuration-time registration from run-on-mount behavior.
- Avoid broad listeners that respond recursively to the script's own mutations.
- Ignore undo history only for script-owned derived motion or synchronization—not user-authored content.
- Keep remote network behavior explicit and minimal.
- Verify the script's applied/error state and inspect its error log when it fails.
- Save the document after the script applies; a successful script reload does not prove the archive was saved.

Never edit the archive internals, SQLite files, lock files, or generated script workspace while the document is open. Work through the official script workspace.

## Custom shapes, tools, and overlays

Use the official installed recipes and current SDK reference before implementing these. Custom types must declare stable identifiers, geometry, rendering, interaction, and migration behavior. Ensure a recipient who blocks the script can still open the document safely, even if custom behavior is unavailable.

## SDK application workflow

1. Confirm the SDK version and licensing terms.
2. Read the application's existing editor configuration, shape utils, persistence, asset handling, and tests.
3. Use tldraw's editor and store APIs instead of writing raw persistence data.
4. Preserve document, session, and presence scope boundaries.
5. Validate actions before applying model-generated canvas operations.
6. Combine structured shape context with screenshots when building an agent.
7. Add deterministic alignment, distribution, and reorder actions rather than relying entirely on model-supplied coordinates.
8. Test undo/redo, migration, asset failure, zoom/pan, selection, and keyboard accessibility.

The public Agent Starter Kit demonstrates a strong architecture: the agent receives user intent, selection, viewport, screenshot, simplified shape data, offscreen clusters, history, and lints; it responds through validated modular actions. Use that principle without copying application-specific code blindly.

