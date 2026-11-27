---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/height_repairs
desc: Positive-preimage, lacunary-window and hyperplane-volume repairs, with their exact hypotheses and the remaining quantitative failures.
tags: []
sources: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/height_repairs

***

## Positive preimages: proved nonvanishing interface

Suppose every macro has length $L$ and exactly one zero, and
$\mu=3^{L-1}/2^L\ge2$. Let $k\ge2$ and $\lambda=\mu^k$.
For a positive integer realizer in $y=x+1$ coordinates, a zero at
offset $f$ gives normalized deposit $\mu(2/3)^f\le\mu$.
Writing $T_h=Y_{hk+1}-Y_{hk}$ gives

$$
(\mu-1)Y_{hk}\le T_h\le(3\mu/2-1)Y_{hk},\qquad
Y_{(h+1)k}\ge\lambda Y_{hk}.
$$

Here the upper bound uses $Y_{hk}\ge2$. Since
$(\mu-1)/(3\mu/2-1)\ge1/2$, one has
$T_{h+1}\ge(\lambda/2)T_h$.
For any nonzero integer weight vector $b$ with
$H=\max|b_h|<\lambda/4$, let $j$ be its last nonzero index. Then

$$
\sum_{h<j}|b_h|T_h
\le\frac{H}{\lambda/2-1}T_j<T_j.
$$

The strict inequality follows from $\lambda\ge4$. Thus
$\sum b_hT_h\ne0$ and its sign is that of $b_j$. Membership in the
constant-deposit kernel makes this a nonzero carry certificate. No
primitive-height bound follows from this argument.

The first test asks whether reduced primitive image directions have
any preimage in this box. For a direction $(U,V)$, compute the full
integer lattice

$$
\{b:\text{deposit rows annihilate }b,\quad
VU_{\rm raw}(b)-UV_{\rm raw}(b)=0\}.
$$

It includes all integer multiples and the zero image. For any integer
basis with Gram--Schmidt squared lengths $g_j$, every nonzero lattice
vector has squared norm at least $\min_jg_j$: use its last nonzero
integer basis coefficient and project away the preceding rows.
Consequently $\|b\|_\infty\ge\sqrt{\min_jg_j/r}$.

All 42 retained directions fail the positivity-box condition by exact
rational squared inequalities. They are the two reduced directions in
the available first one-zero windows at binary-digit anchors 12,20,40,
with $k=2,3$ and $3\le r\le9$ in the specified scan. Representative
$k=2$ bounds, displayed logarithmically, are:

| Anchor | r,L | log2(lambda/4) | Certified lower log2 preimage norm |
| --- | --- | ---: | ---: |
| 12 | 6,32 | 32.27 | 92.74 |
| 20 | 7,45 | 47.48 | 136.25 |
| 40 | 9,78 | 86.08 | 247.04 |

The lower bound is over every preimage of each tested direction, not
just a returned short vector. It says nothing universal about other
directions. Selecting $b$ first might ensure nonvanishing, but a useful
height estimate would still be missing.

## Geometric depths do not supply these windows

Let successive depths from a chosen run be $d b^j$, $b\ge2$, and
start $\delta$ letters into that run, $0\le\delta\le d$.
The subsequent zero offsets are
$z_j-t=d(b^{j+1}-1)/(b-1)+j-\delta$.
If $N$ length-$L$ macros each contain $q\ge1$ zeros, their first
and last relevant zeros force
$L\le z_q-t$ and $z_{Nq-1}-t+1\le NL$. For $N\ge4$,

$$
(z_{Nq-1}-t+1)-N(z_q-t)
=\frac d{b-1}\bigl(b^{Nq}-Nb^{q+1}+N-1\bigr)+(N-1)\delta>0,
$$

since $b^{(N-1)q-1}\ge2^{N-2}\ge N$. This contradicts the two
inequalities. Thus four such macros are impossible, for any common
positive zero count or starting cut. The proposed $r=2,k=4,5$ repair
cannot start on $d_i=4b^i$. This is a statement about these windows;
integer-seed exclusion for this geometric profile is already treated
by L823, and other geometries are outside this test.

## Hyperplane volume: a different valid interface

Let $K$ be an integer polynomial kernel of rank $r\ge1$ and
$w_i=2^i3^{n-i}$. Put $L=\operatorname{diag}(w_i)K$, with Gram
matrix $G$ in an integer basis. For a fixed positive integer realizer
with distinct states, the evaluation functional $\ell$ on its real
span satisfies

$$
\|\ell\|_2\le Y(t_n+1)\sqrt{n+1}
$$

by the coefficientwise version of
[[theory/g1_tower/L3181_weighted_carry_ceiling/_index|L3181's orbit-value bound]].
If a finite bit certifies minimum valuation $\nu$, the image ideal
is $h\mathbb Z$ with $v_2(h)=\nu$. Extend a basis of
$L_0=\ker\ell\cap L$ by a vector of evaluation $h$. Its last
orthogonal height is $h/\|\ell\|_2$, proving

$$
\operatorname{covol}(L_0)=\frac{\|\ell\|_2\sqrt{\det G}}h.
$$

Choose $r$ coordinates $S$ where $K$ projects injectively. Some
$(r-1)$-minor of $L_0$ on $S$ is a nonzero integer times the
coordinate weights. Hence, with
$H_S=\prod_{i\in S}w_i/\max_{i\in S}w_i$,

$$
Y(t_n+1)\ge\frac{2^\nu H_S}{\sqrt{n+1}\sqrt{\det G}}.
$$

There is a content repair. In an integer basis matrix $F$ of $K$,
let $B=F[:,S]$, and let $g_j$ be the gcd of row $j$ of
$\operatorname{adj}(B)$. By Cauchy--Binet, every projected
$(r-1)$-minor deleting column $j$ is divisible by $g_j$. Replace
$H_S$ by
$\min_j g_j\prod_{i\in S\setminus\{S_j\}}w_i$.
This is a lower bound on a simultaneous-minor volume, not an upper
bound on one short vector.

At $n=200$, using the first independent projection and this repair,
the displayed base-two margins are approximately $-166.40,-77.16,
-1361.42,-1846.51,-1120.10$ for the five test words. Selecting a
projection by $w_i\gcd_{P\in K}p_i$ changes the last three to about
$-1360.76,-1842.27,-1119.69$. The evidence recomputes the exact
quantities and checks enclosing integer intervals. These bounds are
too weak at the tested levels. A stronger joint-minor lower bound is
not refuted, but individual gcds, rank and volume do not supply it.
