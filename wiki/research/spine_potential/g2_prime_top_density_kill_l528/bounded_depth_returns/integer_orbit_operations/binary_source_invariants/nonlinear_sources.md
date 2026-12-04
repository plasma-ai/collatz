---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/nonlinear_sources
title: "Nonlinear source operations and their missing integrality"
desc: "Boolean splitting and finite editing retain explicit source prices; no smaller infinite ordinary continuation is supplied."
tags: []
sources: []
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:15:00Z
---

# Nonlinear source operations and their missing integrality

***

Use the exact [coordinate dictionary](_index.md), p=243,q=128,R=115,
lambda=q/p. In Q_2 write the source of a formal address e as

~~~text
Z(e)=-(R/p) sum_(j>=0) e_j lambda^j.
~~~

For consecutive-symbol AND, OR and XOR, linearity gives

~~~text
Z(AND)+Z(OR)=Z(e)+Z(shift e),
Z(XOR)=Z(e)+Z(shift e)-2Z(AND).
~~~

The product-bit source is nonlinear in the input address and is
outside L4897. However, integrality of a sum gives no integrality of
its summands. A descent would need ordinary integrality, the coset
106 modulo115, positivity, and a strict source bound for one fixed
transformed infinite address. These are unproved, not consequences
of the displayed identities.

For a finite e word of length k put D_empty=0 and
D_(w e)=pD_w+R q^k e. Its least source modulo q^k is
r=-D_w*p^(-k) mod q^k. The least source in the ordinary coset is

~~~text
z_min=r+q^k ((106-r)*(q^k)^(-1) mod115).
~~~

It is positive, since its residue modulo115 is 106. Its prefix prices
are nondecreasing. The first test applies the three fixed operations
to actual finite ordinary sources, never to independently optimized
terminal states. From the source 9197231643956315 and its nine blocks,
the first interior z is 55776180184539776. XOR's seventh transformed
block has minimum 58099037475560831, already larger. On the fourteen
block source 59718906902231428199135911 with word 10011100011110,
all three twelve-block transformed minima exceed the input interior
source:

| Operation | Exact minimum |
| --- | --- |
| AND | 491841518866821709235494271 |
| OR | 1670075639850268065196818431 |
| XOR | 617292540682258418897658496 |

These finite counterexamples defeat a uniform prefix contraction.
They do not refute a theorem conditional on an infinite ordinary
input; no arithmetic property supplying such a theorem is known here.
Choosing a different operation at every finite depth would again vary
the proposed original.

## Why finite surgery cannot repair the output

If two distinct addresses differ last at position j, their sources
differ by the rational number

~~~text
-R sum_(i=0)^j (eta_i-e_i)q^i/p^(i+1).
~~~

After clearing p^(j+1), its last coefficient is +/-R q^j, a unit
at three; all earlier terms are divisible by three. Its reduced
denominator is therefore exactly p^(j+1)=3^(5j+5). It is not an
integer. Distinct finite same-clock edits cannot map one ordinary
source to another. The exact check covers all 1302 ordered distinct
pairs through length five. A time shift with the identical eventual
tail follows the same uniquely invertible block chain; it cannot
manufacture a new earlier member of a least-positive-source orbit.

## Nonvanishing on positive zero-line fixtures

The operative nonzero integer in the run analysis is the adjacent
endpoint difference, not a short relation inferred to be nonzero
from its source coefficient. On any legal z step,

~~~text
W=z'-z=R(z+e)/q > 0.
~~~

For the positive integer y_0=173654016 in the z recurrence, e_0=0
is legal and the same formula gives a positive ordinary W. This
checks the stated numerical fixture in this explicitly specified
coordinate, without importing any auxiliary-form construction.

The other positive zero-line value is
zeta=14038596381612258492094717403681372. Its coordinate is x_0+1
in the retained completion fixture, so x_0=zeta-1. L4292 uses
v_0=389961010600340513669297705657816 with x_0=36v_0-5;
these two fixtures are the same original under these coordinate changes.
In the present normalization,

~~~text
z_0=115v_0-9=44845516219039159071969236150648831,
e_0=1,
W_0=40290893478042994478722360604098560,
qW_0=5157234365189503293276462157324615680 > 0.
~~~

Thus this auxiliary difference does not vanish at the fixture. But
L4292's different short relation still evaluates to zero on the same
original: its primitive pair is (1,-v_0). The difference has no new
excess precision over its growing height. Substituting it for the
short relation would discard the needed precision advantage.
The rational-root separation in L4897 proves a symbolic polynomial
nonzero, and cannot remove this evaluated zero line either.

A possible further tool is an S-unit or multiplicity estimate applied
to the exact switch equation q^s b-p^r a=+/-1, with the original
source row retained. Its immediate first test is already decisive
against treating the cores as free units: on the actual nine-block
source, a=435751407691717 and b=6462865726873, with r=1,s=2,
and q^2 b-p a=1. The cores carry unrestricted prime factors;
they are not just powers of two and three. An estimate needs to
control those factors, or explicitly carry their heights, to act on
the source's evaluated nonvanishing step. No such estimate is supplied.

## Post-mortem and next question

Finite affine recoding, bounded carry repair, complete-run repair,
and finite surgery have exact scoped obstructions. Nonlinear product
sources remain outside them. The concrete remaining question is
whether an infinite ordinary input forces one fixed nonlinear output
to have a smaller positive ordinary source, despite the failed finite
prefix bound. A new integrality or zero estimate is needed before
this is a live proof route. Neither symbolic identities nor finite
price growth currently give a reason for that estimate to hold.
