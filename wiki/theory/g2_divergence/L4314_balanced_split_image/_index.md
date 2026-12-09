---
name: theory/g2_divergence/L4314_balanced_split_image
title: Exact evaluation ideal and content of a balanced branch split
desc: |
  Mixed-parity balanced relations have an exact image ideal; zero branch mass yields a four-value form with a full numerical content formula.
tags: []
sources: []
id: L4314
statement: |
  Let distinct integers w_i include at least two even and two odd
  values, T(w)=3w/2 for even w and (w+1)/2 for odd w, and
  K={c in Z^n: sum c_i=sum c_i w_i=0}. Set S(c)=sum c_i T(w_i),
  g=gcd_i(w_i-w_0), and let Delta be the gcd of the three-row minors
  of columns (1,w_i,T(w_i)). If h is the minimum within-parity
  contact valuation, then S(K)=(Delta/g)Z and v2(Delta/g)=h-1.
  Moreover 2^h divides Y_E=sum_(w_i even)c_i; if Y_E!=0 then
  ||c||_1>=2^(h+1). For four values e_1,e_2,o_1,o_2, put
  delta_E=e_1-e_2, delta_O=o_1-o_2, g_*=gcd(delta_E,delta_O).
  The primitive vector (delta_O,-delta_O,-delta_E,delta_E)/g_*
  has zero mass on each branch, S=delta_E delta_O/g_*!=0 and
  v2(S)=max(v2(delta_E),v2(delta_O)). For actual same-source
  prefixes aligned at scale 2^M, let U,V be the two original
  difference pairs. The complete first-failure pair is
  F=3(delta_O/g_*)U-(delta_E/g_*)V. Write U=g_U u,V=g_V v
  with u,v primitive, alpha=3(delta_O/g_*)g_U,
  beta=-(delta_E/g_*)g_V, D=det(u,v), and choose l,m with
  l*u_A+m*u_B=1. Its full coefficient content is
  gcd(alpha+beta*(l*v_A+m*v_B), beta*D).
status: proved
tier: 0
lean: Collatz.L4314.claim
depends_on: []
created: 2026-10-26T22:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Exact evaluation ideal and content of a balanced branch split

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4314_balanced_split_image/_proof|_proof]]: Three-column minors give the evaluation ideal, while a Bezout coordinate gives the complete coefficient gcd of a four-value failure.

***

**Standing.** Author-recorded proof, tier 0; see [the proof](_proof.md).
The declaration named in the `lean:` field, `Collatz.L4314.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded.
The arithmetic image and the full coefficient gcd are separate quantities.
The relation need not be genuine as a polynomial in its source.

The [balanced-fork analysis](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/_index.md)
retains both a formal-initial counterexample and genuine examples that
beat their two constituent pair forms after complete normalization.
Its evidence reconstructs every prefix from the stated source.

## Roadmap

The stated mixed-parity balanced-relation image ideal and content formula are closed at author standing (tier 0), with `Collatz.L4314.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Establish cofinal useful normalized ratios on actual divergent H2 orbits in the linked balanced-forks analysis.
