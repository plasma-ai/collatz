---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e3_band_ceiling
desc: |
  The closed owed leg: the cubic factor-complexity ceiling for the
  logarithmic greedy band (candidate proof, all real c > 0 -- depth
  and parity words O_c(N^3) via the exact ceiling normal form
  s_{j+1} = ceil f(j)), with the exact driver verifying the normal
  form on 23,926 brackets at c = 2, reproducing the pinned complexity
  values, and firing a reverse-greedy mutation control.
tags: []
sources: []
created: 2026-07-31T03:35:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e3_band_ceiling

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e3_band_ceiling/FORMULATION|FORMULATION]]: Formulation of the owed lane A lemma — for every fixed c > 0 the
gap-one greedy word has parity-factor complexity O_c(N^3) — with
the proof outline (ceiling normal form, circular-order cell count,
phase words) and the exact driver's calibration scope: the c = 2
member through 24,000 blocks, pinned factor counts, six rational
targets, and a firing reverse-greedy mutation.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e3_band_ceiling/band_complexity_probe.py|band_complexity_probe.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e3_band_ceiling/band_complexity_proof|band_complexity_proof]]: Candidate proof, awaiting adversarial audit: for every fixed c > 0
the gap-one greedy band's depth and parity words have factor
complexity O_c(n^3), via the exact ceiling normal form for the
greedy counter, an O_c(n^2) bound on circular-order changes of the
thresholds, and at most n+1 phase words per order cell.

***

Contents: `band_complexity_proof.md` (the candidate proof — elementary,
imports no theorem: greedy rule to ceiling normal form, `O_c(n^2)`
circular-order cells, at most `n+1` phase words per cell, parity
transfer through `d -> 1^d 0`), `FORMULATION.md` (target and
falsification conditions), `band_complexity_probe.py` (exact
integer-arithmetic driver: `c = 2` normal form on 23,926 brackets
through 24,000 blocks, pinned `p(8..32) = 9/26/56/91` reproduced,
reverse-greedy mutation rejected at its first post-prefix decision,
six rational targets `c = 1/2 .. 2` at 3,000 blocks each; exit 0 =
green), `output/results.json`. The proof is the route's owed
subexponential ceiling; the computations are finite audits only, never
the proof.

`band_complexity_probe.py` is an archived research probe with no standalone `main.py` or
`# evidence: entry` declaration and is not invoked by the parent
`evidence/main.py` or `collatz evidence`.
