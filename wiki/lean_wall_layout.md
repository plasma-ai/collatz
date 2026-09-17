---
name: lean_wall_layout
desc: |
  Layout of the Wall area in the Lean corpus: which claim folders
  exist, what Wall/Common.lean holds, where staged shared vocabulary
  lives and when each staging promotes, and the build-cost drivers a
  corpus-gate runner should expect. For the windowed-format (L175)
  cluster specifics see lean_wall_windows.
created: 2026-07-24T07:57:12Z
updated: 2026-07-24T07:57:12Z
---

# lean_wall_layout

The Wall area (`lean/Collatz/Wall/`) carries eight claim folders and one
area-shared vocabulary module:

- Full rigid triples (pin `Collatz.L###.claim`): `L244_FirstLetterDichotomy`,
  `L260_ScheduleRigidity`, `L261_CfLadderFloors`,
  `L175_WindowedFormatInfeasibility`, `L176_TowerIdentity` (the
  Statement/Proof/Fidelity shape; consumes `Wall/Common.lean`'s `wE`/`rho` and
  proves the backward-word channel equal to `rho` of the reversed word),
  `L212_ChainStructureTheorem` (Statement/Proof/Fidelity beside the retained
  Theorem T engine `Tower.lean`, whose `realized_iff_tower`/`c2a` names stay
  load-bearing for the L213 and L224 landings), `L213_LastLetterShift`
  (Statement/Proof/Fidelity beside the retained shift engine `Shift.lean`, whose
  `towerOK_lastMod_iff`/`rhoSetE`/`muE`/ `blocked_floor_sharp` names stay
  load-bearing for the L224 landing; the census leaf `Census.lean` consumes the
  L224 reflection layer).
- Vocabulary landing without a claim surface (a proved card that discloses a
  kernel scope narrower than its statement; the disclosed fragments land as
  plain `namespace Collatz` decls, the card's `lean:` cell stays empty under the
  corpus law's own-namespace rule, and the card's standing prose names them):
  `L224_C2bTheoremR6` (`Collatz.veryHigh_bound` in `Frames.lean`). The module
  headers carry provenance plus an explicit NOT-covered disclosure. This shape
  is disclosed and reversible: a deliberate expansion to the full claim surface
  reworks this one folder only.
- `Wall/Common.lean`: the shared chain-word layer (wE / rho / Realized abbrevs,
  margin identities, completion-congruence bank). It qualifies as area-common
  because the three chains folders all consume it. Nothing else has been
  promoted into it.

## Staged shared vocabulary and promotion state

Per the third-claim rule in `lean/README.md`, non-claim-specific vocabulary
stays inside its first consumer's folder until a third committed consumer
exists, then promotes to `Wall/Common.lean`:

- WallSwapDomain fragment (`padicValInt_two_eq_one_iff`,
  `wallFirstLetter_dichotomy/owner`): in
  `L244_FirstLetterDichotomy/NeighborValuations.lean`, one consumer.
- Schedule-word vocabulary (`TInt`/`word*`/`Realizes*`/`xwQ`/ `oddCount`): in
  `L260_ScheduleRigidity/Words.lean`, two consumers (L260, L261) — promotes at
  the next consumer.
- L224 computable reflection layer (`walkV`/`comps`/`chkWit`/ `killB`): in
  `L224_C2bTheoremR6/Reflection.lean`, two consumers (L224, and the L213 census
  leaf `L213_LastLetterShift/Census.lean` through `walkV`/`comps`/`rhoL` with
  the class-membership bridges) — promotes at the next consumer (a future L245
  landing is the expected third).
- Windowed-format vocabulary: see lean_wall_windows.
- WallDatum content: consumed by nothing landed; not carried.

The two oddPart helpers live in `Collatz.Core` — import Core, never redeclare
them.

## Gate rule for module authors

`lake env lean <module>` is not equivalent to `lake build`: the lakefile sets
`autoImplicit = false` under `[leanOptions]` ("No silently-introduced implicit
binders anywhere in the corpus") and `lake env lean` does not apply it — a
module relying on an auto-bound implicit passes the bare invocation and fails
the build. Gate every module on `lake build`; bare `lake env lean` is a quick
elaboration probe only.

## Corpus-gate build costs

The Wall area dominates corpus build time through three kernel-decide leaves:
`L261_CfLadderFloors/Cells.lean` (~152 s wall: chunked rotation sweeps, segment
certificates, four kernel-certified Theorem-Z cells),
`L224_C2bTheoremR6/Tables.lean` (~32 s: the ~80 decide+kernel table layer), and
`L260_ScheduleRigidity/Census.lean` (~11 s: six censuses, the q=3 pair at
maxHeartbeats 4M). Everything else in the area builds in seconds. Slowness with
progressing output under concurrent build load is load, not a hang.
