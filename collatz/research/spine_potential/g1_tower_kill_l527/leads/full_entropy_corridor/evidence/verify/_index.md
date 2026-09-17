---
name: research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/evidence/verify
desc: |
  Independent verification legs adopted from the corridor-packages
  verifier (its first two subjects, pin 009a3af4): disjoint exact rebuilds
  of w_FE and w_FS (binary-search greedy counts, forward-future pd scans, the
  tail inequality in integer-power form) and the exact counterexample
  probe against the pinned float density gate. Named red inputs
  --m-shift=1, --shallow, --candidate-count=630930.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/evidence/verify

[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/evidence/verify/density_gate_probe.py|density_gate_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/evidence/verify/verify_wfe_package.py|verify_wfe_package.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/evidence/verify/verify_wfs_package.py|verify_wfs_package.py]]: ...

***

## The adopted keeper legs

Three legs from the corridor-packages verifier (the independent
fresh-context verifier, judged at pin
`009a3af42b189bd38eb6cf0a99a102c5c69b9313`), adopted whole and preserved
runnable; the checks are never edited (a check that needs changing gets
a new leg). Each is stdlib-only, imports no author evidence module, and
decides every verdict in exact integers or `fractions.Fraction`. Run
each directly; exit 0 = green.

- `verify_wfe_package.py` — independent `w_FE` rebuild: greedy cell counts by
  monotone binary search (not increment-until-failure), every pd
  verdict by a fresh forward scan over the whole remaining score array.
  Deterministic hostile-interface choices use seed `5271061`. Named red
  input `--m-shift=1` (one cell beyond the greedy maximum) must exit
  nonzero at `boundary-band`.
- `verify_wfs_package.py` — independent `w_FS` reconstruction directly from
  the prose rule: tails by monotone binary search on the defining
  inequality, pd decisions by fresh forward future scans, the strict
  tail inequality in its equivalent integer-power form, the
  coefficient-23 appearance ceiling summed directly. Named red input
  `--shallow` (it exits 1 at a found gap-domination violation).
- `density_gate_probe.py` — the exact counterexample to the pinned
  density gate's claimed six-place tooth: the candidate count
  `631930/1000000` was accepted by the pinned float-tolerance decision
  while displaying `0.631930`, not the claimed `0.630930`. The live
  repaired gate in `../full_shift_check.py` rejects it. Named red input
  `--candidate-count=630930` (a compliant count is not a
  counterexample; the probe exits 1).

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`verify_lot1.py` as `verify_wfe_package.py`, `verify_lot2.py` as
`verify_wfs_package.py`; the usage lines in their module docstrings name the new
files. This is path maintenance only, recorded in Git; no check, datum or
verdict was edited.
