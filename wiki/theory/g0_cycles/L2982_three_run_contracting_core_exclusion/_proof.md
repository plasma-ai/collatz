---
name: theory/g0_cycles/L2982_three_run_contracting_core_exclusion/_proof
desc: "A conditional ordinary-cycle exclusion for arbitrary strings of bounded-fixed-point cores with at most three remaining one-runs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2982_three_run_contracting_core_exclusion/_proof

***

The dictionary allows arbitrary strings of the following **actual
core tokens**, always with unit positive forcing:

* any single odd exponent e>=2;
* any seven positive odd exponents whose sum is twelve.

The second class has 462 words. Its sharp numerator range is

    2059 <= S <= 43289.

Moving an excess exponent earlier increases each affected prefix power
in S. Thus the extremes are (1,1,1,1,1,1,6) and
(6,1,1,1,1,1,1), respectively; no 462^N enumeration is used.
Every core is contracting, with slope at most alpha=3/4, and fixed point
f at most

    F0=43289/1909,  Fbar=F0+1=45198/1909.              (P4)

A string of cores has map t*x+(1-t)*F, where 0<t<1 and 0<F<=F0:
its F is a positive weighted average of the actual core fixed points.
This includes arbitrarily long halving exponents. It removes the
divisibility restriction on full A-K that the fixed 12/7 alphabet had.

Between these strings leave r nonempty runs of unabsorbed exponents one,
of lengths L_i>=1. Let M be the total number of core tokens, L=sum L_i,
and n_i the actual ordinary run-start phases. Each run is followed by a
nonempty string of cores. If r=0, all maps contract toward [0,F0], so an
ordinary cycle has a phase below 33; the finite ordinary trajectories
listed below make it the trivial cycle. The all-one word has expanding
full multiplier and cannot give a positive unit closed source.

For r>=1 set z_i=n_i+1, t_i the slope of its following core string,
lambda_i=t_i*(3/2)^L_i, and E_i=(1-t_i)*(F_i+1). The actual closed rows
give

    z_(i+1) = lambda_i*z_i + E_i,
    0<E_i<Fbar,
    lambda=product lambda_i=3^K/2^A<1,
    delta=1-lambda>0.                                 (P5)

Both seams are included in this cyclic recurrence. It is not an open-path
extension. For example an expanding 27-to-377 prefix has no positive
closed delta to which this argument can be applied.

## Closed macro height and ordinary run charge

**Standing: proved, without the global minimum hypothesis.**

Choose a cyclic phase where all backward proper products of the
lambda_i are at most one. It exists by choosing a minimum partial sum
of log lambda_i; the full sum is negative. Unrolling (P5) at that phase
therefore gives

    z_* := min_i z_i < r*Fbar/delta.                  (P6)

For an ordinary source, the L_i one-exponents followed by an odd endpoint
imply

    z_i = n_i+1 == 0 mod 2^(L_i+1),
    z_i >= 2^(L_i+1).                                (P7)

This is where a single positive integer source enters. Arbitrary rational
or 2-adic sources do not obey the positive ordinary lower bound.

Every nontrivial ordinary unit cycle has minimum m>=33: the sixteen odd
starts below 33 are explicitly followed to one. Consequently Fbar<z_i.
Starting at the smallest run-start z_*, (P5) gives

    z_(i+1) < ((3/2)^L_i+1)*z_i < 2^(L_i+1)*z_i.

Writing q_i=log2 z_i, (P7) implies q_(i+1)<2q_i. Summing
L_i+1<=q_i around the r run positions proves

    L+r <= (2^r-1)*log2 z_*,
    delta^(2^r-1) * 2^(L+r) < (r*Fbar)^(2^r-1).      (P8)

This is an actual closed-source height/congruence inequality with no
conductor substituted for the height. The convenient loss 2^r-1 is
explicit; the context-compression note sharpens it. Neither version selects a small r for
every source.

The core-count charge is also uniform. Since every n_i>=33, putting

    eta=(33-F0)/34=9854/32453

in (P5) yields lambda>=eta^r. Indeed
n_(i+1)<=lambda_i*(n_i+1)+F0; multiply the resulting lower bounds on
lambda_i and use

    product_i (n_(i+1)-F0)/(n_i+1)
      =product_i (n_i-F0)/(n_i+1)>=eta^r.
 The exact comparisons

    (3/2)*(3/4)^2<1,  (3/4)^5<eta

then give

    M <= 2L+5r-1,
    K <= L+7M <= 15L+35r-7.                          (P9)

Finally the smallest run start n_* is at most 2^7*m. If the true minimum
is in a core token, its next token boundary is reached in at most seven
odd steps, each of which increases a positive ordinary label by at most
a factor two. All following core boundaries decrease, since their labels
exceed F0. Their next run start is no larger. If the minimum is in a
one-run, it is that run's initial phase. This proves the asserted bound
without treating the global minimum as a maximum.

## Conditional exclusion for at most three runs

**Standing: author-derived conditional theorem, with complete exact finite
evidence. No whole-pillar proof or new verification tier is claimed.**

Assume explicitly the following minimum premise:

    m < (2^18433/3)*K^(17/3).                         (H)

This is the L2921 minimum premise, not a bound on a largest phase and not
a new audit of its upstream sources. If a coded period repeats a primitive
period, using the larger coded K only weakens (H).

By n_*<=128m,

    log2(n_*+1) < 18441+6log2 K.

For 1<=r<=3, (P8) and (P9) imply

    K <= 15*(2^r-1)*log2(z_*)+20r-7
      <= 105*log2(z_*)+53
      < 105*(18441+6log2 K)+53,
    K < 1950000.                                    (P10)

The difference between K and the logarithmic right side has derivative
1-630/(K*log(2)), positive for K>=1950000. At K=1950000, log2 K<21 and the right side is
less than 1949588. These facts establish the infinite reduction; a longer
finite search is not standing in for it.

The finite range is reduced before any large orbit computation. For 0<x<1, put

    ell_N(x)=2 sum_(j=0)^(N-1) x^(2j+1)/(2j+1),
    ell_N(x)<log((1+x)/(1-x))
       <ell_N(x)+2x^(2N+1)/((2N+1)(1-x^2)).

Use N=120, x=1/3 for log 2 and x=1/5 for log(3/2).
These explicit positive tails give strict adjacent dyadic
bounds p/2^80 < log2 3 < (p+1)/2^80,
where p=1916102090242776021049355. For every
1<=K<=1949999 the floors of K times those two endpoints agree. The smallest numerator of the outward gap is
112508263535770772, attained at K=190537. In particular
112508263535770772/(4*2^80)>2^-26, proving

    delta > 2^-26.

For the smallest possible A, write g=A-K log2 3 in (0,1). The elementary
bound 1-2^-g>g/4 transfers the outward gap bound to delta; larger A only
increases delta. No floating-point comparison or external logarithm
estimate is used in this finite leg.

Since (3*Fbar)^7<2^44, the conservative consequence of (P8) is

    delta^7*2^L < (3*Fbar)^7,
    L<226,  K<=3488.                                (P11)

The last K bound is deliberately loose. For each remaining K, only six
A values need consideration: lambda>=eta^3>2^-6, and adding six to the
least A makes lambda smaller than 2^-6. The exact integer comparison

    1909^7*(2^A-3^K)^7 * 2^max(0,ceil((K-98)/15))
        < (3*45198)^7 * 2^(7A)                       (P12)

leaves 4153 total pairs. From (P6), every possible ordinary source in
this class has a run-start label at most 76006. The largest bound occurs
at (A,K)=(2593,1636). Every positive ordinary integer through 76006 is
then followed exactly to one, with no trajectory cutoff. This finite
check takes 127835 shortcut rows outside its memoized set; its largest
visited label is 296639576. Thus none can belong to a nontrivial cycle.

It follows, **conditional on (H)**, that every ordinary positive source
admitting this dictionary with r<=3 is the trivial cycle. There is no
bound on the number of cores or on the lengths of the single contracting
exponents. The source condition is a cyclic parsing of its actual ordered
rows. It is not a conclusion about every word or every ordinary source.

The evidence module `adaptive_macro.py` recomputes the logarithm enclosure, all finite rounding
comparisons, all exact total inequalities, and every needed ordinary
trajectory. It does not use cached success as an input.

## Scope and verification

This proof is author-recorded. Its finite arithmetic is replayed by the
[[research/g0_cycles/cyclic_lag_minors/contextual_heights/evidence/_index|contextual-height evidence]].
The minimum premise (H) is stated as a hypothesis, motivated by
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's qualified minimum bound]].
This conditional statement does not reverify that result's external inputs
or its upstream finite certificate, and it uses no bound on a largest label.

Literal clearing by q changes the forcing to q, the shift to x+q and all
core fixed points to q times their former values. The unit trajectory check
through 76006 cannot be used on that changed map. Negative labels, negative
forcing and multiplier five do not meet the positive unit core hypotheses.
No uniform source parsing is proved.
