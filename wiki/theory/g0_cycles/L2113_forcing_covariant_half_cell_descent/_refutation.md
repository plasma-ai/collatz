---
name: theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_refutation
desc: "Two exact source cycles have integer normalized differences, while a cycle-product bound and exhaustive short iteration exclude every half-cell target."
tags: []
sources: []
created: 2026-10-26T12:54:00Z
updated: 2026-10-26T12:54:00Z
---

# theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_refutation

***

## Sources and coupled coordinates

The [retained source inputs](evidence/assets/controls.json) contain the full
integer value and exponent lists. For d=125, start at 899 and apply the
exact odd map 74 times. The listed values are distinct, the last returns
to 899, and the exponents have total 118. For d=251, start at 1445; the
corresponding checks give 50 distinct values and exponent total 80. These
finite identities prove primitive periods, ordinary closure and all inverse
congruences for the stated forcing, rather than just a rational affine
fixed point.

Define S and U as in the statement, with a plus sign for S. Exact evaluation
at every phase gives:

| d | D | M | D/d | S_0 | U_0 | h_0 |
|---|---|---|---|---|---|---|
| 125 | 126176846412426125 | 1026744658194420851 | 1009414771299409 | 28143/125 | 5 | -4 |
| 251 | 252223018333 | 1946800237219 | 1004872583 | 12313/251 | -3 | -2 |

In both cases gcd(d,M)=1, every U is an integer, every S has reduced
denominator d, and the absolute heights are nonconstant with maximum six.
The unit equations hold exactly at all phases:

$$
2^{\alpha_i}S_{i+1}=3S_i+1+2^{|h_i|},\qquad
2^{\alpha_i}U_{i+1}=3U_i-\operatorname{sign}(h_i)(2^{|h_i|}-1),
$$

where alpha_i=e_i+min(h_(i+1),0)-min(h_i,0)>0. Both S and U belong to
this same closed source; S is half-periodic and U antiperiodic.

The d=125 source has gcd(74,118)=2. Its U changes sign only at
indices 35 and 72, with indices starting at zero at x_0=899. The
changes are +1 to -1 at signed height 3 and -1 to +1 at signed height
-3. At index 35 the physical unit pair is

$$(12133/125,1501/125)=(8Y+1,Y),\qquad Y=1501/125.$$

Thus there is one small sign-change seed in each half, as well as full
closed difference data. The absence of ordinary S, rather than a loss of
the unit difference or small seeds, is explicit. This does not assert
that its seed interval is one of the particular A/B macros.

## An exact finite bound for every possible target

Consider any positive odd integer cycle of 3x+d presented with t steps
and exponent sum a. If z_min is its minimum, multiplication gives

$$2^a=\prod_{j<t}(3+d/z_j)\le(3+d/z_{\min})^t.$$

Consequently, whenever a positive integer B satisfies

$$(3B+d)^t<2^aB^t, \tag{1}$$

the target must have an odd minimum strictly below B. This argument
allows repeated presentations: no primitive-period assumption is used.
Exact integer powers establish (1) for

```text
(d,t,a,B) = (125,37,59,6221), (251,25,40,7986).
```

For each of the 3110 odd starts below 6221, apply exactly 37 odd steps of
3x+125 and add their exact valuations. The complete set of returns to
their starting value is

```text
(start, exponent total) = (1,259), (25,111), (125,74).
```

None has total 59. For each of the 3993 odd starts below 7986, the same
25-step test for 3x+251 returns only

```text
(start, exponent total) = (251,50).
```

Its total is not 40. These exhaustive checks therefore exclude both
target cells. They run in the [evidence entry point](evidence/main.py)
using arbitrary-precision integers, with no trajectory cutoff, floating
point bound, or unexamined minimum. The source of each refutation satisfies
all the statement's premises and has no target.

Equivalently, a target word v would have value d*rho(v)/D=rho(v)/(D/d)
and would require D/d to divide rho(v). The exclusions cover all positive
target words without enumerating their billions or quadrillions of
compositions. For d=125, the only shorter integral cell on the same
primitive slope is (37,59), since gcd(74,118)=2. The example also defeats
the forcing-covariant shorter same-slope assertion for that source.

## Scope and controls

All source minima divided by d exceed five; the d=125 minimum exceeds
seven. Positive source size, a<2t, prime forcing, integral unit differences
and small sign-change seeds therefore do not individually repair the
covariant assertion. The two witnesses do not claim all these extra
features simultaneously: prime forcing is the second witness, and the
small-seed statement is the first.

Forcing 59 has a different defect: its actual source differences are
integers, but its unit-normalized differences are not all integral. The
present controls retain the latter condition. The positive 3x-1 cycles
through 5 and 17, their negative 3x+1 counterparts, and the 5x+1 cycles
through 13 and 17 are replayed as map controls. They are not subject to
(1) with the displayed positive d and multiplier three. No exclusion of
those known cycles is inferred.

To repair the literal selector one must use ordinary S in the unit
normalization, or some other premise absent from these examples. That
remaining implication is open. Nothing here refutes the original selector
from a positive ordinary integer 3x+1 source.
