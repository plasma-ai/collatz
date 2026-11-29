---
name: theory/g2_divergence/L8774_lossless_odd_spine_graph
title: "Lossless odd-spine quotient and finite inverse contours"
desc: "Keeping every inverse even port preserves the ordinary Collatz graph and derives a depth bound from a core bound."
tags: []
sources: []
id: L8774
statement: |
  For positive shortcut Collatz integers define Psi(x)=(U,D) by
  x+1=2^a 3^b U, gcd(U,6)=1 and D=a+b. A vertex (U,D), other than
  (1,0), consists of p_h=2^(D-h)3^h U-1, 0<=h<=D. Its inverse even
  ports are E_h=(R_h/3^b_h,b_h), where R_h=2*p_h+1 and b_h=v3(R_h).
  Its forward edge is P(U,D)=Psi((3^D U-1)/2). These edges represent
  every ordinary positive even edge; odd edges stay within a spine.
  For any inverse path from (U0,D0) with all cores <=K, every depth
  is <=H whenever H>=D0 and 3^(H+1)>=K*2^(H+1). Its reachable
  bounded-core set is therefore finite, with no word-length cutoff.
status: proved
tier: 0
lean: Collatz.L8774.claim
depends_on: []
created: 2026-10-28T01:20:09Z
updated: 2026-11-24T18:27:42Z
---

# Lossless odd-spine quotient and finite inverse contours

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8774_lossless_odd_spine_graph/_proof|_proof]]: Author-recorded argument, with exact hypotheses and controls.

***

**Standing.** Author-recorded by Plasma AI, tier 0. This is a complete
argument at its stated scope, with no independent review. The declaration
named in the `lean:` field, `Collatz.L8774.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as recorded.
It is not a proof of L528.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/evidence/_index|local exact evidence]]
replays the finite witnesses and controls; it does not replace the quantified
argument or supply the missing original-source selector.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/_index|original-source contour sketch]] explains this result's role
and its limits in the proposed descent. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/limits|failure and scope
analysis]] records the still-open forcing implication.
