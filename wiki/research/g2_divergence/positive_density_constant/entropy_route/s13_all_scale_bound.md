---
name: research/g2_divergence/positive_density_constant/entropy_route/s13_all_scale_bound
desc: |
  The routed seed t_1 with 2^(K - 2m) t <= t_1 < 2^K t and the all-scale count:
  at least floor(X/(t^(21/10) D_all)) odd n < X reach t within both clocks,
  D_all = 2^(71 + (21/10) K) < 2^(2^(2^19)).
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s13_all_scale_bound

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 13: The routed seed and the all-scale bound.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

Let $t\ge1$ and $3\nmid t$, allowing even $t$. The favorable startup cylinder
now has depth $q=p+d=3561250<3570000$. Apply clause (a) of L13549 with this
$q$, with $H=q+m$, with $z$ a unit lift of the favorable residue to modulo
$3^H$, and with $r\equiv t\pmod{3^H}$. It gives more than
$\Lambda^{N_{\rm br}}3^{-H}$ label words with
$F_{a_{N_{\rm br}}}\circ\dots\circ F_{a_1}(z)\equiv t\pmod{3^H}$. Each is a
routing word into the cylinder. The composite map is $x\mapsto3^m2^{-K}x+c$
with $c\in\mathbb Z_3$, so the inverse route from $t$ through the blocks
$a_{N_{\rm br}},\dots,a_1$, each the step $I_{\Lambda+1-a}$ followed by the
step $I_a$, ends at $2^K(t-c)3^{-m}\equiv z\pmod{3^q}$. Its points lie in
$\mathbb Z_3\cap\mathbb Z[1/3]=\mathbb Z$; they are positive and odd, those
after $t$ are prime to 3, and its valuations lie in $[1,\Lambda]$ and sum to
$K$. Thus there are more
than

$$
\Lambda^{N_{\rm br}}3^{-H}
 >3^{N_{\rm br}(b_{\rm br}+1)-(3570000+480000)}>2
$$

routing words ending in the favorable cylinder.

Their integer sources are distinct. Indeed the source and the fixed number of
odd steps determine the forward word uniquely; for an even target, subtract
$v_2(t)$ from the last full odd valuation to recover the specified last segment.
At most one of the sources is Syracuse periodic, since a cycle has only one
predecessor a prescribed number of odd steps before the odd part of $t$. Choose
a nonperiodic source as $t_1$.

Every legal inverse step satisfies

$$
I_e(u)=\frac{2^eu-1}{3}\ge2^{e-2}u.
$$

Integrality forces the even positive integer $2^eu$ to be at least four, which
proves the inequality. Multiplying along the bridge and using its exact affine
identity therefore gives

$$
2^{K-2m}t\le t_1<2^K3^{-m}t<2^Kt.
$$

The exact routing parameters imply $K>4p+3m$ and $K>20002m$; thus all reserve
conditions (63) hold. The seed is favorable, not periodic, and reaches $t$ in
$K+m$ ordinary steps and the odd part of $t$ in $m$ odd steps.

Define

$$
D_{\rm all}=2^{71+(21/10)K},\qquad
 K=240000\bigl(2\cdot3^{327501}+1\bigr).
\tag{69}
$$

Since $K>2^{100}$,

$$
71+(21/10)K>5+2^{100}+K.
$$

For $X\ge D_{\rm all}t$ we have $X/32>2^{2^{100}}t_1$. Apply the local census at
$X/32$ and the bound $t_1<2^Kt$ to obtain

$$
\#\{\text{counted odd }s<X\}
 >2^{-71}t_1^{-21/10}X
 >\frac{X}{t^{21/10}D_{\rm all}}.
$$

These sources have both clock bounds just proved. When $X<D_{\rm all}t$, the
requested floor of $X/(t^{21/10}D_{\rm all})$ is zero. This establishes the
all-scale quantifiers with the new denominator.

Finally $K<3^{327513}$, and

$$
71+(21/10)K<3K<3^{327514},\qquad
 \frac{317}{200}\,327514<2^{19}.
$$

Using $3^{200}<2^{317}$ gives

$$
\boxed{D_{\rm all}<2^{2^{2^{19}}}.}
$$

The checker `certify_fixed_length_terminal_19.py` verifies every scalar gate in
this section together with the modified terminal gates at $d=385000$.
