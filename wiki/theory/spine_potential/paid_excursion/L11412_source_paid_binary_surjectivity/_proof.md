---
name: theory/spine_potential/paid_excursion/L11412_source_paid_binary_surjectivity/_proof
title: "L11412: Proof"
desc: "An explicit source-paid width forces the binary Hankel columns to generate the entire integer lattice, without controlling inverse height."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11412: Proof

***

Suppose A has deficient row rank modulo a prime ell. Choose a
nonzero relation, let r<=h-1 be the last nonzero index, and normalize
its coefficient to one. If r=0 then e_0,...,e_(K-1) are zero:
the binary symbols remain distinct modulo every prime. Thus q^K
divides Z_0, contradicting the displayed hypothesis.

If r>=1, the relation is a deterministic order-r recurrence over
F_ell for the observed binary prefix of length L=K+r. There are
at most 2^r binary r-states. The hypothesis implies
K>2^(h-1)>=2^r, because q<p and Z_0+1>1. Therefore two of the
first 2^r+1 states repeat, at 0<=s<t<=2^r. Determinism propagates
the equality through the observed prefix. Closing that cycle defines
a binary eventual-periodic extension agreeing with all L digits;
no integer admission of this extension is asserted.

The [[theory/spine_potential/paid_excursion/L11411_positive_periodic_source_price/_index|finite eventual-period source price]] gives

    q^(K+r)<(Z_0+1)p^t<=(Z_0+1)p^(2^(h-1)),

contradicting the hypothesis. Hence A has full row rank over every
prime field. Its integer column lattice has full rank and no prime
divides its index, so that index is one.

This gives an integer right inverse with clearing one, but no upper
bound for its coefficients. At fixed p,q,Z_0 the guaranteed width
is of order 2^h. The older weighted margin q^h(q/p)^K tends to
zero at this guaranteed width, even with cost one. Smaller useful
widths are not ruled out.

The alphabet hypothesis is essential. Let w_0=1,
a_n=(-9w_n) mod8, w_(n+1)=(9w_n+a_n)/8, and v_n=2w_n.
This positive integer recurrence has digits 2a_n in {0,2,...,14};
every digit matrix has rank zero modulo 2. The exact evidence checks
its first30 steps and a source-size bound of the stated form.
It is not a binary counterexample. Finite binary checks cover all
qualifying words of lengths 7 through 13 at their least positive
9/8 originals and h=1,2,3:1846 cases,30 with h>=2.
