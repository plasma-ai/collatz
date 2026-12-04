---
name: research/record_depth_duality/shadow_repairs
desc: |
  Fixed-shadow good times under pointwise growth, native divisibility for expanding powers, and the open signed-defect extension to arbitrary FAST words.
tags: []
sources: []
created: 2026-10-28T06:00:00Z
updated: 2026-10-28T06:00:00Z
---

# research/record_depth_duality/shadow_repairs

***

These are author-recorded repairs of the
[[research/record_depth_duality/fast_shadow|single-shadow FAST interface]],
not a proof of boundedness. No new independent tier is claimed.

## A sufficient infinite good-time condition

Put S_n=log2 P_n and b=log2(3/2). If r=liminf S_n/n>0, then for
each0<u<r a lower density at least(r-u)/(b-u) of indices j satisfies

    S_(j+h)-S_j>=u h for every h>=0.              (CONE)

At those indices the same infinite shadow obeys

    1<epsilon_j<=1/[3(1-2^(-u))].                (GLOBAL-GOOD)

For the proof, f_n=S_n-un tends to infinity, so m_n=min_(h>=n)f_h
exists. Positive increases of this nondecreasing sequence occur only at
m_n=f_n, which gives CONE, and each increase is at most b-u.
Also m_n>=(r-u-o(1))n. Telescoping proves the density, and
epsilon_j=(1/3)sum_(h>=0)b_(j+h)P_j/P_(j+h) proves the geometric bound.
The strict lower bound uses the integer argument in the shadow account.
TAIL identifies r with the pointwise lower growth rate of the orbit.
FAST only bounds the running maximum, so this is an extra hypothesis.

## Finite good times do not uniformly survive the limit

For the symbolic word1^h 0^h (110)^infinity, all j<h are good up to the
first endpoint h at u=1/2. Their finite errors are

    epsilon_j^h=1-(2/3)^(h-j)<1.

Pulling back the exact periodic shadow5,7,10 instead gives

    epsilon_j=1+(2/3)^(h-j)(5*2^h-1).

The latter grows without bound even at j=0 as h increases. The series
converges and the eventual pointwise rate is positive. Thus existence
of Theta alone gives no uniform estimate for P_j(Theta-Theta_h) on
finite good times. Every finite prefix has positive native lifts; the
infinite eventually periodic plus-three word forces a negative rational
source, so it is not a positive-integer counterexample.

A single oscillating symbolic word separates FAST from CONE even with
a convergent shadow and the power-tail bound. For k>=1 append h_k=2^(k+6)
odd letters and then enough even letters to put S in
[(k+1)^2,(k+1)^2+1). The even length is floor(S_peak)-(k+1)^2>0.
At block k>=2 the entering S lies in[k^2,k^2+1). Writing b=log2(3/2),
the peak height, peak time and next catch-up time are respectively
b h_k+O(k^2), (b+2)h_k+O(k^2) and (2b+3)h_k+O(k^2). Therefore

    Gamma=b/(b+2), lambda=b/(2b+3)>0,
    liminf S_n/n=0.

For every u>0, S_n-un tends to minus infinity along troughs, so there
are no global cone indices. But the half-open ascent contributes less
than3/P_start to sum1/P, and its descent less than1/P_end. The trough
multipliers grow as2^(k^2), making the sum finite. From any fixed positive
real initial value the formal affine trajectory tends to infinity and
has finite Theta. Geometric tails and the successive trough ratio at
least8 give relative error O(1/m(n)), where m is its real future minimum;
in particular the weaker TAIL estimate is compatible with it.

This is a symbolic obstruction to the weaker analytic passage, not a
divergent positive integer. The next argument explicitly rules out its
ordinary-integer realization. At the midpoint of each of its first six
tested ascents the finite error is below1, while one future odd term
already exceeds2^(h_k/8) in the infinite error.

## Exact expanding repetitions have an integer price

Let a block w of length ell and k odd inputs have
T_w(x)=(p x+C)/q, where p=3^k, q=2^ell, p>q, and C>0. Put D=p-q.
If one positive integer literally reads w^a, then

    q^a | Dx+C, hence Dx+C>=q^a.                 (POWER)

Indeed D T_w(y)+C=(p/q)(Dy+C), so
q^a(D T_w^a(x)+C)=p^a(Dx+C). The endpoint is integral, p is odd,
and Dx+C is positive. All intermediate guards remain in the hypothesis.

For w=1, POWER is2^a | x+1. In the oscillating construction an integer
at block k's entrance would have x<Theta*2^(k^2+1), but x+1>=2^(h_k).
This is impossible for all large k. Replacing the long ascent by a long
power of any fixed expanding word has the same problem; w=110 gives
8^a | x+5. No theorem makes an arbitrary FAST word contain powers long
enough relative to its original entering integer.

The proof works for plus-five as well. For minus-three its charge is
Dx-C, which may vanish: w=110 and x=5 give the native cycle5,7,10,5.
Thus this generic argument preserves cycles and supplies no
coefficient-three FAST exclusion.

## Ordered defects retain the unpriced information

Take consecutive literal blocks of the same length ell and odd count k,
with common p/q>1 but different numerators C_j. Keep C_0 as reference,
D=p-q and Y_j=D x_(j ell)+C_0. Then

    q Y_(j+1)=p Y_j+D(C_j-C_0),
    q^a Y_a=p^a Y_0
          +D sum_(j<a)p^(a-1-j)q^j(C_j-C_0).     (F-DEF)

The original source Y_0 does not change. Distinct parity words with
fixed k have distinct C_j modulo q by the parity bijection. If j is
the first block different from the reference, then

    nu_2(Y_0)=j ell+nu_2(C_j-C_0)<(j+1)ell.       (F-FIRST)

The first nonzero term has exactly that valuation; later terms and the
terminal term have larger valuation, and D,p are odd. This prices the
initial exact repetition only. Later signed differences can refund
divisibility, and arbitrary FAST words need not have equal odd counts
in one fixed partition. Their cumulative price and a coverage theorem
are open. This is a forward original-orbit version of the
[[research/record_depth_duality/annular_cycles/correction_memory|native signed-defect interface]],
not a reduction of the whole problem to a proved bound.

## Exact tests and remaining input

The [[research/record_depth_duality/evidence/_index|shared evidence]]
checks the formulas on four finite-tail examples, six oscillating blocks,
positive finite lifts for both signs of three and plus-five,620 expanding
power cases and95 ordered-defect cases. Periodic shadows110 at three
and10 at five test the global cone inequality by one exact period.
These checks use exact integers and fractions and do not infer infinite
positive realization from varying finite sources.

The next mathematical input is an original-integer bound for the ordered
nonperiodic defects, together with coverage. Positive lower pointwise
growth supplies good times for one Theta, but their bounded error still
obeys the height-minus-one floor. Neither the signed-defect formula nor
that selection excludes an arbitrary FAST orbit.
