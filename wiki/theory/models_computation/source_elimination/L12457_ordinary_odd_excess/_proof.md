---
name: theory/models_computation/source_elimination/L12457_ordinary_odd_excess/_proof
title: "Proof of L12457"
desc: "A finite-set argument identifies bounded odd excess, and a positive-state multiplier bound gives linear relative escape."
tags: []
sources: []
created: 2026-10-30T06:32:12Z
updated: 2026-10-30T06:32:12Z
---

# Proof of L12457

***

## Bounded lower subsequences

Write y_t=T^t(y), o(t)=o_y(t), and e(t)=o(t)-t/2. A positive odd
step multiplies its input by at most 2, while an even step divides by 2.
Consequently, for every t>=0,

    y_t <= y*2^(2o(t)-t) = y*4^e(t).

If liminf e(t)<+infinity, some finite E bounds e(t) above along an
infinite sequence of times. Infinitely many y_t then lie in the finite
set of positive integers at most y*4^E. A value repeats, so determinism
gives an eventual cycle. Let its length be L and its number of odd
states be k. The lower-subsequence hypothesis forces k<=L/2: otherwise
e grows by the positive amount k-L/2 on every lap and tends to infinity.

The exact product of the multipliers on this cycle gives

    2^L = product over its odd states w of (3+1/w)
        <= 4^k <= 2^L.

All inequalities are equalities, so every odd state is 1. A positive
cycle has an odd state, since repeated halving alone cannot return to
its start. The cycle is therefore {1,2}. Conversely, after reaching 1
the trajectory alternates between 1 and 2, and e(t) stays bounded.
This proves the first equivalence, including the possibility that the
initial lower-limit hypothesis is negative infinity.

## Nonconvergence forces a linear rate

If y never reaches 1, every y_t is at least 3, since 2 maps to 1.
At an odd input w>=3,

    T(w)/w = (3+1/w)/2 <= 5/3.

Multiplying this bound with the even factors gives

    3 <= y_t <= y*(10/3)^o(t)/2^t,
    3^(o(t)+1)*2^t <= y*10^o(t).

Taking logarithms yields

    o(t) >= [t*log(2)+log(3/y)]/log(10/3).

No limiting or probabilistic assertion about parity is used. The same
inequality holds on any finite prefix before the first entry into {1,2}.

Now suppose the fixed donor x reaches 1. There is a constant B such
that |o_x(t)-t/2|<=B for all t>=0, because its tail is the two-cycle
and its initial prefix is finite. Hence, for d_t=d0+o_y(t)-o_x(t),

    d_t = d0+e_y(t)+O(1).

The bounded-lower-subsequence equivalence follows from the first part.
If y never reaches 1, the multiplier bound gives

    d_t >= [log(2)/log(10/3)-1/2]*t
           +d0+log(3/y)/log(10/3)-B.

Thus d_t>=eta*t-C for a fixed C. Here eta>0 since 10/3<4.
If liminf d_t/t<eta, nonconvergence is impossible. Conversely,
convergence of both tracks makes d_t bounded and d_t/t tend to zero,
which is strictly smaller than eta. The rate criterion is therefore
another equivalent condition under donor convergence; it does not
establish that condition for a prescribed source.

## Initial-floor necessity fails on a fully priced pair

Let R=328 and Q=86. Both are positive even ranks coprime to 3, and Q<R.
The source has literal prefix OOO and the donor has literal prefix O:

    327 -> 491 -> 737 -> 1106,
    85 -> 128,
    1106 = 9*128-46.

Continue from Y_0=1106 and X_0=128 at a common post-cut clock and set
d_t=2+o_Y(t)-o_X(t). Direct iteration gives the source's first hit of 1
at post-cut clock 88 and the donor's at clock 7. Their full original
clocks are consequently 91 and 8. Through post-cut clock 88 the only
returns to d=2 are at clocks 0 and 1. At clock 88 the pair is
(X,Y)=(2,1) and d=10; at clock 89 it is (1,2) and d=11. Two further
letters reproduce these pairs and levels forever. Thus bounded relative
count does not require repeated returns to its initial floor.

The evidence recomputes the entire finite paths, odd counts and both
cycle phases. This complements
[[theory/models_computation/source_elimination/L12454_global_carry_return/_index|L12454's sufficient return consumer]],
whose hypothesis can start at an eventual attained floor. It contradicts
only the proposed necessity of the original floor, not that consumer.

## Controls and integrality

The complete 3x-1 cycles through 5 and 17 have (L,k)=(3,2) and (11,7).
Their excess increases. The complete 5x+1 cycles through 13 and 17
both have (L,k)=(7,3); their excess decreases although neither reaches 1.
Thus transferring the bounded-excess criterion to 5x+1 is false. Its
odd multiplier is not bounded by 2 as in the first part, or by 5/3 as
in the nonconvergent 3x+1 part. The evidence replays all four cycles
with their own affine constants and inverse divisors.

The proof uses w>=1 and w>=3 at distinct stages. Its finite-set argument
uses ordinary integer states. A rational trajectory or a formal parity
sequence does not meet these hypotheses. No independent-clock merger is
obtained until actual convergence or an originally priced donor has been
supplied by a separate argument.
