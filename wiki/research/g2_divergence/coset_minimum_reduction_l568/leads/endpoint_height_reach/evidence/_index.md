---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence
desc: |
  Three exact stdlib batteries, dispatched by main.py: the rung
  battery (endpoint forcing, height collar, reach, incomparability,
  forced/free dichotomy, zone census, and the
  read-set/windowed-minimum identity in its correct boundary form);
  the rung-scale census (window continuity, mandatory dyadic
  visits, the residue read law -- exhaustive at (19,12)); and the
  clause-12 coordinate drivers (carry orbit, head formula, parity
  law, interval decomposition).  Five named mutation controls must
  die.
tags: []
sources: []
created: 2026-07-31T15:48:33Z
updated: 2026-12-09T06:13:26Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence/battery.py|battery.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence/cv_family2.py|cv_family2.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence/cv_gap_converse.py|cv_gap_converse.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence/cv_new.py|cv_new.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence/main.py|main.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence/mutation_controls.py|mutation_controls.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence/rung_scale_census.py|rung_scale_census.py]]: ...

***

Exact standard library integer arithmetic throughout; no floating-point
value and no logarithm call decides any verdict; every dyadic-scale
decision is an integer power comparison; every printed claim is
exit-determining.

- `battery.py` -- the exact rung battery at (19,12) and (27,17): endpoint
  forcing (clearing the forced tape bit destroys every read); the height
  collar as one interval per height; the reach tables at both rungs; the
  lift/height incomparability witnesses; the forced/free dichotomy across
  all 73 carry classes with the full Boolean lattice on the 13 free
  closers realized; the phase-by-phase zone census (356 of 1705 phases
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

Re-run: `uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach/evidence/main.py` (optionally `--output-dir OUT` for the
certificates); each battery can also be run alone.
