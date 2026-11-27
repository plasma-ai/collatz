---
name: theory/g1_tower/L3969_bounded_defect_coefficient_lift
desc: "Uniform full coefficient lifts and exact local images for complete mixed-gap words with arbitrary bounded depth defects."
tags: []
sources: []
id: L3969
statement: |
  Let B>=0 be an integer, epsilon_i (i>=0) any sequence in {0,...,B}, and concatenate
  the complete shortcut parity blocks 1^(7+5i+epsilon_i)0(11010)^(5+i).
  Put r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
  c0=-51/5, c1=(56/5)(32/27)^5, E_i=sum_(0<=j<=i)epsilon_j and
  f_i=r^E_i q^binom(i,2)(c0 z0^i+c1 z1^i). The original two-adic
  source is xi=-(35+16r^7 sum_i f_i)/27 after the complete prefix
  s=(27xi+19)/16. Choose L=1 for B<=1 and L=B for B>=2; set
  mu_i=sum_(0<=h<L)f_(Li+h) and a_i=v2(mu_i)=5L^2 i^2+33Li+E_(Li).
  For n>=2, m=4n, k=3n, use the n by (2n+1) contact matrix
  C_(i,j)=mu_(m+i-j), 1<=i<=n, 0<=j<=2n, original image columns
  E_j=(27,35+16r^7 sum_(0<=l<=m-j)mu_l), and weights W_j=||E_j||_1.
  The rational kernel section supported on columns n-1,...,2n has a
  basis with unit free coordinates at n-1,n and images v^-,v^0.
  Put beta_n=v^-_2/v^-_1>0 and tau_n=det(v^-,v^0)/v^-_1.
  Every rational image z=(U,V) has a unique lift b in this section, whose
  price h_n(z)=sum_j W_j|b_j| satisfies
  2(|U|+|V-beta_n U|/|tau_n|)<=h_n(z)<=250(|U|+|V-beta_n U|/|tau_n|).
  The section and complete kernel have the same Z_(2)-image
  {(U,V): U xi+V=0 mod 2^H_n}, H_n=11+(n+1)a_(k+1)-n a_k.
  For T_N(k)=det(mu_(k+i-j))_(0<=i,j<N),
  |det(v^-,v^0)|=432r^7 T_(n+1)(k+1)/T_n(k) and
  40^(-N)mu_k^N<=T_N(k)<=3^N mu_k^N for N>=1 and k>=N-1.
  Uniformly over epsilon for fixed B,L,
  H_n=75L^2 n^2+O(n) and
  log2|tau_n|=(75-60log2(3))L^2 n^2+O(n).
  For a nonzero integer image z, rational coefficient clearing followed
  by full primitive image division gives exactly h_n(z)/gcd(U,V).
  Cofinal nonzero affine values with unbounded valuation minus log price
  exist in these kernels if and only if xi is irrational. Irrationality
  itself is not asserted. Every displayed word has formal tending H1;
  no positive integer realization or arbitrary-H1 supplier is asserted.
status: proved
tier: 0
lean: Collatz.L3969.claim
depends_on: []
created: 2026-10-28T16:27:49Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L3969_bounded_defect_coefficient_lift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_proof|_proof]]: Uniform real inverse bounds, complete primitive pricing, exact local images and the remaining source arithmetic.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/evidence/_index|evidence/]]: Exact source reconstruction, determinant bounds, full primitive price, complete blocking and actual-cycle controls.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
derives the source, the uniform Toeplitz inverse estimate, the rational
coefficient lift, the independent source cutoff and the primitive price.
There is no external theorem premise or independent verification record.
The declaration named in the `lean:` field, `Collatz.L3969.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded. The finite evidence tests the
formulas and controls; it does not prove irrationality or settle L527.

The coefficient estimate is uniform over every bounded depth defect in
the specified complete mixed-gap grammar. Complete blocking repairs its
real curvature when necessary. The full quotient costs no more than the
explicit section, but equality of the two norms is not claimed.

[[theory/g1_tower/L3966_periodic_source_quotient/_index|L3966 gives the complete circuit quotient used for finite comparisons]];
the proof here derives its own explicit section and prices all its
coefficients. [[theory/g1_tower/L3967_mixed_gap_certificates/_index|L3967 is the exact two-component calibration without defects]],
whereas this result does not require a fixed exponential annihilator.
These are contextual comparisons, not premises for the self-contained proof.

The actual seed-seven zero, the signed cycle through 5 and the five-map
cycle through 1 are retained. A small integer image can be an exact source
zero. A negative root or two independent useful forms would exclude that
failure, but neither is supplied cofinally by the geometric theorem.

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3969_bounded_defect_coefficient_lift/evidence/main.py
```

## Roadmap

The stated coefficient-lift theorem has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/_index|source-selection sketch]]
keeps source-specific nonvanishing and the extension to arbitrary H1
words open. They are obligations toward L527, not conclusions of this card.
