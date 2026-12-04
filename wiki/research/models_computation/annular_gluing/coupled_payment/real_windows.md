---
name: research/models_computation/annular_gluing/coupled_payment/real_windows
title: "Mixed-word real windows and their original-height gap"
desc: "Exact digit and rational-multiplication windows, finite positive survivors, correlated boundary failures and a full-period minimum formulation of the open exclusion."
tags: []
sources: []
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:00:00Z
---

# Mixed-word real windows and their original-height gap

***

An infinite native f=12, g=1122 word from one positive odd integer
would force a positive real power orbit into explicit thin windows.
[[theory/models_computation/annular_gluing/L9309_mixed_real_window_reduction/_index|The reduction]]
is proved at author-recorded standing. The required positive-real
exclusion [[theory/models_computation/annular_gluing/L9310_mixed_positive_survivor_exclusion/_index|ZQ3]]
is open. Finite zero patterns, arbitrary finite positive survivors and
unrestricted bi-infinite digit configurations do not decide it.

## Native and positive-real quantifiers

At a complete native motif boundary, z=27(n+5)/4. Encode f by 0 and g
by 10. For an infinite word the auxiliary integer digit states obey

\[
 z_{t+1}=9\lfloor z_t/8\rfloor
        =\frac98(z_t-\epsilon_t),\qquad
 \epsilon_t\in\{0,1\},\quad \epsilon_t\epsilon_{t+1}=0.
\]

The initial z_0=27(p+5)/4 is an integer at least 54. The assertion that
every positive integer z has a finite admissible digit orbit is false:
z_0=1 gives 1,0,0,... with digits 1000... . It is outside this native
domain. For the native domain the one positive real is

\[
 \xi=z_0-\sum_{j\ge0}\epsilon_j(8/9)^j>0.
\]

The Collatz conclusion implies qualitative native mixed termination Q,
because the orbit reaches 1 and its next native valuation is 2. MC2 also
implies Q by bounding mixed weight. ZQ3 implies Q by L9309. No implication
between full Collatz and quantitative MC2 has been proved here; their
logical incomparability has not been proved either.

For k=1,2,3, the corresponding real is xi/8^k and its power orbit lies in

~~~text
S1 = {0} union [8/17,1],
S2 = {0} union [1/17,1/9] union [16/17,1],
S3 = {0} union [2/17,10/81] union [15/17,8/9] union [152/153,1].
~~~

All intervals are closed on the circle, so 0 and 1 are identified. The
scale changes with k; these are not merely nested windows on the same real.
The proof derives them from nonadjacent prefixes e, their rational sums
P_e=sum e_j*(8/9)^j and residues R_e modulo 8^k. Their component intervals
before circle projection are

\[
 \left[(R_e-P_e-(8/9)^kU_e)/8^k,\ (R_e-P_e)/8^k\right],
\]

where U_e=81/17 or 72/17 according as the last bit is 0 or 1.

## Finite survivors and correlated counting

For any N, the positive real zeta=8^N satisfies
zeta*(9/8)^t=9^t*8^(N-t) in Z for 0<=t<=N. It therefore survives
all these windows through any prescribed finite horizon. This refutes a
uniform finite extinction time independent of the original. It does not
supply one positive real surviving every time.

There are analogous native finite words: p_H=2*8^H-5 follows f^H.
These are different originals as H changes. They cannot be used as
successive returns on one original bank.

For a native finite word of weight h, truncate the tail to zero and set
xi_h=z_0-P_h. Its scaled projection satisfies S_k for every
0<=t<h-k. This weaker final range retains the last native parity
boundary correctly. On all 4179 nonempty words of weight at most 16,
the projection tests perform respectively 55955,51777,47601 checks for
k=1,2,3 and exclude no words. Multiplying source counts by window measure
would count the same compatibility twice; a separate correlation estimate
would be needed.

An anchored interval calculation keeps the same initial band [1,X] and
uses I_next=(9/8)I intersect (Z+S_k), with I denoting current images.
Its exact finite outcomes are:

| Window | X | First empty time | Maximum interval count |
| --- | --- | --- | --- |
| S1 | 72 | 13 | 80 |
| S1 | 5184 | 21 | 5831 |
| S2 | 72 | 4 | 143 |
| S2 | 5184 | 7 | 10367 |
| S3 | 72 | 5 | 214 |
| S3 | 5184 | 8 | 15550 |

Every row has an exact rational last survivor, regenerated and checked at
all earlier times and at its first failure. These bounded-band exclusions
do not supply induction over unbounded original height.

## Local digit propagation and its failed closure

In base 72, define

\[
 g_{p,q}(a,b)=p(a\bmod q)+\lfloor b/q\rfloor,
 \quad F_{p,q}(a,b,c)=g_{p,q}(g_{p,q}(a,b),g_{p,q}(b,c)).
\]

The rule F_(9,8) represents multiplication by 9/8, with inverse
F_(8,9). To see this directly, let B=pq and write a digit
d_i=q*u_i+v_i at weight B^(-i). Multiplication by p contributes
B*u_i+p*v_i, so its digit at position i is p*v_i+u_(i+1), exactly
g_(p,q)(d_i,d_(i+1)). This lies between 0 and B-1 and requires no
further carry. Applying this rule twice multiplies by p^2. Dividing by
B shifts the position once, giving the displayed three-neighbor rule
and multiplier p^2/B=p/q. The canonical floor-defined expansion is
used throughout. The code checks 426 positions against exact rational
base-72 expansions. No outside cellular-automaton exclusion theorem is
used as a premise.

If u,v,w are temporal digits at one position and a is the left neighbor
at the middle time, then

~~~text
r8 = floor(w/9)-floor(v/8) mod 8,
r9 = floor(v/9)-floor(u/8) mod 9,
a  = r8+8*((r8-r9) mod 9).
~~~

The forward outer carry is at most 8 and the inverse outer carry at most
7, proving both congruences and their unique Chinese remainder solution.
All 72^3 spatial triples yield 14400 feasible temporal triples, on which
the reconstruction is checked exhaustively.

Retaining only first fractional digits whose closed cells meet S_k gives
successive left-alphabet sizes

| Window | Sizes |
| --- | --- |
| S1 | 40,66,72,72 |
| S2 | 11,8,48,72,72 |
| S3 | 5,16,72,72 |

Thus a shrinking-alphabet induction fails. In S3, the initial alphabet
is {0,8,63,64,71}; the feasible temporal triple (0,64,63), with right
digit 0, reconstructs left digit 7 outside that alphabet.

Keeping full temporal correlations and the actual reconstructed right
neighbors does not repair that projection. For S2 the left alphabet
sizes at word lengths 1,3,5,7,9 are 11,8,32,62,72. For S3 the sizes at
lengths 1,3,5,7 are 5,16,68,72. The complete final computed levels have
507339 words of length 11 and 208885 words of length 13, respectively;
further growth is censored. These are necessary finite local constraints,
not assertions of a bi-infinite extension or a positive-real survivor.

## Exact arithmetic-period repair

For a fixed window S_k, define the same-original finite survivor set

\[
 P_{k,t}=\{\zeta\ge0:\{\zeta(9/8)^s\}\in S_k,\ 0\le s\le t\}.
\]

Its source period is 8^t, since adding 8^t changes every tested power
by an integer. Let

\[
 I_{k,t}=(9/8)^t(P_{k,t}\cap[0,8^t]).
\]

Then I_(k,0)=S_k and the exact recurrence is

\[
 I_{k,t+1}=(\mathbb Z+S_k)\cap
       \bigcup_{a=0}^7\frac98(I_{k,t}+a9^t).
\]

The eight lifts cover the next source period, and intersection imposes
one additional time condition. Closed endpoints and isolated points are
retained. This is a full arithmetic period, not a finite height sample.
It still describes only finite time.

Let lambda_(k,t) be the least positive source in P_(k,t). Zero is isolated
by the positive gap immediately to its right in S2 and S3. The minima
are nondecreasing and are exactly the least positive endpoints of I_(k,t)
multiplied by (8/9)^t. Absence of a positive-real infinite survivor is
equivalent to lambda_(k,t) tending to infinity. Indeed a survivor bounds
all minima; conversely bounded minima converge to a positive limit, which
belongs to every fixed closed P_(k,s). This is an exact reformulation,
not a proof of its unboundedness.

The complete computation through time 16 has 81775 intervals for S2
and 6766 for S3. Some exact least sources are

~~~text
lambda_(2,0)=...=lambda_(2,5)=1/17,
lambda_(2,10)=...=lambda_(2,13)=106048576/153,
lambda_(2,14)=...=lambda_(2,16)=4026634689/17,
lambda_(3,16)=16408841860673216582493667328/283512088894331673.
~~~

Each minimum is checked against every original time constraint. A second
implementation intersects pullbacks in source coordinates and agrees on
both counts and minima for both windows through time 4; it also checks
each interval's endpoints and midpoint. The plateau 106048576/153 survives
times 0 through 13 and fails at 14. Thus strict per-step growth, or a
fixed growth factor greater than one at every step, is false. Growth on
selected blocks or unbounded growth without a rate remains open.

The full windows also test the earlier spatial projection exactly. At
t=2d the leftmost reconstructed digit is

\[
 \left\lfloor72^{1-d}\zeta(9/8)^d\right\rfloor\bmod72
 =\left\lfloor\frac{72}{81^d}\,\text{current image}\right\rfloor\bmod72.
\]

Every digit 0,...,71 occurs among exact positive finite survivors at d=4
for S2 and d=5 for S3. The witnesses retain their complete histories and
are checked against ordinary base-72 digit extraction. Digit zero can use
zeta=8^(2d). The coarse alphabet failure is therefore not solely due to
discarding the fractional part. These finite witnesses still do not give
one positive original surviving every time.

## Remaining input and relation to whole-orbit payment

The unrefuted construction seeks a source-sensitive boundary estimate
that forces lambda_(3,t) to infinity. The local identity, temporal
correlations, exact finite intervals and shrinking widths do not give
that estimate. A larger finite table alone would leave the open link
unchanged. A rate strong enough to recover MC2 would be additional work;
qualitative mixed termination already requires the open exclusion.

Even solving it would leave the
[[research/models_computation/annular_gluing/coupled_payment/continuation_clock|post-exit continuation clock]]
unpaid. GE_bin leaves the f/g language within the first two blocks and
has its own positive-integer exclusion obligation. The original-dependent
all-prefix bank remains C-equivalent, with no logarithmic restriction
imposed on its possible size.

For 3n-1 the mixed f cycle through 5 has shifted z=0, which is outside
the positive-real target. The native-five motif multipliers differ and
no skip-free property is assumed. Arbitrary bi-infinite cellular patterns
may have nonzero digits arbitrarily far left; a finite positive real must
have a zero left tail at every fixed time. Keeping that boundary and the
one positive-real original is essential to the proposed exclusion.
