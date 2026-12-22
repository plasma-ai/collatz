---
name: theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_proof
desc: |
  Estimate the discrepancy at odd predecessors on each scale.
  Convolve with the fair binomial law and append short paths
  to compare the coefficients at different targets.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_proof

***

For [[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_index|L14146]]
we derive `ll_theorem_f1`(1) of
`paper/parts/p04_backward_tree/predecessor_local_limit.tex`.
We use the residue estimate at three. The recurrence in
`ll_fixed_target`, the guarded count and the comparison of targets
are in `paper/parts/p04_backward_tree/inverse_words.tex`.

## Summing the discrepancy

Fix $y$ as in the statement. Set $\theta=\log_2 3$,
$N=h+n-\theta n$ and
$u(h,n)=2^{-N}\#P_{h+n,n}(y)$ for $h,n\ge0$, zero otherwise.
Here $h$ counts even departures and $n$ counts odd departures.
Every site $z$ has even predecessor $2z$. It has an odd
predecessor $(2z-1)/3$ exactly for $z\equiv2\bmod3$. Thus
$$
 u(h,n)=\tfrac12 u(h-1,n)+\tfrac12 u(h,n-1)+B(h,n)
$$
where $B(0,0)=1$, $B(h,0)=0$ for $h>0$, and
$$
 B(h,n+1)=2^{-N-1}\sum_{z\in P_{h+n,n}(y)}
                    (3\mathbf1_{z\equiv2\bmod3}-1).
$$
Indeed the new odd step multiplies the normalization by $3/2$.

Group these last terms by $v\le N<v+1$ for integers $v\ge4$.
All contributing $z$ are at most $y2^N$, by the nonnegative
offset in $T^{h+n}z=2^{-N}z+U$. Draw $z$ uniformly from
$1,\ldots,D$, $D=y2^{v+1}$. The vector with entries
$F_{h,n}(z)=2^{v-N}\mathbf1_{z\in P_{h+n,n}(y)}$ on this
group has bounded first norm for fixed $y$. Two visits force
$y$ onto a cycle. Each full lap with length $l$ and $k$ odd
departures adds $l-\theta k>0$ to $N$, since a lap contains an
odd step and its positive offset forces slope $3^k2^{-l}<1$.

Put $t=\lfloor v/4\rfloor$. Since $h+n\ge v$, $F$ is a function
of $(T^tz,J_t(z))$. By `eng_residue_lemma`(iii) in
`paper/parts/p07_machinery/ternary_digits.tex`, conditioning on
$z\equiv2\bmod3$ changes this state law by $O_R(t^{-R})$ in
first norm for every $R>0$. Here $D\ge\max(3,2^t)$. The vector
of discrepancies is $y\,\mathbb E[(3\mathbf1_{z\equiv2\bmod3}-1)F]$.
Since the class has probability $1/3+O(1/D)$, the sum of their
absolute values is $O_{y,R}(v^{-R})$. For $N<4$ there are only
finitely many possible $z$ and visits, by the same lap argument.
Thus $B$ is absolutely summable.

## Central counts

Put $K(h,n)=2^{-h-n}\binom{h+n}n$ on the quadrant and zero
elsewhere. Iteration gives $u=B*K$. Take $h=H-n$ and fix $A$.
For each fixed pair $(i,j)$, uniformly for $|H-2n|\le A\sqrt n$,
$$
 \sqrt{\pi n}\,K(h-i,n-j)
   =\exp\left(-\frac{(H-2n)^2}{4n}\right)+o(1).
$$
This is the fair case of Stirling's estimate
`lem_binomial_estimates`(ii) in
`paper/parts/p07_machinery/probability_and_analysis.tex`.
The remaining length is $H-i-j$ and the imbalance is
$H-2n-i+j=O_A(\sqrt n)$ for fixed shifts.

Write $\gamma=1-\theta/2>0$. For $i+j\le(2-\gamma/2)n$ the
remaining length is at least $\gamma n/4$ for large $n$, so the
same lemma bounds the scaled kernel by a constant. For larger
contributing indices $j\le n$ implies
$i+j-\theta j\ge3\gamma n/2$. The scale used for $B(i,j)$
differs from this by $\theta-1$ when $j>0$. The summed tail
estimate with $R=3$ therefore absorbs even the factor $\sqrt n$.
Truncating the absolutely summable part and then letting the
truncation grow gives the formula with $c_y=\sum_{i,j}B(i,j)$.
The exponential is at least $\exp(-A^2/4)$, so the additive
error in the scaled count can go inside its coefficient.

## Comparing targets

The estimate `ll_guarded_counts`
restricts to words with at most $(11/20)b+32$ ones in each
suffix of length $b$. There is an invertible class $a\bmod3^L$
such that for every positive $z$ in the class the restricted
count at length $l$ and odd count $k$, times $3^k2^{-l}$, equals
$$
 \beta(z)2^{-l}\binom lk+o(l^{-1/2}),\qquad \beta(z)\ge1/4
$$
in each fixed window $|2k-l|=O(\sqrt l)$. Choose
$1\le g\le2\cdot3^L$ with $2^gy\equiv1+3a\bmod3^{L+1}$.
Indeed $4^{3^i}-1$ has exactly $i+1$ factors of three by
successive cubing, so two generates the invertible residues.
Then $z=(2^gy-1)/3$ lies in the class and reaches $y$ in $g$
steps with one odd departure. Append these steps to the guarded
paths at $(l,k)=(2n-g,n-1)$, whose imbalance is $2-g$.
Multiplication by $3^n2^{-2n}\sqrt{\pi n}$ and the fair binomial
estimate give $c_y\ge3\cdot2^{-g}/4$. The lower bound is uniform.

For the unboundedness in `ll_unbounded` it suffices to use
the consecutive odd steps in `ll_exponential_range`.
Fix an even $m\ge2$, let $z=2^{m+1}-1$
and $y=2\cdot3^m-1$. Both are prime to three. For $0\le i\le m$,
$T^iz+1=3^i2^{m+1-i}$, so all $m$ departures are odd and
$T^mz=y$. Therefore
$$
 \#P_{2n+m,n+m}(y)\ge\#P_{2n,n}(z).
$$
Let $n$ grow first. The imbalance on the left is $-m$, so both
Gaussian factors tend to one. This gives $c_y\ge(3/2)^m c_z$,
which is unbounded as $m$ grows through even integers.
