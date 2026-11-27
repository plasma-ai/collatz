---
name: theory/g2_divergence/native_remainder/L9162_reduced_shadow_transport/_proof
title: Proof of L9162
desc: Full rational reduction preserves the exact ordinary-output congruence and exposes the branch-dependent reset.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:20:00Z
---

# Proof of L9162

Use the notation of the
[[theory/g2_divergence/native_remainder/L9162_reduced_shadow_transport/_index|statement]].
The gcd formula is the full reduction of
$a=z-(128/13)3^kY$. Its denominator divides $13Q$ and is odd.
Since $3^k/13$ is a 2-adic unit,
$$
v_2(z-a)=7+v_2(Y).
$$
In particular $a$ and $z$ have the same branch. Write the two integer
updates as
$$
z'=\frac{3^bz+1-b}{2},\qquad
Y'=\frac{3^eY+1-e}{2}.
$$
Substitution, using $k'+e=k+b$, gives
$$
z'-\frac{128}{13}3^{k'}Y'
=\frac{3^ba+1-b}{2}-\frac{64}{13}3^{k'}(1-e).
$$
This proves the claimed update without assuming $k\ge0$ or that an
affine carry is integral. For an even output the correction vanishes and
$v_2(Y')=v_2(Y)-1$. For an odd output the new depth is exactly
$v_2(Y+1)-1$. Naming this latter valuation a reset does not bound it.

Two odd-denominator 2-adic integers of difference valuation $m\ge0$
have the same first $m$ native letters and different next letters.
Indeed every common branch divides their difference by 2 and multiplies
it by an odd number; after $m$ steps the difference is odd. Apply this
with $m=7+v_2(Y)$. In the binary block language the only place where a
new choice of next letter is allowed is position 2 of a block (positions
start at zero). At position 3 that choice has already been fixed by
position 2. Because $m\ge7$, the comparison includes that preceding
choice position even when the initial block is partial. Thus the first
disagreement is immediately illegal unless it occurs at position 2.
At position 2 the other block can be chosen; its remaining legal
continuation has no bound supplied by this argument.

## Relation to the synchronized remainder

For a binary source let $z_i=z(7i)$, $c_i=172-36s_i$,
$R_i=(13z_i-c_i)/128$, and use the fixed initial $R=R_0$.
With $K_i=5i-O_Y(0,7i)$ and $B_i=3^{K_i}Y(7i)-R_i$,
the moving shadow at a block boundary is
$$
a(7i)=\frac{c_i-128B_i}{13}.
$$
For $t=7i+h$, the coordinate in
[[theory/g2_divergence/native_remainder/L9156_binary_carry_credit/_index|L9156]]
is instead based at $z_i$:
$$
a_{\mathrm{block}}
=z_i-\frac{2^{7+h}}{13}3^{5i-O_Y(0,t)}Y(t).
$$
Its difference from $z_i$ is divisible by $2^{7+h}$ in $\mathbb Z_2$,
so it follows the source for its first $h$ branches. Multiplying this
difference by $3^{O_z(7i,t)}/2^h$ gives exactly $z(t)-a(t)$.
Consequently $a(t)=S^h(a_{\mathrm{block}})$: these are different
coordinates of the same actual comparison, with their clocks retained.

## Sharp ordinary controls and limits

The evidence reconstructs the original sources, rather than replacing
them with convenient new lifts:

| Original source | Original output | Clock | $k$ | $B$ | Reduced shadow | Output depth | Legal exit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $572072$ | $58100$ | $7$ | $1$ | $4$ | $-340/13$ | $5$ | $12$ |
| $42663920682412258583204444$ | $4333054444307495012356700$ | $63$ | $12$ | $2968996$ | $-380031316/13$ | $13$ | $20$ |
| $42663920682412258583204444$ | $4333054444307495012356700$ | $70$ | $10$ | $5636452$ | $-721465684/13$ | $6$ | $13$ |

All exits in this table are inside the retained source guards.
The 512 nine-symbol cylinders give 28,672 checked literal updates,
including an integral reduced shadow and negative literal count
difference. One such state is
$$
(r,t,z,Y,k,a)=(7000238613841138268,52,
699905641268065744616,213252500073863781558,-1,200/13).
$$
This is not a counterexample to a synchronized $K_i\ge0$ assertion.
Neither that assertion nor integral $B_i$ is assumed here.

The ordinary pair fixes the actual valuations. The algebra also makes
sense for rational controls, but gives no ordinary-spacing bound for
them. Reduction alone does not furnish the missing upper estimate:
$$
dz-n=\frac{128\,3^{\max(k,0)}Y}{g}.
$$
An Archimedean bound on this expression still contains the uncontrolled
output height and count. A positive lower carry floor does not remove them.
