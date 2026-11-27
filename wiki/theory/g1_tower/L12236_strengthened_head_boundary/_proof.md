---
name: theory/g1_tower/L12236_strengthened_head_boundary/_proof
desc: "Complete author proof and exact scope of L12236."
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T20:50:00Z
---

# theory/g1_tower/L12236_strengthened_head_boundary/_proof

***

## Head membership and its value character

Fix the complete module and original map of
[[theory/g1_tower/L12234_complete_block_contact_transition/_index|L12234]].
For $1\le s\le\min b_j$, $N\ge s$, let $\pi_s$ retain every
coefficient of $z$-degree less than $s$, and let
$\Lambda_s=\pi_s K_N(b)$. Exactly

$$
0\longrightarrow z^sK_{N-s}(b-s)\longrightarrow K_N(b)
 \overset{\pi_s}{\longrightarrow}\Lambda_s\longrightarrow0.
$$

Indeed, a zero head is $S=z^sB$ and its contact condition is
$B(z,F)=0\pmod {z^{N-s}}$. The order is $N-s$ at the final cut,
not the weaker order available before the block.

Write $f(S)=E_b(S)(C)$ and $f_{\rm low}(B)=E_{b-s}(B)(C)$.
The natural clearing changes from $D$ to $D-s$, so
$E_b(z^sB)=2^sE_{b-s}(B)$.
If $G_s=2^s\gcd f_{\rm low}(K_{N-s}(b-s))>0$, define

$$
\chi_s(H)=f(S_H)\pmod {G_s},\qquad\pi_s S_H=H.
$$

The exact sequence makes this independent of the chosen completion.
If $\chi_s(H)\ne0$, every completion has nonzero actual value, even
though its original polynomial may change. If the kernel value ideal
is zero, the same assertion uses an integer-valued character instead.
This is a nonroot guard, not a norm estimate.

The inhomogeneous tail equation is also exact. For the polynomial head
$H$, a completion $H+z^sB$ exists precisely when $H(z,F)$ vanishes
below $s$ and

$$
B(z,F)=-z^{-s}H(z,F)\pmod {z^{N-s}}.
$$

All lower rows of this equation matter, including those between the old
cut and the strengthened final order.

## Complete metric and phase

For nonzero integer $C$ and weights $w_{j,h}=2^hp^{D-h}|C|^j$, the tail weight is exactly
$2^s$ times its lower-cap natural weight. Head and tail have disjoint
support. Thus the $\ell^1$ price is the head price plus $2^s$ times
the tail price; Euclidean squared prices add with factor $4^s$.

For a weighted row basis $B$ of the complete tail lattice and target $v$,
put $G=BB^t$, $D_G=\det G$, $A=\operatorname{adj}G$,
$r=Bv^t$, and $a=Ar$. The entire phase is $a/D_G\pmod{\mathbb Z^r}$.
Padding the lower problem by $z^s$ scales both its target and lattice
by $2^s$, so $G$ and $r$ scale by $4^s$, and the phase is unchanged.
The perpendicular head term remains paid. Moving to a later contact cut
changes the lower lattice; phase invariance under padding says nothing
about the price of this changed lattice.

## Actual changed-class comparison

Take the literal source of $x=27$, $C=28$, degree four, equal caps five,
final order $24$, and head width one. The head

$$
(0,-12,-37,69,16)
$$

has modulus $G_s=2^{30}$ and a nonzero character. The retained complete
integer lift produces

$$
J=176-3856X-7307X^2-7747X^3-1024X^4,\qquad
J(28)=-3\cdot2^{28}.
$$

Its complete coefficient price is $25549355520<2^{35}$,
its original norm is $805306720$, and its full content is one.
Compare the specified polynomial

$$
J_0=53587648+1913844X+68349X^2+2441X^3+88X^4,\qquad
J_0(28)=2^{28}.
$$

Its complete zero-polynomial fiber has rank one. The exact perpendicular
part plus rank-one phase distance gives its Euclidean squared minimum
strictly above $2^{128}$. Hence every coefficient lift of $J_0$ has
$\ell^1$ price above $2^{64}$. The changed class saves more than 29 bits
against this fixed-polynomial section. It is not a comparison with the
minimum over all exact-value or modular-value fibers.

The checker retains the lifts, reconstructs both kernels, and compares
complete Gram-adjugate phases before and after $[19,24)$.
It does the same for the literal reset $x=11417944064$, caps three,
head width two, block $[5,8)$. These are finite first tests.
The changed C28 class still has negative primitive integer margin.
Neither head selection nor this price saving supplies the H1 estimate.

For a binary head character of order $2^r$, an exact dyadic value
$2^h\delta$ remains nonzero modulo $2^r\delta$ precisely for $h<r$.
Thus unrestricted dyadic attenuation cannot be assumed to keep a
particular new head class. This restriction does not itself lower-bound
its phase price.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/_index|exact evidence entry point]] reconstructs every finite
input used above and checks the retained witness coordinates.
