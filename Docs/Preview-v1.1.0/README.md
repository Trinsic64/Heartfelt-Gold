# Heartfelt Gold · v1.1.0 field guide

**Unreleased preview with spoilers.** [Download the offline ZIP](Heartfelt-Gold-v1.1.0-Preview.zip), extract it and open `index.html`. Search any section or select a team number from Rivals or Bonus battles. The ZIP also includes every table below.

[What changed](../../RELEASE-NOTES-HEARTFELT-v1.1.0.md) · [Testing and open questions](Testing.md) · [Current public guide for v1.0.15](https://trinsic64.github.io/Heartfelt-Gold/)

| Guide | Coverage |
| --- | --- |
| [Story](Story.csv) · [Rivals](Rivals.csv) | 16 milestones and 100 encounters. Read + as a pair and / as alternate teams. Ally IDs are separate. Base prize estimates use final party levels and the recorded class multipliers before savings or other modifiers. |
| [Bonus battles](Bonus-battles.csv) | The highest party level in each battle, Gym cap targets, team IDs and rewards. A cap target is the scripted value. Earlier progress may already have raised the cap. |
| [Trainers](Trainers.csv) · [Team changes](Trainer-changes.csv) | 851 populated teams with 4,470 party members. EVs and IVs use HP, Attack, Defense, Special Attack, Special Defense and Speed. Held items and abilities describe the party before battle transformations. |
| [Wild slots](Wild.csv) · [Slot changes](Encounter-changes.csv) · [Area index](Area-index.csv) | Choose one table, method and time. Add shares for matching slots. Rate controls encounter selection. Share is conditional on an encounter. The comparison counts individual slots, including repeated time periods. |
| [Pokédex areas](Habitats.csv) | 2,428 markers for 907 species. Choose **Show areas** in the Pokédex or search by number, such as **#744** for Rockruff. Check Wild encounters for exact floors, forms and methods. |
| [Static encounters](Static-encounters.csv) | 91 previously documented encounters with levels read from the corresponding v56 battle commands. Two Suicune rows refer to different event states. |
| [Pokédex](Pokedex.csv) · [Evolutions](Evolutions.csv) | 1,494 species and form records and 552 evolution rows. The guide uses the existing Pokédex extractor with the candidate data, including TM001–092 and HMs. |
| [Marts](Marts.csv) · [Pickups](Pickups.csv) | 1,066 shop rows including 467 price differences. The 427 mapped pickups include hidden items. |

### Reading the data

- Morning, day and night show the regular map markers. Radio and Headbutt use the special markers. Swarm replacements, contest-only slots and Safari pools do not have their own markers. An empty map does not rule out a gift or scripted battle. Route 16 has separate markers for the original area and the new grass.

- Rival locations, map header associations, script entries and battle IDs were checked against the v56 world. Regular trainer and rematch locations carry forward from the previous guide where names and IDs agree, with specific updates for the Dojo, Kimono Girls and Route 35. Rows marked **Placement unverified** include alternate or unused definitions. The source contains 75 previously populated records that are now empty. The party guide omits these, the internal dummy and five Frontier Egg placeholders. The comparison retains the empty records for review. It compares species, levels, held items and moves in party order. Nature, EV, IV, ability and trainer bag changes alone do not count toward the 533.
- The wild list omits empty slots and the Safari placeholder table. Separate Safari rows distinguish normal and bonus pools. Headbutt rows describe tree groups. Neither list gives unconditional spawn odds. A header or script association cannot establish that every tile, warp or trigger is accessible. Static approach names carry forward from the reviewed guide.
- Held slots A and B are possible items. For ordinary eligible wild encounters the engine chooses between two occupied slots before rolling for the chosen item. Berries use 50%. Other items use about 5%, or about 10% with Compound Eyes. Two identical entries do not double that chance. See [wild item logic](../../HG-Engine/preview-v1.1.0/src/field/enemy_party.c) and [slot weights](../../HG-Engine/preview-v1.1.0/src/field/encounter_check.c).
- Shop stock uses the unchanged mart source with prices from the new item table. Ground objects and hidden item coordinates were checked against events, shared or local scripts and the hidden item table. Actual purchases, special evolution conditions and individual pickup access still need gameplay checks.

### Maintaining the preview

[Candidate manifest](candidate.json) records the isolated build, local ROM hashes, source snapshots and table hashes. [Preview sources](../../HG-Engine/preview-v1.1.0/) contain selected changed files and supporting definitions. Unchanged source references stay at their release paths. This is a data reference, not a complete engine checkout.

Run `python Docs/Preview-v1.1.0/preview.py` from the repository root to verify source and table hashes, party links, round counts, slot totals, regenerated Pokédex markers and ZIP contents. The script normalizes line endings and uses the existing standalone guide’s embedded icons. After reviewing new exports and updating the manifest, add `--build` to regenerate the ZIP. The script packages the CSVs. Regenerating field data requires the matching private world and engine sources.

The preview lives outside the Pages deployment directory. Keep both camera patches, versioned checksums, guide manifest and public download links together when promoting the approved build.
