---
name: theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_proof
desc: |
  Match the product to the meeting ratios. A path with
  every gap one and its optimal suffix give a threshold.
  Any ratio at least this large forces a small maximizing
  source, placing its target inside the list.
tags: []
sources: []
created: 2026-12-22T05:56:29Z
updated: 2026-12-22T05:56:29Z
---

# theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_proof

***

For [[theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_index|L14168]]
we use the product and maximum laws at consecutive depths.
We prove the finite comparison in `endpoint_adjacent`,
“Why one list suffices”, in
`paper/parts/p04_backward_tree/profile_endpoints.tex`.

## The ratios

Write $f(x)=1+1/(3x)$, $g(x)=\nu_2(3x+1)$ and
$H_d(x)=\sum_{i=0}^{d-1}g(S^ix)$. Multiplying the identities
$f(x)=2^{g(x)}Sx/(3x)$ gives
$$
 Q_d(x)=\frac{2^{H_d(x)}S^dx}{3^dx}.
$$
For unit $y>1$ no path from $1$ reaches $y$, since $S1=1$.
Thus the finite comparisons of
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828 (1)]]
give an attained maximum $F_d(y)=M_d^*(y)$ at every $d\ge0$
even though that card excludes source one. At $y=1$ the
constant path attains $(4/3)^d$ since $f(x)\le4/3$.
Consequently in the notation of
[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_index|L13830]],
which includes one,
$$
 R_n(y)=\frac{F_{n+1}(y)}{F_n(y)}
       =\frac{M_{n+1}^*(y)}{M_n^*(y)}=r_n(y),\qquad
 r_n(1)=4/3 .
$$

## The product

By L13830 (2), the product of $R_n(y)$ over all units
$y<2\cdot3^{n+2}$ tends to the meeting product of
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827 (2)]].
The cutoff is exactly $6\cdot3^{n+1}$, so the product is $P_n$.
In the meeting product the meeting cutoff tends to infinity
first with the source cutoff fixed, then the source cutoff
tends to infinity. L13830 identifies the single limit of $P_n$
with that iterated limit.

L13827 (2) gives a convergent product with one factor per
odd cycle and one per escaping component. Each shortcut cycle
has odd sites, and its odd sites in order form one $S$-cycle.
Conversely inserting the intervening even sites restores the
shortcut cycle. Its least $S$-period is $k_C$ and its total
gap is $\ell_C$, giving the factor $2^{\ell_C}/3^{k_C}$.
This is the product of $f$ over the odd sites, strictly above
one and equal to $4/3$ for the cycle $1,2$.

On escape the factor is
$$
             B_C=\sup_{x\in C\cap U}\prod_{i\ge0} f(S^ix).
$$
The component contains a unit by taking one return from any
odd site. Every first factor exceeds one, so $B_C>1$.
Finiteness of the product with all factors at least one
gives $B_C<\infty$. For each unit $x$ in $C$ the products
$Q_k(x)$ increase to a value in $(1,B_C]$. Taking their
pointwise limits before the infimum of the reciprocals gives
$b_C=1/B_C$, hence $0<b_C<1$. The two subproducts converge
separately since all their logarithms are nonnegative with
finite sum. This proves the product assertion.

## The maximum after removing one

Fix $h=n+1$. If $x$ attains $M_h^*(y)$, the path from $Sx$
is admissible at depth $n$ since $Sx\in U$. As in
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828, proof (4)]],
$$
             r_n(y)=f(x)\frac{Q_n(Sx)}{M_n^*(y)}\le f(x).     \tag{1}
$$
To get a threshold attained above one, set $a=2$ for even $h$
and $a=4$ for odd $h$. Put $u=a2^h-1$. Then $u$ is odd and
$a2^h\equiv2\bmod3$, so $u\in U$. In fact
$$
             S^ju=a3^j2^{h-j}-1\qquad(0\le j\le h).
$$
For $j<h$ three times the displayed site plus one is twice
the next displayed site, which is odd. Thus each gap is one
and $y_*=S^hu=a3^h-1$ belongs to $V_h\setminus\{1\}$.

For any path of $d$ returns from $x$ to $y$ read the gaps
in reverse order and let $s_i$ be the sum of the first $i$
of them, with $s_0=0$. Composing the steps $v\mapsto(3v+1)/2^g$
gives `rank_offset` in `paper/parts/p04_backward_tree/inverse_duration.tex`,
$$
 Y_d=\sum_{i=1}^d 3^{i-1}2^{-s_i},\qquad
 y=Y_d+3^d2^{-s_d}x,\qquad Q_d(x)=\frac{y}{y-Y_d}.
$$
As $s_i\ge i$, we have $Y_d\le(3/2)^d-1$ with equality
for gaps all one. Maximizing $Y_d$ maximizes $Q_d$ at fixed
$y$. Thus both the path from $u$ and its length-$n$ suffix
maximize at $y_*$, including the empty suffix if $n=0$.
This gives $r_n(y_*)=f(u)$.

For any unit $y>1$ with $r_n(y)\ge f(u)$, (1) bounds its
longer maximizing source by $x\le u$ since $f$ decreases.
The inequality $Sv+1\le(3/2)(v+1)$ gives
$$
          y+1\le(3/2)^h(x+1)\le(3/2)^h(u+1)=a3^h .
$$
As $a\le4$, every such $y$ belongs to $V_h\setminus\{1\}$.
Every unit above one outside the list has a smaller ratio
than $y_*$. This proves equality with the global maximum
$m_n$ of L13828 (1) without assuming periodicity of the ratios.

By L13828 the global $m_n$ are rational, strictly above one
and nonincreasing. They tend to one if all positive integers
reach one and are eventually constant otherwise. The equality
$W_n=m_n$ transfers both alternatives to the prescribed list.
