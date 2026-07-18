# tldraw Master for Codex

A production skill for creating, editing, automating, and reviewing polished tldraw work with Codex.

It adds a repeatable design and verification layer around tldraw Offline's official agent integration: board planning, layout hierarchy, native shape editing, bound connections, document scripts, SDK routing, file safety, archive diagnostics, and visual QA.

## Prerequisites

1. Install [tldraw Offline](https://github.com/tldraw/tldraw-offline/releases/latest).
2. In tldraw Offline, choose **Develop → Install Agent Skills**.
3. Restart Codex and keep the target drawing open while working on it. If the local canvas connection remains unavailable, save your work, restart tldraw Offline, and begin a fresh Codex task.

The official integration owns live canvas access. This repository does not redistribute tldraw Offline or its installed agent skill.

## Install

Copy the skill directory into Codex's skill directory:

```bash
cp -R skills/tldraw-master ~/.codex/skills/tldraw-master
```

Restart Codex after first installation.

## Use

Reference the skill directly or ask Codex to work on a tldraw canvas:

```text
Use $tldraw-master to turn this product brief into a polished editable product-flow map.
```

```text
Use $tldraw-master to audit the open canvas for hierarchy, wrapping, spacing, and broken arrow bindings, then fix it.
```

```text
Use $tldraw-master to add durable clickable behavior to this board without replacing the existing document script.
```

## Closed-file diagnostics

The bundled validator performs read-only structural checks on a closed `.tldraw` archive:

```bash
python3 skills/tldraw-master/scripts/validate_tldraw_archive.py drawing.tldraw
```

It does not repair files and cannot replace opening the board for visual review.

## Test

```bash
python3 -m unittest discover -s tests -v
python3 /path/to/skill-creator/scripts/quick_validate.py skills/tldraw-master
```

## Scope and licensing

The original material in this repository is MIT licensed. tldraw and tldraw Offline are third-party products with their own licenses and trademarks. tldraw Offline's public repository states that the desktop application is not open source and is all rights reserved. This project is independent and is not affiliated with or endorsed by tldraw.
