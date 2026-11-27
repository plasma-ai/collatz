---
name: theory/g1_tower/L3202_source_norm_block_transport/_proof
desc: Parity-preserving integral charts transport independent pairs, polygon vertices compute the full price, and a Gram comparison bounds it.
tags: []
sources: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:12:32Z
---

# theory/g1_tower/L3202_source_norm_block_transport/_proof

***

For an integer $u$ with $u_1$ odd,

$$\gcd(u_1,2^H u_2-\rho u_1)=\gcd(u_1,u_2).$$

Thus $B_j$ bijects primitive odd-first-coordinate coefficient vectors
with primitive odd-slope pairs in the source class. The unimodular
$U_j$ preserves primitivity, independence and the first-coordinate
parity. All cuts consequently use the same admissible coefficient set.

A norm is coercive, so the two minima defining a shortest admissible
vector and a shortest one outside its line are attained. This pair
attains $\sigma_2$: one vector of any independent admissible pair is
outside the first vector's line, and the first vector costs no more
than either member of that pair.

Transporting these two coefficient vectors unchanged from $g_n$ to
$g_m$ gives $\sigma_2(g_m)\le C_{n,m}\sigma_2(g_n)$, proving the gain
inequality. Applying successive norm comparisons to an arbitrary real
vector proves submultiplicativity.

For $g_n(w)=\|T_nw\|_1$, the unit ball is a compact convex polygon.
Its vertices occur on the lines where a nonzero row of $T_n$ vanishes:
inside any sector with fixed coefficient signs, the norm is linear,
so that part of the unit sphere is a line segment. On each polygon
edge the convex function $g_m$ has its maximum at an endpoint.
Every vertex direction is therefore among $(t_2,-t_1)$, proving the
finite maximum formula. Redundant row directions cause no problem.

The positive-semidefinite hypothesis gives, for every real $w$,

$$
\|T_mw\|_1\le\sqrt d\,\|T_mw\|_2
\le2^{-k}\|T_nw\|_2
\le2^{-k}\|T_nw\|_1.
$$

Finally L3200 identifies $h_j(z)$ with the coefficient cost of the
unique rational preimage $P_z$. If $L$ clears it, the image is $Lz$.
For primitive $z$ its full gcd is exactly $L$, and the divided cost
is $D(LP_z)/L=h_j(z)$. No odd or even content has been credited
without its full lift cost.

When the source classes are prefixes of one integer orbit, both
transported forms evaluate at that same original integer. Independent
images cannot both vanish there. This conditional application supplies
no assertion that the finite source classes have one integer realizer.
