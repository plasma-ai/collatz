---
name: theory/models_computation/annular_gluing/L5002_integral_shadow_transport/_proof
title: "Integral shadow transport with a precision cost: proof"
desc: "Author-recorded argument for L5002, with its hypotheses and limits explicit."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Integral shadow transport with a precision cost: proof

***

All logarithms here are to base 2. Put alpha=log2(3) and

\[
Q_r(n)=\sup_{\substack{c\ge1\text{ odd}\\3^r\mid n+c}}
\left(v_2(n+c)-\log_2(c+1)\right).
\]

Write S(n)=(3n+1)/2^v2(3n+1). For every positive odd n and integer r>=0,
this supremum is a finite maximum
and lies in [-r*alpha, -r*alpha+log2((n+1)/2)]. For every actual ell-step
odd-map segment p->q, Q_r(p)>=ell+Q_(r+ell)(q).


For a positive odd integer n and a positive odd center magnitude c, define

    q_c(n) = v2(n+c) - log2(c+1),
    Q_r(n) = sup { q_c(n) : c positive odd, 3^r divides n+c }, r>=0.

The negative integer -c is a comparison center, not a substitute for the
actual positive orbit. Positivity and divisibility give the exact bounds

    -r*alpha <= Q_r(n) <= -r*alpha + log2((n+1)/2).       (13)

For the upper bound, 3^r*2^v2(n+c) <= n+c and
(n+c)/(c+1) <= (n+1)/2. For the lower bound take
c=3^r*2^t-n for sufficiently large t; the corresponding ratio tends to
3^(-r) from above when n>1, and equals it when n=1. In particular

    Q_r(1)=-r*alpha.

The supremum is an exact finite maximum. Set M=3^r. For each t>=1 the
smallest admissible center with M*2^t dividing n+c is

    c_t = M*2^t*ceil((n+1)/(M*2^t))-n.

It suffices to evaluate q_(c_t)(n) until the first t for which
M*2^t>=n+1. Any center of exact binary depth t has no larger score than
this candidate, and beyond that threshold the ratio
2^t/(M*2^t-n+1) decreases. The screen checks this formula against direct
center enumeration in 256 cases. When 2*3^r>n it simplifies to

    Q_r(n)=log2(2/(2*3^r-n+1)).                         (14)

Thus P_r(n)=Q_r(n)+r*alpha is nonnegative, bounded above by
log2((n+1)/2), and tends to zero as r grows at any fixed n.

## Exact return transport

Let y=S(n), a=v2(3n+1). If 3^(r+1) divides y+c, the pullback

    c'=(2^a*c+1)/3

is a positive odd integer, and 3^r divides n+c'. Indeed
3(n+c')=2^a(y+c). It follows that

    q_(c')(n)-q_c(y)
      = log2(3*(c+1)/(c+2^(2-a))) >= 1.               (15)

The minimum in the last inequality occurs at a=1,c=1. Also
3c'-1=2^a*c: the negative center follows exactly the same branch as the
positive orbit. Repeating this calculation along an actual ell-step word
with total valuation A and carry C gives

    2^A*q=3^ell*p+C,
    c'=(2^A*c+C)/3^ell,
    Q_r(p) >= ell + Q_(r+ell)(q).                     (16)

Integrality of the pullback is equivalent to 3^ell dividing q+c. More
precision at the terminal port propagates backward in the same way. Every
intermediate center is positive and integral; no independent choice of a
word or a 2-adic starting point enters (16).

The screen checks (15) for every odd 3<=n<2048 at r=0,1,2,3, and (16) on
380 first-return edges in D_3,...,D_9. All pass. This is a transport lemma,
not gluing: the precision index increases by the number of steps paid.
Its lower bound is -r*alpha, so iterating it cannot use a uniform lower
bound. Normalizing gives only

    P_r(p) >= P_(r+ell)(q) + ell*(1-alpha),           (17)

whose displayed margin is negative. This diagnoses a lost hypothesis,
rather than refuting the exact transport calculation.

For large ell, the compatible maximizing center can be written explicitly.
If q<2*3^ell, (14) selects c=2*3^ell-q; its pullback is
c'=2^(A+1)-p. Thus the anchored carry has not vanished: it constructs a
larger binary complement of the original integer. The center height grows
with the same precision that was supposed to pay for time.
