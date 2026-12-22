---
name: theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_proof
desc: |
  Starts with enough steps left have distinct images. Short
  words give explicit constants and longer iterates give the
  smaller exponents.
tags: []
sources: []
created: 2026-12-20T04:58:39Z
updated: 2026-12-22T07:43:19Z
---

# theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_proof

***

Use the notation of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]].
Let $J_k(y)$ count odd inputs among $y,\ldots,T^{k-1}y$.
For any $k\ge1$ there are at most $k$ indices $i$ with $i+k>N$.
All other $x_i$ have distinct images $T^kx_i=x_{i+k}$ in the
segment. This uses no property of $Tx_N$.

## The explicit constant

Use `lem_sparse_integer_inequalities`, `lem_sparse_remainder_bound`
and `lem_sparse_heavy_words` in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`.
Write $a=1-\eta=H_2(\lambda)$, where $H_2$ is binary entropy.
The integer comparisons there give
$$
 \frac58<\lambda<\frac{12}{19},\qquad
 \frac1{20}<\eta<\frac1{10},\qquad
 2^{-a}<\frac{27}{50},\qquad (12/7)^{24/19}<2 .
$$

For $k\ge10$ count starts $y=x_i\le2^k$. Their words of $k$
parities are distinct by `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`, since
$[1,2^k]$ represents each residue once. The paper proves the
[[../library/terras_1976_stopping_time_problem/theorem_1_2|parity correspondence of Terras]]
by lifting a residue one bit at a time.
Writing $j=J_k(y)$, the offset estimate following
`def_state_offset_correction` gives
$$
            T^k y\le 3^j+(3/2)^j-1<2\cdot3^j .
$$
Thus $j\le\lambda(k-2)$ sends $y$ below $2^{k-1}$.
For $p=\lambda(1-2/k)>1/2$ the number of remaining words is at most
$2^{kH_2(p)}$ by `lem_binomial_estimates` (i) in
`paper/parts/p07_machinery/probability_and_analysis.tex`.
The tangent to $H_2$ at $\lambda$ bounds this by
$$
 2^{ak}\left(\frac{\lambda}{1-\lambda}\right)^{2\lambda}
 <2\cdot 2^{ak}.
$$

Set $A_k=A(2^k)$. The initial observation now gives the recursion
of `lem_sparse_counting`,
$$
                  A_k\le k+2\cdot 2^{ak}+A_{k-1}.
$$
For $0\le k<10$, $A_k\le2^k\le5\cdot 2^{ak}$. Under this induction
bound at $k-1$, division by $2^{ak}$ gives at most
$10\cdot2^{-9}+2+5\cdot27/50<5$, since $k2^{-9k/10}$ decreases for
$k\ge10$. For real $X\ge1$, rounding $\log_2X$ up gives
$A(X)\le5(2X)^a\le10X^a$. Taking $X=\max_i x_i$ gives the claimed
lower bound since then $A(X)=N+1$.

On an unbounded orbit a repetition would force a periodic tail.
Every prefix therefore qualifies, and for each prefix
$$
 \sum_{i=0}^N\frac1{x_i}
    =\int_1^\infty \frac{A(u)}{u^2}\,du
    \le 10\int_1^\infty u^{-1-\eta}\,du
    =\frac{10}{\eta}<200.
$$
The partial sums increase, proving convergence and the same bound.

## The image estimate

Use `thm_sparse_distinct_images` in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`.
For $z=41/25$ and $f=\tfrac12\log_2(2307770049/625000000)$
its threshold is $(24/13)(f-\log_3 z)=s_0>0$.
For each fixed $s>s_0$ it supplies integers $k,m_0\ge1$ such that
for every integer $m\ge m_0$,
$$
       \#\{T^{km}y:1\le y\le2^m,\ y\in\mathbb Z\}\le2^{sm}.
$$

Two inputs to this theorem matter for its scope.
In `lem_sparse_certificate` the positive integer array at depth
eleven satisfies `sparse_values_integer_test` with moment order
$12$, $(u,v)=(41,25)$ and $(p_0,q_0)=(2307770049,10^6)$.
Taking twelfth roots gives the operator bound
$p_0/(v^2q_0)=2^{2f}$. Thus `lem_sparse_correlation_operator` gives
$$
 \left(\sum_{h\bmod 2^B}
     \left(\sum_{y\bmod 2^B} z^{J_B(y)+J_B(y+h)}\right)^{12}
 \right)^{1/24}\ll 2^{fB}
$$
for every $B\ge1$. The integer comparisons suffice regardless of
how the array was found.

For separation the proof uses `eng_subspace_theorem` from
`paper/parts/p07_machinery/separation_lemmas.tex`, in the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational integer-vector form]].
Fix a dimension $d\ge2$, a basis of rational forms $L_{i,v}$ at
each $v\in\{\infty,2,3\}$ and $\delta>0$. The nonzero integer
vectors $Y$ with $\prod_{v,i}|L_{i,v}(Y)|_v\le\|Y\|_\infty^{-\delta}$
lie in a finite union of proper rational subspaces. Here the
forms are successive differences and the last coordinate at
infinity, and coordinates at each prime, with $|p|_p=p^{-1}$.
The proof fixes the observed times on the rescaled profile before
taking $m$ large. Clearing denominators by a common power of three
preserves the product. The strict exponential saving in
`sparse_values_product` and the bound $\|Y\|_\infty\le2^{O(m)}$
give a fixed positive $\delta$. The proof eliminates coordinates
on the exceptional subspaces, using $|y|\,|y|_2\,|y|_3\ge1$ for
nonzero integers in dimension one.

To see where the threshold enters, let $I_k(m)$ denote the image
count above and $\alpha_k=\limsup_m m^{-1}\log_2 I_k(m)$.
These exponents decrease to some $\alpha\ge0$ since further
iteration cannot increase the count. Under $\alpha>s_0$ the
proof obtains families of starts with a common limiting height
profile by Arzelà–Ascoli. For a large fixed integer $K$, separation
bounds the number of completions of a difference of observations
in `sparse_values_completions`. In `thm_sparse_distinct_images`,
applying Hölder to the twelve lists on each side gives a twelfth
root of the moment per observation. The graph bound in
`lem_sparse_bipartite_pairs` takes a further
square root. With $a'=\log_3 z$ and $H\ge0$ the total increase
of the future minima, `sparse_values_budget` then gives
$$
        \alpha\le s_0+(11s_0/24-a')H+O(K^{-1/2}).
$$
By `sparse_values_constants` the coefficient of $H$ is negative.
Letting $K$ grow excludes $\alpha>s_0$. This permits choosing
$k$ with $\alpha_k<s$, then one $m_0$ for all $m\ge m_0$.

Now set $m=\max(m_0,\lceil\log_2 X\rceil)$. Every counted start
lies in the theorem's interval. Discarding at most $km$ terminal
starts leaves distinct images at time $km$, so
$$
                     A(X)\le km+2^{sm}\ll_s X^s.
$$
Indeed $m\le m_0+1+\log_2X$ and $s>0$. Both constants were chosen
before the segment and $X$. This is the segment case of
`cor_sparse_below_entropy`.
