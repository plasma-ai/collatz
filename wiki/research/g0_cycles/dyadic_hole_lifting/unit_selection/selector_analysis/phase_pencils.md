---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/phase_pencils
desc: "Exact common-phase pencil dynamics and the open interblock norm-packing input."
tags: []
sources: []
created: 2026-10-27T07:40:00Z
updated: 2026-10-27T08:08:53Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/phase_pencils

The full source is a primitive positive literal $3x+1$ rational odd cycle
with every state above one. At least one exponent is one: if all were at
least two, every step would strictly decrease. Fix $a_i=1$ and $j=i+1$.
Place all states using a single boundary $b\in(x_i,x_j]$. After common
power-of-two clearing the anchor weights satisfy $l_i=2l_j$.

## Two exact dynamics

Put $r_k=l_k/l_j$, $A=-x_i-1$, $B=(1-x_i)/2$. The canonical triangle
on $i,j,k$ has, up to a signed power of two, value

$$
T_k=A+r_k(x_k+B).
$$

Its relative coefficient vector is $(1-r_k,r_k-2,1)$, and its actual
primitive divisor changes the value only by a power of two. Zero remains
zero. This identity does not replace the source with independently chosen
congruence edges.

When the common boundary passes the placed third state, $r_k$ doubles,
so $T_k$ becomes $2T_k+x_i+1$. Each third label crosses at most once
over the anchor interval; all other labels use the same moving boundary.
At a fixed boundary let

$$
e=\left\lfloor\log_2(x_{k+1}/b)\right\rfloor
 -\left\lfloor\log_2(x_k/b)\right\rfloor,
\qquad \alpha=3/2^{a_k+e}.
$$

The literal row gives

$$
T_{k+1}=\alpha T_k+(1-\alpha)A
 +\frac{r_k[1+(2^{a_k}-3)B]}{2^{a_k+e}}.
$$

The replay checks this recurrence including the closing row, the phase
switch, and agreement with direct primitive canonical vectors. It also
checks the signed version with offset $-1$. For general multiplier $q$
and offset $\epsilon$, the anchor interval is
$(\max(x_i,x_j/2),\min(2x_i,x_j)]$, and
$A=-(q-2)x_i-\epsilon$, $B=((q-4)x_i+\epsilon)/2$.
The interval may be empty; the $q=3$ specialization is not imposed on
the $5x+1$ controls.

## The refutations and the precise live repair

[[theory/g0_cycles/L2305_phase_pencil_supplier/_index|L2305]] refutes the
assertion that some such pencil has a strict member or two distinct norms
less than two apart. Its source C defeats every common phase but has a
strict ordinary pair. Therefore the following repair remains open:

> Every primitive positive literal rational source above one has a strict
> ordinary pair, or a common-phase adjacent-edge pencil with a strict member
> or two distinct nonzero norms less than two apart.

The pair-filtered source F is an exact first test. It has no strict ordinary
pair, but an actual common-phase four-label gap certificate. The original
bounded pair-plus-triangle and full original canonical-gap suppliers remain
separate open alternatives. An arbitrary phase is not the original fixed
annulus, and arbitrary unit multipliers are not bounded multipliers.

For any two actual nonzero values $v/d,w/d$, with $d$ prime to six, write
$v=\sigma uA_0$, $w=\tau zB_0$, where $u,z$ are positive $2,3$-unit
integers, $A_0,B_0$ are positive integers prime to six, and
$\sigma,\tau\in\{-1,1\}$. The actual signed combination has value

$$
\sigma z(v/d)-\tau u(w/d)=uz(A_0-B_0)/d.
$$

If the norms are distinct, this is nonzero. Their numerators are odd, so
its norm is at most $|A_0-B_0|/(2d)$. A distinct norm gap below two
therefore certifies. Two triangles sharing both anchors use at most four
actual labels. Only common denominator clearing and the vector's true
primitive gcd are allowed.

[[theory/g0_cycles/L2306_moving_annulus_triangle_supplier/_index|L2306]]
separately refutes a strict ordinary pair or a single strict canonical
triangle at any common phase. It does not address the two-member gap
alternative. Exact zeros and distinctness must be retained in every version.

## Why another temporal block is needed

Set $y_k=x_k+1$. Along a run of exponent-one rows,
$y_{i+t}=(3/2)^t y_i$. For a third label $k=i+t$ in that same run,

$$
T_k=y_i\left[r_k\left((3/2)^t-\frac12\right)-1\right].
$$

The bracket is in $R=\mathbb Z[1/6]$. Every nonzero norm is therefore
$mN(y_i)$ for a positive integer $m$ prime to six. Also
$N(y_i)=N(x_{i+1}-x_i)$, because their ratio is two. If that adjacent
pair is nonstrict, no same-run member is strict and distinct norms from
this part of the pencil differ by at least $2N(y_i)\ge2$. This applies
uniformly to all its phases, not merely to one numerical example.

The same calculation holds for offset $\epsilon$ with $y=x+\epsilon$.
The first test verifies 15,161 same-run presentations across W1 through
W4, P, C and the negative integer control through seventeen. The proof
does not assume these finite examples exhaust literal cycles.

For a third state in another one-run, write $y_k=(3/2)^t y_s$. Then

$$
T_k=r_k(3/2)^t y_s-(1+r_k/2)y_i.
$$

Ordinary pair nonstrictness constrains actual differences of states. It
does not yet supply a class-spacing estimate for these two-block forms.
The literal shifted rows are

$$
2^a y_{k+1}=3y_k+(2^a-2).
$$

Their forcing has a fixed sign for $3x+1$; replacing the offset by $-1$
reverses it after shifting by $-1$. The missing input is a consequence of
that sign together with full cyclic closure that forces a strict member
or close distinct norms across blocks. Positivity of forcing alone would
also hold for unsuitable multiplier-five variants and cannot be the proof.

The exact adjacent block-gcd computation on
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/cyclic_blocks|cyclic blocks]]
gives ideal minimum $1/d$ at exponent jumps one or two. On the integer
case it is exactly one. Substituting this ideal fact for a strict
interblock estimate would restore the original gap rather than close it.

## Integer controls

| Literal source | Pencil presentations | Exact pencil zeros | Least nonzero pencil norm |
| --- | ---: | ---: | ---: |
| $3x-1$ through $5$ | 0 | 0 | none |
| $3x-1$ through $17$ | 100 | 6 | 1 |
| $5x+1$ through $13$ | 4 | 0 | 5 |
| $5x+1$ through $17$ | 2 | 0 | 1 |

All four sources survive every ordinary-pair and canonical-phase test.
Distinct integer norm gaps are at least two; equality occurs in the
negative control through seventeen. No integer value of norm below one
is created by phase changes, formal quotienting, primitive division or
discarding zeros.
