# v1.1.0 · Release checks

**Status: private test candidate.** The public release remains v1.0.15. [Build and source hashes](candidate.json) · [Release process](../../RELEASING.md)

### Checked on this candidate

- The pre-release world matched 1,158 script banks, 951 text banks, 586 events, 1,003 cached maps and 133 texture packs before removing test access. The build includes the updated bonus menus and compacted Seafoam model. It excludes the recording build.
- The outdoor tester was already absent. Removing only the lab tester still let a copied in-room save call the playtest menu. The second build also ends both tester entry points immediately. Both decoded camera variants loaded the copied save in DeSmuME and stayed in the field after interacting at the old lab position. Old in-room saves can retain a visible actor.
- In a DeSmuME test copy with a controlled save, the Cherrygrove helper refilled 37 Rare Candies to 999 and recognized the full stack on the next visit. All 25 menus compiled in DSPRE and passed 550 simulated cases. With the rival conditions set, Steven’s mural scene played through the Hoenn starter prompt. These checks preceded the final rebuild, which changed only the habitat archive among the ROM files.
- Checked all 60 active Headbutt maps against the world headers. Corrected 12 special markers between Route 16 headers 24 and 422 and verified all 8,608 habitat lookups. Both decoded versions match the compiled Pokédex, regular encounter, Headbutt, Safari and trainer archives. All 4,470 party species and levels match the guide.
- The paired build passed the engine audit and camera comparison. Only the 36-byte Camera 0 region in ARM9 overlay 1 may differ. Both private xDelta patches decoded against the same clean US base and matched their respective builds byte for byte.
- The guide checks link the 100 rival encounters and 26 bonus battles to the listed teams. The mobile and desktop browser checks exercised navigation, round filtering, habitat links, team links, search, pagination and Pokédex details offline.

### Before publishing

| Check | Acceptance criteria |
| --- | --- |
| Fresh game and saves | Verify both player characters and all three starters. Check lab and town tester positions on fresh visits. Compare copies of earlier battery saves at early, midgame and postgame checkpoints. Record compatibility guidance. |
| Story route | Complete one continuous journey through Steven, Day Care, Goldenrod Tunnel, the Kimono Girls, all 11 paired battles, both League rounds, Red and Oak. Retest refusal, loss, full party, return visits and cold reload. |
| Hardware | Verify Hall of Fame save, credits and cold Continue on hardware as well as emulation. See [#122](https://github.com/Trinsic64/Heartfelt-Gold/issues/122). |
| Encounters and rewards | Check wild held-item policy before sign-off. 184 species or form definitions list Mega Stones, including 170 represented in encounter data. Check actual catches, duplicate stone handling, full Bag, bonus losses, alternate Gym order and the cap after each win. |
| Field reports | Retest Route 32 dialogue after Poipole [#135](https://github.com/Trinsic64/Heartfelt-Gold/issues/135), fishing [#127](https://github.com/Trinsic64/Heartfelt-Gold/issues/127), Ultra Space entry and reload, Seafoam ladders [#90](https://github.com/Trinsic64/Heartfelt-Gold/issues/90), and late cave access [#129](https://github.com/Trinsic64/Heartfelt-Gold/issues/129). |
| Battle and PC | Test Egg summaries and deposits, physical controls, Mega form changes, move effects including Salt Cure [#124](https://github.com/Trinsic64/Heartfelt-Gold/issues/124), and repeated PC access on hardware. |
| Community fixes | Compare the candidate with [cave heights](https://github.com/Trinsic64/Heartfelt-Gold/pull/132), [engine changes](https://github.com/Trinsic64/Heartfelt-Gold/pull/133) and [Embedded Tower](https://github.com/Trinsic64/Heartfelt-Gold/pull/134). These PRs are separate from this build. |
| Distribution | Recheck final patch hashes and decoded outputs, refresh the public site and offline ZIP together, and run the release verifier and content safety checks. Revalidate after any new source or world edits. |

Earlier v56 tests covered the four Seafoam B2F approaches on both cameras, 608 simulated bonus branches, and selected reward, Egg and controller cases. Those results came from earlier builds or controlled fixtures. They do not establish end-to-end completion or hardware compatibility.
