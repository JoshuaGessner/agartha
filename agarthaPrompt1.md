# PROJECT: FORGOTTEN PLACES

## Project vision

Develop a premium, highly immersive first-person wilderness exploration and historical investigation game in Unreal Engine for Steam, supporting solo play and online cooperative multiplayer for up to four players.

The experience should capture the feeling of real wilderness expeditions, archaeological discovery, technical climbing, spelunking, camping and investigating historical mysteries.

Prioritize environmental quality, physical interaction, atmosphere, believable world design and meaningful discovery over world size or quantity of content.

The game should appeal to hikers, outdoor enthusiasts, history enthusiasts, archaeology enthusiasts, mystery and conspiracy audiences, casual exploration players and groups of friends seeking a relaxing but substantial cooperative experience.

## Core design principles

- Realistic and immersive, but enjoyable rather than unnecessarily tedious.
- Exploration driven by curiosity, observation and knowledge.
- Meaningful environmental depth rather than excessive map size.
- Authentic equipment behavior and physical interaction.
- Natural cooperative gameplay without mandatory roles.
- Minimal intrusive HUD elements.
- No traditional combat, enemies or mandatory horror mechanics.
- Survival mechanics support exploration rather than dominate gameplay.
- Historical mysteries must respect real cultures and distinguish fact from fiction.
- Build reusable, extensible systems that support future expedition maps and DLC.

## 1. Initial world

Develop one geographically coherent, fictional region inspired by real wilderness environments and historical architecture.

Target approximately 2 × 2 kilometers initially, subject to revision based on traversal testing, environmental density and performance.

The region should incorporate:

- Dense forests and mountainous terrain.
- Arid canyons and desert environments.
- Rivers, streams, waterfalls and natural springs.
- Cliffs and substantial elevation changes.
- Natural caves and underground passages.
- Abandoned historical settlements.
- Ancient ruins and concealed structures.
- Remnants of more recent historical expeditions.
- Natural locations suitable for establishing temporary camps.

Use verticality, interconnected routes, hidden chambers, environmental storytelling and contrasting perspectives to increase perceived world depth.

Design major locations intentionally. Do not indiscriminately generate historical structures. Procedural tools should supplement authored environments through vegetation distribution, rock placement, environmental clutter and other suitable natural details.

The world should feel geographically and historically coherent. Natural routes, water sources and settlements should have believable relationships.

## 2. Asset integration

Begin by auditing the existing project and developer-provided asset libraries.

Identify available environment assets, foliage, architecture, equipment, characters, animations, sound effects and materials.

Build a cohesive visual standard covering:

- Real-world scale.
- Material quality and texel density.
- Color grading.
- Weathering and aging.
- Lighting response.
- Collision quality.
- Animation compatibility.
- Environmental transitions.

Supplement missing assets with legally usable free assets or reusable procedural tools where appropriate.

Maintain a record of asset origins and commercial usage licenses. Do not introduce assets with unclear redistribution or commercial usage rights.

Avoid an inconsistent marketplace asset appearance.

## 3. Character interaction and movement

Develop a polished first-person movement system supporting:

- Walking, running and sprinting.
- Crouching and crawling.
- Mantling and scrambling.
- Rock climbing.
- Swimming and diving.
- Balancing on narrow surfaces.
- Traversing steep and uneven terrain.
- Interacting with equipment while positioned on difficult surfaces.

Movement should respond to slope, surface condition, carried weight, fatigue, injury and environmental conditions.

Provide believable character animation, equipment visibility, footstep sounds, movement feedback and appropriate camera effects.

Avoid excessive camera shake and forced head movement. Include adjustable accessibility and motion-sickness settings.

Support keyboard and mouse, with controller compatibility as a secondary target.

## 4. Technical climbing and rope system

Treat climbing and roping as major foundational gameplay systems.

Create a reusable system supporting:

- Validated natural and artificial anchor points.
- Deployable ropes with finite lengths.
- Harnesses and visible attachment points.
- Carabiner and equipment interaction.
- Controlled rappelling and ascending.
- Slack and tension states.
- Dynamic rope appearance and believable movement.
- Rope attachment and detachment.
- Shared rope access for multiple players.
- Rope retrieval and reuse.
- Rope wear and equipment condition.
- Cooperative assistance and rescue.
- Environmental collision and obstruction handling.
- Equipment-dependent traversal opportunities.

Represent realistic climbing concepts through intuitive interactions rather than requiring players to memorize real-world procedures.

Use an authoritative gameplay representation of rope length, attachment state, load, traversal position and anchor validity. Separate visual rope simulation from critical gameplay logic.

Investigate custom character movement modes, collision sweeps, Chaos constraints and suitable cable or spline rendering techniques.

Do not assume unrestricted rigid-body rope simulation will remain stable or performant in multiplayer.

Test multiple simultaneous climbers, interrupted connections, falling players, rope removal, save/load behavior, high latency and anchors near streamed world boundaries.

The system is a game abstraction and must not be presented as certified climbing or rescue instruction.

## 5. Equipment and inventory

Create a physical, compact inventory centered around backpacks and equipment slots.

Equipment categories should include:

- Ropes and climbing equipment.
- Flashlights, headlamps and lanterns.
- Tents and sleeping bags.
- Water containers and purification equipment.
- Food and basic cooking equipment.
- Compass, maps and GPS.
- Binoculars.
- Camera and investigation tools.
- Batteries and spare consumables.
- First-aid supplies.
- Appropriate clothing.

Equipment should have functional purposes and understandable trade-offs.

Avoid excessive inventory micromanagement. Frequently used equipment should be readily accessible.

Support exchanging, dropping, recovering and sharing equipment between players.

## 6. Camping

Create deployable campsites that can be established at suitable wilderness locations.

Support tent placement, sleeping bags, campfires, firewood, cooking, drinking water, lanterns, resting and equipment storage.

Where practical, favor physical interactions and contextual animations over generic menu operations.

Campfires should provide warmth, lighting and a social gathering point.

Allow camps to remain in the persistent world, subject to reasonable limits.

Implement shared sleeping or time-advancement mechanics that require group agreement and do not unexpectedly disrupt other players.

## 7. Lightweight survival simulation

Develop interconnected systems for:

- Hydration.
- Body temperature.
- Stamina.
- Fatigue.
- Nutrition.
- Injuries.
- Equipment condition.

Environmental temperature, wind, sunlight, rain, wet clothing, elevation and exertion should influence relevant player attributes.

The system should encourage preparation and thoughtful decisions without constantly interrupting exploration.

Use forgiving recovery mechanics. Serious accidents should create cooperative rescue opportunities rather than routinely forcing players to restart expeditions.

Make survival intensity configurable for relaxed exploration and more demanding expeditions.

Do not introduce complicated crafting, combat progression or unnecessary resource grinding.

## 8. Environmental simulation

Implement a coherent environmental system covering:

- Day and night.
- Sun and moon positioning.
- Dynamic weather.
- Temperature variation.
- Rain, fog and wind.
- Surface wetness.
- Environmental audio.
- Interior and underground ambience.
- Selected changes in water levels and traversal conditions.

Weather and time should influence both appearance and gameplay.

Use these systems to create natural reasons to revisit locations, such as better visibility, changing lighting, seasonal conditions or access to previously difficult routes.

Maintain strong visual quality while establishing scalable graphics settings.

Prioritize natural environmental audio and appropriate cave acoustics. The world should remain enjoyable even without background music.

## 9. Historical sites and discovery

Build an extensible historical site system.

Each site should contain authored information such as:

- Unique site identity.
- Geographic location.
- Historical period.
- Cultural and architectural context.
- Related artifacts.
- Related historical sites.
- Possible entrances and traversal routes.
- Associated clues.
- Documented facts.
- Fictional mysteries or disputed interpretations.

Sites should not automatically appear as map markers.

Players should discover locations through navigation, distant visual landmarks, historical records, inscriptions, photographs, geographic clues and exploration.

Support discoveries made in different orders. Avoid narrative dependencies that make an otherwise accessible site impossible to investigate.

## 10. Clue and investigation framework

Create a reusable, data-driven investigation framework.

Clues can exist as:

- Physical documents.
- Historical maps.
- Photographs.
- Journal entries.
- Inscriptions.
- Architectural details.
- Artifacts.
- Geographic landmarks.
- Audio recordings.
- Environmental observations.

A clue may reference multiple sites, artifacts or other clues.

Support overlapping and branching investigation paths rather than strictly linear quests.

Major discoveries should have more than one plausible route to discovery. Important information must not become permanently inaccessible because a player missed one small object.

Use contextual hints when requested, but avoid automatically solving mysteries.

Provide internal developer tools for visualizing clue relationships, validating references, identifying unreachable discoveries and testing investigation progression.

The investigation system should allow future maps and mysteries to be authored primarily through data rather than new gameplay code.

## 11. Artifacts and historical accuracy

Artifacts should have meaningful historical or fictional context.

Support physical inspection, rotation, detailed examination, photography and documentation.

Maintain a persistent artifact catalog and expedition journal.

Reward preservation and documentation of historical objects rather than indiscriminate removal from archaeological sites.

Collectible virtual replicas, photographs, scans and permitted fictional expedition objects can provide tangible progression and personalization.

Clearly differentiate documented real-world history, disputed historical interpretations and original fictional discoveries.

Use reputable historical and archaeological sources when creating factual journal entries. Maintain source references in development data.

Respect sacred sites, burial locations, cultural heritage and living descendant communities.

## 12. Mysteries and conspiracies

Incorporate themes involving lost civilizations, unexplained structures, forgotten expeditions, ancient engineering, secret societies, missing historical records and disputed interpretations.

Create credible fictional mysteries using believable evidence and environmental storytelling.

Avoid making every mystery resolve into the supernatural. Some should have mundane historical explanations, others should challenge the player's initial assumptions, and selected fictional mysteries may remain deliberately ambiguous.

Players should compare evidence, develop theories and discuss discoveries with friends.

Do not rely on real-world misinformation or claims that undermine documented historical cultures to create intrigue.

## 13. Journal, maps and photography

Develop an immersive expedition interface containing:

- Player-discovered maps.
- Personal and shared annotations.
- Photographs.
- Artifact catalog.
- Site records.
- Historical information.
- Clue relationships.
- Expedition history.
- Optional personal notes.
- Completion and achievement tracking.

The journal should evolve as discoveries are made.

Provide a functional in-game camera with freely composed photographs, multiplayer group photographs and saved galleries.

Photographs should be exportable or shareable outside the game with appropriate user control.

Consider a physical evidence board or investigation table at the expedition base camp.

## 14. Multiplayer

Support solo and 2–4 player cooperative gameplay from the beginning.

Initial multiplayer should use player-hosted private Steam sessions with friend invitations and reconnect support.

Multiplayer systems should support:

- Shared world state.
- Shared and personal discovery records.
- Equipment exchange.
- Cooperative climbing and rescue.
- Campsite deployment and shared use.
- Map annotations and discovery markers.
- Group photography.
- Persistent expedition saves.
- Join-in-progress where practical.

Evaluate proximity voice chat with environmental attenuation and appropriate voice, mute and privacy controls. Include non-voice communication alternatives.

Do not require multiple players to complete essential traversal or investigation tasks.

Design natural cooperation around preparation, equipment sharing, navigation, climbing, discovery and rescue.

## 15. Persistence and progression

Progression should primarily represent knowledge, experience and discoveries rather than conventional character levels.

Track:

- Discovered sites.
- Documented artifacts.
- Completed investigations.
- Found routes.
- Photography collections.
- Expedition records.
- Equipment access.
- Personal and cooperative achievements.

Create a versioned persistence system that differentiates host-world progression, personal player records and active expedition state.

Support future map installation without disrupting existing saves.

Players must be able to revisit completed maps without losing their discoveries.

## 16. Unreal Engine architecture

Select a stable Unreal Engine version compatible with the existing asset library and project requirements.

Evaluate the appropriate use of:

- World Partition and streaming.
- PCG Framework.
- Nanite.
- Lumen.
- Niagara.
- Chaos Physics.
- Gameplay Ability System.
- Gameplay Tags.
- Enhanced Input.
- Custom character movement components.
- Primary Data Assets and Asset Manager.
- Control Rig, IK and motion warping.
- MetaSounds and spatial audio.
- Steam-compatible online services.

Use C++ for foundational, networking-sensitive and performance-critical systems where appropriate. Expose configuration and content-authoring functionality through Blueprints and data assets.

Use server-authoritative gameplay state and appropriate replication strategies.

Keep procedural generation, environmental simulation, discovery logic and cosmetic rendering appropriately separated.

Avoid integrating technologies merely because they are available.

## 17. Reusable world-authoring tools

Develop a robust set of editor tools and workflows for future map production.

Provide reusable templates or components for:

- Historical sites.
- Artifacts.
- Clues and documents.
- Climbing anchors.
- Traversable surfaces.
- Campsites.
- Environmental zones.
- Cave entrances.
- Underground passages.
- Discovery volumes.
- Weather and temperature regions.
- Points of photographic interest.

Include validation tooling for broken clue references, invalid anchors, missing collisions, inaccessible sites, inconsistent scales and asset licensing records.

New maps should be primarily a content-production task rather than requiring modifications to foundational systems.

## 18. Development workflow

Do not attempt to implement the entire game simultaneously.

Begin with an audit of the current project, available assets, Unreal version, plugins and target hardware.

Establish a modular architecture and identify technical risks.

Build a representative vertical slice containing:

- A small forested valley.
- A campsite.
- A traversable cliff.
- A functional rope descent.
- A hidden historical ruin.
- A short underground passage.
- At least three interconnected clues.
- An inspectable and documentable artifact.
- Functional journal and map interactions.
- Day/night and temperature variation.
- Basic hydration and fatigue.
- Two-player cooperative traversal.
- Persistent discoveries and save/load.

The vertical slice must represent the intended final gameplay quality rather than disconnected demonstrations of individual systems.

Verify that the entire experience is playable in a packaged build.

Expand only after the foundational systems work together reliably.

Maintain documentation of architectural decisions, known limitations, testing results and unresolved technical risks.

Do not substitute nonfunctional placeholders for completed features or claim functionality that has not been tested.

## Final creative objective

Create a game that makes players genuinely excited to discover what lies beyond the next ridge, beneath an ancient structure or at the end of an unexplained clue.

The experience should be equally enjoyable when playing alone, investigating a difficult mystery with friends or simply sitting around a campfire in a beautiful wilderness.

The world should feel like a real place with a history that existed long before the players arrived.