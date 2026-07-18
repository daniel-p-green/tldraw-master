# Official foundation

## Sources

- [tldraw Offline user manual](https://tldraw.notion.site/User-manual-tldraw-offline-39a3e4c324c080e7b2eacc5afd078e85)
- [tldraw Offline repository and product overview](https://github.com/tldraw/tldraw-offline)
- [tldraw SDK documentation](https://tldraw.dev/quick-start)
- [tldraw Agent Starter Kit](https://tldraw.dev/starter-kits/agent)
- [Layout and composition](https://tldraw.dev/features/composable-primitives/layout-and-composition)
- [Data management](https://tldraw.dev/features/composable-primitives/data-management)

Research snapshot: 2026-07-18. Recheck current documentation when version-specific behavior matters.

## Required foundation for Offline

tldraw Offline can install its official agent integration for Codex and other supported coding tools. In Offline, choose **Develop → Install Agent Skills**, restart Codex, and keep the target drawing open. The official skill owns the local server protocol, authentication, live editor execution, screenshots, bindings, lints, and document-script workspace.

This public skill is a production layer around that integration. It does not copy or replace the installed private skill.

## Product facts that shape the workflow

- `.tldraw` is the preferred portable format and may contain pages, assets, and an embedded document script.
- Each document opens in an independent native window.
- Offline maintains working copies for recovery, but users still need to save and back up files.
- External content changes are not merged into an open document. A later save can overwrite them.
- Pages separate whole canvases; frames organize content within a page.
- Shapes copied normally retain editable structure.
- Export and “Copy as” produce rendered SVG or PNG derivatives.
- Document scripts can read and change the canvas and may request network data. Run only trusted scripts.
- Core drawing and local media workflows work offline; remote embeds and network-using scripts do not.

## Licensing and trademark boundary

The public `tldraw/tldraw-offline` repository states that tldraw Offline is not open source and is all rights reserved. Do not redistribute application code, installed agent-skill code, icons, screenshots, or packaged resources from Offline.

The tldraw SDK has its own current licensing terms. Verify them before shipping an SDK-based product. “tldraw” is a third-party name; describe compatibility accurately and do not imply affiliation or endorsement.

