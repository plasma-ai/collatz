---
name: theory/models_computation/L11194_thue_recurrence_product_leakage
title: "Exact Thue leakage of quadratic recurrence products"
desc: "The first modulated tail survives every further recurrence factor, and its full primitive price retains an explicit odd-content term."
tags: []
sources: []
id: L11194
statement: |
  Use the complete Thue source of L11178, epsilon_k equal to the
  binary digit sum of k modulo 2. Define C(k)=k(k-1)/2,
  T_k(X)=q^(-C(k))*r^(-E_k)*(27X+35+cH_k)/2^(38k+11),
  and Q_a(P;X)=sum_(i,j) p_i p_j T_(a+i+j)(X) for P=sum p_j X^j.
  For m>=1 put P_m=product_(0<=t<m)
  (3^(8t+27)X-2^(10t))(3^(8t+30)X-2^(10t+5)).
  Then v2(Q_1(P_1;xi))=59 and v2(Q_1(P_m;xi))=40m+18 for m>=2.
  If Q_1(P_m;X)=A_m X+B_m, L=4m+1 and
  D2=10C(L)+38L+11+E_L, its least denominator is D=2^D2*3^21.
  For g=gcd(DA_m,DB_m), gcd(g,6)=1. With the primitive pair
  (a_m,b_m)=(DA_m,DB_m)/g and
  A_top=27*3^(16m^2+98m)*q^(-C(L))*r^(-E_L)/2^(38L+11),
  A_m>A_top/2, and for m>=2 the paid conductor is K_m=D2+40m+18,
  with 2^K_m/(|a_m|+|b_m|)<2^(40m+18)*g/[3^21*(A_top/2)].
  No upper bound on the odd content g is asserted.
status: proved
tier: 0
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact Thue leakage of quadratic recurrence products

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11194_thue_recurrence_product_leakage/_proof|_proof]]: The first modulated tail survives every further recurrence factor, and its full primitive price retains an explicit odd-content term.

***

**Standing.** Author-recorded, tier 0. The definitions retain every
head and the original source conversion from
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete quadratic source]].
The size bound uses |a|+|b| and needs no external positive-matrix
criterion. The proof does not treat the two components as independent
originals.

The logarithm of the final bound is
-80(log_2(3)-1)m^2+O(m)+log_2(g). Thus the theorem identifies the
odd-content refund that a uniform improvement would have to supply;
it is not a uniform impossibility theorem for primitive forms.
The [[research/models_computation/source_arithmetic_tools/mahler/quadratic_lifts|quadratic specialization analysis]]
explains the positive-pencil consumer and the independent nonlinear repair.

**How to verify.** Read the all-m proof and run the finite replay:

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part quadratic_lifts
```

The 112 recurrence-product cases include all full coefficients,
denominators and primitive content. They test the formulas and their
controls; the universal statement follows from the written argument.

## Roadmap

Repeated q-shift factors do not remove the full first m Thue tails.
An affordable different nonlinear construction or a sufficient content
refund remains open.
