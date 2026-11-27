---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources
desc: |
  Equal denominator evaluations combine actual component sources;
  exact projected images separate cofinal feasibility from the open value-price bound.
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T13:10:52Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/binary_repairs|binary_repairs]]: Common-polynomial, product and equal-value constructions retain their
exact finite scopes; specialized shift and paid Gaussian failures leave value arithmetic open.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/evidence/_index|evidence/]]: Exact reconstruction of joint coefficient lifts, projected images,
monomial determinants, specialized operators and retained cyclic controls.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/price_scope|price_scope]]: Exact index and integer-price bounds, paid bank transport, odd value
divisors and parity-cylinder identities delimit necessary arithmetic inputs.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/_index|reflection/]]: Two reflection characters give an exact matching Thue image; complete
boundary tests leave the ordinary cofinal price estimate open.

***

The target is L527. The entire literal source, its original shift and
every shallow burst remain in scope. The formal calibration is the
offset-six Thue source with $c_{p_j}=2^j$, where

$$
p_{2m}=2m^2+14m+t_m,\qquad p_{2m+1}=2m^2+16m+8,
\qquad t_m=\operatorname{digit\_sum}(m)\pmod2.
$$

The ordinary identity $1+\sum_{j<J}c_{p_j}=2^J$ holds. Partitioning
the run index modulo a power of two gives components $\Phi_i$ whose
sum is $\Phi$; an individual component is not itself asserted to be a
literal reset word. A theorem for this formal family would still need
a separate actual-H1 transfer.

## Equal values and exact source lifts

Let $(A_i,B_i)$ have coefficients in $\mathbb Z_{(2)}$, degree at most
$D$ and their stated individual contacts. At $\xi=2/3$ write

$$
u_i=3^{D+k}B_i(\xi),\qquad v_i=2^k3^D A_i(\xi),
\qquad \alpha_i=\xi^k\Phi_{i,2}(\xi).
$$

Suppose these coordinates are integers and $u_i=u$ for all $i$.
With $B=B_0$ and $A=\sum_i A_i$ the evaluated identity is

$$
B(\xi)\Phi_2(\xi)-A(\xi)
=\sum_i\bigl(B_i(\xi)\Phi_{i,2}(\xi)-A_i(\xi)\bigr).
$$

Hence the combined integer pair is $(u,\sum_i v_i)$, with precision
at least the minimum component precision. Only $u>0$ and
$v=\sum_i v_i\ge0$ are needed. Large opposite component values may
cancel exactly in $A$; their absolute sum is not an additional price
under this value interface. The actual order and the full odd gcd of
the final pair must be recomputed.

For two components, $B_0-B_1=(3Z-2)C$ with
$C\in\mathbb Z_{(2)}[Z]$, since division by the leading coefficient 3
is legal. This explains the evaluated identity but does not preserve
the old single-source contact: the extra term $(B_0-B_1)\Phi_1$
vanishes at $\xi$ only. For different component degrees $D_i$, take
$D=\max_iD_i$ and scale their polynomials by $3^{D_i-D}$. The odd
coefficient denominators are legal and preserve the integer coordinates
in the common convention. Individual contacts remain individual.

[[theory/g1_tower/L3320_priced_source_images/_index|L3320 supplies the legal odd-lift consumer]]:
at one fixed ordinary positive bank $Y$, compatibility is
$\alpha=\sum_i\alpha_i=-Y$, so any such positive pair of order $W$
satisfies $2^W\le uY+v\le Y(u+v)$. No coefficient-height assertion
or infinite integer realization follows merely from a lift.

## Projecting the joint lattice

Suppose the odd-saturated component images have row bases
$E_i=\langle(p_i,r_i),(0,m_i)\rangle_{\mathbb Z}$. Set

$$
p=\operatorname{lcm}_i p_i,\qquad
m=\gcd_i m_i,\qquad r=\sum_i r_i p/p_i.
$$

The exact image of the equal-first-coordinate lattice under addition
of the second coordinates is

$$
E_{\rm sum}=\langle(p,r),(0,m)\rangle_{\mathbb Z}.
$$

Indeed $u=pt$ and $v_i=tr_i p/p_i+m_i z_i$; Bezout gives exactly
$m\mathbb Z$ for the sum of the last terms. This proves both
inclusions and supplies the component lifts. If each $E_i$ is the
full congruence lattice of order $W_i$ at $\alpha_i$, the projection
is exactly the full congruence lattice of order $\min_iW_i$ at
$\sum_i\alpha_i$. Thus positivity of each component is an optional,
strictly stronger restriction than positivity of the final pair.

At $(D,L)=(64,112)$ the component orders are126 and127; at
$(187,264)$ they are282 and281. Exact minimization and coefficient
lifting give:

| D,L | W | u | v | certified saving |
| --- | --- | --- | --- | --- |
| 64,112 | 126 | 8128313000973510525 | 7685752373179404608 | greater than 62 bits |
| 187,264 | 281 | 388634407411291584847303226421836294201051 | 7831442748615676201570877235676272904320192 | greater than 138 bits |

The actual orders equal the displayed $W$. The component values in
these lifts have opposite signs. Requiring both to be nonnegative
still gives exact retained witnesses with order 128 and saving greater
than 48 bits at the smaller cut, and order 288 and saving greater than 100
bits at the larger cut. Their final odd contents are 555 and 7. The
combined polynomial pairs in these latter witnesses have formal
contact 8, not the old 112 or 264.

## Cofinal feasibility and the remaining arithmetic

[[theory/g1_tower/L3322_relaxed_monomial_images/_index|L3322 supplies explicit cofinal full images at relaxed contacts]].
For increasing supports and strictly increasing coefficient orders
$G_j=v_2(c_j)$, put

$$
t=p_{j+1}-p_j,\quad L=p_{j+1},\quad
D=\max(p_j,p_{j-1}+t,t),\quad W=k+L+G_j.
$$

Two monomial truncations of degree at most $D$ and contact $L$ have
odd-saturated image exactly $\Lambda_W(\alpha)$. Applying this to
each component and using the projection above produces cofinal joint
full images too. For the Thue supports $L/D\to1$: this says nothing
about L3002's original forced contact, height or repeated-factor
hypotheses.

The minimum price of this relaxed construction is exactly
$P_W(\alpha)$. By
[[theory/g1_tower/L3321_fixed_value_filtration/_index|L3321's value-price characterization]],
unbounded saving holds exactly outside negative rational values.
This identifies the missing arithmetic theorem, not an impossibility
of proving it using actual literal coefficients. The ordinary bank
ceiling is the intended consumer of a successful contradiction.

Individual component irrationality is insufficient. Take an irrational
$\beta\in\mathbb Z_2$, with $\alpha_0=\beta$ and
$\alpha_1=-8-\beta$. Both individual prices escape, but any positive
joint triple satisfies
$2^W\le8u+v_0+v_1\le8(u+v_0+v_1)$. This is a coherent value control,
not a literal Thue counterexample. The complete seed-seven source has
component values $-1112/567$ and $-3424/567$, summing to -8. At its
cut (8,16) the two component images have rank one and retain these roots.
At the relaxed cuts of L3322 the full source has full congruence image
and price exactly $2^{W-3}$: the cyclic ceiling is attained.
The source algebra also transports to odd multiplier five, as checked
in the finite replay. Negating the bank removes the positive nonzero
consumer rather than excluding the sign-control root. Any eventual
orbit contradiction therefore still needs arithmetic specific to its
actual positive source; no such distinction is supplied by image rank.

## End-to-end obligations

1. Retain the complete literal source of one hypothetical positive
   divergent H1 orbit, with its same original bank and all shallow bursts.
2. Use exact source contact, odd lifts and residual precision. Cofinal
   rank at the formal endpoint cuts is supplied by L3309; cofinal full
   images at the relaxed monomial cuts are supplied by L3322.
3. **Open:** prove $P_W(\alpha)=o(2^W)$ from the actual literal arithmetic,
   or construct an explicitly sufficient paid family. For the Thue
   calibration this asks that its total dyadic value is not a negative
   rational. Formal nonrationality does not answer it.
4. **Open, separate:** transfer a paying formal-family theorem to arbitrary
   H1 sources, or prove the price estimate directly for those sources.
5. Use $2^W\le uY+v\le Y(u+v)$ at the one fixed positive integer $Y$
   to contradict cofinal saving.

[Binary repairs](binary_repairs.md) retain the tested constructions and
their exact failures. [Price scope](price_scope.md) retains the index,
bank and peak-window corrections. The original L3002 arithmetic
hypotheses, L1467 and L527 remain open. All arguments are author-recorded;
the [evidence](evidence/_index.md) certifies its stated finite domain only.

## Matching reflection contacts

[[theory/g1_tower/L3324_matching_reflection_images/_index|L3324 gives an exact matching Thue image]] with two reflection characters, full original-prefix pullback and an intrinsic price sandwich within one bit. The [reflection construction](reflection/_index.md) retains its proof interface, complementary rank exceptions, two finite doubling chains and failed scalar price recurrences. Cofinal price and arbitrary-H1 transfer remain open.
