---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/root_geometry
desc: Near-null and double-zero identities, the refuted primitive-coset implication, and the scope of planar geometry.
tags: []
sources: []
created: 2026-10-26T15:05:28Z
updated: 2026-10-26T15:05:28Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/root_geometry

***

Use the notation of the [quotient-selection page](_index.md), with the
same original integer $Y$. Let $t_j$ be the time of odd step $j$,
$W_j=2^{E_j}y_{t_j}/2$ and
$\omega_j=\prod_{s<t_j,\ s\text{ even step}}(1+1/y_s)$. Then

$$(2-3q)W(q)=Y+f(q),\qquad W_j=3^jY\omega_j/2^{j+1}.$$

For $P\in K_{n,N}$ put $Z_k=\sum_i p_iW_{k-i}$. The coefficient
identity gives $2Z_k-3Z_{k-1}=[Pf]_k$ for $k>n$. Hence $Z_n=0$
if and only if $Z_{N-1}=0$, and

$$\Lambda_P(Y)=0\quad\Longleftrightarrow\quad
 \sum_i p_i(2/3)^i\omega_{N-1-i}=0.$$

Set $a=N-1-n$, $b=N-1$ and $\varepsilon=\omega_b/\omega_a-1$.
Subtract the constant factor $\omega_a$ and use positivity and
monotonicity to obtain the near-null bound

$$|\pi_n(P)_1|\le\varepsilon D_n(P)\qquad(\Lambda_P(Y)=0).$$

Divergence alone does not make $\varepsilon$ small on growing windows.
[[theory/g1_tower/L3185_slow_formal_h1/_index|The slow formal H1 control]]
refutes that inference under the weaker word/real hypotheses.

For $n\ge1$, the double-zero lattice is exactly

$$\mathcal D:=K_{n,N}\cap\ker\pi_n=(3q-2)K_{n-1,N}.$$

Indeed, if both images vanish, Gauss's lemma divides $P$ and $B$ by
$3q-2$ in $\mathbb Z[q]$. Its nonzero constant term preserves order
at zero, so the quotient pair still agrees modulo $q^N$ and has degree
at most $n-1$. The reverse inclusion follows by multiplication.

## Root cosets and full content

Let $R=\{P\in K_{n,N}:\Lambda_P(Y)=0\}$ and suppose the image has
rank two. Its image is $\mathbb Z g(1,-Y)$ for some $g>0$. Choose a
lift $S$ of $g(1,-Y)$; then $R=\mathbb ZS+\mathcal D$. A short
vanishing row can lie in any $kS+\mathcal D$, not necessarily in
$S+\mathcal D$.

[[theory/g1_tower/L3186_primitive_root_coset/_index|L3186 refutes the proposed cheap-primitive-coset necessity]]
with a complete integer-prefix witness. Further retained tests give:

| Original seed | $n,N$ | $\log_2 T$ | Short root-row $\log_2 D_n$ | Minimum primitive-coset weighted Euclidean log norm |
| --- | --- | ---: | ---: | ---: |
| 63728127 | 70,133 | 164.360 | 149.418 | 171.457 |
| 63728127 | 80,152 | 188.180 | 168.286 | 194.695 |
| 7887663552367 | 160,304 | 395.275 | 382.810 | 400.461 |

Here $T=2^\nu/[Y(t_n+1)]$, $\nu$ is the minimum exact evaluation
valuation of the full integer kernel, and $g=1$ in all three cases.
Every displayed strict comparison is checked exactly. Rational
Gram--Schmidt sphere enumeration gives the exact Euclidean minimum;
its value is a lower bound for the weighted $\ell^1$ minimum. These
finite prefixes are not counterexamples to H1 exclusion.

The correct repair is to minimize over all multiples.
[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184's quotient lemma]]
shows that this equals the real quotient norm and is attained after
clearing a rational optimum. For seed seven at $n=4,N=7$,

$$P=-5-68q+688q^2-1280q^4,\quad
 \pi(P)=211(1,-8),\quad D_4(P)=49325.$$

The quotient minimum for $(1,-8)$ is $49325/211$, while the minimum
in its single integral coset is 19939. In this example the double-zero
lattice has rank one, so breakpoints of $\sum_i|S_i+tD_i|$ and their
neighboring integers prove both minima. Eleven such small cases are
retained. This division preserves the actual seed-seven root.

Every nonzero row vanishing at integer $Y$ has primitive image
$\pm(1,-Y)$ and content equal to its absolute slope. This is not a
unique content-maximizing property: every integer-root direction has
the same property. Content alone cannot identify the realizer root.
Also, on the actual cycle $x=1$, one has $f=q/(1-2q)$,
$W=1/(1-2q)$ and $\omega_j=(4/3)^j$. The accumulated product is not
eventually periodic, although the word and orbit are periodic.

## What planar geometry does and does not show

In coordinates $(u,z)=(u,uY+v)$, let $B$ be the centrally symmetric
convex quotient unit ball, $h_0=h(1,-Y)$ and
$b=\max_B|uY+v|$. Its central horizontal section has length $2/h_0$.
No parallel section is longer: the midpoint of the sections at $z$ and
$-z$ lies in the central section by symmetry and convexity. Therefore

$$\operatorname{area}(B)h_0\le4b.$$

For $\Gamma=\pi(K_{n,N})$, if its exact evaluation group is
$\Delta\mathbb Z$, then $\det\Gamma=g\Delta$. If
$\Gamma\subset\{(u,v):2^\nu\mid uY+v\}$ has relative index $I$,
the primitive root class in the finite quotient has order $g$, so
$g\mid I$. Neither statement produces a short specified integral lift.
The area inequality prevents the particular contradiction obtained by
substituting a root length and an off-root width cost into a planar
second-minimum comparison: that contradiction would require
$\operatorname{area}(B)h_0>4b$. It is not a prohibition on using new
arithmetic information about the quotient ball or the H1 orbit.
