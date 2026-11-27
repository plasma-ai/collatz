---
name: theory/g2_divergence/L784_cyclic_congruence_kernel_span
desc: |
  L784: a cyclic quotient of a pivot cokernel reduces integral kernel
  lifting to two-variable congruences. Its finite kernel is cleared
  explicitly. Short independent pairs give a full rational kernel
  span with a Cramer height bound. Author-recorded, tier 0.
tags: []
sources: []
id: L784
statement: |
  Let A be an integer r by n matrix, n>=r+2, and let B=A_I be
  a nonsingular r-column minor with Delta=det B. Let h be a positive
  divisor of |Delta| and put delta=Delta/h. Suppose an integer row v
  and a free column b_0=A_{j_0}, j_0 not in I, satisfy
  vB=delta e_l^t for some pivot coordinate l and gcd(delta,vb_0)=1.
  Put d=|delta| and t_j=(vA_j)(vb_0)^(-1) modulo d for every other
  free column j; when d=1 the only residue is zero. For each j
  choose two independent integer pairs (x,y) satisfying
  x+t_j y=0 modulo d. Place hx and hy in free coordinates j_0 and j,
  put the other free coordinates zero, and put
  -h B^(-1)(x b_0+y A_j) in the pivot coordinates. All these vectors
  are integral and belong to ker A, and together they span
  ker_Q A. If T is the maximum absolute pair coordinate, S the
  maximum pair 1-norm, and D the largest absolute r-column minor
  of A, their heights are at most max(hT,S D/d). Moreover the gcd
  of all maximal minors of A divides h, and D divided by this gcd
  is at least d. For a sign matrix M, apply this to the integer matrix
  A with row 0 equal to row 0 of M and row i equal to
  (row i of M-row 0 of M)/2 for i>=1. Then ker A=ker M,
  d=|det M_I|/(2^(r-1)h), and the height bound is at most
  max(hT,S r^(r/2)/(2^(r-1)d)).
  More generally, any integer family spanning Q^(n-r) in the
  congruence sum_(j not in I)(vA_j)x_j=0 modulo d lifts by the
  same formula, with free part hx and pivot part
  -h B^(-1) sum_j x_j A_j. The bound remains max(hT,S D/d),
  with T and S the maximum infinity norm and 1-norm of that family.
status: proved
tier: 0
lean: Collatz.L784.claim
depends_on: []
created: 2026-10-20T20:15:55Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L784_cyclic_congruence_kernel_span

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L784_cyclic_congruence_kernel_span/_proof|_proof]]: Proof of L784 by the index of the pivot image, a cyclic quotient
character, integral lifting of two-variable congruences, and Cramer's
rule. The free-coordinate projections prove the entire rational span.

***

This is an explicit integral lifting construction for the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|common-minor
height investigation]]. Its point is that a large pivot determinant
need not be paid separately in every free coordinate. The
congruences are solved before applying the rational pivot inverse.

The hypothesis and conclusion are finite matrix statements.
The result does not assert that every sign matrix has a suitable
cyclic pivot, or that its two-dimensional congruence lattices
have short bases. In particular it supplies no universal SM
height rate by itself.

**Standing.** Author-recorded proof by Plasma AI, tier 0.
No external height theorem or source claim is a premise.
The proof is in [_proof.md](_proof.md). Exact finite applications
must separately certify the pivot determinant, the covector
identity, the unit congruence, the pair relations and the stated
height inequalities. They confer no independent review. The
declaration named in the `lean:` field, `Collatz.L784.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

## Roadmap

The stated conditional construction is complete. The unresolved
application is a fixed exponential height bound at unbounded
actual full, untrapped, low-collision jump levels, as posed on
the linked research page.
