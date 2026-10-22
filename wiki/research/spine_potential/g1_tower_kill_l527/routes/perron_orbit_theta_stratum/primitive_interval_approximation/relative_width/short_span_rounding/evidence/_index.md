---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/evidence
title: Exact controls for short-span rounding
desc: |
  Complete contact, relative-width and height checks for rounded rows,
  including a changed leading valuation, and a separate nonbinary
  control for the price of an evaluated combination.
tags: []
sources: []
created: 2026-10-21T04:41:34Z
updated: 2026-10-21T04:41:34Z
---

# Exact controls for short-span rounding

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/evidence/main.py|main.py]]: ...

***

The deterministic [entry point](main.py) checks finite controls for
the [rounding argument](../_index.md) and its
[saturation limit](../selection_attempts.md). The proof of the
rounding lemma is the argument on the owning page. These computations
test its implementation and the stated controls; they do not prove
that an arbitrary binary word has a good real direction in an
affordable span. All conclusions remain author-recorded by Plasma AI.

## Inputs and complete coverage

The first control reads the complete binary word and pair from
[the signed-cone asset](../../signed_selection/evidence/assets/signed_cone_row.json)
and the `negative_quotient` pair from
[the coprime-row asset](../../evidence/assets/coprime_slab_rows.json).
It checks that the words agree and rebuilds all M=64 coefficients
from their exact binary transitions. Both pairs, R_0 and R_1, have
full contact and fit the degree cap. Their rational functions differ;
R_0 passes and R_1 fails the relative inequality.

Set J=2^(M^2)+1 and normalize the real direction
J R_0+R_1 to denominator norm one. It has the required factor-two
margin. Direct primitive denominator clearing has 4168 coefficient
bits and no common polynomial factor. The lemma's rounded row has
779 bits, and its explicitly checked primitive quotient has 72 bits.
The program checks every contact coefficient and the exact relative
inequality on both rounded and final rows. Changing the numerator's
constant term makes the contact check fail.

The second control reconstructs the constant word 0^(M-1) at the
actual n=11 scale:

```text
k=2048, d=17, D=3^17, x=2^24, M=1928, L=1205,
v=L-2=1203, h=ceil((2M+2)/24)=161,
F=(Dz-x+1)^h,
R_0=(F+z^v,(1-z)(F+z^v)),
R_1=(2F+z^v,(1-z)(2F+z^v)).
```

Each generator fails relative escape, but 2R_0-R_1 has a
normalized good direction. Round its normalized real coefficients
at scale ceil(8H/epsilon), increased by at most two to enforce
T 2^(v+1)=1 mod 3. The rounding error leaves exactly one copy
of F, so the leading valuation changes from 1203 to zero.
The resulting integer pair has complete contact, strict relative
escape and height below D^(M/4). The generators have 4366 bits
and the rounded row has 9319 bits. Omitting the prescribed large
scale fails the relative inequality. Its optional common-factor
cancellation is explicit and gives (1,1-z), whose full contact and
relative escape are checked again.

The third control is explicitly nonbinary. It reconstructs the
model A/B in the saturation argument at n=8:

```text
M=293, L=183, p=M-L+2=112,
R=Dz-x, B=1-z^p, A=B+zR.
```

Its coefficient of z is -x. The program checks two inexpensive,
formally independent contact pairs, their simple determinant factor
Dz-x and their proportional evaluated rows. It then constructs the
exact evaluated combination and divides by Dz-x over the integers.
The evaluated multipliers are coprime, and the new row is evaluated
independently with contact M and degree at most L-1. The multiplier
and the divided row both have 2486 bits. Its lower conductor bound
and the upper bound including the multiplier are checked exactly.
Its height exceeds D^(M/4) at this finite scale. The unbounded
failure of a generic price inference follows from the displayed
formula on the owning page, not from that finite comparison. No
binary or positive-word obstruction is claimed from this model.

The [runtime closure](assets/runtime_closure.json) lists the exact
entry point, both retained inputs, every repository module observed
at execution, standard-library and external modules, and the pinned
environment files. Formulas in the entry point reconstruct all other
words and rows. There is no discovery search, optimizer, private
input or cached success dependency.

## Execution

From the repository root, use the prepared environment:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/evidence/main.py
```

The default and `--quick` have identical coverage: 53 exact predicates
using integers and rationals, with one python-flint thread. The
program writes no files and takes less than a second in the checked
environment. A false obligation exits nonzero, including under
`python -O`. Finite success changes no verification tier and leaves
the uniform real-width premise open.
