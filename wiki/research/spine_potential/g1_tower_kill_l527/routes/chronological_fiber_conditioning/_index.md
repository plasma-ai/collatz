---
name: research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning
desc: |
  An open whole-H1 selection route joining chronological height to a
  whole-future real tail. Affordable rows have zero coefficient sum;
  repeated windows give literal escape, leaving mixed-sign transports.
  A periodic control separates real conditioning from literal escape.
tags: []
sources: []
status: open
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T04:55:29Z
---

# research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/evidence/_index|evidence/]]: Exact finite checks of contact reconstruction, natural-state modular
fibers, pairwise count-path swaps, periodic denominators and two
retained witnesses; no infinite selector or source theorem is tested.

[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/ordered_transport|ordered_transport]]: Affordable chronological rows have zero coefficient sum on every
DIV* word. Extreme columns exclude one-sided supports; equal-count
suffix swaps and ternary carries describe the surviving mixed case.

[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/periodic_scales|periodic_scales]]: A near-critical periodic denominator makes every real contact angle
small. One free DIV*/TENDING word realizes cofinally many such paid
scales, while repeated windows exclude its fixed natural realization.

***

## Target and standing

The target is the whole repaired
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 horn]]:
exclude a positive natural seed whose shortcut orbit satisfies H1.
The argument and new finite identities here are Plasma AI's
author-recorded work, without independent review. The selector is open;
no horn exclusion or verification-tier promotion is asserted.

The starting inputs are the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|ordered
chronological construction]] and
[[theory/g1_tower/L849_chronological_height_supplier/_index|L849]],
which supplies the height at author tier 0. The natural-realizer part of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], also tier 0,
identifies the target and gives divergence from natural H1. The real-tail
consumer additionally uses
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]
at its recorded standing and the quantitative classical-case
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|Garcia--Tal import]].
The printed estimate (6), page 249, is used through that import, not
claimed to have a new complete source-proof audit.

## One coordinate system

Suppose a fixed positive integer n has an actual H1 orbit x_t=T^t(n).
Write eps_t=x_t mod 2 and set

```text
O_t=sum_(i<t) eps_i,              a_t=3^O_t/2^t,
S_t=sum_(i<t) eps_i 2^i/3^O_(i+1),
x_t=a_t(n+S_t),                  X_t=a_t(1+S_t),
F(z)=sum_(i>=0) eps_i z^i/3^O_(i+1).
```

Here X_t is the prescribed positive affine orbit starting at 1; its
parity need not equal eps_t. We have X_t<=x_t<=nX_t. L601's
natural-realizer argument gives x_t and X_t tending to infinity.
A repeated natural state would make the orbit eventually periodic, so
the states are distinct. No arbitrary-word implication H1 implies DIV*
is used.

For N=u+r, index columns by b=1,...,u and rows by h=0,...,r-1.
Put K_(b,h)=O_(b+h)-O_b and

```text
U_(h,b)=eps_(b+h) 3^[-K_(b,h+1)],
L_h=max_(b:eps_(b+h)=1) K_(b,h+1),
V_(h,b)=3^L_h U_(h,b).
```

Discard rows with no active column. V is the integer matrix of L849;
U and V have the same kernel. For W in its integer kernel define

```text
Q(z)=sum_(b=1)^u 3^O_b W_b z^(u-b),
P(z)=trunc_(degree<u)[Q(z)F(z)].                       (1)
```

Both polynomials are integral: every contribution to P uses a series
index i<b, hence O_(i+1)<=O_b. The contact equations give
QF-P=0 modulo z^N. At 2 the exact identities are

```text
I=P(2)+nQ(2)=2^u sum_b W_b x_b,
2^N divides I,
|I| <= n 2^u price(W),      price(W)=sum_b |W_b|X_b.   (2)
```

The divisibility also follows directly from the finite affine orbit
formula, with only odd denominators. L849 supplies cofinal N and
nonzero W with

```text
(3/5)N-2 <= u <= (24/29)N+2,
price(W) <= 2^(r-N/400).                              (3)
```

For fixed n, (2)--(3) force I=0 eventually. The missing object is an
affordable row for which nonzero I has a separate proof.

## The whole-future depth floor and the real tail

Let m(t) be the minimum depth over all actual pd times at least t.
Actual pd recurrence defines this number, and H1 gives m(t) tending
to infinity. The attained-score argument underlying
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825]]
selects, after any s>=t, a future pd point of depth d>=m(t) at distance
h<=3d/2: maximize 3d(x_(s+h))-2h. The maximum exists by the recorded
pd machinery and is at least the nonnegative score at h=0.
Shortcut growth gives

```text
x_s+1 >= 2^d/(3/2)^h >= rho^m(t),
rho=sqrt(32/27)>1.                                    (4)
```

L683 gives reciprocal summability on the hypothesized divergent natural
orbit. The product identity

```text
n+S_t = n product_(odd i<t)(1+1/(3x_i))
```

therefore has a finite positive limit L=n+F_R(2). With
E_t=F_R(2)-S_t, finite-product comparison followed by passage to the
limit gives

```text
E_t/L = 1-product_(odd i>=t)(1+1/(3x_i))^(-1)
      <= (1/3) sum_(odd i>=t) 1/x_i.                    (5)
```

The quantitative Garcia--Tal import bounds the number of distinct orbit
values in [R,2R) by C(1+log R)R^(1-delta), for fixed C,delta>0.
Use (4), then sum these counts divided by R over successive dyadic
intervals. Enlarging constants for the bounded initial range yields

```text
E_t/L <= C_1(1+m(t)) rho^[-delta m(t)].                (6)
```

This uses the literal +1 map, injectivity and the quantitative import;
summability alone gives no rate. Real and 2-adic values of F have not
been identified.

For the same row as (1), put

```text
theta(W)=|sum_b a_b W_b| / sum_b a_b |W_b|,
norm_2(Q)=sum_j |Q_j|2^j.
```

Then Q(2)=2^u sum a_bW_b and norm_2(Q)=2^u sum a_b|W_b|.
Finite convolution, using contact through degree N-1, gives

```text
Q(2)F_R(2)-P(2)=sum_(j=0)^(u-1) Q_j 2^j E_(N-j).
```

Consequently I=0 implies

```text
theta(W) <= E_(r+1)/L
         <= C_1(1+m(r+1))rho^[-delta m(r+1)].          (7)
```

No primitive cancellation or odd-constant condition is needed.

## Composition with evaluated rows and the zero-position series

The author-tier
[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|limiting-growth
supplier]] gives a different admissible row budget when
`lim log_2(X_t)/t` exists: at every sufficiently large N its integral
contact row has `(P(2),Q(2))!=(0,0)` and
`2^u price(W)<=2^(11N/12)`. Equation (2) still forces I=0 for a fixed
natural seed, so Q(2) is nonzero and `-P(2)/Q(2)=n`. This pays removal
of a zero evaluated pair, without supplying literal escape or extending
evaluated nonvanishing to all nonlimiting DIV* profiles. Its order and
price bounds are its own, not an instance of every bound in (3).

There is also an exact coordinate interface with the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/_index|zero-position
series]]. If k_j is the position of the j-th zero, indexed from zero,
put `F_0,<t(q)=sum_(k_j<t)3^j q^k_j`, with q=2/3. Applying the
affine recurrence to x_t+1 gives

```text
(x_t+1)/a_t=n+1+F_0,<t(q),
1+F_0,<t(q)=S_t+1/a_t.
```

On the hypothetical natural H1 orbit above, reciprocal summability
and x_t tending to infinity give a_t tending to infinity. Thus the
real zero-position series converges and
`L=n+F_R(2)=n+1+F_0,R(q)`. Its finite tail
`epsilon_t=F_0,R(q)-F_0,<t(q)` satisfies
`E_t=epsilon_t+1/a_t`; the two finite tails are not identical.
No real value is thereby identified with a 2-adic value.

The zero-position argument supplies odd-Hankel companion nonvanishing
under natural H1, but leaves the companion's height unpaid. Conversely,
L849 and L850 pay their chronological rows without making them that
companion. A composition must construct one row with both properties,
or prove a transformation preserving contact, integral normalization,
nonvanishing and the full price. Merely sharing the real limit L does
not provide such a transformation.

## The open selector

It would suffice to find, on every hypothetical natural H1 orbit and
at cofinally many contacts, a row satisfying (3) and either:

1. theta(W)>=(1+m(r+1))^(-c), for some finite constant c on the orbit;
2. an independent sign, order or arithmetic certificate that
   sum_b W_b x_b is nonzero.

The first alternative contradicts (7) eventually. The second contradicts
(2) directly. L849 supplies neither alternative. A lower bound
2^(-o(N)) for theta is insufficient: no rate m(t) versus t is held.
The alternatives are sufficient certificates, not a proved dichotomy.

## What the integer fibers do and do not supply

For an actual finite natural orbit, exactly,

```text
x_b = -sum_(h<r) 2^h U_(h,b)
      + 2^r x_(b+r)/3^K_(b,r).                        (8)
```

Thus Vz determines x dot z modulo 2^r, over the ring in which powers
of 3 are invertible. If 0<=z_b<=H_b and
n sum H_bX_b<2^r, then x dot z is an integer in [0,2^r), so Vz
determines its exact value. All equal-image differences in that box
automatically annihilate x. Increasing the number of collisions cannot
by itself refute this exact graph property.

There are nevertheless many independent cheap rows. In L849's notation
the largest fiber has logarithmic size at least
(79/23200)T^2+o(T^2), while log_2 H_max<=(2/5)T+o(T).
If its affine dimension is d, some d coordinate projections are injective
on its affine span. Hence its size is at most (1+H_max)^d. Differences
from one fiber point therefore span at least
(79/9280)T-o(T) dimensions, all at the original box price.
This is not full kernel rank and does not escape one extra hyperplane.

The [[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/ordered_transport|ordered
transport argument]] proves more specific restrictions. Every sufficiently
late affordable row on a DIV* word has sum W_b=0. Each binary window is
a vertex of an explicit triangular polytope. A row with one position
on either sign side must use identical columns; at the supplied price,
those repeated windows contradict natural-orbit injectivity. The residual
therefore has at least two positive and two negative positions.

Mixed-sign dependence is real, including on chronological columns of
finite natural prefixes. Equal-count suffix swaps produce four distinct
columns with a relation. Larger integer weights admit further ternary
carry relations. Vertex extremality supplies no positivity for these
transports; their global availability and nonzero literal evaluation
are the unproved link.

## Tests of the sketch and reopening conditions

The [[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/periodic_scales|near-critical
periodic control]] has a positive denominator root so close to 2 that
every real contact direction has very small angle. One DIV*/TENDING word
realizes this at cofinally many of L849's admitted scales, with genuine
quadratic volume surplus. Thus an every-admitted-scale conditioning
claim based only on those hypotheses is false. This does not refute the
existential-cofinal selector on natural H1 orbits.

Repeated columns dispose of that control by the second alternative,
even when the angular certificate fails. Moving defects far enough into
the contact window removes the rational-denominator argument along with
the obvious repetitions; correcting those defects at the original price
has not been proved.

The failed fiber-count attempt therefore does not justify abandoning the
target. It does justify replacing unqualified angular selection and
one-sided convex separation with a mixed-sign integer transport problem.
A useful next result must force either a nonzero literal transport or
sufficient real separation within the actual chronological support and
the same weighted box. A decomposition that introduces unvisited
windows, an arbitrary-height basis, or a re-derivation of x dot W=0
does not meet that obligation. This page owns that open composition;
the independent local demand and H2 payment programs retain their own gaps.

The finite [[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/evidence/_index|evidence]]
checks the matrix, modular graph and transport witnesses. It does not
decide the open selector or certify the infinite source imports.
