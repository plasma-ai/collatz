---
name: g2_divergence/realization/L113_level3_density_barrier/evidence
desc: |
  Machine evidence for L113: level-3 steering rigidity tables, the
  exhaustive 19683-schedule sweep both signs with exact Perron
  certificates (min 59113/68513, mirror optimum-to-optimum), the
  cap-constant ceilings (350478 exact; +1: emitted 10059 vs
  corrected 10748 -- the refutation record), size floors,
  deficit-doubling counterexamples, pure-odd termination, honest
  lower-bound censuses with Lemma P (E)-instances, and the exact
  decimals (7875 tight). Exact arithmetic; ~0.1 s quick, ~3 s
  full.
tags: []
sources: []
created: 2026-07-23T22:03:06Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/realization/L113_level3_density_barrier/evidence

[[g2_divergence/realization/L113_level3_density_barrier/_index|..]]

[[g2_divergence/realization/L113_level3_density_barrier/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no load-bearing floats, exit 0 = green,
~3 s full / ~0.1 s --quick): level-3 steering rigidity mod 27 both
signs, the exhaustive 19683-schedule sweep per sign with exact Perron
certificates (raw minimum exactly 59113/68513, 9-way ties
mirror-equivariant), the winner certificates T v <= (863/1000) v
entrywise, the eps = -1 cap ceiling 350478 exact and the +1
refutation record (emitted 10059 vs corrected 10748, deficit
doubling), pure-odd termination within 9 steps, the honest
lower-bound censuses with Lemma P (E)-instances, and the bracket
decimals pinned by integer powers (7875 tight).

[[g2_divergence/realization/L113_level3_density_barrier/evidence/verify/_index|verify/]]:
Second-route check for L113 from the fresh-context adversarial round: a full
independent 19683x2 sweep both signs (exact minimum 59113/68513 and pinned
winners confirmed) with a tie census — 9 minimizing schedules per sign, tie sets
exactly mirror-equivariant — plus independent cap/floor arithmetic, deficit
simulations both signs reproducing the +1 native-cap refutation, a Lemma-P
instance, and the odd-edge chain-length pin. Exit 0 = all attacks survived.

***

`main.py` re-derives everything from the congruences -- schedules,
certificates, cap constants, censuses -- with no pinned vectors: only
the two winner schedules and the two root sizes are constants, and
every certificate inequality is recomputed exactly on each run. Default
mode runs the exhaustive 19683-schedule sweep per sign (~3 s) and
confirms the pinned winners are the swept optima; --quick (~0.1 s)
sweeps a deterministic 200-schedule prefix per sign and re-verifies the
pinned winner certificates entrywise. Exit 0 = green.
