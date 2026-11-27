---
name: theory/g0_cycles/L10332_one_bit_ascent_charge/_refutation
desc: "An explicit infinite family of literal ordinary prefixes defeats every constant repair of a one-source-bit-per-excess-ascent bound."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10332_one_bit_ascent_charge/_refutation

***

Fix $c\ge4$. Choose a positive $b>c+10$ with

$$
b\equiv5\pmod6,\qquad
5\cdot3^b+1\equiv2^{c+3}\pmod {2^{c+4}}.                    \tag{1}
$$

Such $b$ exist. For $m\ge3$, powers of three modulo $2^m$ form
exactly the units congruent to one or three modulo eight. Their order
is $2^{m-2}$: induction using factorization of a difference of squares
gives $\nu_2(3^{2^j}-1)=j+2$ for $j\ge1$.
Thus the subgroup has the same size as the stated residue set.
The target $(2^{c+3}-1)/5$ is three modulo eight and determines an
odd exponent class modulo $2^{c+2}$. Its simultaneous condition
$b\equiv2\pmod3$ is compatible because the moduli are coprime.
Adding multiples of $3\cdot2^{c+2}$ makes $b$ arbitrarily large.

Set

$$
a=1,\quad e=2,\quad f=3,\quad
r=\frac{5\cdot2^{b+2}-1}{9},\quad v'=5,\quad
W=\frac{3(5\cdot3^b+1)}8.
$$

Since $b\equiv5\pmod6$, $r$ is positive odd integral. The equations

$$
9r+1=2^{b+2}\cdot5,\qquad
3^{b+1}\cdot5+3=8W                                      \tag{2}
$$

use the same positive odd middle cofactor. With
$B=2^{b+5}$, $P=3^{b+3}$ and
$C=3^{b+1}+3\cdot2^{b+2}$, they give $Pr+C=BW$.
Also $0<r<B$, so this is precisely the least base residue.
Equation (1) gives $\nu_2(W)=c$ exactly.

The [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|literal source construction]]
now supplies the ordinary prefix from $n=4r-1$. Directly,
$\nu_2(9r-1)=1$ gives first descent exponent two, and odd $b$ gives
$\nu_2(5\cdot3^{b+1}-1)=2$, hence second exponent three.
The final run has exactly $c$ ascents.

For $d=b+c-2$,

$$
\frac{2^d}{r}>
\frac{9\cdot2^{b+c-2}}{5\cdot2^{b+2}}
=\frac9{80}2^c\longrightarrow\infty.
$$

No fixed $A$ can satisfy the claim. Conversely $B/16<r<B$ for
this family, so the large-residue theorem L10328 already proves its
original R3 bound. The stronger supplier fails on cases the required
estimate handles.

The evidence constructs witnesses for $4\le c\le16$ by modular
lifting, verifies both equations and literal descent valuations, and
recomputes the large integers. The proof above, not the finite list,
establishes the unbounded family.
