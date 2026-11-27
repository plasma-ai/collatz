---
name: research/spine_potential/adjacent_pair_trace/annular_payment
desc: "Exact original-annulus valuation centering and floor sums; failed bounded and cross-run payments, with the all-time arithmetic estimate open."
tags: []
sources: []
created: 2026-10-24T18:54:49Z
updated: 2026-10-24T21:03:34Z
---

# research/spine_potential/adjacent_pair_trace/annular_payment

[[research/spine_potential/adjacent_pair_trace/_index|..]]

[[research/spine_potential/adjacent_pair_trace/annular_payment/evidence/_index|evidence/]]: Exact residual rows, finite-cell floors with full tails, signed congruence collection, and periodic controls for the annular payment argument.

[[research/spine_potential/adjacent_pair_trace/annular_payment/seed_arithmetic|seed_arithmetic]]: Same-seed evaluation lattices and their ideal powers have explicit indices but do not force a short polynomial to be nonzero at the seed.

***

This is an author-recorded argument and failed supplier test for the
[[research/spine_potential/adjacent_pair_trace/quadratic_trace|actual adjacent-pair trace]].
Its exact identities and counterexamples do not prove convergence. A
conditional Haar mean is always distinguished from the unchanged counting
measure on one finite interval of positive integers.

The [seed-arithmetic test](seed_arithmetic.md) proves that the full
adjacent-endpoint evaluation lattice carries one seed congruence.
Its ideal powers have larger indices but retain short polynomials
vanishing at the actual seed. Restricted word-dependent images and
positive cones remain outside that obstruction.

## Whole-conjecture implication and the missing estimate

Let `T(x)=x/2` for even `x` and `(3x+1)/2` for odd `x`. For a fixed
`N=2^k`, give each original adjacent pair `(n,n+1)`, `N<=n<2N`, mass
`1/N`. Write `X_t=T^t(n)`, `Y_t=T^t(n+1)`,
`z_t=(X_t mod 2)-(Y_t mod 2)`, and let `d_t` be the difference of their
odd counts before time `t`. Thus `d_0=0` and `d_(t+1)=d_t+z_t`.
Put `E_N(H)=mean d_H^2`, `p_N(t)=mean z_t^2<=1` and
`Gamma_N(t)=mean d_t z_t`. Exactly,

    E_N(H)=sum_(t<H) p_N(t)+2 sum_(t<H) Gamma_N(t).       (1)

If a least bad positive integer `b` exists, every entry of its orbit is
at least 3. Each odd multiplier is at most `5/3`, whence
`A_H(b)>=tau H-O_b(1)`, where `tau=log(2)/log(10/3)>1/2`.
Its good neighbor has `A_H(b-1)=H/2+O_b(1)`. One fixed dyadic interval
containing `b-1` therefore has `liminf E_N(H)/H^2>0`. Any subquadratic
bound on these original-interval energies would contradict it. This is
where one positive integer and well-ordering enter, rather than a family
of residues or a density.

The valuation correction in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|arithmetic-correction argument]]
uses

    a(x)=v2(x+1),
    b(x)=0 if x is odd, v2(x/2+1) if x is even,
    r_t=a(X_t)-a(Y_t),   w_t=b(X_t)-b(Y_t),
    D_t=d_t+r_t,        Q_t=D_t^2+r_t^2 >= d_t^2/2.

Directly, `a(Tx)-a(x)=-(x mod 2)+b(x)`, so
`r_(t+1)=r_t-z_t+w_t` and `D_(t+1)=D_t+w_t`. The exact increment is

    Q_(t+1)-Q_t=z_t^2+R_t,
    R_t=2(d_t+2r_t)w_t+2w_t^2-2w_t z_t-2r_t z_t.       (2)

For `N=2^k>=2`, `Q_N(0)=12-8/N`: each interior odd endpoint
is counted twice, giving
`Q_N(0)=4 sum_(j=1)^(k-1) j^2/2^(j+1)+4(k+1)^2/2^k`.
For `N=1` it is 2. A linear upper bound
for the cumulative average of `R_t` would suffice. Its existence for
every fixed `N` is equivalent to convergence, since convergence bounds
`d_H,r_H` on every finite original interval. It is not a weaker keystone.
The proposed unit-slope estimate `Q_N(H)<=Q_N(0)+H` remains open here.

## Two residual generations

For each individual endpoint, `b(x)b(Tx)=0`: a positive reset makes the
next endpoint odd. Consequently

    w_t w_(t+1)=-b(X_t)b(Y_(t+1))-b(Y_t)b(X_(t+1))<=0.  (3)

This useful sign does not control all the terms in (2).
For an original even input `n=2m`, write `m+1=2^a u` with `u` odd.
After its first step the pair is `(m,3m+2)` with `d=-1`. After `a`
common odd steps, one common even step and one mismatch, there are two
possibilities. If `3^a u=3 mod 4`, the endpoints merge with `d=0`.
If `3^a u=1 mod 4`, the residual state at time `a+3` is

    (X,Y,d)=(z,9z+2,-2),     z=(3^a u-1)/4.            (4)

These statements follow by iterating `x+1 -> 3(x+1)/2` on the odd run.
Writing `epsilon_a=1` for even `a` and 3 for odd `a`, the surviving
original inputs are exactly

    n=c_a+2^(a+3)j,       c_a=2^(a+1)epsilon_a-2,
    z=3^a j+(3^a epsilon_a-1)/4.

Their number in the original interval is

    floor((2N-1-c_a)/2^(a+3))-floor((N-1-c_a)/2^(a+3)).

Each still has weight `1/N`. Odd starts, incomplete blocks and merges
remain in the original time-H accounting; these residual classes are
not renormalized.

Two further steps from (4), with `z=4v+c`, give exactly:

| c | X | Y | d |
| --- | --- | --- | --- |
| 0 | v | 27v+2 | -3 |
| 1 | 3v+1 | 81v+26 | -3 |
| 2 | 3v+2 | 9v+5 | -1 |
| 3 | 9v+8 | 27v+22 | -1 |

Each row has one mismatch in these two steps. The distinction between
the reference geometric distribution of `v` and the actual finite
arithmetic progression in (4) is essential.

## Bounded conditional centering

On a time-t prefix cell `n=u+2^t j`, the two endpoints have affine forms
`X=alpha*j+x0`, `Y=beta*j+y0`, where `alpha=3^A`, `beta=3^B` and
`d=A-B`. This also covers `u=2^t-1`: use `y0=T^t(u+1)` before adding
the common free variable. Define

    h=v2(alpha*(y0+1)-beta*(x0+1)),
    G=12*2^(-h),      Phi=Q-G,                        (5)

with `h=infinity`, `G=0` when the difference is zero.
The two affine valuation poles have separation of valuation `h`.
If `a1=v2(X+1)`, `a2=v2(Y+1)`, either `a1=a2<=h` or
`min(a1,a2)=h`. Hence, for finite `h`,

    r=sum_(ell>=1)(1_(a1>=h+ell)-1_(a2>=h+ell)),
    r^2=sum_(ell>=1)(2ell-1)
                     *(1_(a1>=h+ell)+1_(a2>=h+ell)).  (6)

These follow by expanding the integer difference above the common
valuation; beyond `h` the two events cannot both occur. Under Haar
measure for the remaining free `j`, each event has probability
`2^(-h-ell)`. Therefore

    E_Haar r=0,   E_Haar r^2=6*2^(-h),
    E_Haar Phi=d^2,          Phi>=d^2/2-12.           (7)

Coincident poles give `r=0` away from their common zero; positive actual
endpoints never equal that zero. Formula (7) is conditional centering,
not a martingale or a drift inequality for a fixed original integer.

For (4), `h=1`, `G=6`, and the reference mean of `Q` is 10. The four
rows above have `h=3,0,0,2`. Their mean `G` is `57/8`, and their mean
`d^2` is 5, so the next reference mean `Q` is `97/8`. The increase
`9/8` in `G` accounts for the excess reset cost beyond the one mismatch.
It does not account for a finite interval's boundary discrepancy.

## Exact finite-cell boundary and its tail

Let the remaining free integers of a cell be `j=L,...,L+M-1`. Put

    rho_X(s)=-(x0+1)*alpha^(-1) mod 2^s,
    C_X(s)=floor((L+M-1-rho_X(s))/2^s)
           -floor((L-1-rho_X(s))/2^s),
    epsilon_X(s)=C_X(s)-M/2^s,

and analogously for `Y`. Each discrepancy has absolute value less than
one. Summing (6) and subtracting the complete mean in (7) gives

    sum_cell(Phi-d^2)
      =2 sum_(ell>=1)[(d+2ell-1)epsilon_X(h+ell)
                     +(-d+2ell-1)epsilon_Y(h+ell)].   (8)

If the actual counts vanish for every `ell>J`, the omitted tail in (8)
is exactly

    -4M(2J+3)/2^(h+J).                               (9)

Indeed `sum_(ell>J)(2ell-1)2^(-ell)=(2J+3)2^(-J)`.
One cannot truncate the discrepancy series when the actual counts vanish:
the reference tails still contribute (9).

Let `Lambda_N(H)` be the sum of (8) over occupied time-H cells, divided
by `N`. Then

    Q_N(H)=E_N(H)+G_N(H)+Lambda_N(H).                 (10)

There is a second exact finite-cell identity:

    sum_cell d*z
       =d*((x0 mod 2)-(y0 mod 2))*(-1)^L*(M mod 2).   (11)

It follows because `alpha,beta` are odd, so the difference of their
parities alternates with `j`. For `t<k`, every cell has even `M` and
`Gamma_N(t)=0`. At `t>=k`, every occupied cell is a singleton. No
unexposed random bit remains in that original interval.

For `J=k+H+2`, all actual levels above `J` vanish. Taking absolute
values separately in (8) gives only

    |Lambda_N(H)| <= (4 min(2^H,N)/N)*(HJ+J^2)
                    +4(2J+3)/2^J.                  (12)

The endpoint bound `T^H(n)+1<=2^(k+H+2)` suffices for this choice of
`J`. Bound (12) is quadratic after the original bit horizon. Together
with `|Gamma_N(t)|<=t`, it cannot contradict the least-bad edge.

## The bounded corrected supplier is false

The proposed estimate `Phi_N(H)<=H`, and the stronger estimate
`Phi_N(H)<=Phi_N(0)+H`, are false on actual positive integers. At
`N=16,H=3`, exact iteration gives

    E=9/4,   mean r^2=31/8,   mean d*r=1/16,
    Q=81/8,  G=45/8,         Phi=9/2,   Lambda=9/4.

For direct reproduction, the time-three endpoints for `n=16,...,32` are

    2,20,7,22,8,8,26,80,3,29,10,31,11,11,35,107,4,

and their odd counts are

    0,2,1,2,1,1,2,3,0,2,1,2,1,1,2,3,0.

Other short witnesses are `Phi_8(2)-Phi_8(0)=9/4>2`, and
`Phi_4(6)-Phi_4(4)=53/16>2`. These disprove the stated bounded-correction
suppliers, not the uncentered unit-slope bound or the existence of a larger
annulus-dependent linear constant.

## Cross-time pole collection

For `T_c(x)=(3x+c)/2` on odd inputs and `x/2` on even inputs, with
positive odd `c`, write

    X_t=(3^A_t*n+B_t)/2^t,
    lambda_t=2^t/3^A_t,    pi_t=-(B_t+c*2^t)/3^A_t.

Then `X_t+c=(n-pi_t)/lambda_t` and

    v2(n-pi_t)=t+v2(X_t+c),
    pi_(t+1)=pi_t                  on odd steps,
    pi_(t+1)=pi_t-c*lambda_t       on even steps.      (13)

All poles are negative, fixed during odd runs, and strictly decreasing
at even steps. For the second endpoint use its pole minus one in the
first endpoint's variable.

For `c=1`, a valuation event in (8) is precisely the original-input
congruence `n=u+2^t*rho_X(s) mod 2^(t+s)`. Collect identical congruences
across times with their signed coefficients before estimating them.
At nonterminal times the coefficients are `2d,-2d` at the level-one
X,Y events. At time H they are the two coefficients in (8), together
with the full parent coefficient `-12*2^(-h)`. The parent includes (9).
This yields the exact dictionary identity

    S_N(H):=2 sum_(t<H)Gamma_N(t)+Lambda_N(H)
           =Q_N(H)-G_N(H)-sum_(t<H)p_N(t).            (14)

At `N=16,H=33`, its values are

    2 sum Gamma=41/8,   Lambda=75/4,   S=191/8,
    sum p=231/16,       G=6,          Q=709/16.

The terminal tails sum to `-267/64`. Combining identical nodes changes
the positive/negative charges from `721/8,-265/4` to `459/8,-67/2`.
Thus collection supplies real cancellation, but occupied positive nodes
remain after the bit horizon. This finite observation alone does not
refute an estimate with an unspecified constant.

## The cross-run sign and its proposed linear repair

The same valuation reset formula holds for every positive odd `c`, with
`a_c(x)=v2(x+c)` and the corresponding reset. From `D_(t+1)=D_t+w_t`,
putting `W_H=sum_(t<H)w_t` gives the exact packet identity

    Q_H-Q_0=2r_0 W_H+sum w_t^2
             +2 sum_(s<t)w_s w_t+(r_H^2-r_0^2).       (15)

The lag-one part is nonpositive by (3). General cross-run products are
not: the ordinary `c=1` edge `(18,19)` has endpoint traces
`(18,9,14,7)` and `(19,29,44,22)`, with reset differences `(1,0,3)`.
Its off-diagonal term is 6; its left poles are `-1,-2,-2,-10/3`.
The two positive reset packets are distinct pole births. Initial and
terminal terms could still pay this finite cost.

A generic linear payment from negative-pole motion, positivity, bounded
resets and finitely many temporal lags is also false. For `c=5`, adjacent
starts 2 and 3 enter the cycles `(2,1,4)` and `(19,31,49,76,38)`, of odd
frequencies `1/3` and `3/5`. The second path reaches 19 after five steps.
Both starts and their trajectories are coprime to 5. From time five the
paired state has period 15 and reset word

    (0,1,0,0,-2,0,0,1,0,-3,1,0,0,1,-3).

Its sum is -4 and square sum 26; the preceding reset word is
`(1,0,0,-3,0)`. At `H=5+15m` it follows for every `m>=0` that

    d_H=-4m-2,   r_H=-3,   W_H=-4m-2,
    sum w_t^2=26m+10,
    2 sum_(s<t)w_s w_t=16m^2-10m-6,
    Q_H=(4m+5)^2+9.                                 (16)

In particular `liminf E_2(H)/H^2>=8/225`. Every reset difference is
bounded by 3, so any fixed lag band of width K has absolute contribution
at most `18KH`; removing that band leaves the quadratic growth in (16).
The shared pole and reset identities cannot imply the required linear
payment. Scaling by `1/5` gives positive rational `3x+1` trajectories
(parity is that of the numerator in lowest terms, with odd denominator),
showing exactly where those identities fail to distinguish normalized
integer starts from positive rationals. This control does not refute a
method that uses additional arithmetic specific to `c=1`. The cyclic
`3x-1` and `5x+1` controls in the quadratic-trace argument also persist.

## Remaining gap and post-mortem

[GAP] For every fixed dyadic N, prove
`S_N(H)<=C_N(1+H)` for some finite `C_N` and every H. By (14),
`0<=G<=12` and `p<=1`, this bounds Q linearly and proves convergence by
the least-bad argument. Conversely convergence bounds Q, so it implies
this upper bound. The gap is C-equivalent, not a strictly weaker result.

The attempted tool was exact congruence collection followed by charging
unmatched runs to earlier occurrences of their poles. Collection is valid;
the claimed sign of the unmatched products is false. Extending only to
fixed lag bands or using the shared pole/reset axioms still leaves (16).
Neither failure excludes a nonlocal, integer-specific estimate of (14).
Such an estimate must control coherent different-pole births on one
fixed positive-integer path, with the original finite weights intact.
No such inequality is constructed here. The
[[research/spine_potential/adjacent_pair_trace/actual_clock_repair|regular-initial-budget obstruction]]
and the stated finite-pole exclusions do not exclude arbitrary arithmetic,
full-endpoint or time-dependent corrections.

## Reproduction and standing

From the repository root run
`uv run --no-sync python wiki/research/spine_potential/adjacent_pair_trace/annular_payment/evidence/main.py`.
It checks exact residual transitions, conditional pole separation, complete
finite-cell floor sums including their tails, cross-time collection, actual
integer counterexamples and the finite period proving (16). Its finite
checks do not establish the unbounded estimate in the gap. The written
arguments above retain author standing only.
