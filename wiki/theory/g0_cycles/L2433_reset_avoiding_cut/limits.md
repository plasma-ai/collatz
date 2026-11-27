---
name: theory/g0_cycles/L2433_reset_avoiding_cut/limits
desc: "Complete clock labels, ordinary aliases, rational height controls and the missing restrictions after the reset wrap is removed."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2433_reset_avoiding_cut/limits

The [cut lemma](_index.md) preserves every reset and homogeneous row.
It removes one binary label, not the unbounded clock data.

## Two encodings and the remaining boundary data

Given a visible descent gap s and the clock change, equation (5) of
the [proof](_proof.md) leaves at most two choices of q. These determine
the physical exponent segment (q+1,1,...,1), which has s odd steps.
A consumer using that physical word does not require the absolute
initial normalization clock.

A full affine context in the expanded normalized graph does require
the absolute clock as well: the reset carry is 2^a(2^q-1). Counting
only physical words and claiming to have counted all normalized
affine contexts would lose this data. Initial and terminal partial
runs also require an explicit count, as in the restricted
[[theory/g0_cycles/L2432_short_w_return_frequency/_proof|W-frequency
argument]]. Neither count is supplied here for unrestricted sources.

The uncorrected W run-label interval is false for arbitrary old suffixes.
The ordinary segment 9->7->11->17 has q=1,s=3, but
(s-1)log_2(3/2)>1. Its clock correction cannot be discarded.
The normalized alias of physical states 11 and 5 is also preserved:
their v coordinates are 18 and 9, so they have the same representative
for every dyadic normalization cut. A cut change does not remove
the need for reset anchoring in a spacing argument.

## Rational controls for the missing height input

The evidence constructs rational positive cycles of the physical
word P^r E^t, where P=(1,2) and E=(2), then chooses an exact rational
cut outside every reset arc. The quantities in the table are computed
from the full closed source, without rounding its vertices.

| (r,t) | Odd period K | Descent resets | Clock range R | Total clock variation |
| --- | --- | --- | --- | --- |
| (39,16) | 94 | 55 | 7 | 14 |
| (83,34) | 200 | 117 | 15 | 30 |
| (188,77) | 453 | 265 | 32 | 64 |
| (464,190) | 1118 | 654 | 79 | 158 |
| (1016,416) | 2448 | 1432 | 173 | 346 |

The minimum floors are 631,1152,720,723,731, and the maximum
integer-part bit lengths are 17,25,42,89,183. All tested t_i>=1,
so these controls also pass the parameterized height inequality.
They remain nonintegral rational cycles. They show that removing
the reset wrap does not eliminate the observed height spread;
they do not refute an ordinary-source bound on R or prove an
unbounded-family assertion from finitely many examples.

Three retained rational short-alphabet controls containing Q or
physical D=(1,2,2) have clock ranges 0,1,1. The ordinary fixed cycle
at one satisfies the lemma. The ordinary open descent path
9->17->13 admits cut B=43 with clock pairs (2,1) and (1,2) on its
two jumps, where (q,s)=(1,3) and (1,1). Every local normalized row
is integral. This path supplies no closed-source product identity.

Changing the cut within one log2 period changes individual clocks
by at most one. Arbitrary choices of representative add a common
integer to all clocks. Thus the clock range continues to reflect
the actual spread of descent heights; a cut choice cannot remove
that spread.

## Exact remaining link

A sufficient language or range restriction must use the full clock
word together with the same ordinary integer source. The cut lemma
does not bound its language, total variation, R, or the proportion
of short runs. Real closure and small reset measure alone have not
supplied these inputs. The frequent-short restriction of
[[theory/g0_cycles/L2432_short_w_return_frequency/_index|L2432]]
applies only to its complete common-height W class.

The H19 nested intervals 1769408<1769462<1769464<1769472 and
[[theory/g0_cycles/L2918_unbounded_post_cut_paths/_index|arbitrary finite
post-cut continuations]] are unaffected. Neither is a refutation
of a source-dependent closed operation. No whole-cycle exclusion,
polynomial maximum bound, or strictly weaker keystone follows here.
