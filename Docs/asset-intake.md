# Asset intake

Assets are being supplied by the project owner. Do not treat a partially copied folder as a completed import. Inventory each pack before integration; confirm it opens and is compatible with the selected engine and project dependencies. Respect original commercial-use and redistribution terms; do not assume all marketplace or free assets have identical licenses. Unreal `.uasset` dependencies should be migrated through Unreal's content workflow when appropriate.

Record for each pack: name, publisher, source URL or local origin, license and redistribution terms, supported engine versions, plugins and dependencies, included categories, scale and quality observations, and integration status. Never commit private account details or license keys.

## Inventory snapshot — 2026-11-27

Names and counts below are based on files present on disk, not an Unreal asset-registry, visual-quality, dependency or license audit. More assets may be added; refresh this inventory before integration. Counts cover `.uasset` and `.umap` files within the pack folder and do not include separately stored external actors. Folder sizes are approximate.

| Local pack or project | Inventory | Origin, license, compatibility | Status |
| --- | --- | --- | --- |
| `/Game/Jungle_Ruins_Kit` | 168 assets/maps; about 1.0 GB. Folders include trees, palms, plants, rocks, ruins, waterfalls, procedural foliage and showcase maps. | Publisher, license and supported versions unverified. | Candidate for jungle test area; inspect representative assets and dependencies. |
| `/Game/Abandonned_Temple` | 257 assets/maps; about 1.3 GB. Folders include architectural modules, cliffs, foliage, vegetation, and showcase maps. Folder spelling reflects source. | Publisher, license and supported versions unverified. | Candidate for secondary structural and natural materials; inspect visual fit and dependencies. |
| `/Game/Egyptian_Temple_kit` | 139 assets/maps; about 488 MB. Folders include architecture modules, foliage, water, and showcase maps. | Publisher, license and supported versions unverified. | Reference or selective candidates only; architectural identity must fit the fictional setting. |
| `~/Documents/Unreal Projects/GameAnimationSample` | Separate sample project, about 7.0 GB. Project descriptor specifies Unreal 5.8 and numerous animation, motion and other plugins. | Official sample origin and applicable terms to be confirmed against the actual acquired listing; engine association is not proof of successful launch. | Do not copy or migrate wholesale; inspect and test before selecting assets or enabling dependencies. |

Verify file provenance and exact licenses through the user's Fab/Epic library or other sources before external redistribution. Inspect representative assets in Unreal for loading errors, material and texture dependencies, scale, collision, LODs, lighting and appearance. Do not edit, move, rename, or resave pack content merely for organization; migrate or wrap only what is needed. Track additional packs and findings here rather than creating duplicate inventories.

The project repository is public by user choice. The three pack folders and non-project external actors/objects are excluded from Git; they remain available locally. Collaborators who clone the repository must obtain eligible asset packs separately. Check new content and its redistribution terms before committing it. Project-owned World Partition external actors and objects belong under `/Game/ForgottenPlaces` and must be tracked along with their levels.
