---
name: theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_proof
desc: |
  Select central odd counts by a rotation of bounded gaps.
  Rounding the time down preserves enough room for the whole
  modulus. The first visit makes the counts disjoint.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_proof

***

For [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
use `predecessor_density_bound` (a) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
We derive it from `eng_first_visit_supply` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.

## The count at a fixed time

Write $\theta=\log_2 3$, $\gamma=1-\theta/2$, $R=X/y$ and
$L=\log_2 R$. Set $i=J_j(a)$ for a positive representative $a$.
Adding $2^jq$ to $a$ preserves the first $j$ parities and adds
$3^i q$ to the site after these steps. Indeed,
the difference at time $s<j$ is $2^{j-s}3^{J_s(a)}q$, which
is even, so both starts take the same branch. This is the shift
identity in `lemma_parity_bijection`. See also
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's parity coding]].

Put $W=2^H/3^n$ for integers $H,n\ge1$. Fix $A>0$ and
$0<\eta<1$. For sufficiently large $n$, if
$$
 |H-2n|,\ |2i-j|\le A\sqrt n,\qquad
 m=2^jq\le W^{1-\eta},\qquad 2^{-\sqrt n}\le\zeta\le1/4 ,
$$
the supply theorem with width parameter $c'=1$ gives at least
$c_1\zeta W/(m\sqrt n)$ starts in the prescribed class with
$$
 \begin{gathered}
 T^H x=y,\quad J_H(x)=n,\quad (y-\zeta)W<x<yW,\\
 T^{H-b}x>2^{b/16}y\qquad (1\le b\le H).
 \end{gathered}
$$
Here $3\nmid y$ and the prime factors of $q$ lie in $S$.
Both $c_1>0$ and the threshold depend only on $A,\eta,S$.

To see the range of the class estimate, put $N=\log_2 W$.
In `paper/parts/p04_backward_tree/inverse_words.tex`,
`ll_words_progressions` maps the input class onto the whole
positive class $T^ja\bmod Q$ with $Q=3^iq$, even if $3\mid q$.
The remaining length $H-j$ and count $n-i$ satisfy
$$
 \begin{aligned}
 H-j-2(n-i)&=O_A(\sqrt n),\\
 H-j-\theta(n-i)-\log_2 Q&=N-\log_2 m\ge\eta N .
 \end{aligned}
$$
Since $N=2\gamma n+O_A(\sqrt n)$ and $j\le N$, we have
$n-i\ge(1-\gamma)n-O_A(\sqrt n)$. The final segment of
`eng_first_visit_supply` costs $g=\log_2(1/\zeta)+O(1)=O(\sqrt n)$
steps and one odd departure. Thus the remaining exponent still
exceeds $\log_2 Q$ by a fixed positive multiple of $n$, and the
remaining length is twice the remaining count up to $O(\sqrt n)$.

The intermediate target $y'=(2^gy-1)/3$ must lie in the fixed
class $r\bmod 3^b$ prime to three of `ll_guarded_counts` and
exceed $M+1$, where $M$ bounds the allowed word offsets. As
in `ll_fixed_target`, cubing gives $\nu_3(4^{3^s}-1)=s+1$
by induction, so $2$ has order $2\cdot3^b$ modulo $3^{b+1}$.
Thus $2^gy\equiv1+3r\pmod{3^{b+1}}$ selects one class of $g$
modulo $2\cdot3^b$ for every $3\nmid y$. Choosing the first
such $g$ above $\log_2(1/\zeta)$ plus a sufficiently large
absolute constant gives both conditions, even for $y=1$.
For $Q>1$ we can therefore apply `ll_odd_modulus` (2) in
`paper/parts/p04_backward_tree/predecessor_local_limit.tex`
uniformly in $y'$ with prime set $S\cup\{3\}$. For $Q=1$
it uses `ll_guarded_counts` directly.

In `ll_observations` the comparison for $Q>1$ uses
`eng_separation` (b) at two and (d) at infinity. The input is
`eng_subspace_theorem`, normalized in `rem_subspace_theorem_form`
of `paper/parts/p07_machinery/separation_lemmas.tex`. For fixed
$k\ge2$, places $\mathcal S=\{\infty,2,3\}\cup S$, a fixed basis
of rational linear forms $L_{r,v}$ at each place and $\delta>0$,
the nonzero integer vectors $w$ with
$$
 \prod_{v\in\mathcal S}\prod_{r=1}^k |L_{r,v}(w)|_v
      \le\|w\|_\infty^{-\delta}
$$
lie in finitely many proper rational subspaces. Here
$|p|_p=1/p$ and the vector norm is the maximum absolute coordinate.
This is the rational form of the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Schmidt–Schlickewei Subspace Theorem]].
The fixed prime set allows the modulus to vary without adding
places. The comparison gives no effective threshold.

## Placing the starts and their arrival times

Choose $0<\zeta\le1/4$ and $0<\delta<1$ in terms of $\alpha$
so that $(1-\zeta)2^{-\delta}>\alpha$. Let $v_1<v_2$ trisect
the interval $(u_1,u_2)$. Select the integers $n$ satisfying
$$
 v_1\sqrt L\le\theta\left(n-\frac{L}{2\gamma}\right)
       \le v_2\sqrt L,\qquad b_n=\{L+\theta n\}\in(0,\delta),
$$
where braces denote fractional part. There are $\gg\sqrt L$
choices uniformly in the phase $L$. Indeed $\theta$ is irrational
by unique factorization. The pigeonhole principle gives an integer
$D>0$ with $0<h=\operatorname{dist}(D\theta,\mathbb Z)<\delta$.
The multiples $rD\theta$ for $0\le r\le\lfloor1/h\rfloor$ leave
gaps at most $h$ on the circle, even after translation. Thus
each block of $1+D\lfloor1/h\rfloor$ integers in the interval
for $n$ gives a choice. This is `landing_law_and_densities_rotation`.

Take $H=\lfloor L+\theta n\rfloor$ for each choice. Then
$$
 W=2^{-b_n}R,\quad H-L/\gamma=\theta(n-L/(2\gamma))-b_n,
 \quad H-2n=L-2\gamma n-b_n .
$$
The time is in the open window once $(v_1-u_1)\sqrt L>\delta$.
We have $n=L/(2\gamma)+O(\sqrt L)$, $|H-2n|=O(\sqrt L)$
and $|2i-j|\le K\sqrt L$. Thus one fixed $A$ suffices.
The fixed $\zeta$ eventually exceeds $2^{-\sqrt n}$. Use
$\eta=\epsilon/2$, since
$$
 (1-\eta)\log_2 W-\log_2 m
 \ge (\epsilon/2)L-(1-\epsilon/2)\delta>0
$$
for all large $L$. The position bounds give
$$
 x>(y-\zeta)W\ge(1-\zeta)yW>\alpha X,\qquad x<yW\le X ,
$$
using $y\ge1$. Every earlier site exceeds $y$, so $H$ is the
first visit. Even on a cycle each such $x$ determines a unique
pair $(H,J_H(x))$. The disjoint contributions each have size
$\gg R/(m\sqrt L)$. Their sum is $\gg R/m$, with all constants
and the threshold depending only on the fixed data.
