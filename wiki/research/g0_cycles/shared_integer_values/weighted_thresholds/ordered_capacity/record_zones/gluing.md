---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/gluing
desc: First-collision geometry alone misses cylinder capacity; inverse exponent completion and a fixed-period seam shift give exact multiplier-five controls.
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T06:45:00Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/gluing

***

[[theory/g0_cycles/L2629_literal_path_gluing/_index|L2629 proves conditional gluing]]
of a literal forward path and a literal inverse path from the same ordinary
source. A unique first terminal collision gives the correct rank order.
Nearest-residue or common-interval inequalities then give enough room for
the free seam. These are distinct obligations.

## A first collision with an empty cylinder

Take the first 232 forward shortcut steps from 7 under $5x+1$, and the first
13 canonical inverse steps with exponent floor 3. Their terminal collision
is the first positive collision of the entire path order. The concatenated
word has $K=245,E=569,B=12$, and both path lengths exceed the depth 11.
Its actual target order is correct, but phase 241 has inclusive integer
bounds $[4656,1779302]$, residue 167772160000023059 and modulus
209715200000000000. That cylinder is empty.

This is a complete counterexample to first collision implying ordered
feasibility. Its nearest-rounding inequality already fails at adjacent
target values 3583 and 3603: their radii are zero and
6,553,600,000,000,000. The empty-cylinder certificate proves more than the
failure of that particular sufficient rounding inequality.

## Ordinary multiplier-three calibration

From 31, take the first 30 literal forward rows and nine canonical inverse
rows with exponent floor 2. Trimming these paths to a first collision repairs
their order but not their depth or capacity:

| Forward, inverse lengths | K,E,B | First terminal collision | Target order | Both lengths at least B-1 | Ordered feasible |
| --- | --- | --- | --- | --- | --- |
| 30,9 | 39,62,9 | No | Fails | Yes | No |
| 27,7 | 34,54,10 | Yes | Holds | No | No |
| 12,5 | 17,27,10 | Yes | Holds | No | No |

The two trimmed words already fail at phase zero. Their residues are
89579551 and 65691679 modulo 161243136, with inclusive intervals $[1,152]$
and $[1,149]$. The shorter inverse paths no longer supply a full literal
incoming window at the chosen integer source. These tests do not refute a
supplier restricted to sufficiently high, well-spaced excursions.

## Inverse completion and the closing coefficient

The two-terminal-step lemma in L2629 realizes every sufficiently large
prescribed inverse exponent total. Its exact tests cover 21,645 cases for
multiplier three and 26,000 for multiplier five: positive odd sources at
most 999, coprime to the multiplier, and 65 consecutive totals beginning
at 10 or 28 respectively. The terminal predecessor is divisible by the
multiplier in 7,217 and 5,200 cases. Such a predecessor is allowed at a free
seam; the lemma does not promise an indefinitely extendible inverse branch.

Fixing the forward path and choosing $E$ to be the least integer with
$2^E>m^{N+L}$ does not automatically preserve the collision chamber. For
inverse lengths 2 through 200, the $m=3,n=31,N=30$ test has two completed
budgets and neither has the required height/window fit. The
$m=5,n=7,N=1140$ test has 92 completed budgets, 56 height/window fits,
and two displacements in $(-1,1)$. They have inverse lengths 40 and 71,
with final exponent pairs $(17,190)$ and $(17,87)$. Neither is a first
terminal collision or has a feasible nearest assignment. This is the exact
scope of the finite search; other totals and inverse branches are not ruled out.

A successful repair preserves $K=1239,E=2877$ while moving the seam.
The canonical split $(N,L)=(1140,99)$ and the completed split $(1144,95)$
both satisfy every full-depth hypothesis of L2629. The latter uses 93
canonical inverse steps followed by exponents 4 and 24. Their nearest
assignments have 24 and 25 nonliteral rows respectively, each confined to
the prescribed seam. The source displacement changes by less than
$2^{-328}$; the finite carry bound certifies a change below $2^{-324}$,
which is smaller than the common anchor chamber margin $1/8$.

Both have a unique record phase. Thus they satisfy all record rotations
in the multiplier-five analogue of L2625. They do not refute L2625 for
multiplier three, and the nonliteral rows prevent interpreting their selected
integers as cycles. No infinite multiplier-five trajectory is a premise.

## Remaining implication

An ordinary high excursion does not automatically supply a useful first
collision or sufficient residue spacing. A multiplier-three construction
must provide those hypotheses, preserve $1\le n,z_-<H$, and handle every
record rotation; a unique record phase is one sufficient way to do the last.
The fixed-coefficient carry bound controls the low anchors while a seam is
moved. The free phases' rank and interval margins remain additional inputs.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/_index|retained checker]]
reconstructs all the finite tests from literal paths and exact word assets.
The successful repair is a concrete continuation mechanism, not an assertion
that the missing multiplier-three supplier exists.
