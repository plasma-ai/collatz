---
name: theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/divergence
desc: |
  A family of rises supplies distinct first targets
  with large contributions away from the center.
tags: []
sources: []
created: 2026-12-12T20:33:42Z
updated: 2026-12-12T20:33:42Z
---

# theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/divergence

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|..]]

***

Write $I_a=[2^a,2^{a+1})$, $\delta_a=m_a/2^a$. Suppose
$$
                \sum_a\sqrt{(1+a)\delta_a}=\infty .
$$
There is a single set $A$ with $|A\cap I_a|\le 2^a \delta_a$
for every $a$.
Its ordinary first-target distribution converges in total
variation, including the label of never visiting. For every
cutoff the error sum in [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|the statement (2)]]
is infinite. It suffices to use **one start per target**, with
shortcut time $h=O(\log a)$ for targets in $I_a$. All logs
below are binary.

## 1. Choosing the allowances

Ignore small $a$, discard allowances below $a^{-4}$ and cap the
others at $(1+a)^{-1}$. The first loss is summable, and infinitely
many capped terms would already give divergence. Take successive
finite blocks, starting block $i$ above both the previous block
and $4^i$, stopping when the sum first reaches one. Each block
has sum between one and two. Call the resulting allowances $p_a$,
zero outside the blocks. Then
$$
 \sum_a u_a=\infty,\qquad u_a=\sqrt{(1+a)p_a},\qquad
 \sum_a\sqrt{p_a}\le\sum_{i\ge1}2^{1-i}<\infty .
$$
For $p_a>0$ put $R=p_a^{-1/2}$, so
$\sqrt{1+a}\le R\le a^2$. We will stay within $2^ap_a$ sites
at level $a$. The first-target label changes under a shortcut
step only at a member of $A$, so the convergence part of
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_proof|L13806]] gives the ordinary assertion.

## 2. A first crossing with many different endpoints

Let $T(x)=(3^e x+e)/2$ for $e=x\bmod2$. On a parity word put
$L_i=3^{J_i}2^{-i}$, where $J_i$ counts the ones in its first
$i$ letters. Under the law $Q$ of independent bits with chance
$3/4$ of one, $1/L_i$ is a martingale and
$\alpha=E_Q L_1^{-1/2}<1$ by strict concavity. Write
$H=\lceil C\log R\rceil$ with $C$ large enough that
$\sqrt R\,\alpha^H\le1/8$.

Stop at the first $L_i\ge R$, require this by $H$ and all
prefix slopes at least one, then append **one** more one.
These words are prefix-free with total $Q$-mass at least $3/32$.
Indeed a first one has probability $3/4$ and from slope $3/2$
the reciprocal martingale bounds the chance of ever falling
below one by $2/3$. Failure to cross by $H$ costs at most
$Q(L_H<R)\le\sqrt R\,\alpha^H$. The appended one costs a
factor $3/4$. For each retained word $w$ of length $h$, put
$L=L_h$. Then
$$
        3R/2\le L<9R/4,\qquad L_i\le 2L/3\quad(0\le i<h).
$$
Use all its starts $x$ in the word-dependent interval
$$
                [2^a/L,\ (5/4)2^a/L).
$$
One word selects exactly one class modulo $2^h$ by parity
lifting. Its number of starts is
$$
           (1+o(1))\,\frac{2^a}{4L\,2^h}
         =(1+o(1))\,\frac{2^a Q(w)}{4L^2}.
$$
The relative error is uniform since $2^h L$ is polynomial
in $a$. Thus the total number $N$ of starts satisfies
$N\asymp 2^a/R^2$ and $N\le 2^a/R^2$ for all sufficiently
large $a$, with room for rounding. Prefix-freeness prevents
double counting.

Writing $e_k$ for the departure bit at time $k$, we have
$$
         T^i x=L_i(x+D_i),\qquad
         D_i=\sum_{0\le k<i}\frac{e_k}{2L_{k+1}}\le h/2 .
$$
The endpoint $z=T^h x$ is between $2^a$ and
$(5/4)2^a+O(RH)<2^{a+1}$. Every earlier state is at most
$(5/6)2^a+O(RH)<2^a$. Hence $z$ is the first crossing of
$2^a$ by the actual states.

## 3. Controlling multiplicity by the record bound

Let $M(z)$ count the starts just constructed with endpoint $z$.
Read the word backward, numbering positions from one. Its $j$
ones occur at $H_1<\cdots<H_j=h$ since its first forward bit
is one. Use $H_0=0$, $w_i=3^i2^{-H_i}$ and
$Y_i=\sum_{l=1}^i w_l/3$. Then
$$
   z=Lx+Y_j,\qquad w_j=L,\qquad
   w_j/w_i=L_{h-H_i}\ge1\quad(0\le i<j).
$$
Thus $z\equiv Y_j\bmod 3^j$ and $j$ is a strict record for
$w_i2^{cH_i}$ for the small positive tilt $c$ of L13779. Each
compatible gap list contributes $w_j$ to its record sum.
For fixed $z$ that list recovers the word and the unique
start. In particular
$$
                 R M(z)\le Z_{\le H+1}(z).
$$
Here $Z_{\le H+1}$ is [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/variation|the record majorant]]
restricted to at most $H+1$ gaps, with unrestricted total and
multiplier. Its period divides $3^{H+1}$ and its Haar upper tail
is $O(t^{-2})$ by
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 (7)]].
Since $3^{H+1}=o(2^a)$, counting complete periods and one
remainder gives
$$
       \#\{z\in I_a:M(z)>t\}\ll 2^a/(Rt)^2\qquad(t\ge1).
$$
The starts at endpoints of multiplicity greater than $K$ thus
number $O(2^a/(KR^2))$ by tail integration, including the
term at $K$. Choose an absolute $K$ so these cost at most half
of $N$. The remaining distinct endpoints $B_a$ satisfy
$$
                 2^a p_a\ll |B_a|\le 2^a p_a .              \tag{1}
$$
Take $B_a=\varnothing$ if $p_a=0$.

## 4. Avoiding earlier targets without spacing the intervals

Proceed in order of increasing $a$. From $B_a$ delete the first
crossing of $2^a$ from each previously kept site, if it exists
and is in $B_a$. Keep the rest as $A_a$, put $n_a=|A_a|$ and
$A=\bigcup_a A_a$. Each witness for a kept site is a first hit
of $A$. Indeed any earlier hit would be below $2^a$ and its
first subsequent crossing would be exactly the deleted endpoint.
This argument also excludes a hit at time zero.

By (1), $2^a p_a\ll\sum_{l\le a}n_l$. Set
$q_l=n_l/(2^lp_l)$ when $p_l>0$ and zero otherwise. Taking
square roots and using $(1+a)/(1+l)\le1+a-l$ gives
$$
       u_a\ll\sum_{l\le a}2^{-(a-l)/2}\sqrt{1+a-l}\,
                         u_l\sqrt{q_l}.
$$
Sum through any finite cutoff $n$. The kernel is summable, so
Cauchy–Schwarz yields
$$
 \sum_{a\le n}u_a\ll \sum_{a\le n}u_a\sqrt{q_a}
    \le\left(\sum_{a\le n}u_a\sum_{a\le n}u_a q_a\right)^{1/2}.
$$
Consequently $\sum_{a\le n}u_a q_a\gg\sum_{a\le n}u_a$ for
every $n$. There is no dependence on the gaps or ratios between
the nonzero allowances.

For each $z\in A_a$ take one witness $x,h,j$. Its input height
$b=\log z+h-j\log 3=\log(z/L)=a-\log R+O(1)$ tends uniformly
to infinity, and $x\asymp2^a/R$. Therefore the scaled harmonic
contribution from this interval is at least
$$
        \sum_{z\in A_a}\sqrt{b/\gamma}\,F_z(h,j)
              \gg n_a\sqrt{1+a}\,R\,2^{-a}=u_a q_a,
      \qquad \gamma=1-\tfrac12\log 3 .
$$
The sum diverges after any finite cutoff. The Gaussian terms
at these chosen indices have bounded sum because the ordinary
first-target densities sum to at most one. This proves the
assertion.
