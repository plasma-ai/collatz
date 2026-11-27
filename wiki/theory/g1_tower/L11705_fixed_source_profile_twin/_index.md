---
name: theory/g1_tower/L11705_fixed_source_profile_twin
desc: |
  A fixed positive source refutes useful-vector prices based only on the nonlinear valuation profiles.
tags: []
sources: []
id: L11705
statement: |
  With d_i=16+i+floor(sqrt(i)), k_i=d_(i+1)+1 and u_0=7, there is an
  explicit infinite sequence 3^d_i u_i+A_i=2^k_i u_(i+1) with every
  u_i positive odd, 0<A_i<2^(k_i+2) and gcd(A_i,6)=1. Its coefficients
  f_i=A_i(2/3)^c_i have the same valuations at two and three as the
  unit-carry grammar, with 0<F_real<3^16 and F_2=-3^16*7. For its
  coefficient modules, in the notation of L11704, rank(F_S)=k=n+1-S
  and nu_S=H-max_(j>=S)H_j<G, but
  lambda_k(F_S;W)>=2^E/(8*3^(H+16-nu_S)) for every r>=1 and 0<=S<=n.
  On Lambda_G={a in Lambda_bin:3^G divides ell(a)},
  lambda_(n+1)(Lambda_G;W)>=2^E/(8*3^(H+16-G)). Every nonzero
  primitive source form has v2(7A+B)-log2 max(|A|,|B|)<=3.
  Thus these profile hypotheses cannot imply a useful-vector price
  with unbounded surplus. The carries are nonnative and fail positive
  clearance; no native-grammar or H1 counterexample is asserted.
status: proved
tier: 0
depends_on:
  - L11696
  - L11697
  - L11704
created: 2026-10-29T16:10:00Z
updated: 2026-10-29T16:19:55Z
---

# theory/g1_tower/L11705_fixed_source_profile_twin

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11705_fixed_source_profile_twin/_proof|_proof]]: An infinite ordinary positive-source construction preserves valuation data but defeats the useful-vector price.

***

The [proof](_proof.md) constructs infinitely many positive integral
algebraic rows from the same ordinary u_0=7. Their coefficient series
has the exact binary and ternary valuation profiles of the nonlinear
unit-carry grammar and a bounded positive real sum. The separate
2-adic sum is -3^16*7. This forces the asserted lower bounds on the
last successive minima and a gain ceiling of three for every nonzero
primitive source form.

The rows are **not native Collatz rows**. With the stated gap one,
native realization requires carry one; the constructed first carry is
138553. Positive clearance also fails: the third carry satisfies
1910075^5>3^63. Neither L527 nor the useful-price estimate on the
actual unit-carry grammar is refuted.

## Roadmap

The barrier decides whether the
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/_index|useful-vector proof]] can use only these profiles,
strict convexity, the exact ternary ideal and a bounded positive real
series. It cannot. A successful native argument must use actual
coefficient units or a further native restriction not shared here.
The complete carry and H1 acquisition steps remain open.

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence/_index|retained inputs and checker]] replay
82 rows at source seven, the complete finite coefficient modules,
exact image ideals and source-zero short directions. The infinite
construction and lower bounds are proved separately; finite output
and lattice reduction do not warrant independent standing.
