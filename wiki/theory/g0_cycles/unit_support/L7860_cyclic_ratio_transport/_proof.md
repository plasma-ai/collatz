---
name: theory/g0_cycles/unit_support/L7860_cyclic_ratio_transport/_proof
desc: |
  Self-contained author proof, with explicit domain and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7860_cyclic_ratio_transport/_proof

***

## 1. Exact normalizer required for cyclic successor matching

Consider a genuine positive odd cycle for m*n_i+c=2^a_i*n_(i+1), c=+1 or -1,
with k rows, and an integer vector h with sum h_i=1. Indices below are cyclic.
For each shift j define

    X_j=product n_(i+j)^h_i,
    E_j=sum a_(i+j)*h_i,
    K_j=2^E_j*X_(j+1)-m*X_j.

The source product is 2^E_j*X_(j+1)/(m*X_j). If it produces an eligible
literal row, that row is exactly

    x_j=c*X_j/K_j,   y_j=c*X_(j+1)/K_j,
    m*x_j+c=2^E_j*y_j.

This is an identity over Q, followed by the separate checks K_j has the
proper sign, x_j,y_j are positive odd integers prime to m as appropriate,
and E_j>0. All these acceptance checks are necessary.

The proposed new rows join in this natural cyclic order precisely when

    y_j=x_(j+1)  iff  K_j=K_(j+1).

Thus a constant normalizer K_j, rather than product balance alone, is the
missing condition for this transport construction. If all rows happen to
be accepted, product balance already holds automatically:
product y_j/x_j=product X_(j+1)/X_j=1, and sum E_j=sum a_i.
This does not make their successor vertices match. Arbitrary rematching is
a separate question; the constant-normalizer condition classifies the
natural shift order only.

The positive ordinary path gives a direct failure of automatic transport:
Xi(3*143,3*215;3*91)=4521 is integral, but shifting every source state once
gives Xi(3*215,3*323;3*137)=13287/2. Its normalized output is not an integer
unit pair. On the genuine 3x-1 cycle through 17, each of the four new direct
eligible triples has a cyclic shift that fails acceptance. No nontrivial
triple on any of the retained integer control cycles survives all shifts.
This last statement is an exhaustive finite triple test, not an all-product
classification of those cycles. Its exact finite domain is recorded in [[theory/g0_cycles/unit_support/L7861_finite_signed_product_comparisons/_index|L7861]].

## 2. A period-dependent repair and its precise failure

The fixed-word finiteness theorem does not cover coefficients depending on
the whole cycle. A natural such choice is

    h=q*1-(k*q-1)*e_j,   q>=1,   d=k*q-1.

It has weight one. Using the source cycle product 2^A/m^k, its ratio reduces
to

    2^E*n_j^d/(m*n_(j+1)^d),   E=q*A-d*a_j.

For d>=1 and E>0, unit-offset source rows imply gcd(n_j,n_(j+1))=1 and
both states odd and coprime to m. Therefore

    K=2^E*n_j^d-m*n_(j+1)^d

is coprime to m*n_(j+1): it is coprime to n_(j+1) by adjacent coprimality and oddness, and to m because n_j is coprime to m. The signed unit-pair parameter equals m*n_(j+1)^d/K. Thus its integrality, and in particular integrality of the generated row, forces |K|=1;
positivity forces K=c. The resulting row, if it exists, is exactly the
reversed power row n_(j+1)^d -> n_j^d with exponent E.

For d>1 these cannot be accepted for every j on any nontrivial unit cycle.
Indeed the reversed rows would have the same exponent total A, since
sum_j E_j=k*q*A-d*A=A. The product identity of those rows would then give

    product (1+c/(m*n_i^d)) = 2^A/m^k
                            = product (1+c/(m*n_i)).

At least one n_i>1. For c=+1 every corresponding factor on the left is
no larger and one is strictly smaller; for c=-1 every factor is no smaller
and one is strictly larger. Both contradict the equality. This holds for
multiplier 5 too, so it preserves all sign/multiplier controls.

The q=1,2 first tests retain the original rows in the degenerate d<=1
cases (T1 and the two-row cycles M5,F1) and supply no eligible rows for M17,
F13,F17. The proof rules out simultaneous power-reversal transport for all
q with d>1. It does not exclude individual reversed power rows, nor force
enough of them for the counting consumer. Therefore this repair does not
provide a cycle-forced growth law.
