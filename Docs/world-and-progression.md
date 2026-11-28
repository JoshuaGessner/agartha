# First expedition: working design

Status: proposals for playtesting, not implemented or final story canon.

## Scale and identity

Target approximately one square mile (2.59 square kilometers) of playable surface at real-world scale. A square equivalent is 1,609.344 m per side; final playable boundary may be irregular. Terrain and visual backdrop can extend past it. Vertical routes and interiors add traversable area, not extra surface footprint. Unreal units are centimeters. Choose landscape dimensions only after testing terrain resolution, boundary, and streaming.

Use a fictional tropical environment blending influences in a geographically coherent watershed. Establish climate, rainfall, geology, elevation and water flow before laying out vegetation, routes, or settlement locations. Research inspirations and living cultures before choosing visual motifs; do not treat a real civilization as a fictional lost one or present speculation as documented fact. The historical record and the player's possible interpretations should remain distinguishable.

## Layered spatial concept

Start with an expedition camp near a navigable river edge; follow the watershed to an interior basin, tributaries, rocky escarpment and a higher catchment. The boundary, topography, and distances remain provisional until blocked out to scale.

- Jungle floor: watercourses, old paths, small structures, vegetation clearings, and evidence of prior visitors. Near-camp loops let players learn navigation and return without specialist gear.
- Rocky elevations: exposed ridges, cliffs, and breaks in the canopy provide landmarks, route choices, and climbing opportunities. A distant architectural silhouette establishes a destination without a map marker.
- Elevated jungle: limited overlooks, natural ledges, and credible constructed routes provide views and shortcuts; do not assume free-form tree climbing is a launch feature.
- Underground: sinkholes, caves and constructed passages follow geology and connect selected locations. Keep routes distinct and safe to test; avoid turning every cave into a separate linear level.

Place authored landmark sites around plausible water, routes, and historical use. Hand-author landmarks, routes, ruins, sightlines and important environmental storytelling. Use seeded, constrained PCG for compatible vegetation, rocks and low-significance dressing; use exclusion areas near paths, anchor points, entrances and discoveries. PCG is subject to collision, visibility, performance and art review, not a substitute for them.

## Spatial sketch for blockout

This is a proposed starting layout for testing, not an approved final topography or existing level. Use a nominal square local planning grid of 1,609 m per side, origin southwest, X east and Y north. Coordinates describe intended relationships, not finished geometry; choose the actual irregular boundary and landscape format after Unreal scale and terrain tests. Heights below are conceptual relative elevations, not surveyed elevations.

| Feature | Approximate planning coordinate (m) | Purpose and relationship |
| --- | --- | --- |
| Base camp | (250, 250) | Safe arrival near lower stream; first outward and return loops. |
| Near-camp site | (390, 380) | Accessible first documentation and two independent leads. |
| Main confluence | (700, 540) | Navigation decision; water flows generally from the northeast high ground toward the southwest outlet. |
| Ridge viewpoint | (420, 870) | Higher ground with a controlled partial view of the distant landmark and an alternate route. |
| Waterfall / cliff | (1040, 920) | River descends from higher catchment; visible potential rope descent and a safe alternative route to test. |
| Major ruin | (1190, 1170) | High landmark reached by multiple approaches; sightlines and settlement relationship to water must be tested. |
| Cave entrances | (850, 750) and (1080, 1050) | Potential underground connection; test geology, elevation and whether both entrances are believable. |

Suggested route graph: camp → near-camp site → confluence, then branch toward ridge or waterfall; both can eventually lead toward the major ruin. Cave access may create an additional loop once its entrances, lighting and exit are validated. No coordinate implies an impassable gate: first block out accessible returns, clear landmarks, the possible equipment constraint and at least one alternate clue route. The existing 150 m sketch is a separate test scene, not a section already fitted into this grid.

Allocate terrain by function before vegetation: define catchment and outlet, major elevation changes, traversable corridors, site footprints, and only then biome bands and dressing. Jungle should feel dense at walking height while allowing selective canopy breaks and readable sightlines. Use rock faces and changes in elevation to support believable layered routes; do not stack arbitrary floating levels or conceal all orientation cues.

## Initial route and equipment hypotheses

| Stage | Player opportunity | Proposed requirement or reward | Alternatives and safeguards |
| --- | --- | --- | --- |
| Arrival | Camp and nearby stream, first documented object, views of a distant landmark | Basic light, map, water and short rope; first credits | Close, navigable route and clear return to camp |
| First loop | Accessible ruins and records point toward two different sites | Earn credits from multiple discoveries; choose an equipment upgrade | No single hidden object gates basic progress |
| Expansion | Cliff, waterfall and dark passages reveal connected history | Longer rope, stronger light or water capacity make particular routes practical | At least one meaningful route remains viable for each initial purchase; define safe fallback |
| Deeper investigation | Link evidence across a major ruin, high viewpoint and underground passage | Further equipment and knowledge reveal access and interpretation | Solo completion; alternate clue paths and recoverable equipment |
| Payoff | Resolve the first expedition mystery and reveal an additional question | Meaningful story resolution and new optional leads | No mandatory supernatural conclusion |

These are hypotheses rather than prices or locked gates. Prototype and measure actual travel and discovery times. Equipment should change what is practical and open routes, not impose invisible distance limits. Camping and resupply may extend range, but balance must not force repeated grinding. Decide how shared and personal credits, purchases and equipment persist before implementing co-op economy.

## Discovery and suspense

Introduce a concrete mystery early: an earlier expedition documented a major site but its map and the visible landscape disagree. Multiple independent clues suggest different destinations or interpretations. Each discovery answers something and raises a sharper question; periodically give players a complete, satisfying payoff. Make alternate explanations plausible theories that the game can interrogate, not assertions about real peoples or history. Avoid mandatory horror and supernatural answers.

Award research credits for unique documentation, contextual evidence and meaningful investigation milestones rather than removing artifacts. Preserve enough accessible credits for necessary equipment even if discoveries are missed. Playtest duplicate rewards, co-op fairness, soft locks and choices that feel consequential.

## Decisions still open

Civilization, geography and cultural inspiration; final mystery; exact camp and site locations; walk speed and travel times; credit pricing and sharing; baseline equipment; rescue behavior; time and weather settings; and minimum target hardware. No world layout or equipment balance is approved yet.
