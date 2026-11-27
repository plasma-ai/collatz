---
name: research/g0_cycles/primitive_parity_bridge/forcing_reconstruction
desc: "Full forcing and conductor tests for cubic modes, local reductions and conjugated target reconstruction."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/primitive_parity_bridge/forcing_reconstruction

***

## Literal reconstruction after local reduction

Shrinking one real embedding does not produce a target. On the rational
word (1,1,3), an exact reduction of fine-clock half phase 2 is

```text
(5-2*sqrt(6))*(76+31*sqrt(6))/5=(8+3*sqrt(6))/5.
```

The decoded candidate starts at 3/5 and follows 3/5,7/5,13/5,11/5;
it does not close in the original three odd steps. Positive coefficients
and a norm relation have not preserved the literal orbit.

Allowing a new half height and retaining ramified factors gives useful
candidate operations, on integer coefficient pairs (a,b):

```text
d=2: (-a+2b,a-b);
d=3: (-a+3b,a-b), divided by 2 if a,b are both odd;
d=6: (-2a+6b,a-2b), divided by 2 if a is even.
```

These are explicit local reductions, not a closure theorem. All local
normalizations must remain in the forcing reconstruction. The stronger
[[theory/g0_cycles/L2383_single_coordinate_unit_obstruction/_index|single-coordinate obstruction]] already defeats arbitrary localized
units, even with conjugation, on a source with genuine smaller targets.
It therefore cannot be repaired merely by more unit powers or a new height.
[[theory/g0_cycles/L2384_conjugated_quadratic_reconstruction/_index|Mixing phases and conjugating]] escapes both its norm and
conductor barriers with a fully replayed rational target.

This successful operation is not a uniform three-phase reconstruction.
On (1,1,3), no nontrivial target of denominator dividing five has odd
period below three. On (1^12,2,3,7), no signed sum of three distinct
A-clock half phases has matching J_6 norm with any half coordinate of
any positive word at totals (5,8). The evidence compares all 35 target
words, 140 half coordinates counting rotations. Norm is unchanged by
conjugation, so either conductor orientation is covered by this necessary
obstruction. The strict-norm branch reaches both diagnostics instead.

## Cubic characters retain the missing data, not a target

For weighted source phases u0,u1,u2 let

```text
S=u0+u1+u2,
C=(u0-u2)+(u1-u2)*zeta=A+B*zeta, zeta^2+zeta+1=0.
u0=(S+2A-B)/3, u1=(S-A+2B)/3, u2=(S-A-B)/3.
```

This Fourier coordinate change is invertible. It supplies no new
mass-equalization operation. On w=(2,2,2,1,2,1,2,2,1), reduced denominator
2617, the exact three-tick data are

```text
weights=(1,2,1),(1,1,1),(1,1,1),
Q=(4,3,3), S=(24,19,15), alpha=(2,2,1),
C=((-288,-531),(-216,256),(-162,192))/2617.
```

For Y_i=S_i/Q_i the actual equation is
2^alpha_i*Q_(i+1)*Y_(i+1)=Q_i*(3Y_i+1). The values (6,19/3,5) do not
satisfy the literal unit-forcing recurrence; the mass ratios 4/3,1,3/4
are not all powers of two.

Every one of the six positive words at intended target totals (3,5)
has reduced denominator five. A combination of S,C,conjugate(C) and
integral offsets with coefficients in Z[1/6,zeta] has rational denominator
supported only on 2,3,2617. It therefore cannot produce any of these
targets. Introducing a factor five in the coefficient denominator needs
an additional cancellation proof on the intended ordinary-source domain.
This is a rational linear-operation obstruction, not such an ordinary
source theorem. The long word (1^12,2,3,7) has masses 73,73,73,37,10;
its trace and character components retain the factors 13 and 186793
of the full conductor.

Separately, [[theory/g0_cycles/L2388_constant_mass_normalization/_index|L2388 shows that integral constant-mass trace need not normalize integrally]].
The surviving elementary bound is denominator dividing gcd(c,2^a-3^t).
Full ordinary source integrality might impose additional divisibility;
that assertion is open and is not refuted by the rational trace example.

## Localized sign is not an ideal invariant

Z[sqrt(3)] and Z[sqrt(6)] have no norm-minus-one unit, as reduction
modulo three shows. But the allowed localized ring inverts six, and
-sqrt(d) is a unit for d=2,3,6, with negative norm -d. For
 theta=P-Q*sqrt(d) of negative real sign and positive conjugate, its
associate dQ-P*sqrt(d) is totally positive.

On the positive 3x-1 control through 17,

```text
theta=64-27*sqrt(6), N(theta)=-278,
(-sqrt(6))*theta=162-64*sqrt(6), norm=1668.
```

The second element is totally positive and generates the same localized
ideal. Thus narrow sign alone cannot separate this control in that ring.
Restoring the full order and local valuations avoids this error but does
not supply literal reconstruction. On an ordinary positive source, the
natural ideal (theta,theta*S_j,...) is already (theta); its principal
status does not yield an additional contradiction.

## What remains to be supplied

The [[theory/g0_cycles/L2381_rational_half_return_rank/_index|formal rational-function barrier]] prevents a globally
intertwining shortcut. It leaves source-dependent phase selection and
piecewise word decoding open. The live operation uses actual mixed-tick
forcing, retains both conductor orientations and all bad-prime valuations,
and verifies one complete target. A proof must force that target's
existence, positivity, nontriviality and primitive period below the original
K, or force a nonzero strict-norm witness. Each of these obligations
remains visible even when a local reduction succeeds.
