---
name: spine_potential/L528_g2_prime_top_density_kill/leads/ladder_slicing_two_base_repulsion/evidence
desc: |
  Machine evidence for the link-4 opening instantiation: exact
  cardinalities and 12-level two-prime covering profiles for all
  sixteen nontrivial signed rows at window width 2*10^5, with the
  Yu-band and aligned-intersection tests and the affine-exponent
  scramble control. Outcome: no three consecutive rungs in the
  Yu-compatible band; rungs 8-9 pass both tests both signs; the
  scramble degenerates every aligned intersection. Exact integer
  arithmetic, stdlib only.
tags: []
sources: []
created: 2026-07-30T05:59:00Z
updated: 2026-07-30T06:03:55Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/ladder_slicing_two_base_repulsion/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/ladder_slicing_two_base_repulsion/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/ladder_slicing_two_base_repulsion/evidence/probe.py|probe.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/ladder_slicing_two_base_repulsion/evidence/result.json|result.json]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/ladder_slicing_two_base_repulsion/evidence/run.log|run.log]]: ...

***

The link-4 opening instantiation, refuted as a three-rung pump with a
located rung-8/9 positive residue. `probe.py` computes, for every
nontrivial signed rung of the certified ladder, the chain-head digit sets
(values among the first 2·10^5 powers of 2, respectively 3-coprime
multiples among powers of 3, of the b = 0 anchor), their exact
cardinalities at conductor resolution, dyadic and triadic 12-level
covering profiles, the Yu-band test (n₂n₃)² < D ≤ (n₂n₃)^27, the
aligned-intersection nondegeneracy test I^27 ≥ D, and the
affine-exponent scramble control. `result.json` is the machine-readable
outcome; `run.log` the executed command and per-row table. The refuted
statement and the surviving residue are stated on the parent entry's
link 4.
