---
name: theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label
desc: |
  The time of the first tilted minimum has a Gaussian limit
  jointly with its label. The same law for first hits of a
  fixed finite set retains the mass of hits. Among visitors
  to one it gives a conditional Gaussian law.
tags: []
sources: []
id: L14131
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on positive integers. Take x
  uniform on the integers in [1,X] for real X>=2. Put v=log_2 X,
  theta=log_2 3, gamma=1-theta/2, sigma=theta/(2 gamma),
  u(s)=v/gamma+s sigma sqrt(v/gamma) and let Phi be the
  standard normal distribution function. Let t_Lambda be the
  earliest integer t>=0 minimizing 2^(t/16) T^t x and Lambda
  its site. For each fixed finite set F of positive integers
  let t_F be the first integer t>=0 with T^t x in F and
  Lambda_F its site. Set t_F=infinity and Lambda_F=none on a
  miss. Let varpi and varpi_F be the respective limiting
  label laws of L14130.
  As X tends to infinity through the reals,
  Pr(t_Lambda<=u(s), Lambda in S)=Phi(s) varpi(S)+o(1)
  uniformly in real s and all subsets S of the positive integers.
  For each such F, Pr(t_F<=u(s), Lambda_F in S)
  =Phi(s) varpi_F(S)+o(1) uniformly in real s and S contained
  in F, excluding the miss symbol. Let t_1 be the first time
  at 1 and V the set of x with t_1(x)<infinity. Then
  Pr(t_1<=u(s) given x in V)=Phi(s)+o(1) uniformly in real s.
  For every fixed c>1/gamma, including c=5, all but o(X)
  visitors x<=X satisfy t_1(x)<=c log_2 X. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14129, L14130]
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_proof|_proof]]: Compare fixed finite hits to passage by the fair walk. Recover
the tilted minimum from the first site in a large fixed interval
and divide by the visitor density at one.

***

**The normalized time of the first tilted minimum is
asymptotically normal and independent of the minimizing site.**

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Let $x$ be uniform on the integers in $[1,X]$ for real
$X\ge2$. Write
$$
 v=\log_2 X,\quad\theta=\log_2 3,\quad\gamma=1-\theta/2,
 \quad\sigma=\frac{\theta}{2\gamma},\quad
 u_v(s)=\frac v\gamma+s\,\sigma\sqrt{v/\gamma}.
$$
Let $\Phi$ be the standard normal distribution function.
Let $t_\Lambda(x)$ be the earliest integer $t\ge0$ minimizing
$2^{t/16}T^tx$, with site $\Lambda(x)=T^{t_\Lambda(x)}x$.
For fixed finite $F\subseteq\mathbb Z_{>0}$ let $t_F(x)$ be
the first integer $t\ge0$ with $T^tx\in F$ and $\Lambda_F(x)$
its site. On a miss set $t_F=\infty$ and $\Lambda_F=\mathrm{none}$.
Write $\varpi,\varpi_F$ for the respective limiting laws of
the two sites, including the miss symbol for $F$.

As $X\to\infty$ through the reals,
$$
 \sup_{s\in\mathbb R,\,S\subseteq\mathbb Z_{>0}}
 \left|\Pr(t_\Lambda(x)\le u_v(s),\ \Lambda(x)\in S)
                  -\Phi(s)\varpi(S)\right|\longrightarrow0.
$$
For every such $F$,
$$
 \sup_{s\in\mathbb R,\,S\subseteq F}
 \left|\Pr(t_F(x)\le u_v(s),\ \Lambda_F(x)\in S)
                  -\Phi(s)\varpi_F(S)\right|\longrightarrow0.
$$

**Visitor corollary.** Put $t_1=t_{\{1\}}$ and
$V=\{x\ge1:t_1(x)<\infty\}$. Uniformly for $s\in\mathbb R$,
$$
 \frac{\#\{x\in V\cap[1,X]:t_1(x)\le u_v(s)\}}
      {\#(V\cap[1,X])}=\Phi(s)+o(1).
$$
In natural logarithms the center and scale are
$$
 \frac{2\ln X}{\ln(4/3)},\qquad
 \sqrt{\frac{2(\ln3)^2\ln X}{(\ln(4/3))^3}}.
$$
For every fixed $c>1/\gamma$, in particular $c=5$, all but
$o(X)$ visitors $x\le X$ have $t_1(x)\le c\log_2 X$.

## What it says

For a finite target the formula keeps the original mass of
each set of first hits. At one, dividing by the proportion
of visitors gives the distribution among visitors.

## What it does not give

The set $F$ is fixed as $X$ grows. The conditional limit
neither determines the visitor density nor bounds the last
arrival among visitors through $X$.

## What was on file and what is new

The ledger search for first arrivals, odd counts and Gaussian
limits found the reciprocal weights of L13807 and L13863.
L14073 considers targets along an orbit with starts in a
progression. Here the starts are uniform through $X$ and
the error is uniform over the sets of labels.
[[../library/leen_2026_gaussian_law_collatz_total_stopping_times/_index|Leen's preprint announces the visitor law]].
The library digest covers the abstract. The argument here
uses the accompanying paper's proof.

## Standing

Proved, tier 0. The statements are `theorem_a_typical_orbit` (3)
and `corollary_a1_arrival_time` in
`paper/parts/front_matter/introduction.tex`.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|L14129]]
gives the conditional restart and exact agreement after the
delay. Its proof also controls the count before passage.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives both limiting site laws, tightness of the tilted label
and a positive mass at the head one.

## How to verify

In the [proof](_proof.md), check the height before agreement
and the order of limits for the remaining finite hitting times.
Check the truncation to a fixed entrance interval and the
denominator in the visitor corollary.

## Roadmap

The two joint limits and the visitor corollary are proved.
