---
name: theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof
desc: |
  Cut off each difference of ternary densities at its own scale.
  The remaining sources are summable. Compute their sum on
  each component by counting crossings, then combine sources
  whose paths eventually occupy the same site at equal dates.
tags: []
sources: []
created: 2026-12-22T05:55:29Z
updated: 2026-12-22T05:55:29Z
---

# theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof

***

For [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
we derive the decomposition and the component calculation of
`mass_source`, `mass_flux` and `mass_component` in
`paper/parts/p04_backward_tree/inverse_mass.tex`. We use the
adjacent ternary estimate, the density of a component and the
paper's comparison of means in odd residue classes. The last
step gives `mass_norm_limit` and `mass_criterion` in the stated range.

## Transport on the odd sites

First keep all positive odd sites, including one. Write
$$
 h(x)=1/x,\qquad \alpha(x)=\frac{3x}{3x+1},\qquad
 (L_t f)(y)=\sum_{Sx=y}\alpha(x)^{\mathrm i t}f(x).
$$
Every input has one image, so $\|L_t f\|_1\le\|f\|_1$ on
summable inputs. At gap $g\ge1$ the only possible parent of
$y$ is $x=(2^gy-1)/3$. Thus
$$
 L_0h(y)\le\sum_{g\ge1}\frac6{2^g y}=\frac6y .
$$
Multiplication along the path gives
$\prod_{j<n}\alpha(S^jx)=3^nx/(2^{H_n(x)}S^nx)=1/Q_n(x)>0$.
Hence $m_n(t)=L_t^nh$ with absolute sum at most $6^nh$ site
by site. This proves finiteness of the norms since $h\in\ell^p$
for $1<p\le\infty$. The series at each site converges uniformly
in $t$ and is continuous there.

## Periodic weights

Let $W$ replace $\alpha(x)^{\mathrm i t}$ in $L_t$ by $\alpha(x)$.
Use independent gaps $g_j$ of law $\Pr(g_j=g)=2^{-g}$ for
$g\ge1$. With $s_j=\sum_{a=1}^j g_a$ put
$$
 Y_i=\sum_{j=1}^i3^{j-1}2^{-s_j},\qquad
 \Pi_i(y)=3^i\Pr(Y_i\equiv y\bmod 3^i).
$$
Use modular inverses for powers of two and set $\Pi_0=1$.
Conditioning on $g_1$ in $Y_{i+1}=2^{-g_1}(1+3Y'_i)$ with
$Y'_i$ formed from the remaining gaps gives
$$
 \Pi_{i+1}(y)=\sum_{\substack{g\ge1\\3\mid 2^gy-1}}
       \frac3{2^g}\Pi_i\left(\frac{2^gy-1}{3}\right).
$$
Thus $W(\Pi_i h)=\Pi_{i+1}h$ since $\alpha(x)/x=3/(2^gy)$.
The admissible gaps have at most one parity, whose weights sum
to at most two. Hence $0\le\Pi_i\le2^i$, and the mean of
$\Pi_i$ over all $3^i$ residues is one.

Put $\nabla_0=1$ and $\nabla_i=\Pi_i-\Pi_{i-1}$ for $i\ge1$.
For every $B>1$,
$$
 \operatorname{av}|\nabla_i|
   =3^{-i}\sum_{y\bmod 3^i}|\Pi_i(y)-\Pi_{i-1}(y)|
   \ll_B (1+i)^{-B}\qquad(i\ge1).
$$
For $i\ge2$ this is
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E3)]]
at $q=i$, $m=i-1$. The first index is bounded directly.
The paper obtains the same estimate in `mass_source`.
`eng_digit_lemma` (a) in `paper/parts/p07_machinery/ternary_digits.tex`
with $j=h=i$, $Q=1$ replaces digit $i$ by an independent
uniform digit with this first norm error after forgetting $s_i$.
The lower digits already agree with those of $Y_{i-1}$.

## The summable part of the difference

Write $[P]$ for an indicator. Put
$$
 \begin{aligned}
 \beta_0&=h,\qquad
 \beta_i(x)=[x>3^{i-1}]\nabla_i(x)/x\quad(i\ge1),\\
 \sigma_i(t)&=L_t\beta_i-\beta_{i+1}-[i=0]h\quad(i\ge0).
 \end{aligned}
$$
Since $d_0(t)=\beta_1+\sigma_0(t)$ and $d_{n+1}(t)=L_t d_n(t)$,
induction gives
$$
 d_n(t)=\beta_{n+1}+\sum_{i=0}^n L_t^{n-i}\sigma_i(t).
 \tag{1}
$$
For $i\ge1$ and $U\ge3^{i-1}$, covering $(U,2U]$ by at most
$U/3^i+1$ blocks of length $3^i$ gives
$$
 \sum_{U<x\le2U}|\beta_i(x)|\ll\operatorname{av}|\nabla_i|,
 \qquad
 \sup_{U<x\le2U}|\beta_i(x)|\ll2^i/U .
$$
For $U=2^r3^{i-1}$ multiply the first bound by the second
to the power $p-1$ and sum over $r\ge0$ when $1<p<\infty$.
At infinity use the second bound alone. Including $i=0$ gives
$$
 \|\beta_i\|_p\ll_p(2/3)^{i(1-1/p)}.                         \tag{2}
$$

For $X\ge1$, $i\ge1$ and any $A>0$ we also have
$$
 \sum_{x>X/3,\ Sx\le X}|\beta_i(x)|
   +\sum_{x\le X<Sx}|\beta_i(x)|\ll_A(1+i)^{-A}.             \tag{3}
$$
Indeed $Sx\le2x$, so both sums require $x>X/3$. Through
$2^{3i}X$ use $O(i+1)$ doubling intervals starting at
$\max(X/3,3^{i-1})$ and take $B>A+2$. On
$(2^rX,2^{r+1}X]$ for $r\ge3i$, $Sx\le X$ forces
$2^r\mid3x+1$. At most $X+1$ integers qualify, at total
cost $O(2^{i-r})$. Summing gives (3).

For $i\ge1$ and $y>3^i$ every parent exceeds $3^{i-1}$, so
$W\beta_i=\beta_{i+1}$ there. At $y\le3^i$ the latter is zero.
Thus (3) at $X=3^i$ bounds $\|W\beta_i-\beta_{i+1}\|_1$.
At $i=0$, $W\beta_0-\beta_1-h=0$ even at one, since
$\Pi_1(1)=\sum_{g\ge2,\ g\ \mathrm{even}}3\cdot2^{-g}=1$.
Finally
$$
 |\alpha(x)^{\mathrm i t}-\alpha(x)|
     \le(1+|t|)/(3x).
$$
For $R\ge0$ the cost of replacing $W$ by $L_t$, summed over
outputs after taking the supremum on $|t|\le R$, is at most
a constant times $(1+R)2^i\sum_{x>3^{i-1}}x^{-2}$. Consequently
$$
 \sum_y\sup_{|t|\le R}|\sigma_i(t)(y)|
       \ll_A (1+i)^{-A}+(1+R)(2/3)^i.                        \tag{4}
$$
The same majorant for the replacement gives continuity at
each site. In (1) every term after $\beta_{n+1}$ comes from a
summable source, with (4) summable also in $i$ for $A>1$.

## Total mass on a component

Two positive integers belong to the same component $C$ when
their shortcut orbits meet, possibly at unequal times. Since
$x$ and $Tx$ have the same component, $C$ is invariant.
By [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
its natural density among all positive integers exists and
satisfies $d_C\ge c/(2\min C)>0$ for an absolute $c>0$.
Existence is also the assertion for invariant sets in
`landing_law` (e). We use `odd_residue_classes` in the same file,
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
For the bounded invariant indicator of $C$, on $[1,D]$ with
integer $D\to\infty$, its mean in any fixed class modulo a
fixed odd integer differs from its ordinary mean by
$O((\log_2 D)^{-1})$ for large $D$. This is the case $A=1$
with no defects. Thus each such relative density is $d_C$.

On the odd sites let $\mathsf U=\sum_i\beta_i$. At $x$ the
last possible index is $\lceil\log_3 x\rceil$, so
$\sum_i|\beta_i(x)|\ll x^{-1+\log_3 2}$. This bound is summable
over the geometrically spaced parents of any fixed site. Hence
$$
 G=\sum_{i\ge0}\sigma_i(0)=(L_0-I)\mathsf U
$$
pointwise, and $G\in\ell^1$ by (4). Cut off the output first.
Summing over odd members of $C$ and using invariance gives
$$
 \sum_{\substack{y\in C\ \mathrm{odd}\\ y\le X}}G(y)
    =\sum_{i\ge0}\sum_{x\in C\ \mathrm{odd}}\beta_i(x)
             \bigl([Sx\le X]-[x\le X]\bigr).                 \tag{5}
$$
The parent bound permits the expansion at fixed $X$. Bound (3)
allows the limit $X\to\infty$ termwise in $i\ge1$.

For fixed $i\ge0$ take the limit separately at each gap $g$.
If $g\ge2$, a crossing requires $x>X$, $y=Sx\le X$, whence
$y>2^{-g}X$. Its total absolute weight at this gap is bounded by
$$
 O_i\left(2^{-g}\sum_{2^{-g}X<y\le X}1/y\right)
      \ll_i(1+g)2^{-g}.
$$
For each fixed $g\ge1$ and $a\bmod 3^i$, the conditions
$$
 3x+1\equiv2^g\pmod {2^{g+1}},\qquad x\equiv a\pmod {3^i}
$$
give one progression of step $2^{g+1}3^i$. Its first $g+1$
parities are $1\,0^{g-1}1$. Thus $T^{g+1}$ carries successive
members to successive terms of a progression of step $3^{i+2}$.
Indeed the two odd steps supply two factors of three, and
each step divides the difference by two, as in
`ll_words_progressions` in `paper/parts/p04_backward_tree/inverse_words.tex`.
Invariance and the odd class estimate give the count of members
of $C$ on the input progression through $s$ as
$d_Cs/(2^{g+1}3^i)+o(s)$.

Here $Sx\le X$ means $x\le(2^gX-1)/3$. The ratio of this cutoff
to $X$ tends to $2^g/3$. Partial summation between the cutoffs
therefore gives a signed reciprocal sum tending to
$d_C\ln(2^g/3)/(2^{g+1}3^i)$, negative at $g=1$.
The cutoff of $\beta_i$ is eventually below both endpoints.
Multiplication by $\nabla_i(a)$ and summation over $a$ leave
the factor $\operatorname{av}\nabla_i$, zero for $i\ge1$ and
one for $i=0$. Thus (5) yields
$$
 \sum_{i\ge0}\sum_{x\in C\ \mathrm{odd}}\sigma_i(0)(x)
   =d_C\sum_{g\ge1}2^{-g-1}\ln(2^g/3)
   =\tfrac12\ln(4/3)\,d_C .                                 \tag{6}
$$

## Meeting at equal dates

Now delete one. Since $S1=1$, restriction in (1) gives exactly
the entries above one. A pair $(i,x)$ puts mass $\sigma_i(t)(x)$
at $x$ at date $i$. Each such pair in the component of one
eventually disappears. In every other component choose an odd
site $z_0$ on its cycle if present, or any odd site otherwise.
Write $z_b=S^b z_0$. Each odd $x\in C$ satisfies $S^a x=z_b$
for some $a,b\ge0$ since a common shortcut tail contains an odd
site. Put $L(x)=b-a$, taken modulo the least odd return period
on a cycle. This is well defined by nonrepetition or by the
least period. At all large dates $n$ the pair is at
$z_{n+L(x)-i}$. Thus two pairs eventually coincide at equal
dates exactly when their labels $(C,q)$, $q=L(x)-i$, agree.

Take one representative per occurring label. Write
$$
 \chi_{i,x}(n,t)=\prod_{j=0}^{n-i-1}\alpha(S^jx)^{\mathrm i t}
 \qquad(n\ge i).
$$
Divide this phase by the representative's phase at any date
after meeting. The quotient $\omega_{i,x}(t)$ is independent
of that date since subsequent factors cancel. It is continuous
and has modulus one. For $1\notin C$ set
$$
 w_{C,q}(t)=
   \sum_{\substack{i\ge0,\ x\in C\ \mathrm{odd}\\L(x)-i=q}}
          \omega_{i,x}(t)\sigma_i(t)(x).
$$
By (4) these sums converge absolutely, even after taking
suprema of the summands on a compact interval and summing over
labels.

Fix $R>0$ and $\epsilon>0$. Keep finitely many pairs so that
the sum of the omitted absolute suprema on $[-R,R]$ is below
$\epsilon$. The omission costs at most $\epsilon$ in each
$\ell^p$ norm of both arrays, by first norm contraction in (1).
For all large $n$ the retained pairs have started and those
reaching one have disappeared. The rest have met their
representatives and different labels occupy different sites.
Hence the truncated transported array has the same norm as
the truncated label array, since each entry differs only by
the representative's phase. This holds simultaneously in $t$.
Consequently
$$
 \sup_{|t|\le R}
 \left|\|d_n(t)\|_p-\|(w_{C,q}(t))_{C,q}\|_p\right|
 \le 2\epsilon+\|\beta_{n+1}\|_p
$$
for all sufficiently large $n$. By (2) this proves local
uniform convergence for each $1<p\le\infty$. The limit is
continuous by the same finite approximations.

At $t=0$ all quotients equal one. For each component missing
one, (6) gives $\sum_q w_{C,q}(0)=\tfrac12\ln(4/3)\,d_C>0$.
At least one label then has positive absolute mass. If every
positive integer reaches one the label array is empty and has
norm zero. The supremum norm of this array is precisely
$\mathcal D_\infty(0)$, proving both directions.
