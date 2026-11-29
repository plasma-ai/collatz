---
name: theory/g1_tower/L3498_graded_source_ceiling
title: Graded full-source norms and bank exclusions
desc: |
  The actual numerator gives a graded, submultiplicative norm and exact exclusions for one positive integer bank.
tags: []
sources: []
id: L3498
statement: |
  For odd p>=3 and b>=0 define W_(L,b)(C)=sum_(i,k)|c_(i,k)|2^i p^(L-i)b^k
  on integer polynomials C(q,Z) of q-degree at most L. This weighted
  coefficient norm (a seminorm when b=0) is submultiplicative with
  additive q-degrees, and |p^L C(2/p,b)|<=W_(L,b)(C).
  If f has nonnegative integer coefficients, e is 1 or -1,
  C=sum_(k=1)^D (-e)^k A_k(q)Z^k-B(q), deg A_k<=L,
  and B=[sum A_k f^k]_(0..L), put a_k=sum_i |A_(k,i)|2^i p^(L-i)
  and F_L=sum_(i<=L)f_i(2/p)^i. Then U_b=W_(L,b)(C) satisfies
  U_b<=sum_k a_k(b^k+F_L^k)<=V_b=sum_k a_k(b+F_L)^k.
  For a nonzero R=p^L C(2/p,Z), g=content(R)>0, z=R/g and a certified
  order kappa at alpha=-e f(2/p), if alpha=N is one positive integer and
  z(N) is nonzero, then 2^kappa g<=U_N. Thus U_b<2^kappa g excludes
  all such banks N<=b. For N>=1, U_N<=N^D U_1 and
  (2^kappa g/V_1)^(1/D)<=(N+F_L)/(1+F_L).
status: proved
tier: 0
lean: Collatz.L3498.claim
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# Graded full-source norms and bank exclusions

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3498_graded_source_ceiling/_proof|_proof]]: The actual numerator gives a graded, submultiplicative norm and exact exclusions for one positive integer bank.

***

The [proof](_proof.md) is author-recorded at tier 0. The declaration
named in the `lean:` field, `Collatz.L3498.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded. The Lean statement reads a certified order at the 2-adic
value of `-e f(2/p)` as a 2-adic norm bound on `z` there, as the proof's
divisibility by `2^kappa` requires.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|paid prefix construction]] states the
role and limits of this result in the L527 argument. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/_index|portable evidence]] checks finite
instances and original-bank controls; the infinite statement rests on the proof.

## Roadmap

The stated proposition has no remaining proof gap at its recorded standing.
The separate supplier of inexpensive certificates on arbitrary H1 words remains open.
