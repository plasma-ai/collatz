---
name: theory/g1_tower/L3430_primitive_coset_rational_obstruction
desc: |
  A sparse permutation-product family has an exact dyadic jet module;
  primitive short-coset failure is equivalent to a matching rational bank.
tags: []
sources: []
id: L3430
statement: |
  Let b_j be arbitrary binary digits for j>=1, T_j=2j^2+8j+sum_(h=1..j)b_h,
  Z_j=j(j-1)/2, and let L_j in Z[X] be affine with odd slope. Suppose one
  rho in Z_2 satisfies v2(L_j(rho))=T_j for every j>=0. For n>=3 define
  P_pi=2^(sum_i Z_(i+pi(i))-nZ_(n-1)) product_i L_(i+pi(i)), and let D_n
  be the integer span of the reverse term, the reverse term with the images
  of rows 0 and 1 exchanged, and the n-1 terms reversing both blocks of
  each cut 1<=l<n. Put g_0=0, g_m=mT_(m-1)+nm(n-m)/2 for 1<=m<=n,
  and V_n=g_n. In Y=X-rho, D_n tensor Z_2 consists exactly of the polynomials
  sum_(k=0..n)q_k Y^k with 2^g_m dividing q_(n-m) for all m and
  q_0/2^V_n congruent to q_n modulo 2. In particular D_n has rank n+1
  and dyadic index exponent 1+sum_(m=0..n)g_m. Let S_n be its odd
  saturation in Z[X]_(<=n), and C_(n,r)=min{||Q||_2:Q in S_n,
  Q(r) nonzero modulo 3}. For each r in F_3,
  (V_n-log2 C_(n,r))/n tends to infinity if and only if rho is not a
  reduced rational a/b with b>0, gcd(b,6)=1, and a/b=r modulo 3.
  Consequently cofinal primitive families from D_n covering all three
  residues with unbounded common value margin per n exist exactly when
  rho is not a rational with reduced denominator prime to 6.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T13:10:00Z
updated: 2026-12-09T06:13:26Z
---

# theory/g1_tower/L3430_primitive_coset_rational_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3430_primitive_coset_rational_obstruction/_proof|_proof]]: Cut products and a near-reverse term determine the dyadic module;
small character moments force bounded-height rational reconstruction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies the
module calculation, an elementary character transference argument, and
the rational exception. No independent review or formal verification is
recorded. No finite computation is a premise of the all-order argument.

**Conventions.** The norm is the Euclidean norm of the coefficient vector.
Odd saturation means that an integer polynomial belongs when some odd
integer multiple belongs to D_n. A primitive family Q_i/C_i has value
precision at least V_n-v2(C_i), where C_i is its full coefficient content.
Its common value margin is the minimum of
V_n-v2(C_i)-log2(||Q_i/C_i||_1). The proof shows why odd saturation
preserves exactly this optimization.

**Scope.** The clock includes reset tapes with gaps one and depths
d_j=4j+5+b_j, with b_0=0. The theorem does not prove the compatible bank
of any specified binary digit sequence irrational or nonintegral. A
positive integer bank is one of the necessary rational exceptions. The
argument permits modified affine forms with such a bank, so rank and
covolume alone cannot remove it. The converse tests a reduced rational
bank with denominator prime to six in the specified residue; a rational
with reduced denominator divisible by three can pass all three lattice
tests (for such a bank, 2(bX-a)^n lies in the parity module and escapes
every residue modulo three).

The construction is a sparse family of actual permutation products. Its
near-reverse generator has dyadic coefficient-clock cost one. No equality
with a different recursive sparse family is asserted. Its short-coset
conclusion follows from a character argument, not a product of successive
minima.

**Relation to the target.**
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 requires excluding positive integer banks on arbitrary H1 tapes]].
For the present clock, the remaining arithmetic question concerns the
exact reset recurrence and its rational banks.
[[theory/g1_tower/L3431_sampled_primitive_cosets/_index|Convex sampling supplies a geometric replacement]]
on arbitrary tapes, including shallow bursts, while retaining the
positive-integer exception. The constant-bit arithmetic is covered by
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|an explicit partial-theta argument]].
No strictly weaker keystone or solution of L527 is claimed.

**How to verify.** Read the complete proof, including its integer
normalization and rational reconstruction. The displayed inequalities are
symbolic and apply to arbitrary binary digits; no census or stored
success output is consumed.

## Roadmap

The stated module and obstruction theorem are closed at author standing.
Exclusion of the positive-integer exception on general H1 tapes remains
open. The sampled replacement closes geometric applicability but does
not supply that arithmetic input.
