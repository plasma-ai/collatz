---
name: theory/g1_tower/L8894_irreducible_contact_integer_bank_zero/_proof
title: "Proof: A formally irreducible quadratic can retain the integer bank"
desc: "An explicit degree-seven contact has positive fully paid budget and is irreducible over Q(X), yet vanishes at the original bank minus seven."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# Proof: A formally irreducible quadratic can retain the integer bank

***

The recurrence keeps every $a_n$ integral and gives the telescoping
identity, with $q=2/3$,

$$
 -7=\sum_{i=0}^{n-1}e_iq^i+q^n a_n.
$$

Its last term tends to zero dyadically, proving the stated original
bank identity. The first twenty-one coefficients are obtained by this
integer recurrence; direct polynomial multiplication with the displayed
$A_j$ makes all twenty-one coefficients of $P(X,f)$ zero.
The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable checker]]
recomputes this exact finite identity from the recurrence and the three
coefficient lists, without using a saved verdict.

At $X=1$ the quadratic discriminant is

$$
 A_1(1)^2-4A_0(1)A_2(1)=(-6)^2-4\cdot8\cdot2=-28.
$$

A polynomial that is a square in $\mathbb Q(X)$ is a square of
a polynomial in $\mathbb Q[X]$, by cancellation in that unique
factorization domain. Its value at one would be a rational square.
Thus the discriminant is not a square in $\mathbb Q(X)$ and the
quadratic is irreducible over that field.

Literal evaluation and absolute-coefficient summation give

$$
 3^7P(q,Z)=3794-2069Z-373Z^2=(Z+7)(542-373Z),
 \qquad W=21582.
$$

All denominators and even the factor $7^2$ in the integer-value
ceiling are paid: $49W=1057518<2097152=2^{21}$.
Nevertheless $P(q,-7)=0$ exactly. The counterexample refutes the
implication from formal irreducibility and paid contact to specialized
nonvanishing. Its digit series is not asserted to be a complete H1
source or an ordinary positive Collatz orbit.

## Verification record

Author-recorded proof. Finite arithmetic checks supplement the stated
derivation; no independent verification or external value theorem is
asserted.
