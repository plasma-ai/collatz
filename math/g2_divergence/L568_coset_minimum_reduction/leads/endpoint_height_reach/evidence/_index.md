---
name: g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence
desc: |
  Three exact stdlib batteries: the rung battery (endpoint forcing, the
  height collar, reach, incomparability, the forced/free dichotomy, the
  zone census, and the read-set/windowed-minimum identity in its correct
  boundary form with both counterexample cells and a tight-threshold
  cell pinned); the rung-scale census (window continuity of the T-map,
  mandatory dyadic visits on whole trajectories, and the residue read
  law -- exhaustive over all 2^19 residues at (19,12), documented
  stride at (27,17), witness end-to-end); the clause-12 coordinate
  drivers (the one-division carry orbit, the general-endpoint head
  formula with its eps bound, the endpoint-uniform parity law, the
  interval decomposition and gap table; the eps=0 threshold extension
  with the eps>=1 escape; the strip form's measured vacuity on the
  audit family); and five named mutation controls, each of which must
  die.  main.py dispatches all six.
tags: []
sources: []
created: 2026-07-31T15:48:33Z
updated: 2026-08-01T02:07:15Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence/battery.py|battery.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence/cv_family2.py|cv_family2.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence/cv_gap_converse.py|cv_gap_converse.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence/cv_new.py|cv_new.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence/main.py|main.py]]: Entry point: runs the three batteries below and exits 0 only
if every pinned verdict reproduces.

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence/mutation_controls.py|mutation_controls.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/evidence/rung_scale_census.py|rung_scale_census.py]]: ...

***

Exact standard-library integer arithmetic throughout; no floating-point
value and no logarithm call decides any verdict; every dyadic-scale
decision is an integer power comparison; every printed claim is
exit-determining.

- `battery.py` -- the exact rung battery at (19,12) and (27,17): endpoint
  forcing (clearing the forced tape bit destroys every read); the height
  collar as one interval per height; the reach tables at both rungs; the
  lift/height incomparability witnesses; the forced/free dichotomy across
  all 73 carry classes with the full Boolean lattice on the 13 free
  closers realised; the phase-by-phase zone census (356 of 1705 phases
  wholly Zone II at the rung's own scale); and the
  read-set/windowed-minimum identity in the correct boundary form --
  readable closers are the v-bad states among `B_v..B_l`, nonemptiness is
  decided by the ODD-restricted window minimum -- with the two boundary
  counterexamples pinned exactly (hover base at l = 14: unrestricted
  minimum 94 below the threshold 111 with nothing readable; base 105:
  v-bad at h = 0 unreadable) and a tight-threshold cell (base
  4672 = 73*2^6, odd-minimum 73 strictly between thr/2 and thr).  One
  truncated-constant control probe (79/50 for log2(3)) is a pinned check.
- `rung_scale_census.py` -- window continuity of the T-map (up-steps
  cannot pass over a dyadic window, exhaustive to 2*10^6; down-steps drop
  exactly one window), mandatory dyadic visits verified on whole
  trajectories including the 1445-bit witness (all 1444 windows visited),
  and the rung-scale read law: exhaustive over all 524288 residues at
  (19,12) -- coset split 124962/124982/249936/24408 with the plus and
  twin counts equal to the independent carry-class sums, 14591 reading
  points, multiplicity histogram {1: 14588, 2: 3}, band split
  (12627, 1962, 2), zero clean-window read/dip mismatches -- and on the
  documented stride R = 1023 s + 7 at (27,17), plus the witness
  end-to-end rows (raw tape reader equals the residue formula on every
  scale visit at both rungs).
- `mutation_controls.py` -- five named mutations, each killed: the
  threshold halved (caught by the tight cell), the readability clip
  removed (caught by the base-105 cells), the truncated F7 constant
  79 -> 80 (the designated flip destroyed), the endpoint sign
  tau - h -> tau + h (caught by the census pins), the strict up-step
  bound made non-strict (caught by window continuity).

Re-run: `python3 main.py` (optionally `--output-dir OUT` for the
certificates); each battery can also be run alone.
