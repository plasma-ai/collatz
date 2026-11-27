---
name: theory/models_computation/annular_gluing/L5724_critical_support_bounds
title: "Original-source and depth bounds at a critical support"
desc: "Every literal P16 failure with first shifted-window support z has explicit finite source, depth and valuation bounds determined by the actual finite profile of z."
tags: []
sources: []
id: L5724
statement: "Use the c=16 rank R, H(n)=floor(log2(n^16)), cumulative valuation A, weight w_t=19t-10A_t, windows j_t, maxima mu_t and T=j_1 as defined in the proof. If a positive odd integer m>1 fails P16, let s be the first maximizer on [1,T], z=S^s(m), g=w_s-mu_0 and lambda_z=log2(R(z)/z^10). Then 4<=g<=99, H(m)<A_s<=H(m)+11, every reverse suffix satisfies 10(A_s-A_(s-j))<19j, m^225 z^15<2^(8(lambda_z+g)), and 3s<lambda_z+g. Hence m<=M(z), s<=D(z), and A_s<=H(M(z))+11 for the exact M,D defined in the proof. These are finite bounds for each fixed integer z, not a uniform cover of all z."
status: proved
tier: 0
depends_on: [L5007, L5014]
created: 2026-10-27T13:00:34Z
updated: 2026-10-27T16:03:29Z
---

# Original-source and depth bounds at a critical support

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_proof|_proof]]: Every literal P16 failure with first shifted-window support z has explicit finite source, depth and valuation bounds determined by the actual finite profile of z.

[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/evidence/_index|evidence/]]: Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim.

***

The [proof](_proof.md) turns the finite profile of one actual supporting
integer into bounds on the original source and the incoming word. Either
reversed necessary inequality certifies strict descent at that support
when the stated premises hold.

**Dependency roles.**
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007 supplies the finite integer rank]];
[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|L5014 supplies the literal finite core and avoidance of states below 33]].
The finite-core premise is used at its author standing.

**Standing.** Author-recorded proof, tier 0. Neither independent review nor
a proof of P16 is claimed. The open task is a uniform cover of the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|critical inverse source cells]].
The two displayed large fixed-anchor problems are closed by
[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/_index|complete signed-shell source partitions]].
This does not close the uniform family.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5724_critical_support_bounds/evidence/main.py
```

The [evidence specification](evidence/_index.md) distinguishes finite checks from the general argument.

## Roadmap

The stated bounds are proved at author standing. Uniform exclusion over all critical anchors remains open; the two complete fixed-anchor certificates are scoped applications.
