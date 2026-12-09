---
name: theory/g2_divergence/L4399_binary_confinement_filters
title: Binary rational-power confinement and charged filter limitations
desc: "An exact fixed-source approximation reformulates binary integer survival; uniform integer filters, including the original conductor quotient, do not supply the narrower confinement."
tags: []
sources: []
id: L4399
statement: |
  For coprime P>Q>1, a nontrivial positive integer infinite orbit of
  F(Qa+s)=Pa+s, s in {0,1}, corresponds exactly to an alpha>0 with
  distance(alpha(P/Q)^n,Z)<=1/P for every n>=0. The nearest integers
  and the signs of their errors recover the same orbit and source.
  For any nonzero finite integer filter, the exact worst-case absolute
  filtered error over all formal binary tails is at least 1/P.
  For P=243,Q=128 and the original residue y=107 mod115, let
  v_n=(a_n-79+62s_n)/115 and beta=alpha/115. Then v_n is integral
  on an actual orbit. For every integer polynomial H with H(P/Q)!=0,
  its filtered errors v_n-beta(P/Q)^n, viewed as explicit functions of
  arbitrary formal binary tails, cannot all lie in any closed torus arc
  of length 1/243. A source-annihilating filter is excluded essentially.
  These uniform formal-tail limitations do not exclude a further
  arithmetic restriction on one actual orbit or prove binary exclusion.
status: proved
tier: 0
depends_on: ['L4396']
created: 2026-10-27T16:47:25Z
updated: 2026-12-09T08:08:24Z
---

# Binary rational-power confinement and charged filter limitations

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4399_binary_confinement_filters/_proof|_proof]]: Nearest-integer error signs give the exact binary map; digit coefficients and independent torus toggles prove the two uniform filter limitations.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
retains one source, the original conductor, and the exact domain of
each filter statement. The approximation reformulation does not prove
exclusion at its required width, and does not supply arbitrary-H2 alignment.

[[theory/g2_divergence/L4396_binary_center_source_identity/_index|L4396 identifies the original integer lattice for the binary macro]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_confinement|The confinement analysis records the tested repairs and the original-word repetition consumer]].

**How to verify.** Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
Exact finite bridge tests distinguish finite integer prefixes from one
infinite orbit. Filter tests include source-zero exceptions, conductor
reductions and the changed quinary multiplier. The infinite implications
are the written proof, not inferences from these finite domains.

## Roadmap

The stated fixed-source approximation reformulation and uniform-filter obstruction are closed at author standing (tier 0; no independent review or Lean formalization). Proving exclusion at the required narrower width and arbitrary-H2 alignment in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_confinement|the binary-confinement analysis]] remains open.
