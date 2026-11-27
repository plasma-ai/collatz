---
name: theory/g2_divergence/L4901_formal_tail_minimum_transfer_failures/_proof
title: Proof of formal tail minimum transfer failures
desc: A complete author-recorded argument with exact coefficient normalization and explicit
  scope.
tags: []
sources: []
created: '2026-10-26T05:50:25Z'
updated: '2026-10-26T05:50:25Z'
---

# Proof of formal tail minimum transfer failures

***

The tapes and constants below are those of
[[theory/g2_divergence/L4900_balanced_excursion_two_period_supply/_index|L4900, which supplies H2, DIV* and irrationality]].
Write `a=3/2`, `D=D_j=j+8`, and let t_j be the stage start. Follow the
prescribed real branches from z_0=4. The stage bounds give

```text
(4/3)z_j < z_(j+1) < (8/3)z_j+2 <= (19/6)z_j,
z_j>=4.
```

At intermediate positions the real value is at least the stage-start
value. This follows from expansion of each deep and shallow block,
and from the final even chain decreasing to a larger next endpoint.
Thus z_t tends to infinity. Both notions of future tail minimum use
weak inequality against every strictly later time.

## Ordinary height

Take k=1. After the third odd step of a stage,
`z=(27/8)z_j>(19/6)z_j>z_(j+1)`. All subsequent odd steps in that
run have still larger values. Its final even step leaves at least
`(a^D/2)z_j`, also larger than the next endpoint since D>=8.
Shallow blocks increase their starting value. The final extra-even
chain decreases strictly to z_(j+1), so every earlier point in that
chain is larger. Therefore a future tail minimum in this stage can
occur only at offsets 0,1,2, with depth at least D-2.

## The future depth envelope

Take k=2. Define

```text
E_t=max_(u>=0)(3d_(t+u)-2u), U_t=z_t^3 a^E_t.
```

The maximum is finite: depth grows only linearly in the stage number,
whereas the distance through the intervening stages grows quadratically.
At a stage start the maximum is `3D`. In the first deep run, at offset
0<=i<=D, the only competitors that can maximize the score are the
current depth and the beginning of the second deep run:

```text
E_(t_j+i)=max(3(D-i), D-2+2i),
U_(t_j+i)/U_(t_j)=max(1, a^(5i-2D-2)).                (1)
```

Indeed, inside each later odd run its score decreases by five per step;
the plateau has depth at most two; and the next stage's depth D+1
arrives only after the two deep runs, the long plateau and the extra
zeros. Every still later stage is farther away by more than its depth
increase can offset. These comparisons also prove E_(t_j)=3D.

At the next stage E=3(D+1), so

```text
U_(t_(j+1))/U_(t_j) < (19/6)^3 a^3
                  = (19/4)^3 < a^12.                (2)
```

The last inequality follows from `19/4<a^4=81/16`. By (1)-(2), a
first-run position with `5i-2D-2>=12` is already above the next stage
and cannot be a future tail minimum.

No later position in this stage is a U-tail minimum either. At the
zero preceding the second deep run, that upcoming run gives
`E>=3D-2` and `U^(1/3)>=a^(2D-2/3)z_j`, larger than
`a^(D+1)z_(j+1)`. For D>=8 this follows from `a^(D-2)>19/6`.
Along the second deep run, `E>=3d` yields
`U^(1/3)>=(1/2)a^(2D)z_j`. After its even step and throughout the
shallow plateau, already `z>=(1/4)a^(2D)z_j`. Both bounds exceed
`a^(D+1)z_(j+1)` because `a^D>=a^8>19`.

Finally consider a position s>=1 extra-even steps before the next
stage. Its real value and envelope satisfy

```text
z=2^s(z_(j+1)-1)+1 >= (3/4)2^s z_(j+1),
E>=max(0,3(D+1)-2s).
```

If `2s<=3(D+1)`, the ratio of its U cube root to the next one is at
least `(3/4)(2/a^(2/3))^s>1`; at s=1 this is `a^(1/3)>1`, and
it increases with s. If `2s>3(D+1)`, that ratio is greater than
`(3/4)(2^(3/2)/a)^(D+1)>1`. Thus these positions cannot be minima.

Every U-tail minimum consequently has

```text
i < (2D+14)/5,
d_(t_j+i)=D-i > (3D-14)/5.
```

As E_t>=0, U_t>=z_t^3 tends to infinity. A sequence tending to infinity
attains a minimum on every suffix: beyond a finite initial portion all
values exceed the first suffix value. Hence the sets of future tail
minima of both z and U are cofinal. Their depth bounds tend to infinity,
while the tapes have cofinally many depth-two pd anchors.

## Exact limitation

These results refute the two stated implications from formal H2/DIV*
and a positive real affine trajectory to shallow future minima. They
do not refute an integer-specific implication. The same finite words
have positive integer completions, but those completions depend on the
horizon. The infinite tapes have irrational two-adic seeds by L4900.
A repair must keep shallow and minimum endpoints separate, or supply an
additional constraint specific to one fixed positive integer.
