---
name: research/models_computation/tao_power_rate/quotient_core_bounds
title: "Actual quotient cores and endpoint-preserving restarts"
desc: "An exact hypergeometric restart narrows the actual growing-core question; finite certificates and a gauge obstruction leave its uniform rate open."
tags: []
sources: []
created: "2026-10-25T02:00:00Z"
updated: 2026-12-04T03:37:29Z
---

# Actual quotient cores and endpoint-preserving restarts

***

The target is an exponential coefficient bound for the actual growing
quotient cores after the overlapping entries of L1179. Such a bound controls
the complex expectation on that event; it is not alone a proof of global
mixing or the power-density target. All implications and obstructions here
are author-recorded, without independent review.

The [[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/_index|shadow-return counterexample]]
rules out a local shadow-only renewal price. It does not concern this exact
quotient-core family. The remaining alternatives are a whole-chain marked
estimate or actual complex cancellation, retaining the common frequency.

## Actual first crossing

Use L1179's E=7 family and the notation of
[[research/models_computation/tao_power_rate/overlap_continuation|the exact overlap continuation]]:

    L=6M-4, H=2L+2-E, eta0=2^k u_M,
    a=(4 sigma-2)/3, b=(2-sigma)/3, sigma=log_2 3,
    k=aL+O_E(1), log_2 u_M=bL+O_E(1).

All uniform-in-M hypotheses below range over sufficiently large M. The
explicit formula also defines each member used in the finite tests.

Let B have distribution Bin(k,1/2). The exact crossing identity of L1161
and its absolute coefficient bound give

    sup_tau |Phi_L(eta0,tau)|
      <= P(B>=L) + E[1_(B<L) sup_tau |Phi_(L-B)(u_M,tau)|].      (A1)

**Proved.** No independence of different core coefficients is used here.
The conditional tail on the overlap event is the uniform composition
with L letters and height H. Fourier inversion divides an all-twist
bound by p_(L,H), whose reciprocal is polynomial in L. Thus exponential
decay in A1 gives exponential decay of that conditional *complex*
expectation. It does not bound the positive white-point majorant or the
complement of the overlap event.

## Any rate for the restricted all-twist estimate is sufficient

Suppose the family-specific bound

    sup_tau |Phi_r(u_M,tau)| <= C rho^r
    for every M and 1<=r<=L_M, with rho<1                         (QC0)

holds. Increasing rho preserves it. For

    g(rho)=(1-a)log rho+a log((1+rho)/2),
    g'(rho)=(rho-(a-1))/(rho(1+rho)),

we have g(1)=0 and g(rho)<0 on [a-1,1). Take a weakened rho in that
interval. A1 is then at most

    P(B>=L) + C rho^L ((1+rho)/(2rho))^k = O(exp(-cL)).

The cold term is exponential since a<2. Therefore **QC0 at any positive rate suffices.** It does not prove that
QC with a factor u_M^kappa implies QC0 for all r. That stronger conversion
was not established. QC satisfying the exponent condition P5 in the
[[research/models_computation/tao_power_rate/overlap_continuation|overlap continuation]]
and QC0 are alternative sufficient inputs for the same conditional conclusion.

## A sufficient all-twist band

Put c0=1-a/2=2b>0. Fix 0<delta<c0. It is enough to prove some C,gamma>0
such that

    sup_tau |Phi_r(u_M,tau)| <= C exp(-gamma r)
    whenever |r-(L-k/2)|<=delta L.                              (CB_delta)

Indeed, in this band r>=(c0-delta)L-O_E(1), while Hoeffding gives

    P(|B-k/2|>delta L) <= 2 exp(-2 delta^2 L^2/k).

Use the bound 1 outside the band, including the cold event. A1 is
exponentially small, with any exponent strictly smaller than

    min(gamma(c0-delta), 2 delta^2/a).

This is a proved repair and a sufficient supplier; it is not asserted
equivalent to QC0 or necessary for the conditional complex estimate.

In this band the ordinary-core exponent lies, up to O_E(1/L), between

    b/(c0+delta) and b/(c0-delta).

The central exponent is exactly 1/2. This requires a fixed neighborhood
on **both sides** of 1/2. A bound only for u<=2^(r/2+O(1)) does not
control the lower half of the central binomial depths. An O(sqrt L) band
has a constant-order tail, and a general o(L) band has no fixed positive
large-deviation exponent. Consequently a numerical list of small cores
at a few depths cannot supply this band estimate.

**Open input.** CB_delta for the actual u_M, for any fixed delta>0 small
enough, is unproved here. It is a narrower adequate task than QC0 for all
r, but still an asymptotic all-twist bound for a growing arithmetic family.


## Keep the final height

The [[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/_index|fixed-height restart]]
improves the conditional interface. Put h=H-k and
r_bar=L-k(L-1)/(H-1). Its cut-set bijection and hypergeometric tail give P7-P8
in that proof. For reference the original and residual coefficients use the
negative-character convention c_r(h;v)=E[e(-v X_r/3^r);A_r=h].

For the actual family,

    h/L -> 2-a=2c0,       r_bar/L -> c0,
    r_bar-(L-k/2)=O_E(1), log_2(u_M)=h/4+O_E(1).

Therefore the following new sufficient input, for some fixed
0<delta<c0 and C,gamma>0, gives exponential decay in P7:

    |f^-_(r,h_M)(u_M)| <= C exp(-gamma r)
    for every M and |r-r_bar_M|<=delta L_M.                    (FH_delta)

The proof uses P8 outside the band and the bound inside it. Any exponent
strictly below min(gamma(c0-delta),2delta^2/a) is valid after changing the
constant. All finitely many small M can be absorbed in that constant.

**Exact remaining input:** FH_delta is open. P6-P8 do not prove it, and
finite checks of it do not supply its quantifier over M. FH_delta is a
sufficient single-height question; no equivalence with QC0, necessity
for the conditional conclusion, or strict separation is asserted.


## Finite actual tests

The [[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/finite_bounds|finite coefficient bounds]]
cover full remaining-height bands for M=10,20,40,80,160,320, with 225
depths, and 59 all-twist pairs. The last two all-twist sets contain only
their endpoints and center. Their exact enclosures do not supply a uniform
estimate in M. A square-root-width apex census is also available:

`evidence/util/apices.py` under L1181 makes the paired-coordinate check
explicit. For each M in {10,20,30,40,60,80,100}, use

    theta(j,l)=eta0 2^(1-l)/3^(L-2j+2),
    l>k+1, |l-floor(2jH/L)|<=3 isqrt(L)+1,

and the positive-composition feasibility inequalities for a marked pair.
At every black point the actual top is recovered by dividing its centered
integer residue by its largest power of two. The leftmost column is
recovered from the three-adic valuation of
eta0-2^(top-1)*(odd centered residue), using the full frequency. Blackness,
apex identification and integer depth floors use exact arithmetic.

| M | L | candidate points | distinct apices | greatest floor of actual triangle depth | greatest remaining rise to its top |
|---:|---:|---:|---:|---:|---:|
| 10 | 56 | 357 | 1 | 0 | 0 |
| 20 | 116 | 949 | 6 | 7 | 7 |
| 30 | 176 | 1797 | 12 | 2 | 2 |
| 40 | 236 | 2762 | 18 | 3 | 3 |
| 60 | 356 | 5030 | 27 | 10 | 10 |
| 80 | 476 | 7829 | 47 | 6 | 6 |
| 100 | 596 | 11218 | 89 | 7 | 7 |

These are finite facts about the stated bands, not asymptotic estimates or
coverage of all possible continuations. In particular, an O(sqrt L) band
cannot be discarded at exponentially small cost. Both inside-shadow and
beyond-shadow apices occur in these samples. No new long trap for the
specific u_M was found in these bands.

**Open.** Uniform exponential decay of the actual after-top marked tail
or CB_delta remains unknown. Neither is proved equivalent to the other.
In particular, controlling deep apices beyond the shadow is not the sole
unresolved part of QC0.


## The positive stopped kernel

The fixed-height law must also be retained after stopping. For an even
number r of remaining letters and total remaining height h, its first-pair
transition has exact probability

    p_(r,h)(b)=(b-1) C(h-b-1,r-3)/C(h-1,r-1),
    2<=b<=h-(r-2),                                           (A9)

with the deterministic last-pair case treated separately. Let Z_(r,h)(eta)
be the expectation of exp(-cW) for the actual marked process. Then

    Z_(r,h)(eta)
      = sum_b p_(r,h)(b)
          exp(-c 1_(b=3) 1_(|centered(eta 2^(1-b)/3^r)|>epsilon))
          Z_(r-2,h-b)(eta 2^(-b) mod 3^(r-2)).                 (A10)

The endpoint is Z_(0,0)=1. This is an exact positive recursion, including
the endpoint conditioning and inherited frequency. Stopping and grouping
its paths at top crossings is legitimate, but introduces no uniform
contraction. For a prefix of pair sums b_1,...,b_j with sum l, its weight
is exactly

    [prod_i(b_i-1)] C(h-l-1,r-2j-1)/C(h-1,r-1).

For a terminal prefix the weight is prod_i(b_i-1)/C(h-1,r-1) when l=h,
and zero otherwise; the displayed binomial formula concerns a nonempty
remainder. Thus after a stopped prefix the remainder has its *remaining* height
fiber, not the unconditional iid law or the original height weights.
A pointwise local CLT bound on an unstopped bridge cannot silently
replace this weight after low-white survival conditioning.

**Proved link:** the displayed recursion and its stopped composition.
**False repair:** shadow-only per-excursion contraction, by L1180.
**Open repair:** a whole-chain estimate for A10, or a superharmonic
bound retaining the cumulative arithmetic/core state and exact fiber
weights. No such bound is supplied here. The kernel is the exact place
where a future proposed renewal proof must produce an inequality.


## Column cancellation and the alternating gauge

The following uses the exact doubling identity and column rule from
[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_proof|the ordinary-core bridge]].
In P16 below, the coefficient form of the L1181 restart is stated explicitly.

Consider using the fixed-height column rule of L1161 in P6.
This can be made quantitative for one summation by parts. It does not
yield an exponential estimate.

Write beta=2^k u/3^L and define

    F(S)=sum_(j=1)^B 3^(j-1)2^(-s_j),
    P_B=E exp(-2 pi i beta F(S)),
    alpha_r=2^(-k)binom(k,L-r) P_(L-r),

with alpha_r=0 outside its allowed range. The coefficient version of P6 is

    c_L(H;2^k u)=sum_r alpha_r c_r(h;u).                       (P16)

For the actual family beta stays bounded (in fact it tends to 9/2048).
There is a useful quantitative prefix estimate. Couple a uniform
B-subset S of {1,...,k} to a uniform (B+1)-subset by adding a uniformly
chosen missing t. The marginal t is uniform on {1,...,k}; conditional on
t, S is uniform among B-subsets avoiding t. The increase of F is exactly

    Delta F=3^(#{s in S:s<t})2^(-t)
         +2 sum_(s in S,s>t) 3^(#{v in S:v<=s}-1)2^(-s).       (P17)

Take zeta=1/2. Subadditivity of x^zeta and factorial moments of sampling
without replacement give, with p=B/(k-1),

    E[3^(zeta J)] <= (1+p(3^zeta-1))^m

for the number J of chosen sites among any m available sites. Consequently

    E[(Delta F)^zeta | t] <= C lambda^t,
    lambda=2^(-zeta)(1+p(3^zeta-1)) < 1

uniformly when p<=8/15. The elementary inequality
(7+8 sqrt(3))/15<sqrt(2) checks the last strict inequality.
Since |e(x)-e(y)|<=C|x-y|^zeta, averaging t proves

    |P_(B+1)-P_B| <= C beta^zeta/k                            (P18)

in a fixed neighborhood of B=k/2, for all sufficiently large k.
Thus the needed first prefix-smoothness estimate is proved, rather than
assumed. Its constants need not be small.

Let E_r=e(-u(1-3^(-r))/4). The first doubling identity gives exactly

    c_r(h;u)/E_r=(b_r-b_(r-1))/2,
    b_r=c_r(h-1;u/2)/E_r.

For h>=2 there is no endpoint term, and P16 becomes

    c_L(H;2^k u)
       = (1/2) sum_r (alpha_r E_r-alpha_(r+1)E_(r+1)) b_r.      (P19)

Write m_B=2^(-k)binom(k,B). Elementary mode and ratio estimates give
max m_B=O(k^(-1/2)) and max |m_(B+1)-m_B|=O(k^(-1)). For k=2v,
induction gives m_v<=1/sqrt(3v+1), and the product of successive ratios
gives m_(v+j)<=m_v exp(-j^2/k). Combining that with
m_(B+1)/m_B=(k-B)/(B+1) proves the difference bound; an odd-k row is
the average of two shifts of the preceding even-k row. Outside a fixed
relative central range these masses are exponentially small.
Combining this fact with P18 gives max |Delta alpha|=O(k^(-1)).
In that range r is a fixed positive fraction of L and u/3^r is
exponentially small, so the same bound holds for Delta(alpha E).
Also sum_r |c_r(h-1;u/2)|<=sum_r p_r(h-1)=1/2.
Therefore P19 is O(L^(-1)). Induction also gives
4^(-v)binom(2v,v)>=1/(2sqrt(v)) for v>=1. The fixed-E shift from the
central coefficient changes it by a factor bounded below, so
p_L(H)>=c_E L^(-1/2). Dividing by this probability gives

    |f^-_(L,H)(2^k u_M)|=O_E(L^(-1/2)).                       (P20)

This is only a checked one-step estimate. It supplies one inverse power
of L, not the missing exponential input, and is not claimed as progress
on the power win. Its role is to test whether smooth repeated differences
could produce the missing exponential gain.

Small adjacent gauge differences after the second halving are false,
including along the actual family. For any odd u set

    Q_r(u/4)=product_(j=1)^r [-e(-(u/4)/3^j)].

An exact evaluation gives

    Q_r(u/4)=a_r e(-u(1-3^(-r))/8),
    a_r=1 for r even, and i^u for r odd.                       (P21)

To verify it, the representative of u/4 has numerator u+t_j 3^j,
where t_j=-u 3^(-j) mod 4. The signs in the product alternate with j;
each consecutive pair has product one, leaving i^u at odd r. Summing
the ordinary u/(4*3^j) terms supplies the displayed smooth phase.

Thus the ratio R_r=Q_r(u/4)/E_r is

    R_r=a_r e(u(1-3^(-r))/8),
    R_(r+1)/R_r=(a_(r+1)/a_r) e(u/(4*3^(r+1))).              (P22)

As u/3^r tends to zero, |R_(r+1)-R_r| tends to sqrt(2), not zero.
For the actual cores this convergence is uniform on sufficiently narrow
fixed central bands, including delta=3/100, as M tends to infinity.
A second summation by parts
therefore contains a term of the size of the FIRST weight difference,
not automatically its second difference. Even u=1 gives an explicit
counterexample to the alleged small adjacent gauge difference.

This refutes the proposed automatic repeated-smoothness argument. It
does not refute cancellation of these oscillating terms against the
actual coefficients. That correlation is a new quantitative input, not
an output of the column identity. The L1163 countermodel already warns
that a column identity and a probability envelope alone supply no
exponential decay. Using a finite phase period or a local block norm
does not fill the gap uniformly through linearly many halvings; the
actual resulting weighted coefficient sums remain unbounded here.

**Consequence.** Retain P6 as the narrower actual endpoint problem and
P9 as its efficient finite evaluator. The prefix coupling repairs the
first smoothness step, but the next gauge already carries a nonvanishing
alternating phase. An asymptotic repair must control that actual phase
correlation, or supply FH_delta/CB_delta by another mechanism. Numerical
contraction in finitely many rows is not an invariant class of rows and
cannot justify an induction to all M. No uniform invariant class or contraction is established here.


## Remaining route and controls

The narrow conditional supplier FH_delta remains open. A repair of the
column argument must exploit the oscillating gauges against the actual
coefficient rows; smooth weights and column sums alone do not do so.
Alternatively, the positive kernel needs a bound for its entire compatible
chain. No new uniform inequality for either operator is established.

A third mechanism for FH_delta is a kernel for the carry across a late
cut. Take a uniform composition of height h, cut it at the first index j
with A_j>=h-w, where w=floor(h/4), and compare the joint law of j, A_j,
the dyadic carry at the cut and the remaining composition with the
product of its marginals. Its first test is the exact enumeration for
h<=18. The test was recorded when the route was planned. It is not
derived or carried out here. The carry is not defined beyond this
description; in A10 a prefix of height b hands the remainder the
frequency eta 2^(-b), which is the natural reading with b=A_j.
Independence of the two sides of the cut is not a premise: after a cut
the remainder has its remaining height fiber, as the stopped kernel
above shows. A product law at small h would also say nothing uniform
in M.

Negation conjugates all coefficients, preserving the 3x-1 control. The
favorable crossing parameters use log_2(3)<2; base five loses that drift.
These are finite positive words and ordinary integer residues, with no
single-orbit conclusion. A power-rate proof still needs the global joint
estimate consumed by L1150, not only this event-specific continuation.
