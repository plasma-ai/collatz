---
name: theory/g1_tower/residue_lifts/L3233_finite_alphabet_qshift_periodicity/_proof
title: "Proof of L3233"
desc: "Complete author-recorded argument for L3233, with its scope limitations."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Proof of L3233

***

The series is entire because the coefficients c_n are bounded. Clear
denominators in a proposed equation and write P_j(z)=sum_l p_(j,l)z^l.
For n above all finite initial cutoffs, compare the coefficient of z^n and
divide by q^(n^2). The result is

    sum_k q^(2kn) C_k(n)=0,
    C_k(n)=sum_l p_(l+k,l)q^(-l^2-2kl)c_(n-l).

Only finitely many k occur. For each k, C_k(n) takes values in a finite set.
Choose the least k. A nonzero value of C_k(n) has a fixed positive lower
bound in complex absolute value, whereas the terms for larger k, after
division by q^(2kn), tend uniformly to zero. Therefore C_k(n)=0 for every
sufficiently large n. Remove that k and repeat; every C_k eventually vanishes.

Some k contains a nonzero p_(l+k,l). For that k the equality C_k=0 is a
nonzero constant-coefficient recurrence for c_n: each l occurs once, so a
nonzero coefficient cannot disappear before forming the recurrence. Its
least l determines each new value from finitely many previous values. Those
windows range over a finite set, and the recurrence gives their deterministic
successor. A repeated window has a repeated future, proving eventual
periodicity. The case of a one-term recurrence simply gives eventual zero.

Conversely, if c_n=c_(n-p) for all sufficiently large n, then

    f(z)-q^(p^2)z^p f(q^(2p)z)

has only finitely many nonzero coefficients, giving the required equation.

For signed Thue--Morse, set s_n=(-1)^(binary digit sum of n). It is not
eventually periodic. If p were an eventual period, take arbitrarily large
N with 2^N>p. Disjoint binary digits give

    s_(2^N-1)=(-1)^N,
    s_(2^N+p-1)=-s_(p-1).

The first sign alternates with N and the second does not, a contradiction.

**Scope.** This is a functional-equation criterion, not an arithmetic theorem
about any single value f(z_0). In particular it does not prove irrationality
at rational z_0. Periodic coefficients pass the criterion, and nonlinear
equations or methods using an unbounded family of values are not excluded.
