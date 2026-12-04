---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/diagnostics
title: 'Scoped tests of guarded runs, two-place values and rooted boundaries'
desc: |
  Exact finite controls preserve the limits of periodic lifting, real windows and source-dependent counting.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# Scoped tests of guarded runs, two-place values and rooted boundaries

***

These diagnostics accompany [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/_index|the marked-run sketch]].
Their mathematical scope is explicit: none is a divergent ordinary orbit
or a uniform full-joint count.

## Oldest-point and endpoint checks

The two range-only candidates of the complete decoder fail before their
proposed marked points. Their actual oldest traces are:

| Band | Candidate oldest y | Required J | Depths through exit | sigma | Exit-inclusive cost |
|---|---:|---:|---|---:|---:|
| 27 | 15927484 | 25 | 2,2 | 3 | 6 |
| 60 | 22459240852957864 | 57 | 3,2,2,2,3,2,2 | 20 | 23 |

They are not accepted pasts and cannot be used as hits in L4981. The exact
decoder rejection, not the type range, decides membership. Even y=4 has
sigma=0 and exit-inclusive cost three, illustrating the terminal distinction.

## Periodic lifts and their limitation

For a fixed nonempty P5 period p, write its affine map as
(3^K z+E)/2^J and D=3^K-2^J>0. Its negative periodic point is -E/D.
If a positive y follows r copies of p then

```text
2^(rJ) divides D y+E,
0<D y+E<=D(y+4)<3^K(y+4).                          (D1)
```

The bound E<=4D follows by composing expanding affine maps whose fixed
points lie in [-4,-8/11]; equivalently their displacement constants give
a positive weighted average of those fixed points. Therefore, for r>=3,

```text
rJ <= [r/(r-(3/4)log_2 3)] log_2(y+4).             (D2)
```

Here K/J<=3/4. Fixed-period repetition has asymptotic exponent at most
one. Variable periods and nonperiodic words are not excluded.

The exact finite test covers all 510 periods of one through eight letters,
each repeated r=1,...,32. At precision rJ+4 it tests both the least
positive residue of -E/D and the least congruent integer at least
2^ceil(rJ/2). All 32640 candidates retain the specified repeated prefix
and terminal D guard, and all satisfy 2^(2 sigma)<y^3. A separately
checked lift at exactly rJ bits has 32640 candidates, each satisfying
2^(exit_cost)<y^2; 26746 fail to retain the prescribed terminal D guard.
The latter set must not be silently substituted for complete futures.
These are finite statements, not exponent theorems for all integers.

## Exact two-place series and the scope of rationality

For an infinite word w, with J_i,K_i the costs before position i, define

```text
S(w)=sum_(d_i=3) 2^J_i/3^(K_i+3).
```

Both real and 2-adic series converge. On an ordinary infinite normalized
P5 orbit S_2(w)=u_0, while S_R(w) lies in [0,1/11]. Thus
u_n=(3^K_n/2^J_n)(u_0-S_R(w))+S_R(shift^n w).
For all threes both values are 1/11, with partial sum
(1-(16/27)^n)/11. There is no factor sixteen multiplying S_2.
The inverse images [0,8/99] and [1/27,1/11] cover the real hull.
That is not an arbitrary-initial-value confinement theorem: for the all-three
word and ordinary u_0=1 the real shadow U=10/11 gives fractional part
47/88 at its next step, outside the proposed window.

Writing B_i for the number of threes before i gives J_i=3i+B_i,
K_i=2i+B_i. With epsilon_i=1_(d_i=3), put
G(t)=sum_i epsilon_i 3^i t^(3i+B_i); then 27S=G(2/3).
If infinitely many epsilon_i are nonzero, its real and 3-adic convergence
radii are

```text
R_infinity=3^(-limsup_(epsilon_i=1) i/J_i),
R_3=3^(liminf_(epsilon_i=1) i/J_i),
R_infinity R_3<=1.
```

At other finite primes the radius is one. These follow directly from the
coefficient root test; they do not yield analytic continuation or rationality
of G from one rational evaluation.

A broader two-place rationality criterion is false. Set v_0=2,
epsilon_i=v_i mod2, v_(i+1)=floor(3v_i/2). Then

```text
2=sum_(i<n) epsilon_i 2^i/3^(i+1)+(2/3)^n v_n.       (D3)
```

The integer tail vanishes 2-adically, so the 2-adic sum is two. Its real
sum is in [2/9,2/3], because epsilon_0=0,epsilon_1=1 and all digits
are zero or one. Eventual periodicity would make both sums the same
rational geometric expression, a contradiction. This is an explicit
nonperiodic finite-alphabet S-unit series with rational 2-adic value.
It is not the sparse P5 grammar, which has the growing exponent gaps above.
Consequently it refutes only a criterion based on generic two-place
rationality, positivity and finite digit alphabet.

## Exact rooted boundary and pd controls

At shortcut length h=4 and odd count O=2, consider all positive ordinary
inverse histories ending in the z band [2,4). Let A=16/9 and write
oldest=A*current-B. The complete active list is:

| Current z | Oldest z | B |
|---:|---:|---:|
| 2 | 2 | 14/9 |
| 3 | 3 | 7/3 |
| 3 | 4 | 4/3 |

This follows by checking the six parity orders with two odd steps: inverse
even is z->2z-1, inverse odd is z->2z/3 when z is divisible by three.
The common oldest interval from the active minimum and maximum is
[ceil(2A-4/3),ceil(4A-7/3)-1]=[3,4], deleting the actual root z=2.
Active-history pruning does not always preserve a fixed root. This bounded
cycle example does not refute a divergence-only interior theorem or prove
that the boundary failure persists at every later length.

Every x=2 mod4 fails the pd test at time one: d(x)=0 but d(Tx)>=1.
Thus the set of pd points has upper density at most 3/4, independently
of a depth cutoff; it is not of density 1-O(2^(-V)) as V grows.
In the 1,2 cycle only one is pd. The distinct selected count is one,
while the visit count through time H is floor(H/2)+1. The rooted consumer
requires distinct values, not time multiplicity.

[[theory/g2_divergence/L4983_shallow_pd_small_cocycle/_index|L4983 gives the source-varying globally pd small-cocycle family]].
It refutes a depth-only charge from the actual prefix, not a charge only
on the boundary events above. The original selected count must remain
uniform in time for the same fixed source. Neither diagnostic supplies it.

The rooted cocycle also gives no automatically finite global budget.
If B_h tends to a finite limit, its logarithmic budget is finite but local
increments can vanish; the explicit shallow-pd family realizes this on
arbitrarily long finite prefixes. If B_h tends to infinity, the logarithmic
budget diverges. From source x=1 the ordinary 1,2 cycle gives
B_(2r)=2((4/3)^r-1), although its distinct selected count is one.
Neither case bounds the number of distinct shallow-pd returns of a
divergent orbit from a fixed source.
