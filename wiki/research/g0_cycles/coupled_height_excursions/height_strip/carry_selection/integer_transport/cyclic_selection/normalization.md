---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/normalization
desc: "Canonical positive carries retain the conductor but can lose literal powers; simultaneous residue and signed corrections repair exact local failures."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/normalization

***

For an integer periodic state define
G_i=(2^alpha_i*R_(i+1)-3R_i)/f. On a full-U source at actual
forcing f, the minimum and maximum loops f*min(P,Q) and f*max(P,Q)
have positive integer G. On a unit source ordinary S and U also make
these references ordinary. [[theory/g0_cycles/L2717_positive_cyclic_carry_normalization/_index|Positive cyclic carry normalization]]
preserves positivity and the entire periodic conductor while reducing the
forcing to 1<=G_i<=2^alpha_i. Its terminal state need not be literal.

Every periodic R retains the
[[theory/g0_cycles/L2709_twisted_u_carry_remainders/_index|full remainder and coefficient seam]]
against that same source: k=R-fP=A*U+eta has eta_t=eta_0 and
A_t=-A_0-f. The operation does not replace that seam by a sign average.
Its exact tests on the eleven full-U retained sources fail target acceptance
for both the minimum and maximum seed. Seven have nonpower terminal
coefficients. The forcing2617, corridor233, closure2617 and empty6511
minimum seeds are already stable with power forcing, but violate the
literal valuation or positive-exponent test.

## Final orbit restrictions need not hold during correction

For alpha=(1,1,3), the ordinary positive periodic unit state
R=(19,31,49), G=(5,5,5) normalizes to R=(10,16,25), G=(2,2,5).
This state has the full periodic conductor, but is not a literal paired
source. It refutes sufficiency of that relaxed integer forcing data.

Restricting intermediate R to nonmultiples of three still terminates:
reduce a proposed carry by one if it would land on a multiple of three.
The terminal digits lie in 1,...,2*2^alpha_i and are not divisible by
three. The same unit seed now gives R=(16,25,38), G=(2,1,14), still
nonliteral. All eleven source tests also fail under this extra restriction.

For the genuine literal unit input alpha=(1,3), R=(4,8), G=(4,8),
the restriction stops at (4,7), with coefficients (2,11). Allowing an
auxiliary coordinate divisible by three repairs it to (2,4), with forcing
(2,4). Equivalently a simultaneous decrement delta=(2,3) does so directly:

```text
G'_i=G_i-2^alpha_i*delta_(i+1)+3*delta_i.
```

[[theory/g0_cycles/L2718_monotone_carry_target_preservation/_index|The base normalization can also destroy every target in its lower box]].
That unit counterexample requires a coordinate increase to restore literal
forcing. Both controls represent fixed cycles with a=2t; they refute
operation-preservation assertions, not the primitive nonfixed source win.

## Full simultaneous residue correction

Updates of size f preserve every R_i modulo f, an extra restriction.
An integral simultaneous correction preserves integral forcing exactly when

```text
2^alpha_i*delta_(i+1)=3*delta_i (mod f).
```

For a full-U source f divides D, so every delta_0 modulo f extends to
one cyclic residue vector. At f=1 this class obstruction disappears.
None of the 107 retained changed-forcing targets lies in the source
minimum loop's residue class. The f-sized local operation therefore
cannot find them, irrespective of its update order.

For the restriction q_i<=alpha_i, each integer R_i determines the only
possible coefficient in 1,...,2^alpha_i: the representative of
-3R_i*f^(-1) modulo 2^alpha_i. Iterate this exact map from every entrance
up to the bound in L2717 and require the original t seam, powers,
height bounds, physical valuations and positive exponents. This considers
every simultaneous residue class without supplying target words first.

| Source | Entrance bound | Closed positive states | Stable-power targets | All strip targets |
|---|---:|---:|---:|---:|
| forcing47 | 303 | 80 | 6 | 7 |
| forcing2617 | 24415 | 6550 | 14 | 16 |
| corridor233 | 3655 | 1170 | 11 | 12 |
| projection233 | 5753 | 1171 | 11 | 26 |
| closure2617 | 16289 | 6554 | 20 | 46 |
| empty2483 | 85868 | 10836 | 0 | 0 |
| empty6511 | 44927 | 8436 | 0 | 0 |
| empty125 | 5247 | 577 | 0 | 0 |
| empty251 | 6347 | 1084 | 0 | 0 |

The 62 targets exactly match the independently composed strip targets
with q_i<=alpha_i. The other 45 require larger powers. Allowing every
congruent power permitted by H repairs the restriction and recovers all
107 through [complete branch composition](composition.md). The empty
controls remain empty. No universal source-conditioned nonemptiness has
been inferred from either finite procedure.

## Sign, multiplier and integrality controls

On the scaled literal 3x-1 cycle R=(20,28), alpha=(1,2), f=-1,
G=(4,4), the same algebraic update gives R=(20,29), G=(2,7).
The coordinate sum increases, so the positive-forcing descent proof
does not transfer to negative forcing. This is a distinction in the
operation, not a new exclusion of negative-forcing cycles.

At multiplier five the positive carry algebra transfers with 5 replacing
3. The literal control R=(4,12), alpha=(1,4) is sent to (4,11),
with forcing coefficients (2,9). Thus normalization alone supplies no
multiplier separation. The primitive comparison cycles still have no
even-even antecedent; their doubles are nonprimitive.

Termination needs positivity and a discrete correction lattice; it also
works in a fixed rational translate of that lattice. It does not by
itself detect ordinary unit membership. Ordinary S and full U supply
the integral unit reference, and the final physical valuation checks
use every ordinary phase. The open step is a compatible signed correction
on that exact source, or a contradictory cut bound. No shorter ordinary
nonfixed cycle is available for leastness until that step succeeds.
