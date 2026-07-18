# Production system

## 1. Compose for reading, not storage

Start with the story the viewer must understand. Use one dominant path and subordinate evidence, detail, or return paths. A board can contain many objects without presenting them at equal emphasis.

Use a stable role hierarchy:

| Role | Typical treatment |
| --- | --- |
| Board title | XL text, isolated above the work |
| Section/frame title | L text, consistent position |
| Primary node | M or L text, largest card family |
| Supporting node | M text, smaller card family |
| Metadata/evidence | S text, quiet color |

Never use the same text size and object size for every element.

## 2. Use repeatable geometry

- Work from an 8-unit spacing rhythm when placing objects programmatically.
- Use at least 24 units of internal frame padding and 32 units between major regions.
- Give parallel cards identical dimensions unless their semantic importance differs.
- Keep a dedicated gutter for arrows between columns or lanes.
- Use alignment and distribution operations after creation.
- Group only when objects should transform as one. Use frames for spatial ownership.

These are defaults, not tldraw schema requirements. Increase them when the board must remain legible at a distant Zoom to Fit view.

## 3. Control text before resizing shapes

- Write labels as interface copy, not prose.
- Prefer a short heading plus one supporting line.
- Avoid more than three short lines in a process card.
- Insert deliberate line breaks when line grouping matters.
- Widen a card before shrinking important text.
- Use metadata-sized text only for content that can disappear at overview zoom.
- Check for clipped descenders, orphaned words, unexpected rich-text wrapping, and collisions with shape padding.

## 4. Route connections deliberately

- Bind arrows to semantic endpoints so they survive movement.
- Prefer left-to-right or top-to-bottom flow within one region.
- Use one return path for feedback or stale-state loops.
- Avoid diagonal crossings through cards.
- Separate evidence links from process links by color, line style, or lane—and label the distinction.
- Treat an unbound arrow as decorative and lint/annotate it accordingly.

## 5. Use color semantically

Limit the palette to neutral structure plus a small number of accents. Assign accents to stable meanings such as stage, state, evidence, warning, or ownership. Pair state color with text or an icon. Avoid coloring every card merely to create variety.

## 6. Match the board type

### Process or architecture map

Use stage frames, a single spine, concise stage cards, and a separate exception/return lane.

### Storyboard

Use repeated frames or cards with identical media aspect ratios. Separate scene number, image, narration, duration, and status. Keep the reading order linear.

### Product flow

Distinguish user actions, system responses, decision points, and persistent objects. Show alternate/error paths only after the happy path reads cleanly.

### Workshop or research synthesis

Preserve source/evidence nodes, cluster synthesis spatially, and mark inference separately from sourced claims. Use frames for themes, not arbitrary decoration.

### Wireframe

Use a consistent viewport frame, component scale, and annotation system. Keep interaction notes outside the interface frame or in a dedicated annotation lane.

## 7. Review at three distances

1. **Overview:** Zoom to Fit. Can the viewer identify title, sections, and primary path in five seconds?
2. **Reading:** At the intended delivery zoom, is all required text readable without panning for every card?
3. **Detail:** Inspect wrapping, bindings, alignment, selection state, and script-owned elements.

Capture the final screenshot at the delivery distance. Structural record validation cannot replace this review.

