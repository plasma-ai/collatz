---
name: theory/g0_cycles/L2346_outgoing_sum_repetition_bound
desc: "Outgoing odd residues bound repetition by high-letter tags and by the actual prefix radius."
tags: []
sources: []
id: L2346
statement: |
  Let a primitive positive odd integer forcing-one 3x+1 cycle have
  constant integer absolute half-height H>=1, original period 2t,
  and even exponent total 2a. Write its
  normalized sum word beta=gamma^k, with gamma primitive, length n,
  total b and h>=1 exponents greater than H. Put X=2^b, Y=3^n,
  B=2^H and z=S/(B+1). At every cut immediately after a high letter,
  the radius R=(B-1)z satisfies R<Y<X. At such a cut the first h-1
  high-letter reversal flags distinguish all k copies, so k<=2^(h-1).
  More generally, if a prefix ending at the m-th high letter has total P
  and R<2^P, then k<=2^(m-1). Put
  lambda=log2((3/2)^n*X/(X-Y))/b. Then
   k<=2^(min(h,ceil(h*lambda))-1).
  The all-period size estimate consumes L328 with its published-source
  qualification. Full ordinary W phases and original primitivity are
  required for the distinct-copy and residue argument.
status: proved
tier: 0
depends_on: ["L2339", "L328"]
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T11:57:28Z
---

# theory/g0_cycles/L2346_outgoing_sum_repetition_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2346_outgoing_sum_repetition_bound/_proof|_proof]]: Closed-sum radius bound, outgoing tag injectivity, averaged windows and exact flag valuations.

***

**Significance.** The residue modulus is twice the full outgoing power of two. A radius bound for the actual closed sum turns this into injectivity of the truncated flag tags.

**Dependency roles.** [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|L2339 supplies the same sum, difference, cone and original inverse phases]]; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the all-period power separation with its published Rhin qualification]].

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) states the source domain and the limits of the conclusion. No independent verification or solution of the constant-height residual is asserted.

**How to verify.** Run from the repository root:
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/_index|The evidence contract]] distinguishes exact certificates from finite source diagnostics and identifies every held premise.

## Roadmap

The stated result is established at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|The remaining full-source sketch]] retains actual difference-conditioned sum cancellation and the unbounded repeated-sum branch as open links. [[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_index|Complete signed closure and lattice packing]] supplies a stronger uniform necessary count, while its two-copy exchange leaves a mixed-core arithmetic gap.
