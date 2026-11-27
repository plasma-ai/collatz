---
name: research/g0_cycles/shared_integer_values/residual_shadows/coupled_carries
desc: >-
  Exact two-state denominator shadows after maximal factor removal, and a finite carry construction retaining their closing dependence.
tags: []
sources: []
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T21:44:31Z
---

# research/g0_cycles/shared_integer_values/residual_shadows/coupled_carries

***

The exact witness statement is
[[theory/g0_cycles/L2514_coupled_denominator_shadows/_index|L2514]].
The carry construction and finite failure of a uniform reset are
[[theory/g0_cycles/L2518_persistent_literal_carries/_index|L2518]].
Both have author standing. The uniform strict two-state supplier
remains open.

## Closed sources and complete prime powers

Use the [[research/g0_cycles/shared_integer_values/residual_shadows/periodic_lanes|literal periodic-lane construction]] with
n=17,m=27,p=3,q=5^t,i=1,j=15,U=(0,0,1). Let V have two ones
at the indicated positions. These are primitive normalized unit
sources, with all labels at most three and minimum greater than 54.

| t | K | Marked positions in V | v_5(D) | v_5(g) | deg gcd(F_0,P_h1) mod 5 | deg gcd(F_+,P_h1) mod 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 255 | 0, 3 | 2 | 0 | 136 | 2 |
| 3 | 6375 | 28, 81 | 4 | 0 | 4216 | 4 |
| 4 | 31875 | 240, 313 | 5 | 0 | 21216 | 6 |

Here h_1 is the actual legal stabilization of 2f. The check constructs
the source from these parameters, checks the unit numerator recurrence
through every closing edge, and recomputes g=H(3) as an exact integer
gcd. It checks P_f(-3)=0 modulo 5^(t+1), not just modulo five.
The resultant argument in
[[research/g0_cycles/shared_integer_values/residual_shadows/denominator_shadows|the denominator-shadow construction]] gives
that entire power in both entry anchors. B(f)=0.

For each second-state resultant, the degree of the polynomial gcd
over F_5 is a lower bound for Sylvester matrix nullity. An integer
matrix with nullity d modulo five has determinant divisible by 5^d:
invertible row and column operations over the localized integers
leave a d by d block divisible by five, or use its Smith form.
Thus the displayed degrees retain all t+1 powers in both required
second-state norms. The
[[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|full-divisor consumer]]
also retains g, which is prime to five. Consequently

```text
625g divides C_2 at K=6375,
3125g divides C_2 at K=31875.
```

The full C_2 values at these two lengths are not computed. Neither
C_2<D nor C_2>=D is asserted for them. They certify surplus factors,
not a failure of the strict supplier.

At K=255 the complete integer resultants are computed, after exact
factorization where useful. They give

```text
E=405, min y>80, g=H(3),
C_pm0=C_2=25g<D, gcd(D,C_2)=25g.
```

This is an in-domain failure of exact-content equality even after
intersecting the two-state certificate with D. It also exposes a
failed repair: P_h1(-3)=10 modulo 25, so the same root at minus
three does not retain 25 after doubling. Nevertheless modulo five
the upper anchor and P_h1 share two distinct roots, one and two.
Each contributes a factor five; the full resultant still retains 25.

## The maximal exact polynomial factor is already removed

Index blocks by (u,v)=(b mod p,b mod q), using coprimality to
identify every pair. In each of the three displayed sources the
actual second state satisfies the integer identity

```text
h_(u,v,k)=h_(u,0,k)+h_(0,v,k)-h_(0,0,k)
```

at every block and phase. The same geometric-sum calculation as for
the original lanes proves H divides P_h1. Hence B(h_1)=0 exactly.
The identities are checked over the integers, not inferred from a
modular gcd.

Reduction modulo 101 gives gcd(P_f,P_h1) of degree exactly
136,4216,21216, respectively, which equals deg H. The entry
polynomial P_f is monic because f_0=1. Thus any monic rational common
factor is integral and retains its degree modulo 101. Since H is
already a monic integral common divisor, these modular degrees prove
that the characteristic-zero gcd is exactly H. The residual
polynomials P_f/H and P_h1/H are therefore coprime over Q.
Removing another exact common polynomial factor cannot account for
the remaining common resultant powers.

## A constructor and its failed restricted lift

Choose an even position a and an odd position b for the V marks.
The principal-unit logarithm in the denominator-shadow construction
solves the entry congruence; then compute the actual stabilization
and its entire modular polynomial gcd, including nonlinear factors.
The optional constructor retains all of its parameters and checks.

At t=1,2,3 there are respectively 1,6,29 solved entries in this
specified two-mark class; the lower-bound checks certify the full
power after stabilization in 1,0,4 of them. Failure to certify a
power is not proof that it is absent. Restricting the t=4 search to
the successful t=3 even positions modulo 125 gives six entries and
no certified successor. Expanding to all 159 solved t=4 entries
gives two certified successors, including the displayed witness.
The other has marks (356,339); its upper nullity is two, with a
simple-root Hensel lift supplying the additional valuation.

The restricted inherited-position lift fails at its exact scope.
The expanded construction has a successful first test, but no
universal lift theorem is proved. The retained checker uses the
displayed witnesses directly; the optional producer replays the
entire finite construction.

## Literal carries retain the closing information

Write h_1=2f-Mu. The stability inequalities at phase k are equivalent to

```text
u_(k+1)=floor((3u_k+2f_k)/2^epsilon_k).
```

Thus a stable nonnegative integral odometer is a nonnegative closed
carry. Legal stabilization gives the least such odometer. To see
leastness, compare with any nonnegative stabilizing vector v. If a
legal firing were the first to make u_j exceed v_j, then beforehand
u_j=v_j and u_(j-1)<=v_(j-1). The value at j-1 would be no larger
than the stable value supplied by v, and so could not legally fire
toward j. This contradiction proves u<=v.

Each floor map is monotone. Starting the whole-word return map at
zero and iterating therefore converges to its least nonnegative
fixed carry whenever an invariant finite interval is supplied. Here
2f<=4, and x_base=M^(-1)1 bounds each carry by 4x_base: if
u_k<=4x_base,k, the recurrence gives u_(k+1)<=4x_base,k+1.
The exact bound at phase zero is floor(4x_base,0)=830.

Use the three-block background U=(0,0,1), V=0. Its 51-step map on
the 831 allowed starting carries has exactly these nineteen fixed
points:

```text
131,148,161,167,175,182,188,197,205,212,
220,229,236,238,247,248,259,269,280.
```

Every starting carry reaches a fixed point within nineteen
iterations of the entire background map. It does not reach a
single common carry. Arbitrarily many unmarked background repetitions
therefore need not erase the incoming carry.

For the actual 255-state source, the least closed carry starts at
161 and is reached by four iterations of its full return map from
zero. The background's least fixed carry is 131. The resulting
carry agrees with the legal odometer at every vertex.

## Remaining input

Retain the finite persistent carry and its transitions under marked
blocks. The [[research/g0_cycles/shared_integer_values/coupled_pencils/carries|uniform
least-carry argument]] supplies the actual second polynomial for nonempty
coprime binary lanes and proves that the expanded two-mark congruence lift
preserves that carry. Its next actual state gives a full D-part bound for
the [[research/g0_cycles/shared_integer_values/coupled_pencils/three_state_bound|three-state
coefficient content on the two-mark family]]. The original common-resultant
full-size estimate and the general strict coupled-divisor supplier remain
open. No background-reset or independent-defect assumption replaces those
missing estimates.
