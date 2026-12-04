---
name: theory/models_computation/unit_return_trace/L8140_repeated_word_height/_proof
title: "Ordinary height forced by a repeated contracting word \u2014 proof"
desc: "Argument, exact scope, and limitations for the stated claim."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Ordinary height forced by a repeated contracting word — proof

***

Write the single-word map as (3^r n+C)/2^A and D=2^A-3^r>0. Since the
remaining r-i exponents after a prefix are at least one,

    C <= 2^(A-r)(3^r-2^r) < 2^(2A-r).                       (P3)

Let n_j=T^(jr)(n), and let d_j=n_j-n_(j+1). The same affine map at every lap
gives

    2^A d_(j+1)=3^r d_j.

All n_j are odd ordinary integers. Since 3^r is coprime to 2^A and the last
drop d_(J-1) is even,

    2^(A(J-1)+1) divides d_0.                               (P4)

If d_0=0, the word returns. If d_0<0, then

    C=D n-2^A d_0 >= D n+2^(AJ+1),

contradicting (P3), because J>=2. Thus d_0>0 and (P4), together with
n_1>0, gives the stated height bound. This proof spends ordinary integrality and positivity at
the original input, not a density or an arbitrary 2-adic representative.

An equivalent precision proof is useful for a fixed pole x=p/d in lowest
terms. Literal realization gives n=x modulo M=2^(AJ+1). Since p<=C<M and
d<=D<2^A, either dn-p=0 or dn-p>=M. In the second case,

    n >= (M+p)/d > 2^(A(J-1)+1).

In particular a nonintegral pole cannot be the exceptional case. This also
records the stronger fixed-pole cost dn-p>=M used in the excursion tests.
