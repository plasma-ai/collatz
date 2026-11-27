---
name: theory/g1_tower/L3652_proportional_gap_values
desc: Exact nonzero compatible-bank values for every rectangular minor at orders divisible by twenty.
tags: []
sources: []
id: L3652
statement: |
  Use L3650 with odd a>2 and eta in {1,-1}. Let n>=20 be divisible by 20,
  and let J=(j_0<...<j_(n-1)) be any nonnegative integer column tuple.
  Let P_J be the primitive integer polynomial, with positive leading
  coefficient, of det(y_(i+10j_k)(M))_(0<=i,k<n).
  Define E_J=sum_(i<n)R_(i+10j_i)-10n,
  W_n=(13/80)n^3+(279/80)n^2+(19/4)n,
  theta_(2k-2)=13k-3, theta_(2k-1)=13k (k>=1), and
  T_J=E_J+W_n+sum_(r<n)theta_r j_(n-1-r).
  Then deg(P_J)=n and v2(P_J(rho))=T_J+n/2 is finite.
  In particular the primitive polynomials do not vanish at the original bank.
status: proved
tier: 0
depends_on: [L3650]
created: 2026-10-26T23:01:58Z
updated: 2026-10-26T23:01:58Z
---

# theory/g1_tower/L3652_proportional_gap_values

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3652_proportional_gap_values/_proof|_proof]]: A periodic dyadic kernel certifies first-packet cancellation and all rectangular minor values.

[[theory/g1_tower/L3652_proportional_gap_values/evidence/_index|evidence/]]: Exhaustive finite-state certificate and direct determinant checks for the period-twenty kernel.

***

**Standing.** Author-recorded proof with an exact finite induction
certificate; neither the mathematical bridge nor the implementation
has an independent examination. The [proof](_proof.md) reduces the
cofinal statement to explicit transitions on dyadic precision
classes. The [evidence](evidence/_index.md) recomputes every transition.
This is stronger than a table of finite determinant valuations, but
it gives no ordinary norm estimate.

**Dependency role.**
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the fixed bank, tail nodes and bilinear clocks]].
[[theory/g1_tower/L3653_proportional_gap_odd_coset/_index|L3653 uses the exact values to define a nonzero evaluation character]].
The content estimate L3651 is not needed for this valuation theorem.

For $J=(0,\ldots,n-1)$ the exact value is

$$v_2(P_J(\rho))=(2197/80)n^3+(2967/80)n^2-(1291/20)n.$$

## Roadmap

Nonvanishing is closed at author standing on this cofinal sequence.
A claimed full Smith pattern is unnecessary and remains unproved.
The supplier's unresolved norm estimate is recorded separately in
[[theory/g1_tower/L3654_proportional_gap_coset_norm/_index|L3654]].
