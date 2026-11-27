---
name: theory/g1_tower/L3456_integral_lift_phase_bound/_proof
desc: Integral evaluation fibers have rational dual phases; exact lower certificates separate expensive minima from an affordable source subfamily.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3456_integral_lift_phase_bound/_proof

Let $K$ be the integral contact module and $J$ its full integer
evaluation kernel. By
[[theory/g1_tower/L3453_contact_defect_image_update/_index|L3453's integral factor identity]], $J=(3X-2)K(D-1,L)$. Fix a full integer basis
$j_1,\ldots,j_r$ and its rational dual $y_i$ inside their real
span, so $\langle y_i,j_k\rangle=\delta_{ik}$. Every lift of a
fixed image is $u'=u+\sum z_kj_k$, $z_k\in\mathbb Z$. Thus

$$
 \langle y_i,u'\rangle\equiv\langle y_i,u\rangle\pmod{\mathbb Z}.
$$

Put $\eta_i=\operatorname{dist}(\langle y_i,u\rangle,\mathbb Z)$.
Duality between the maximum norm and the sum norm gives

$$
 \|u'\|_\infty\ge\frac{\eta_i}{\sum_k|y_{i,k}|},\qquad
 \sum_kw_k|u'_k|\ge
   \frac{\eta_i}{\max_k(|y_{i,k}|/w_k)}.
$$

These lower bounds hold for every integral lift, regardless of how a
reduction algorithm selected the displayed representative. Fullness of
$J$ matters: a dual for a proper sublattice would not certify all lifts.

For $\xi_i=\langle y_i,u\rangle$, set
$u_\perp=u-\sum_i\xi_i j_i$. It is perpendicular to the span of
$J$. Orthogonality gives the exact least squared Euclidean lift norm

$$
 \|u_\perp\|^2+
    \min_{z\in\mathbb Z^r}\left\|\sum_i(\xi_i+z_i)j_i\right\|^2.
$$

The phases $\xi_i\bmod\mathbb Z$ are independent of the chosen lift
and are additive on the actual image. They are rational because the Gram
matrix of the integer basis has a rational inverse. This is information
about the integral fiber, not just its image covolume or real direction.

The contact update transports it explicitly. With defects $c,d$,
correction $z$ and modulus $\beta$ from L3453, a dual $y$
of the new evaluation kernel pairs with the constructed lift as

$$
 \langle y,u'\rangle
   =k\langle y,u_v\rangle+l\langle y,u_w\rangle
     -\frac{kc+ld}{\beta}\langle y,z\rangle\pmod{\mathbb Z}.
$$

This equality supplies no quantitative smallness by itself.

## A complete finite burst obstruction

Define the formal source with gap-one tolls $c_{e_j}=2^j$. Starting
at $e_0=0$, block $i\ge0$ contains
$7i+(\operatorname{popcount}(i)\bmod2)$ increments of size two,
followed by an increment of size $15(i+1)+3$. The source for the
finite test is its exact truncation through degree 306. Take initial
depth three, $D=80,L=153$, and paid weights $a=1,b=27$.

The full image has common precision $e=179$. Use the finite source
metric of [[theory/g1_tower/L3455_real_tail_lift_bound/_index|L3455]], with
$N=306$, and its two Gauss rows. The complete evaluation kernel has
seven retained basis rows with coefficient-height bit lengths
$51,51,51,92,93,157,160$. Dividing each by $2-3X$ gives a full
primitive lower-degree contact kernel. The evidence checks its rational
dimension and integral primitivity before using its duals.

For coordinate weights

$$
 w_{P,j}=2^j3^{80-j},\qquad w_{Q,j}=27\,2^j3^{80-j},
$$

the exact rational dual bounds imply:

| Source-aligned Gauss row | Every lift has height greater than | Every lift has weighted cost greater than |
| --- | --- | --- |
| First | 2^156 | 2^240 |
| Second | 2^157 | 2^242 |

Both rows have odd bank content one. Their primitive coefficient gain is
therefore less than $-61$ and $-63$ bits, respectively, despite
their short evaluated output. This is a certified obstruction to the
specified lift cosets, not an inference from a large returned basis.

The finite source is realized by a positive 384-bit original bank, initial
depth three, and 77 gap-one resets. Its complete depths, gaps, bank and
clocks are retained in `evidence/assets/realizers.json`. The construction
uses the positive residue

$$
 M=(2^T-E)3^{-S}\pmod{2^{T+1}},
$$

and the driver verifies every odd and even shortcut letter and every
intermediate odd bank. The same $M$ gives precision 179 on the tested
image. This establishes an actual finite-prefix counterexample to the
proposed lift comparison. It does not identify a positive integer realizing
the entire infinite formal word.

## Repairs with exact costs

Increasing the real penalty $\kappa$ by
$2^{16},2^{32},2^{48},2^{64},2^{96}$ at this same cut does not fix
the selected rows: the retained exact duals give weighted costs greater
than $2^{179}\operatorname{odd}(g)$ for every tested row. This decides
these five choices, not all possible metrics or weights.

Releasing contact to $L=145$ at $D=80$ gives an explicit guarded
50-bit-height lift, common precision 164, and positive primitive weighted
gain. The contact loss and precision loss are both charged. More directly,
another retained source row at the original $L=153$ has same-sign
evaluations and height bit length 50. Its full bank content is
$6912=2^8\cdot27$, and its weighted cost $C_1$ obeys

$$
 2^{25}C_1<2^{179}\cdot27.
$$

After division by full content, the precision is at least 171 and the
coefficient certificate is divided by 6912; the displayed inequality
correctly charges the eight lost bits. It gives more than 25 bits of gain
with a positive-root guard. No integral division of the underlying pair by
6912 is assumed. Thus a short guarded source subfamily can succeed even
when both minimizing image cosets have unaffordable lifts.

The open step is a cofinal selection theorem for an actual H1 orbit with
all original-prefix weights retained. The dual identity alone works for
other rational evaluation points, including 2/5, and excludes no cyclic
control. Positivity and integrality enter only at the original-bank
consumer, after a paid nonzero form has been supplied.
