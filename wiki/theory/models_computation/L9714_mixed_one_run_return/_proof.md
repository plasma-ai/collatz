---
name: theory/models_computation/L9714_mixed_one_run_return/_proof
title: "Proof of L9714"
desc: "A compatible mixed one-run return."
tags: []
sources: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:30:00Z
---

# Proof of L9714

***

Set $A=112$, $B=1126$, $U=1112$ and use the first state of
[[theory/models_computation/L9713_long_one_run_descent/_index|L9713]]:

$$
H(x)=\frac{409x-133}{486},\qquad J(x)=\frac{409x+65}{432}.
$$

Put $S_0=BUB^2$ and $T_0=114123214131321116$. Their types
are $(16,35)$ and $(18,38)$. The following fixed identities are
verified by direct affine composition:

$$
F_{T_0}H=JF_{S_0},\qquad F_{3124}J=JF_B,\qquad F_1J=HF_A.
$$

Therefore, for every $q\geq2$, $h\geq1$,

$$
BUB^qA^h\longmapsto T_0(3124)^{q-2}1A^{h-1}
$$

returns to H. The prefix adds two odd steps and three halvings; the
final 1 replacing A removes exactly those amounts. Each intervening
3124 loop has the same type as B. Thus this is a recurring H-to-H
return through the transient J, with exact counts for every parameter.
It can concatenate with the neutral A and all the B-run modules of L9713.

## Height with a mixed prefix

At an initial ordinary B cut x, its native cylinder gives $x\geq391$
(the modulo-three class needed for that bound is also supplied by
incoming exponent two at every parsed module boundary). The finite
source prefix has every production at most
$T(x)=(27x+19)/4$. Every target production of $T_0$, of a 3124
loop starting from $J(F_{S_0}(x))$, and of the final 1 at that state
is at most $B_0(x)=(409x+209)/72$.
These are coefficient and endpoint inequalities for fixed words, all
reconstructed in `mixed.py`. A production inside $T_0$ attains $B_0$.

Additional source B's decrease each ordinary cut, so monotonicity
bounds any number of J loops and the eventual exit by the same line.
The internal U does not require a new global maximum assumption:
the complete mixed prefix is already charged to a real production
$T(x)$ at its initial B. The remaining neutral A blocks satisfy

$$
T(H(x))=\frac{409}{486}T(x)-\frac{266}{243}.
$$

Every charged $T(x)$ is a genuine source production and is at most
the source maximum M. L9713 supplies the same bound for the unmixed
modules. Therefore every target production satisfies

$$
M'\leq\frac{409M-532}{486}<M.
$$

Both H and J are positive at all applicable ordinary source cuts.
They have only two and three in their coefficient denominators.
The same closed-cut denominator intersection as in L9713 supplies one
integer target cut, then all positive odd native target labels. The
preserved type and $E<2n$ give nonterminality. The theorem has no
conductor gate, but it does require the stated cyclic parse.

The positive native rational fixture $BUB^2A^{11}$ has type $(49,79)$,
source maximum
$2338691133612941245930055684/365163580576697057763005$ and target
maximum
$1967758038318572359569265136/365163580576697057763005$.
It attains the bound exactly and is checked at every phase.

## Why a transient state matters

The two H slopes of L9713 have ratio $339/409$, outside the group
$2^{\mathbb Z}3^{\mathbb Z}$. Every affine native word transition
preserves slope valuations away from two and three. Thus the displayed
states cannot be joined by such a transition, even after phase rotations.
Moreover U fixes $-65/49$, which H sends to $-613/441$; the latter
has denominator divisible by three, impossible as the fixed point of a
closed positive-exponent word, whose conductor is coprime to three.
This rules out a pure U-power recurring row at H. It classifies a
formal identity and is not an ordinary-cycle exclusion by a negative
real fixed point. The B-containing prefix above supplies a concrete
repair outside both obstructions.


[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/_index|Executable evidence]] reconstructs the finite exact calculations used here.
