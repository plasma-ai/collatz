---
name: theory/g1_tower/L10774_fixed_prime_run_cofactors
desc: |
  A fixed finite set of primes supporting every odd run cofactor bounds
  depth, even with unbounded period, floor and drop count.
tags: []
sources: []
id: L10774
statement: |
  Fix (q,s) in {(3,1),(3,-1),(5,1)} and a finite set P of odd primes. Consider positive odd integer cycles 2^K_i m_(i+1)=q^d m_i+s with d,h>=1, K_i>=h, Q=q^d>A=2^h, and Q-A>=2 when s=-1. Partition a word into runs of r_j-1 floor letters followed by one letter h+e_j with e_j>=1, and put z_j=((Q-A)m_(b_j)+s)/A^r_j at each run start b_j. If every z_j has all prime factors in P, then only finitely many depths d can occur. The period, floor, run lengths, excesses and number of runs may vary. No bound uniform over changing P or on solution heights is asserted.
status: proved
tier: 0
depends_on: [L10772]
created: 2026-10-28T23:23:54Z
updated: 2026-10-28T23:23:54Z
---

# theory/g1_tower/L10774_fixed_prime_run_cofactors

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10774_fixed_prime_run_cofactors/_proof|_proof]]: Fixed-group rank and complete subsum nondegeneracy for the three-term
normalization of an integer run transition.

***

## Statement and scope

Fix $(q,s)\in\{(3,1),(3,-1),(5,1)\}$ and a finite set $P$ of odd primes.
Consider positive odd integer cycles

$$2^{K_i}m_{i+1}=q^d m_i+s,\qquad K_i\ge h,$$

with $Q=q^d>A=2^h$, and also $Q-A\ge2$ when $s=-1$.
For each run of $r_j-1$ floor letters followed by one drop, set

$$z_j=\frac{(Q-A)m_{b_j}+s}{A^{r_j}}.$$

If every $z_j$ is supported on $P$, the possible depths $d$ form a finite
set. Period, floor, run lengths, excesses and drop count may all vary.

This excludes a fixed prime alphabet as a repair of the pure-power
construction. It does not exclude changing prime sets, even when their
cardinalities stay bounded. No uniform height or last-depth bound is supplied.

**Dependency roles.**
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772's run
identities]] give positive integer cofactors and the transition equation.
The external input is the published
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|Evertse--Schlickewei--Schmidt
finiteness theorem]] for a fixed finite-rank multiplicative group; its
precise use and source-version limits are in the proof.

**Standing.** Proved, tier 0, by the author specialization in
[_proof.md](_proof.md), importing the published finiteness theorem.
The external theorem's proof has not been rederived here. There is no
independent review or Lean verification of this specialization.

**How to verify.** Read the rank and nondegeneracy arguments, then run from
the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

Its control transitions check the algebra and every subsum, not the
published theorem or an infinite height bound.

## Roadmap

The stated fixed-set result has no remaining mathematical gap. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|inverse
construction]] allows new prime factors and therefore lies outside this
obstruction.
