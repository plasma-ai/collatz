---
name: theory/g1_tower/L8898_prescribed_support_integer_bank/_proof
title: "Proof: Integer banks with prescribed support and valuations"
desc: "A positive-coefficient construction matches a chosen support and valuation schedule while retaining one fixed negative integer bank; it does not satisfy the full run-gap coefficient identity."
tags: []
sources: []
created: 2026-10-28T10:15:00Z
updated: 2026-10-28T10:15:00Z
---

# Proof: Integer banks with prescribed support and valuations

***

Put $q=2/3$ and

$$
 r_1={(-M-1)3^{S_1}\over2^{S_1+v_1}},\qquad
 \delta_j=S_{j+1}-S_j+v_{j+1}-v_j\ge1.
$$

The first state is a negative odd integer. Given $r_j$, choose the
unique odd $a_j$ in $0<a_j<2^{\delta_j+1}$ for which
$(r_j-a_j)/2^{\delta_j}$ is an odd integer. This is the representative
of $r_j-2^{\delta_j}$ modulo $2^{\delta_j+1}$. Define

$$
 c_j=2^{v_j}a_j,\qquad
 r_{j+1}=3^{S_{j+1}-S_j}{r_j-a_j\over2^{\delta_j}}.
$$

Every state is again a negative odd integer, and induction gives

$$
 -M-\left(1+\sum_{i<j}c_iq^{S_i}\right)
       =2^{v_j}q^{S_j}r_j.
$$

The right side has exact valuation $S_j+v_j\longrightarrow\infty$.
This proves the fixed bank, exact coefficient valuations, and

$$
 \log_2 c_j<v_j+\delta_j+1
                 =v_{j+1}+S_{j+1}-S_j+1.
$$

For the specified Thue-Morse support, the balance of pairs
$\tau(2n)+\tau(2n+1)=1$ yields
$d_j=(3/2)j+O(1)$ and $S_j=(3/4)j^2+O(j)$.
Taking $v_j=j-1$ gives $\log c_j=O(j)=O(\sqrt{S_j})$.
The first coefficients are

$$
 h(X)=1+7X^2+74X^5+52X^{10}+2984X^{17}+\cdots.
$$

Its real value at $q$ is finite and positive, its coefficients tend
to zero dyadically, and its support gaps tend to infinity.
To see formal transcendence, an algebraic characteristic-zero series
has its derivatives in a finite extension of $\mathbb Q(X)$, hence
satisfies a nonzero polynomial-coefficient linear differential equation.
Its coefficients therefore satisfy a finite-width recurrence with a
nonzero polynomial leading coefficient. Beyond that polynomial's finitely
many integer zeros, a sufficiently long zero block propagates to all
subsequent coefficients. The present arbitrarily long zero blocks,
each followed by a positive coefficient, contradict that conclusion.

This is not a complete run-gap source. Such a source satisfies
$c_j=2^{v_{j+1}}-2^{v_j}$; already $c_1=7$ contradicts the
required value $2^1-2^0=1$. A valid complete-word escape estimate must
use additional structure, such as this odd-part identity.

For comparison, taking $v_j=\lfloor(S_j-2)/2\rfloor$ in the same
construction gives dyadic radius exactly $\sqrt2>1$ and the same bank
$-3$. Its coefficients have logarithmic size at most
$S_j/2+O(\sqrt{S_j})$, so its real value at $q$ still converges,
since $\sqrt2\,q<1$. Strengthening dyadic radius alone does not
repair the generic escape implication either.


## Verification record

Author-recorded argument. No external value theorem, independent review, or
whole-target proof is asserted. Finite exact evidence supplements the proof.
