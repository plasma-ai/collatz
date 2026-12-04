---
name: theory/g2_divergence/L4586_binary_repetition_primitive_consumer/_proof
title: "Proof: Binary repetition with its complete primitive source price"
desc: "A repeated binary prefix gives a positive divisible integer and an odd-content original-source pullback, with no forced-repetition conclusion."
tags: []
sources: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:40:00Z
---

# Proof: Binary repetition with its complete primitive source price

***

Put p=243, q=128, D=115, and F(qa+s)=pa+s for s in {0,1}.
Let a positive integer F-orbit with y0>=2 agree for L digits with u v^infinity,
where |u|=m, |v|=r>=1. For a finite word w define

    A(w)=D sum_(i<|w|) w_i q^i p^(|w|-1-i).

The eventually periodic word has the rational value A/B, with

    B=p^m(p^r-q^r),
    A=(p^r-q^r)A(u)+q^m A(v).

Its real value belongs to [0,1], by the convergent geometric sum. Reduce A/B
to a/b. Both B and b are odd. Agreement of the q-adic expansions gives

    q^L | b y0-a.

Since y0>=2 and 0<=a<=b, this integer is positive. Consequently

    q^L <= b y0-a <= b y0 <= y0 p^(m+r).             (E)

This proves the exact-length inequality

    7L <= (m+r) log_2(243)+log_2 y0.

Consequently, along prefix repetitions of growing m+r on one fixed source,
the limiting length ratio cannot exceed
log_128(243)=1.1321160719... . This statement by itself is not a theorem
forcing repetitions, nor a dichotomy covering every low-complexity word.

On an original integral source substitute y0=(115z0+172)/36. The complete
original pair is

    (A0,B0)=(115b, 172b-36a),
    A0 z0+B0=36(b y0-a)>0.

Both coefficients are positive, B0>=136b, and their gcd g is odd because
A0 is odd. Full primitive division therefore loses no dyadic precision:

    2^(7L+2) | (A0 z0+B0)/g,
    max(A0/g,B0/g) <=172 p^(m+r).

No prefix is discarded and no nonzero polynomial is substituted for a
nonzero evaluation. This is a correct scoped supplier consumer, not a
cofinal supplier on one integer.

The exact checker replayed all 63,326 nonconstant square-prefix cases with
m<=4,r<=10, plus 1,806 partial-repeat cases. It checks the positive evaluation,
divisibility and entire original gcd, not only floating logarithms. It
reproduces the smallest recorded slack, at 1010 and y0=91890305, and the
m=0,r=10 witness. The sample includes lengths up to 24, not only 20.

The statement that these square samples behave like the minimum over all
2^L words is not supported by this experiment: they range over at most
2^(m+r) prefix/period choices. The numerical slacks do not prove a survivor
growth law. They also do not retire repetition as a possible integer-specific
mechanism.

The bound and source pullback do not force cofinal repetition on one fixed integer.
