---
name: research/g0_cycles/coupled_height_excursions/seed_returns
desc: "Canonical small-difference seeds, ordinary descent before a first height reversal, and the exact failure of unrestricted seed-return descent."
tags: []
sources: []
created: 2026-10-26T08:59:22Z
updated: 2026-10-26T08:59:22Z
---

# research/g0_cycles/coupled_height_excursions/seed_returns

***

Use the half heights and normalized differences of the
[[research/g0_cycles/coupled_height_excursions/_index|coupled selector sketch]].
An A-seed is a state with $h>0$, $U>0$ and $3U<2^h-1$.
A B-seed has $h<0$, $U<0$ and $3|U|<2^{|h|}-1$.
The light coordinate is $Y_i=x_{i+t}$ when $h_i>0$ and $Y_i=x_i$
when $h_i<0$. It is needed here only at seeds, where $h_i\ne0$.

## Seed decomposition

In a primitive positive integer source of odd period $2t$ and total $2a$,
$U_i$ cannot vanish. At a nonzero height its normalized expression is odd;
at height zero it is the difference of two odd states, and vanishing would
give equal states a half period apart, contradicting primitivity. Also
$U_{i+t}=-U_i$.

The exact recurrence is

$$2^{\alpha_i}U_{i+1}=3U_i-\operatorname{sign}(h_i)(2^{|h_i|}-1).$$

At height zero it preserves sign. With opposite signs of $h_i$ and $U_i$
both terms have the sign of $U_i$. With equal signs it reverses sign exactly
at a seed; equality of the numerator to zero is excluded above. Consequently
seeds exist, alternate A and B, and every $t$ consecutive edges contain an
odd number of seeds. A half shift exchanges their types and preserves their
light values.

Between an A-seed and the next B-seed, all subsequent $U$ are negative.
There are three possible height shapes: strictly positive interior heights;
nonnegative interior heights with a zero; or an interior negative height.
For the first two shapes,
[[theory/g0_cycles/L2106_integer_zero_height_return/_index|L2106 proves strict ordinary light descent]].
To match its endpoint convention, replace the terminal negative signed height
by its positive magnitude. The final normalized exponent satisfies
$\alpha_{n-1}>H_{n-1}$, because its opposite physical exponent is positive.
If the preceding height is zero, the same inequality is simply
$\alpha_{n-1}>0$. The physical endpoint is exactly the scaled endpoint in
L2106. The B-to-A case is the swapped pair, with the same hypotheses.

Thus every nontrivial primitive even-even integer cycle has a consecutive-seed
interval with an interior negative height after orienting its initial seed
as A. More precisely, some such interval must have a nondecreasing light
endpoint: if all intervals decreased, cyclic concatenation would give a
strict decrease back to the same light value. This is a necessary excursion
condition, not exclusion of those cycles and not a shorter target.

## The unrestricted local extension is false

Start with $(x_0,y_0,h_0)=(10225,639,4)$, so $U_0=1$ is an A-seed.
The literal paired trajectories have the following states:

| $i$ | $x_i$ | $y_i$ | $h_i$ | $U_i$ |
|---|---:|---:|---:|---:|
| 0 | 10225 | 639 | 4 | 1 |
| 1 | 7669 | 959 | 3 | -3 |
| 2 | 719 | 1439 | -1 | -1 |
| 3 | 1079 | 2159 | -1 | -1 |
| 4 | 1619 | 3239 | -1 | -1 |
| 5 | 2429 | 4859 | -1 | -1 |
| 6 | 911 | 7289 | -3 | -1 |

The only seeds in the table are its endpoints. The light value increases
from 639 to 911. At the first negative height, $3|U|=3>1=2^{|h|}-1$,
so that reversal is not a seed. At height $-1$, the difference $U=-1$
is stationary under normalized exponent one, while both actual coordinates
grow. All source values are positive odd integers with exact literal
valuations. The pair is a local path; it asserts no closed integer source.

This refutes universal light-value descent between arbitrary consecutive
seeds, including the proposed extension of the local theorem past an earlier
height reversal. It does not refute L2106 or a globally conditioned selector.
The shared evidence reconstructs the table and checks the consecutive-seed
condition, rather than merely comparing its endpoints.

## What a seed potential would need

Seed data $(Y,H,r)$ specify the pair $(2^H Y+r,Y)$ and hence its actual
future. If a next seed exists, swap its physical roles into A-form and obtain
a partial deterministic return map. A periodic point of this map gives a
nontrivial positive integer Collatz cycle: after the full return the pair is
either restored or swapped, so each coordinate returns after that duration
or twice it. Conversely every primitive even-even source gives such a
periodic seed orbit by the decomposition above.

A strictly decreasing rank would exclude these periodic seed orbits. A rank
with values in a well-founded order would also exclude infinite chains, so
absence of periodic points alone is not asserted equivalent to existence of
such a rank. The local increasing interval defeats the light value as that
rank; it does not prove impossibility of every potential or every global
correction. The remaining selector must use full source closure or construct
a target without this monotone seed-return premise.
