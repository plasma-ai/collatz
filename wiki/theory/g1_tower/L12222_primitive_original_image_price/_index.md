---
name: theory/g1_tower/L12222_primitive_original_image_price
desc: "The optimal complete primitive price is an odd-saturated original-image minimum, in any image rank."
id: L12222
statement: |
  Let K be an integral coefficient lattice, J:K->Z[X]_(<=4) an integral
  linear map, C>=1 an integer, and N>=0 an integer. Suppose J(v)(C) is not
  identically zero. Put Lambda=J(K), Lambda^odd={P in Z[X]_(<=4):
  mP in Lambda for some positive odd m}, and mu_C=min{sum_j |P_j| C^j:
  P in Lambda^odd, P(C)!=0}. If g(v) is the gcd of all five coefficients
  of J(v), the supremum of N+log2(odd(g(v)))-log2(sum_j |J(v)_j|C^j)
  over J(v)(C)!=0 is attained and equals N-log2(mu_C).
  If Lambda has full rank and e=v2([Z^5:Lambda]), then
  Lambda^odd=Lambda+2^e Z^5. If every J(v)(C) is divisible by 2^N,
  a strictly positive margin is impossible.
status: proved
tier: 0
lean: Collatz.L12222.claim
depends_on: []
created: 2026-10-29T09:29:01Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L12222_primitive_original_image_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12222_primitive_original_image_price/_proof|_proof]]: Odd saturation removes precisely the odd content of the complete polynomial, while binary content remains charged.

***

The [proof](_proof.md) is an elementary lattice and integer argument.
The assertion uses the gcd of **all** original coefficients. A row gcd or
a gcd of values is a different object. No bound on the coefficient lift is
asserted.

**Standing.** Proved by the elementary argument in [_proof.md](_proof.md).
The declaration named in the `lean:` field, `Collatz.L12222.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded, tier 0.

**How to verify.** Read the proof. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence/_index|finite image checks]]
also reconstruct odd-denominator lifts and verify their complete original
polynomials; these checks are examples, not a substitute for the proof.

## Roadmap

The identity is proved at the stated standing. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/selection|cofinal actual-source bound on this minimum]]
remains open.
