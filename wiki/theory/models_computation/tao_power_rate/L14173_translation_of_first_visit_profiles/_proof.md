---
name: theory/models_computation/tao_power_rate/L14173_translation_of_first_visit_profiles/_proof
desc: |
  Convert finite profile identities to identities at individual
  dates. Test them after initial halvings and at different entries
  to a cycle. Four successive cycle sites must include a possible entry.
tags: []
sources: []
created: 2026-12-22T06:27:41Z
updated: 2026-12-22T06:27:41Z
---

# theory/models_computation/tao_power_rate/L14173_translation_of_first_visit_profiles/_proof

***

For [[theory/models_computation/tao_power_rate/L14173_translation_of_first_visit_profiles/_index|L14173]]
we derive the correspondence `conditional_profile_identity` and
`conditional_row_identity` in `conditional_shift` of
`paper/parts/p04_backward_tree/conditional_starts.tex`.
All times count shortcut steps.

## Profiles and individual dates

For a finite list of $y_i\in U_3$, $h_i\in\mathbb Z$ and
$c_i\in\mathbb R$ put
$$
 F(z)=\sum_i c_iG_{y_i}(z+h_i),\qquad
 A_N(x)=\sum_i c_i\mathbf1_{\{t_{y_i}(x)=N+h_i\}} .
$$
A term contributes zero on a miss or when $N+h_i<0$. We claim
$$
 F=0\quad\Longleftrightarrow\quad
 \exists B\ \forall x\in U_3\cap(B,\infty)\ \forall N\in\mathbb Z,
       \quad A_N(x)=0 .
 \tag{A}
$$
The same $B$ must work for every date.

Write $L=\log_2 X$, $\gamma=1-\theta/2$ and
$b_v=\theta\sqrt{v/\gamma}/(2\gamma)$. We use the measure
and exact-date assertions of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
These are `first_visit_series` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
and the shortcut case of `arrival_profile` in
`paper/parts/p04_backward_tree/arrival_profiles.tex`.
For every fixed $y\in U_3$ the limit $\mu_y$ on the card exists
with mass $d(y)>0$ and $\Omega_y$ is continuous and $\theta$-periodic.
The factor in $G_y$ is $\theta\ln2/(2^\theta-1)=(\ln3)/2$.
For $v=L-\log_2 y$ and standard normal density $\varphi$,
uniformly over integers $H\ge0$ as real $X\to\infty$,
$$
 \frac{\#\{1\le x\le X:t_y(x)=H\}}{\lfloor X\rfloor}
 =\frac{d(y)}{b_v}\varphi\left(\frac{H-v/\gamma}{b_v}\right)
       \Omega_y(H-v)+o(v^{-1/2}).
$$
Only the supremum error is needed. Replacing the denominator
by $X$ costs $O(1/X)$.

Fix $M>0$ and take $|N-L/\gamma|\le M\sqrt L$.
For $H=N+h_i$ and $y=y_i$, eventually $H\ge0$.
As in `conditional_separate_clocks`, $b_L/b_v=1+O(1/L)$
and the standardized argument differs from $(N-L/\gamma)/b_L$
by $O(L^{-1/2})$. In the phase both shifts remain, since
$H-v=N-L+h_i+\log_2 y_i$. Boundedness of each profile
and finiteness of the list give uniformly on this window
$$
 \frac{b_L}{X}\sum_{1\le x\le X} A_N(x)
 =\varphi\left(\frac{N-L/\gamma}{b_L}\right)F(N-L)+o(1).
 \tag{B}
$$

Use [[theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts/_index|L14172]],
`theorem_date_rigidity` in `paper/parts/front_matter/introduction.tex`,
with constant marks $f_i=c_i$ and the single clock $(1,1)$.
These marks have no defects. Unless the first assertion of
alternative (1) holds, namely the right side of (A), alternative
(2) applies with $s=2$. Taking $I=(-1,1)$ and modulus one gives
$\gg\sqrt{\ln X}$ dates with $|N-L/\gamma|<\sqrt L$ and
$|\sum_{x\le X}A_N(x)|\gg X/\sqrt{\ln X}$ for every sufficiently
large $X$. If $F=0$, (B) excludes this since $b_L\asymp\sqrt{\ln X}$.

Conversely, assume only the right side of (A). To bound the
contribution from $3\mid x$, write $x=2^j m$ with $m$ odd.
Every site through $m$ is divisible by three. The next site
$w=(3m+1)/2$ lies in $U_3$. All targets lie there, so
$$
 A_N(2^j m)=A_{N-j-1}(w).
$$
Only $w\le B$ can contribute, leaving finitely many $m$.
For each, $0\le j\le\log_2(X/m)$ when $x\le X$. Together with
the finitely many $x\in U_3$ below or at $B$ this gives
$O(1+\ln X)$ starts. Each contribution is at most $\sum_i|c_i|$
in absolute value, so the left side of (B) tends uniformly to zero.

For any real $z$ take even integers $N\to\infty$ and
$X=2^{\gamma N-z}$. Then $N-L=z+\theta N/2$ and the standardized
argument in (B) tends to zero. Periodicity gives
$\varphi(0)F(z)=0$. This proves (A).

In an unshifted relation test (A) at $x=2^ju$, $N=j$ for
any $u\in U_3$ and sufficiently large $j$. The first $j$ steps
halve down to $u$. At date $j$ only $u$ has a first visit.
Its coefficient is therefore zero, proving independence.

## First visits away from a cycle

Halving an even member of $U_3$ stays in $U_3$, and every odd
step lands there. For $y\in U_3$ let $B_k(y)=\{u\in U_3:t_y(u)=k\}$.
Each site has at most two parents, so $|B_k(y)|\le2^k$.
We derive `conditional_ordinary_row` for $y$ off every cycle
and also for $y$ on a cycle of length $\ell$ when $k\ge\ell$.
In both cases
$$
 R^kG_y=\sum_{u\in B_k(y)}G_u .
 \tag{C}
$$
In fact no $u\in B_k(y)$ can be periodic. Its cycle would
contain $y$, and $k$ would be smaller than the cycle length.

For $x\in U_3$ and $N\ge0$, a first visit to $y$ at $N+k$
requires $u=T^Nx\in B_k(y)$. It is the first visit to $u$,
since any earlier occurrence would give an earlier $y$ after
$k$ further steps. Conversely the first visit to such a $u$
at $N$ gives $y$ at $N+k$. A visit to $y$ before $N$ would
put $u$ on a path from $y$ back to $y$, contradicting
nonperiodicity. The definition of $B_k(y)$ excludes an earlier
$y$ from $N$ onward. For $N<0$ only starts with $t_y(x)<k$
could contribute. These all satisfy $x\le2^ky$ since $Tx\ge x/2$.
Thus (A) gives (C).

The only arrow into $\{1,2\}$ from outside is $4\to2$.
Hence every $x>4$ reaching this cycle first visits $4,2,1$
at consecutive dates. By (A), $RG_1=G_2$ and $RG_2=G_4$.
This handles the first shift of both sites. At one, $B_0(1)=\{1\}$
and $B_1(1)=\{2\}$, and (C) applies for every $k\ge2$.
This is `conditional_tree_expansion`. By independence the
expansions are unique and a site occurs exactly at its first
date of reaching one, if any. Every positive integer enters
$U_3$ by its first odd step. Grouping each ordinary odd step
with the following halving preserves reachability of one,
so coverage of $U_3$ is equivalent to the conjecture.

## Two entries to the same cycle

Fix a cycle $C$ of length $\ell$. It has an odd site since
halvings alone cannot return. It follows that $C\subset U_3$.
Let $E$ consist of sites $s\in C$ with a parent $w_s\in U_3$
outside $C$. Such a parent is unique since one parent is on $C$.
As in the partition in `first_visit_minima` of
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
each $x\in U_3$ outside $C$ visiting $C$ has a unique last
site outside it, necessarily some $w_s$. Every entry $s\in E$
occurs from arbitrarily large $x=2^j w_s$. None of the initial
halvings can meet $C$, since the orbit would then stay there.

Write $r(s,y)$ for the forward distance along $C$ in
$\{0,\ldots,\ell-1\}$. Fix $0<k<\ell$ and $y\in C$.
Let $z\in C$ satisfy $T^kz=y$. The arc $(z,y]$ consists of
$Tz,\ldots,T^kz$ and $(y,z]$ is its complement in $C$.
For the obstruction in `conditional_arc_split`, suppose
$$
 \sum_{v\in U_3} q_v R^kG_v=\sum_{u\in U_3} a_u G_u
 \tag{D}
$$
with finitely supported real coefficients. For each $s\in E$
test (A) on this identity with
$$
 x=2^j w_s,\qquad N=j+1+r(s,z)
$$
for large $j$. The first entry is at $s$ at time $j+1$.
The first visit to $z$ occurs at $N$, and the only site at
$N+k$ is $y$. This visit to $y$ is its first exactly when
$r(s,z)+k<\ell$, equivalently $s\in(y,z]$. Thus
$$
 a_z=q_y\mathbf1_{\{s\in(y,z]\}}\qquad(s\in E).
$$
If both arcs meet $E$, these tests force $q_y=0$.
This applies separately to each such $y$ in the same relation,
including those on different cycles.

## Translation by a fixed number of steps

Every odd $p\in C$ gives an entry $Tp$, since the other
parent $2Tp$ lies off $C$. If $p$ were the sole odd site,
one circuit would give $(2^\ell-3)p=1$, hence $p=1$.
Thus on every extra cycle $m=|E|\ge2$, as distinct sites
on the cycle have distinct images.

For $0<k<\ell$ the number of entries in a moving arc of
$k$ sites has mean $km/\ell$ over the $\ell$ positions.
Each entry is counted $k$ times. The count changes by at most
one per step. Since the mean lies strictly between $0$ and $m$
and $m\ge2$, some count lies strictly between them as well.
For the last site $y$ of that arc, (D) rules out $R^kG_y\in\mathcal V$.
Conversely, if every extra cycle has length at most $k$, (C)
and the two first shifts on $\{1,2\}$ put every $R^kG_y$
in $\mathcal V$. This proves the inclusion criterion.

At $s\in C$ the even parent is $2s$. The odd parent $(2s-1)/3$
is integral and prime to three exactly for $s\equiv2,8\pmod9$.
Thus these residues characterize $E$ on $C$. A site outside $E$
on the cycle has an even predecessor. Four consecutive sites
outside $E$, read backwards, would have four consecutive residues
in the doubling cycle $1,2,4,8,7,5$ avoiding both $2$ and $8$.
There are at most three such consecutive residues.

Every extra cycle has $\ell\ge8$. Its odd sites are at least
$7$ since $3\to5\to8\to4\to2\to1$. With $h$ odd sites,
multiplying the ratios $Tp/p$ around the cycle gives
$$
 3^h<2^\ell=\prod_{\substack{p\in C\\p\ {\rm odd}}}(3+1/p)
     \le(22/7)^h .
$$
For $\ell\le7$ we have $1\le h\le4$ since $3^5>2^7$.
For $h=1,2,3,4$ the upper bounds are strictly below
$4,16,32,128$ respectively, the next powers of two above $3^h$.
This excludes every such $\ell$.

At $k=4$ both arcs therefore contain at least four sites and
each meets $E$ on every extra cycle. By (D) the corresponding
classes are linearly independent modulo $\mathcal V$.
All remaining translates lie in $\mathcal V$ by (C), so
these classes span $(\mathcal V+R^4\mathcal V)/\mathcal V$.

## Escape

If $u\in U_3$ escapes, no site repeats and for every $k\ge0$
the site $y=T^ku$ is off all cycles. Then $t_y(u)=k$,
so (C) gives coefficient one at $G_u$ in
$R^kG_y\in\mathcal V\cap R^k\mathcal V$.

A bounded orbit repeats and enters a cycle, say of length
$\ell$ after $r$ steps. Fix $k=r+\ell$ and write any function
in the intersection in both forms of (D). Test (A) at
$x=2^ju$, $N=j$ for large $j$. The unshifted side gives $a_u$.
At $j+k$ the orbit repeats the site at $j+r$, so every
first-visit indicator on the shifted side is zero. Hence
$a_u=0$ for every such function, proving (3).
