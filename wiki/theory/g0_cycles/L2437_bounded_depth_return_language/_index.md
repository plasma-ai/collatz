---
name: theory/g0_cycles/L2437_bounded_depth_return_language
desc: "A complete physical-context count for descent peaks within one dyadic band, retaining the perturbation, both boundary runs and the last exit label."
tags: []
sources: []
id: L2437
statement: |
  Let a primitive positive ordinary odd Collatz cycle have K steps,
  defect Lambda=A log2-K log3, and descent coordinates v_i=3(x_i+1)/2
  with max v_i/min v_i<=2^D, 0<=D<1. Put alpha=log_2(3/2),
  epsilon=Lambda/log2, Q=max v2(v_i-1), N=l+1<=K.
  Assume D+4epsilon<1 and epsilon<min_(1<=j<=N)||j alpha||.
  Let E_N=min(N,inf_q(3floor(N/q)+q)), where the infimum is over
  positive q admitting coprime a,q with |alpha-a/q|<1/q^2.
  Then the number p_src(l) of distinct cyclic physical exponent
  contexts of length l satisfies
  p_src(l)<12Q(l+2)exp((l+1)(h(D)+4epsilon log2)+E_N log(8/3)),
  where h(D)=D log2+max(D-alpha,0)log(3/4).
status: proved
tier: 0
depends_on: [L2917]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2437_bounded_depth_return_language

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2437_bounded_depth_return_language/_proof|_proof]]: A shifted pure rotation realizes the perturbed floor word; disjoint forbidden pairs count all eligible reset masks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a
complete upper count under its explicit phase-separation and depth
hypotheses. It does not give a lower bound on ordinary-source entropy.
Exit depths and completed run lengths are not artificially bounded.

**Dependency roles.**
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|L2917 supplies
the full descent blocks and their normalized homogeneous rows]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/g0_cycles/integer_return_cells/evidence/main.py`.
The exact checks enumerate the joint eligibility factors at four
depths through length 24, compare short masks with brute force,
and reconstruct complete contexts on rational closed words.
They do not supply the ordinary packing premise.

## Roadmap

The qualified count is proved. Its phase separation and a sufficiently
small source depth still need suppliers in the
[[research/g0_cycles/integer_return_cells/_index|whole-source argument]].
