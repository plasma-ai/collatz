---
name: theory/g2_divergence/L14483_linear_ramp_prefix_bound
desc: |
  For every positive integer x, the first L shortcut parities
  can match the sequence of odd runs of lengths 1,2,3,... with
  one even step between them only if 2^L <= (x+1)^7. No
  unspecified height cutoff or additive constant is needed.
tags: []
sources: []
id: L14483
statement: |
  For every positive integer x, put T(x)=x/2 for x even
  and T(x)=(3x+1)/2 for x odd. For each integer L>=0,
  if the parities of T^i(x) at 0<=i<L agree with the first L
  letters of the concatenation of 1^j 0 for j=1,2,3,...,
  then 2^L<=(x+1)^7. [map: shortcut T]
status: proved
tier: 0
depends_on: [L30, L14482]
created: 2026-12-23T04:46:14Z
updated: 2026-12-23T04:56:43Z
---

# theory/g2_divergence/L14483_linear_ramp_prefix_bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14483_linear_ramp_prefix_bound/_proof|_proof]]: Convert a parity prefix into an approximation to a
Tschakaloff value. Use consecutive determinants after
removing the factor at zero, then cover log heights
by exact intervals and a final cubic inequality.

[[theory/g2_divergence/L14483_linear_ramp_prefix_bound/evidence/_index|evidence/]]: Verify the small shortcut starts and all 555 consecutive
pairs of determinant orders in the finite height range
by exact integer and fraction arithmetic.

***

**Matching $L$ bits of the linear ramp costs at least
$L/7$ bits of $\log_2(x+1)$ at every positive integer start.**

## Statement

For $x\ge1$ integral, take $T(x)=x/2$ on even inputs and
$T(x)=(3x+1)/2$ on odd inputs. If the parities of
$x,Tx,\ldots,T^{L-1}x$ agree with the first $L$ letters of
$$
 w=10\,110\,1110\,11110\cdots=\prod_{j\ge1}1^j0,
$$
then $2^L\le(x+1)^7$. This includes prefixes ending inside
a run.

## What it says

The bound has no additive constant in the logarithm. Its
proof uses two adjacent orders of a determinant at each
height. The same estimate applies at a later date if $x$
denotes the site at that date.

## What it does not give

This treats one prescribed word. It neither bounds a ramp
with arbitrary perturbations nor excludes upper odd density
one as asked by
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]].

## What was on file and what is new

[[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964]]
excludes all infinite arithmetic ramps with a constant gap.
[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444]]
bounds the initial odd part of $x+1$ on finite arithmetic
ramps with one even step between runs. At run lengths
$1,2,\ldots,k+1$ its conditions $t\ge3$ and $k\ge13t+1$ give a leading
term $4t^2/5$ in that log height. Here the same prefix
through the final full run costs at least
$((k+1)(k+2)/2+k)/7$ in $\log_2(x+1)$.
L14482 gives a better asymptotic exponent, with a threshold
depending on the word. The present bound applies from $x=1$.

**The search behind "new".** On 2026-12-23 a search of the
ledger and claim titles covered arithmetic ramps, Tschakaloff,
partial theta and Hankel determinants. The
[[research/g2_divergence/growth_ceiling_l984/_index|growth ceiling survey]]
identifies the linear ramp among the excluded words.
No literature priority claim is made.

## Standing

Proved at tier 0. Working notes supplied the statement,
the determinant approach and the three ranges. A Fable 5.2
reader separate from the card author checked the source determinant argument
and the large-height arithmetic, leaving the finite ranges
and parity identity unchecked. This was a reading of the
source only. Independence from its writer is unknown.
The card author derived the identity, inequalities and
range coverage and wrote and ran the exact checks.

**Dependency roles.** The tier 1
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]]
gives the prefix congruence. Sections 1 to 3 of the tier 0
[[theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_proof|L14482 proof]]
give nonvanishing, the Taylor valuations and the power of
$z$ in the determinant. No cyclotomic estimate is needed.

## How to verify

Read the [proof](_proof.md) for the shift of one bit in
the valuation and the choice of both adjacent orders.
The [exact checks](evidence/_index.md) test the small
starts and intersect the height intervals through order
$560$. The tail follows from the cubic inequality.

## Roadmap

Can one obtain an all-height bound with a smaller exponent
by keeping the cyclotomic factors at finite orders?
