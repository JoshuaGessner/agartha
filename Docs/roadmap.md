# Execution roadmap

Status: working plan, 2026-11-27. Requirements and acceptance criteria below guide future work; no milestone is complete unless its gate has been verified. World and narrative design belong in [world and progression](world-and-progression.md), character and graphics requirements in [characters and scalability](characters-and-scalability.md), technical practices and test evidence in [production and verification](production-and-verification.md), and pack records in [asset intake](asset-intake.md).

## Operating approach

Agents should execute the next unblocked milestone in small coherent increments, inspect existing project state and assets first, and preserve user work. Select reversible technical details using project conventions and documented evidence. Raise questions only when a decision materially changes the intended experience, budget, hardware target, permissions, or irreversible work; continue independent tasks. A design proposal is not an approved requirement, and no agent should invent approval.

Each increment should state its intended behavior and how to verify it, then implement, run suitable checks, inspect results, correct failures and improve the implementation where evidence shows a benefit. Test changed behavior and meaningful failure cases; do not create tests that merely duplicate implementation. Integrate relevant feedback and retest affected behavior. Stop iterating when acceptance criteria are met and no material issue is known; record outstanding risks and untested cases. Perfection and zero defects cannot be guaranteed.

## Milestones

### 0. Asset and project baseline

**Inputs:** completed asset delivery, pack origins and license information. Do not interfere with transfers in progress.

**Work:** inventory packs and plugins, including MetaHuman content and the Game Animation Sample when available; verify engine compatibility and dependencies; establish a representative asset shortlist and appropriate source control and binary-asset handling before substantial project edits. Preserve originals and use Unreal-supported migration where needed. Check available disk space and identify target hardware and Windows build access.

**Gate:** asset records identify source, license status, engine compatibility and missing information; the chosen engine and project open with the intended dependencies; source control and backups are suitable for project assets or the gap is explicitly recorded. No assumption that all packs are usable or licensed until checked.

### 1. World and route blockout

**Depends on:** baseline and enough compatible assets or clearly labeled temporary geometry. Can begin planning before all packs arrive.

**Work:** establish approximate one-square-mile playable boundary and real-world scale; block out the watershed, base camp, ridge, stream, cliff, first ruin, underground connection and return loops. Plan landmark sightlines, physically plausible water flow, intended routes and gear constraints. Test walking times and navigation before dressing. Place an initial small test area within the larger layout.

**Gate:** a reviewer can traverse the proposed initial loop at scale and understand navigation; camp, route alternatives, major landmarks and intended equipment barriers are documented and testable. Measurements and unresolved geography are recorded; no quality or performance claim is implied by graybox geometry.

### 2. World-authoring foundation

**Depends on:** a test area and representative, cleared assets.

**Work:** build a repeatable hybrid workflow for hand-authored terrain, paths and landmarks, plus constrained PCG dressing. Provide editable seeds, biome and slope rules, and exclusions around navigable routes and authored features. Add focused validation and editor automation as supported by the engine. Protect hand-authored content from destructive regeneration.

**Gate:** regenerate the same test area reproducibly; a reviewer can modify constraints and inspect the result. Verify paths, entrances and discoveries remain accessible, review collisions and floating or intersecting instances, and measure representative performance. Record device, settings, measurements and limitations; thresholds await target hardware.

### 3. Integrated discovery and traversal prototype

**Depends on:** a test area. Networking and save architecture should be explored alongside this work; use the provisional defaults below until better evidence or user direction changes them.

**Work:** connect movement, a basic contextual interaction, at least three related clues, one documentable artifact, a journal record, earned credits, an equipment choice and a traversal obstacle. Prototype the MetaHuman first-person view and animation integration using the character plan. Use temporary content where required and label it. Provide more than one lead to essential discoveries, a way back, and no mandatory two-player action.

**Gate:** a fresh player can complete the loop and explain the next lead; record what they actually do and where they struggle. Verify missing a nonessential clue cannot block required equipment or core progression, rewards cannot be duplicated unintentionally, and progress survives save/load once persistence is implemented. This first loop may be tested solo while the parallel co-op risk prototype is developed.

### 4. Cooperative and persistence risk prototype

**Depends on:** a minimal playable interaction loop; may run in parallel with milestone 3.

**Work:** prototype server-authoritative interaction, shared world state, chosen credit ownership, equipment exchange, reconnect and versioned persistence. Investigate rope length, anchors, attachment state and movement as authoritative gameplay distinct from visual simulation. Use a small focused network scene before attempting full climbing simulation.

**Gate:** record repeatable two-player tests for join, interaction, ownership, disconnect/reconnect, save/load and simulated latency where supported. Verify failures do not duplicate rewards, lose essential gear or corrupt the session. Clearly identify features and edge cases not yet covered.

### 5. Representative vertical slice

**Depends on:** evidence from previous milestones, approved experience and viable hardware/build targets.

**Work:** combine the forested jungle test area, camp, cliff and rope descent, ruin, underground passage, investigation, journal/map, lightweight survival, weather/time and persistence into one cohesive expedition. Iterate on art, audio, accessibility, pacing and cooperative play based on observation. Keep full-world expansion dependent on findings.

**Gate:** complete the intended slice solo and with two players in a packaged build on the agreed target platform. Verify the character, first-person and settings criteria in the character plan. Record test environment, performance, defects, coverage and outstanding risks. Establish a separately verified Windows/Steam build workflow before making Windows release claims. A feature is not complete solely because it exists in the editor.

### 6. Expansion decision

Use measured slice quality, performance, workflow cost and playtest feedback to decide whether to expand the full map and systems. Revise the plan before adding content if the slice reveals that scale, pacing, traversal or tooling is not working.

## Provisional defaults and remaining inputs

The user has asked work to proceed without waiting for further decisions. Use a fictional civilization with credible engineering and a history open to multiple interpretations; use a shared host-expedition credit pool with shared equipment access as the initial economy hypothesis; and build an initial solo-testable loop alongside co-op technical prototypes. These are reversible working assumptions, not user-approved final decisions. Confirm join/leave ownership, balance and narrative detail through testing before committing to production behavior.

Remaining external inputs are completed asset delivery, their sources and usage rights, and eventual target Windows hardware, performance expectations and access to a Windows build/test machine. Exact packs and dependencies must be audited before selection; Mac editor results do not establish Windows performance. Exact layout, pricing, traversal timing, and mystery details remain provisional in the world plan. Do not hold independent work for these inputs; bring material trade-offs to the user when they arise.
