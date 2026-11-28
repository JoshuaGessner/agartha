# World-building workflow

This is the implementation handoff for the first world-building agent. The design, grid, site relationships and equipment hypotheses are maintained in [world and progression](world-and-progression.md); current assets and restrictions are in [asset intake](asset-intake.md). Follow [project instructions](../AGENTS.md) and the [roadmap](roadmap.md). This document defines execution and review, not a second design specification.

## Starting conditions

The project uses Unreal 5.8.3 provisionally. There is a saved 150 m graybox test level; its verified status and limitations are in [production and verification](production-and-verification.md). It is not the one-square-mile world or a finished gameplay map. No custom terrain, PCG world-generation system, gameplay movement or rope traversal is confirmed. Do not overwrite the current test scene, existing maps, asset packs, or user edits. Inspect the workspace and running editor state before modifying anything. Assets may still be arriving; never interfere with an active import.

## First deliverable: inspectable scaled blockout

1. Read the indexed plan, inspect the supplied pack showcases and representative meshes in the editor when safe, and record useful assets and unresolved dependencies in the asset inventory. Keep the sample animation project separate. Confirm pack licensing and compatibility before distributing content.
2. Establish a separate project-owned working level and non-destructive source-control/backup approach before substantial changes. Decide and document World Partition and landscape component dimensions from a small test, including memory and streaming implications; do not assume the requested playable boundary must match a particular landscape extent. Never rescale characters or assets to fake map scale.
3. Block the full spatial concept at real-world scale using the planning coordinates as a starting hypothesis. Identify boundary, watershed, elevations, key sites, alternate routes, camp and major sightlines. Keep major features readable and editable. Annotate intended traversal barriers, possible access routes, candidate clue positions and return paths. Use simple clearly identifiable temporary geometry; do not represent it as final art or functioning mechanics.
4. Build a small representative jungle test area to evaluate suitable real assets, ground-to-canopy layering and hand-authored composition. Keep architectural motifs coherent and avoid implying that identifiable real cultures were invented or disappeared. Inspect asset size, materials, collision, foliage behavior, lighting response, LOD and performance before broad use. Existing asset-pack demo scenes are references, not production-ready level layouts.
5. Prototype PCG only after routes and composition are clear. Use explicit seeds and inputs, environmental rules, paths and exclusion volumes. Keep landmarks, story clues, anchor points, routes, critical collision and other gameplay objects authored and independent of cosmetic foliage density. Record how to regenerate, verify that regeneration cannot delete manual work, and test reproducibility and path clearance.

## Handoff and quality gates

- Provide the project-owned level paths, a map or annotated overview of routes and sites, coordinate origin and units, and how to open and regenerate relevant content.
- Record measurements and actual observations: map extent, elevation range, walking times when a representative pawn exists, sightline checks, collision and asset loading results. Do not infer walkability from a visual-only blockout.
- Validate a return route, multiple investigation approaches and equipment-dependent opportunities against the world plan; mark unimplemented traversal and clue logic clearly. Do not build progression gates from assumed future mechanics.
- Inspect composition and assets at ground level, elevated viewpoints, underground entrances and boundaries; verify no unintended foliage blocks paths or required sightlines. Treat visual observations and automated checks as complementary.
- Record representative performance only with hardware, platform, settings, resolution, scene and methodology. Desktop Windows acceptance remains unverified until a Windows test environment and targets are available.
- Flag blockers, unsafe changes, missing assets, references and specific open decisions in the owning documents. Update the roadmap status only for work actually verified; no polished or playable claim without the relevant test.

## Next-agent instruction

Start by inspecting project and editor state and reporting the current inventory and any active imports. Then work through the first deliverable in order, using the smallest reversible step that provides useful evidence. Continue independently within the settled direction; ask the owner only when a significant creative or irreversible decision, unavailable prerequisite, permissions issue or unexpected conflict blocks progress. The first review should focus on the landscape and route blockout plus a small sample area, not a finished square mile of scenery.
