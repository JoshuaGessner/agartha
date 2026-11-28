# Production and verification plan

## Working approach

Unreal Engine 5.8.3 is the provisional local engine because its editor is installed. Revisit before importing packs if their supported versions or plugins require it. The local 5.7 directory was present but did not contain an editor binary when checked. The project has no gameplay modules; its startup map is an engine template. PCG and editor Python scripting are enabled. Asset status is tracked in [asset intake](asset-intake.md).

An initial 150 m by 150 m test-area sketch exists at `/Game/ForgottenPlaces/Maps/L_JungleGraybox`, created by [the graybox script](../Scripts/create_jungle_graybox.py). On 2026-11-27 a headless Unreal commandlet saved it, then reopened it and verified the nine named blockout actors and player start. The geometry represents camp, stream, rock and ruin placeholders, not the full map or finished terrain. It has not been visually inspected or tested in play; it does not establish route accessibility, lighting, game movement or visual quality. The script refuses to overwrite an existing level; preserve manual edits.

Build one small test area first: jungle floor, stream, camp clearing, rock face, ruin fragment and a clear loop. Verify actual scale and player sightlines before expanding toward the one-square-mile target. Then integrate one small end-to-end playable sequence: navigation, documentation, equipment decision and traversal. Co-op, persistence and rope authority are foundational risks to prototype early, not assumed complete.

## Authoring architecture to evaluate

- Keep authoritative world plans and decisions in text; use named coordinates, site IDs, routes, clue links and constraints once the design has been tested. Convert to data assets or suitable structured source when it helps authoring.
- Use Unreal Editor Python and commandlets for repeatable asset inspection, validation, batch operations, screenshots where supported, and generation. PCG graphs and editor tools should expose artist controls and stable seeds. Scripts must not overwrite hand-authored work without a clear plan.
- Use authored terrain, meshes, splines, volumes and exclusion masks to guide PCG. Make generation reproducible and reviewable, with deliberate boundaries between generated dressing and authored features.
- Use C++ for foundational networking-sensitive systems when justified; expose tuning to Blueprint and data assets. Server-authoritative traversal, shared world state and saves need prototypes before production commitments.
- Evaluate World Partition, Nanite, Lumen, HLODs, foliage, audio and physics against actual hardware, assets and performance. No feature is automatically appropriate merely because it exists. In particular, Mac editor performance and Windows/Steam player performance must be measured separately.

## Verification gates

1. Inventory packs and plugins, versions, source, license, dependencies and disk requirements; don't relocate or modify incoming assets during transfer.
2. Headless Unreal Editor 5.8.3 loaded this project and ran a Python commandlet successfully on 2026-11-27, with PCG enabled. The sandboxed launch stalled; an unsandboxed launch succeeded. This did not test interactive rendering, map editing, gameplay, or packaging. Win64 SDK was reported unavailable locally; a Windows build environment still needs to be established and tested.
3. Graybox routes at scale; test multiple sightlines, return routes, travel time and environmental plausibility.
4. Inspect procedural output for collision, floating assets, cluttered paths, occluded clues, reproducibility and visual consistency.
5. Prototype equipment, multiple clue routes, solo access and co-op ownership/save edge cases; test for soft locks.
6. Profile representative dense jungle scenes and a packaged Windows build on agreed target hardware. Track frame time, memory, streaming and visual quality; select budgets after hardware is defined.
7. Maintain a record of actual results, failures and unresolved risks. A placeholder or untested system is not a completed feature.

## Tool access

Current options include the local filesystem, Unreal's editor and commandlet, editor Python and scripting plugins, and native UI automation if enabled. See verification gate 2 for tested access and limitations. An Unreal MCP bridge may add interactive operations, but requires vetting its source, supported engine version, commands and security; it is not a prerequisite and should not be assumed installed. Avoid opening a remote execution or network endpoint without understanding its scope and access controls.
