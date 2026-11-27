---
name: research/g0_cycles/source_context_carries/profile_selection/residue_selection
desc: "Full-modulus binary coefficients and affine corridors construct native witnesses but not an ordinary supplier."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/residue_selection

***

Put $w_i=g^{K-1-i}2^{e_0+\cdots+e_{i-1}}$,
$\rho=\sum_iw_i$, and $G=\gcd(2^A-g^K,\rho)$.
A binary profile pays the full native determinant exactly when
$\sum_iw_iH_i=0\bmod G$. The automaton tracks this entire
residue, current height, and whether a zero occurred. It anchors
$H_0=1$, forbids $1\to0$ at exponent one, and keeps the seam.
Bitset rotations implement exact residue addition; predecessors
reconstruct witnesses. No target is an input.

An independent block calculation partitions the word into runs of
ones ending with an exponent at least two. In a block legal
heights are zeros followed by ones; the first block is all ones.
For $R_b(s)=\sum_{j=s}^{\ell_b-1}w_{b,j}$, the polynomial
$$
z^{R_0(0)}\prod_{b>0}\left(\sum_{s=0}^{\ell_b}z^{R_b(s)}\right)
\quad\text{in }\mathbb Z[z]/(z^G-1),
$$
with the all-one term removed, counts proper anchored profiles.
Its zero coefficient is the missing binary supplier. Complete
integer coefficient supports and independent Boolean supports
agree on all seven fixtures.

| Source | $G$ | Proper profiles | Zero profiles | Constructed minimum |
| --- | ---: | ---: | ---: | --- |
| $122$ | 1 | 1 | 1 | $23\to19$ |
| $11222$ | 1 | 3 | 3 | $283\to227$ |
| $1^7 2^{10}$ | 71 | 511 | 16 | $3496357\to2775461$ |
| bad40 | 124585 | 849346559 | 15193 | $795087143808265\to510144345284873$ |
| relation40 | 124585 | 1061683199 | 139839 | $858608434816273\to501747393515513$ |
| $5x+1$ through $17$ | 3 | 1 | 0 | none |
| $5x+1$ through $13$ | 3 | 0 | 0 | none |

The forty-letter supports have 124585 and 124560 residues. Target
maxima 3603388916734919 and 4142998241618759 exceed source maxima
3229928244530855 and 3458006026534727. These are minimum reductions.

## Affine rounding and the missing implication

For an admitted carry $u$, test all real slopes with
$$
\max_i(u_i-\alpha X_i)-\min_i(u_i-\alpha X_i)<c.
$$
For $X_j>X_i$, the interval is
$$
(u_j-u_i-c)/(X_j-X_i)<\alpha<(u_j-u_i+c)/(X_j-X_i).
$$
The intersection is an exact all-real test. Given the already
admitted class $u=qX\bmod c$, a suitable $\beta$ gives
$$
u_i=qX_i+c\left\lfloor(\alpha-q)X_i/c+\beta\right\rfloor .
$$
Fitting the corridor does not pay the class. Exactly 2319 of 15193
bad40 profiles and 19579 of 139839 relation40 profiles fit.
All sixteen profiles of $1^7 2^{10}$, one of $122$, and three of
$11222$ fit; the multiplier-five fixtures have no binary profiles.

An averaged-charge argument fails on an ordinary row.
For $4\cdot7-3\cdot9=1$ and
$u_i=\lfloor x_i/3+\beta\rfloor$, $0\le\beta<1$, the charge is
$-1$ below $\beta=2/3$ and $3$ otherwise. Its mean is $1/3$
but it is never binary. A mean does not supply literal charges
or cyclic legality.

The complete primitive binary-necklace census for $2\le K\le19$
contains 58634 necklaces. Exactly 13079 have $D>0$ and rational
unit minimum greater than one; 13078 have a corridor witness.
The remaining eighteen-letter source has no admitted anchored
binary profile. No modulus-cap cases are omitted.
[[theory/g0_cycles/L13142_native_height_repairs/_index|L13142]]
gives its direct 13823-mask exclusion and height-two repair.

## Ordinary failure point

**[GAP19-D]** At $g=3,c=1,G=D$, prove that the distinguished
zero coefficient is positive on a globally least-minimum
nontrivial source, or supply useful larger heights. Finite
admission does not establish uniform nonemptiness.

Residue saturation is too strong. Conditional on the published
input retained by
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
for $K\ge1024$ and $D>0$,
$$
D>3^K/(720K^{14})>2^K.
$$
The first bound follows from L328's gap, $\log2>1/2$ and
$\exp(t)-1>t$, weakening $K^{133/10}$ to $K^{14}$.
The second is checked exactly at 1024; its ratio increases since
$(1+1/K)^{14}\le(1-14/K)^{-1}\le1024/1010<3/2$.
At most $2^K$ masks cannot cover all residues. This retains L328's
published-source qualification; its proof is not re-derived or
regraded here. It says nothing against the distinguished zero
coefficient. Closed ordinary integrality must do more than native
residue density.
