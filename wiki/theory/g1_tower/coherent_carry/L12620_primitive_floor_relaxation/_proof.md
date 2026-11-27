---
name: theory/g1_tower/coherent_carry/L12620_primitive_floor_relaxation/_proof
desc: All consecutive-block primitive difference floors on the rising-depth H1 word admit one fixed real shadow.
tags: []
sources: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:24:49Z
---

# theory/g1_tower/coherent_carry/L12620_primitive_floor_relaxation/_proof

***

## Exact valuations on finite integer realizers

The head relation is
$$
x_{j+1}=\frac{3^j x_j+3^j-2^j}{2^{j+1}},\qquad
2x_{j+1}+1=\frac{3^j(x_j+1)}{2^j}.
$$
The head depths $j$ and $j+m$ differ, so the difference of the
two odd head states has exact 2-adic valuation $j$.

If the original source $x_1$ is zero modulo three, $x_1+1$ is
a 3-adic unit. The relation gives $v_3(2x_2+1)=1$ and
$x_2\equiv1\pmod3$. Inductively every head $x_j$, $j\ge2$,
is $1$ modulo three and
$v_3(2x_j+1)=j-1$. Subtracting two such expressions of
different valuation gives
$v_3(x_{j+m}-x_j)=j-1$ for $j\ge2$.

The original clock is $n_j=(j-1)(j+2)/2$ and the odd count
is $S_j=j(j-1)/2$. Hence the odd part of this difference,
divided by $3^{S_j}/2^{n_j}$, has exact reduced denominator
$3^{(j-1)(j-2)/2}$. This conclusion holds on each sufficiently
long finite integer realizer, not on an arbitrary real shadow.

## All real floors with one fixed parameter

Set $M_*=2^{64}-1$ and apply the displayed affine relations
over the rationals. All carries are positive. These head
coordinates satisfy
$$
X_j\ge16\cdot6^j\qquad(j\ge1).
$$
For $j\le7$, each multiplier is at least $3/4$, and the
exact inequality $(3/4)^6M_*>16\cdot6^7$ proves the bound.
For $j\ge7$ each next multiplier $3^j/2^{j+1}$ exceeds 6,
so induction continues it.

For $j\ge2$, every single-block multiplier is at least $9/8$.
Any $m$-block multiplier is therefore at least $9/8$, with
positive additive carry. It follows that
$$
X_{j+m}-X_j>X_j/8\ge2\cdot6^j>2^j3^{j-1}.
$$
For $j=1$, the one- and two-block differences are
$(1-M_*)/4$ and $(29-5M_*)/32$, whose absolute values exceed
2. Three or more blocks have multiplier greater than $9/8$,
so the same argument handles them. This proves every stated
floor, without a bound on block memory.

## H1 and the missing integer compatibility

On the formal word, every run head is pd: a future head
gains three in depth score and loses at least four in clock
penalty per run. Interior odd scores decrease, and zero
scores cannot exceed the positive head score.
For a point with $r$ ones left in run $j$, the current depth
or the next head gives envelope at least
$\max(3r,3(j+1)-2(r+1))$, which grows with $j$.
At the intervening zero the next head gives $3(j+1)-2$.
The future maximum is finite because elapsed clock to
later heads grows quadratically while their depth grows
linearly. Thus the word is H1. Its complete-block totals are
$$
N_J=J(J+3)/2,\qquad D(N_J)=J(J+1)(J+2)/6,
$$
and the depth average diverges.

The real parameter $M_*$ has initial actual depth 64, not
the word's depth one. No formal valuation is being assigned
to this parity-wrong real path. For any finite horizon,
CRT does supply an integer in the required binary parity
class, zero modulo three and greater than $M_*$. That
source depends on the horizon. This does not preserve one
ordinary integer source at all horizons and does not
refute L527.
