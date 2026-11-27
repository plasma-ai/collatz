---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/minimum_charts
desc: "Initial minimum-chart integrality, exact failures of eventual descent, and an actual-source translated repair."
tags: []
sources: []
created: 2026-10-29T11:16:16Z
updated: 2026-10-29T11:16:16Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/minimum_charts

***

## Initial payment is not recurrence

In a nontrivial ordinary binary cycle, a minimum $m$ starts a 1-run.
It follows at least two twos. Indeed, if only one two followed the
preceding one, then

$$
T_{12}(x)=\frac{9x+5}{8}>x\qquad(x>0)
$$

would contradict minimality. If it follows $a$ consecutive twos, then

$$
m-1=\frac{3^a}{4^a}(x-1)
$$

for the ordinary integer state $x$ preceding that run. Since $m$ is odd
and greater than 1, $m-1$ is a positive multiple of $2\cdot3^a$.
Consequently, for $1\le r\le a$, $b\ge1$ and $2^b<3^r$,

$$
F_{r,b}(m)=\frac{2^b}{3^r}(m-1)-1
$$

is a positive odd integer strictly below $m$. In particular,
$F_{2,3}(x)=(8x-17)/9=H_0(x)$.
This proves payment and initial descent, not membership in any cycle.

## Exact native failures

Native offset $d$ means applying $(3Y+d)/2^{v_2(3Y+d)}$ to positive odd
integers $Y$. Dividing states by $d$ gives the normalized rational
$3x+1$ cycle. These controls refute offset-uniform extensions; they do
not refute a selector conditional on an ordinary source.

Already on the native-five word 122, with normalized minimum $23/5$,
$H_0$ gives native state 11, which is transient. It enters
$19\to31\to49\to19$, word 113, after one step. Allowing a transient
prefix may repair this failure, but the eventual cycle must still be
checked for both its minimum and its clock.

There are failures above normalized minimum 33:

| Source word | Source minimum | $H_0$ transient | Eventual cycle clocks | Eventual minimum |
|---|---|---:|---|---|
| 11111221222221222 | $306124163/5077565$ | 1330 | $(17,27)$ | $334381003/5077565$ |
| 11112121222222122 | $931457/14303$ | 26 | $(1092,2155)$ | $101/14303$ |

Both sources have clock ratio $27/17$. The first target's minimum is
larger than the source minimum. The second target has a smaller minimum
but the wrong clock ratio, so it cannot close an affine transfer with
nonzero slope over repeated source periods.
The exact finite native orbits are retained and recomputed by the
[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence/_index|evidence]].

The deterministic discovery search stops when both above-33 failures
are found. It tested 1419 source words, with 45 trajectories unresolved
at its 2000-step cap. These unresolved trajectories have no claimed
verdict. The two exact witnesses, rather than search exhaustion, establish
the failures used here.

## The complete run-chart family on fixed inputs

For each of five fixed native sources, test every $F_{r,b}$ allowed by
the two-run preceding its minimum. Discard nonpositive native images.
Follow positive ones for at most 4000 steps and 4096 bits. If a cycle
is found, accept only if its normalized minimum is smaller and its
clock ratio equals the source's.

For an accepted chart, compose its affine map with the actual transient
prefix leading to the eventual cycle minimum. Repeat source and target
words to align both clocks and check the full affine identity. Equality
at one fixed point alone is not the acceptance check.

| Source | Preceding two-run | Charts | Accepted | Unresolved |
|---|---:|---:|---:|---:|
| $1^4 2^4 1^3 2^6$ | 6 | 30 | 26 | 0 |
| $1^7 2^{10}$ | 10 | 82 | 27 | 0 |
| First failure above | 3 | 8 | 6 | 0 |
| Second failure above | 2 | 4 | 0 | 0 |
| Native499 word 1122212212 | 2 | 4 | 1 | 0 |

The third row repairs $H_0$'s failed minimum with a target minimum
$193345987/5077565$. The last row has normalized source minimum
$10849/499$ and a period-tripled target minimum $2381/499$.
The long-run row includes a period-tripled target minimum $997541/71515$
from source minimum $3496357/71515$.
All four charts on the second failure enter known cycles and fail the
acceptance test. That is a complete failure of this particular chart
family on that native input, not a timeout or a failure of every
source-conditioned translation.

## A translation chosen from the complete source

The [actual-source graph](_index.md) on the second failure, parsed as
$11112,\ 12,\ 1222222,\ 122$, gives the exact closed path

$$
\frac{8x-89}{9}
\xrightarrow{11112}\frac{8x-329}{9}
\xrightarrow{12}\frac{16x-739}{9}
\xrightarrow{1222222}\frac{16x-199}{3}
\xrightarrow{122}\frac{8x-89}{9}.
$$

Its literal target is $11211114111111315$, with clocks $(17,27)$
and minimum $686521/14303<931457/14303$.
The initial map is $H_0-8$, outside the fixed $F_{r,b}$ family.
Every displayed edge and the full closed identity are checked.

In the declared unit-class box the graph has 29500 vertices, 40356
edges, 75 cyclic vertices and one recurrent minimum-phase dip. Bases
11 and 121 give respectively 33918 and 38238 vertices, 13 and 5
cyclic vertices, and no recurrent dips in those boxes.

This is a successful first test of selecting translations jointly from
the full cyclic source. General availability remains open. The next
test is to vary the actual run blocks of this four-map path while
solving for boundary translations and preserving the same closed
minimum-phase criterion. A transient or initial congruence condition
alone cannot supply that criterion.
