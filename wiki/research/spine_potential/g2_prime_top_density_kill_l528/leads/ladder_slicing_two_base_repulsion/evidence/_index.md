---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/evidence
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
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/evidence/probe.py|probe.py]]: ...

***

The link-4 opening instantiation, refuted as a three-rung pump with a
located rung-8/9 positive residue. `probe.py` computes, for every
nontrivial signed rung of the certified ladder, the chain-head digit sets
(values among the first 2·10^5 powers of 2, respectively 3-coprime
multiples among powers of 3, of the b = 0 anchor), their exact
cardinalities at conductor resolution, dyadic and triadic 12-level
covering profiles, the Yu-band test (n₂n₃)² < D ≤ (n₂n₃)^27, the
aligned-intersection nondegeneracy test I^27 ≥ D, and the
affine-exponent scramble control; the per-row data goes to the `--output`
path.
Re-run the program to check its conclusions. The refuted
statement and the surviving residue are stated on the parent entry's
link 4.

`probe.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
