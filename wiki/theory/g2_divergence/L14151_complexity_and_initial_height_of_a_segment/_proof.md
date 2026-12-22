---
name: theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof
desc: |
  Use the height bound on subwords that stay high. At all
  lengths this gives geometric descent. At one length count
  the distinct low inputs between descents.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof

***

Use the words and indices of
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]].
Write $h_i=\log_2 x_i$ and $\theta=\log_2 3$. Any subword inherits
the upper bound on factor counts at every length for which the
bound holds on the full word.

## The estimate while all states are large

We use `prop_complexity_high_segments` of
`paper/parts/p05_non_reaching_orbits/factor_complexity.tex`.
Fix $c\ge1$, $\delta>0$, $0<\alpha<1$ and $\epsilon>0$. For
all sufficiently large integers $l$, suppose the $l$ parities
from time $i$ have at most $cm$ factors of length
$m=\lfloor\alpha l\rfloor$ and $h_j\ge\delta l$ throughout
$i\le j\le i+l$, including the output. Then
$$
               l\le h_i+((1+\theta c)\alpha+\epsilon)l.       \tag{1}
$$
The proposition does not require distinct states.

To see the role of its hypotheses, suppose (1) fails along a
sequence $l\to\infty$. Then $h_i\le l$. Put $t=l-m+1$ and let
$J_a$ count odd steps in the first $a$ steps from $i$. The lemma
`factor_complexity_parity_sum` in the same file applies since
$m\ge\alpha l/2$ eventually and the height bound holds through
$i+t$. With $B_a=2^a3^{-J_a}$ it gives on a subsequence
$$
 B_t x_{i+t}=x_i+\sum_{v=1}^r a_v B_{t_v} z_{j_v},\qquad
 \sum_j\log_2\max(1,|z_j|\,|z_j|_2\,|z_j|_3)\le\theta cm+o(l).
$$
The lemma groups paths in the graph of overlapping factors,
using one rational $z_j$ for repeated traversals of the same arc.
The numbers of terms and generators, the signs and the generator
indices are fixed. Nonzero generators and multipliers have
logarithmic height $O(l)$, the part of their common denominator
prime to six is $2^{o(l)}$, and each term has absolute value
at most $x_i2^{-\delta l/2}$.

These are the hypotheses of `prop_repeated_summands` in
`paper/parts/p07_machinery/separation_lemmas.tex` with positive
integers $x_i,x_{i+t}$ and nonnegative exponents $t,J_t$.
Its proof uses `separation_lemmas_several_primes` at two and three.
The valuation at two of $B_tx_{i+t}$ is at least $t$ and the
valuation at three of $x_i$ is nonnegative. The separation argument
uses `eng_subspace_theorem` for fixed bases of rational forms at
$\infty,2,3$, with $|p|_p=1/p$. In fixed dimension at least two,
if the product of the local absolute values of the forms at $Y$
is at most $\|Y\|_\infty^{-\rho}$ for fixed $\rho>0$, the nonzero
integer solutions lie in a finite union of proper rational subspaces.
The resulting bound counts each generator once and gives
$t\le h_i+\theta cm+o(l)$, contradicting failure of (1).

## All lengths

Fix $c$ and suppose the count bound holds at all lengths. For fixed
$\delta>0$, taking $\alpha$ and $\epsilon$ arbitrarily small in (1)
gives $l\le h_i+o(l)$ uniformly on subwords satisfying the height
condition. Fix $0<\xi<1/4$. At sufficiently large height $h=h_i$,
put $l=\lceil(1+\xi)h\rceil\le(1+2\xi)h$. If these steps are
available and the height stays above $\xi h$, apply the estimate
with $\delta=\xi/(1+2\xi)$. This contradicts $l\ge(1+\xi)h$.

Choose a fixed threshold $h_*$ above which this argument applies.
In each run of inputs above $h_*$, begin at the first height $h$
and cut just before the first height at most $\xi h$, or at the
end of the run. Repeat from each cut. Each piece uses at most
$1+2\xi$ times its initial height in inputs. Successive starting
heights have ratio at most $\xi$. Thus the run has length at most
$(1+2\xi)h/(1-\xi)$. At most $2^{h_*}$ inputs lie below or at
the threshold by distinctness. Each run after such an input
starts at height at most $h_*+1$ since $Ty\le2y$. Consequently
$$
                n\le\frac{1+2\xi}{1-\xi}h_0+O_{c,\xi}(1).
$$
Choosing $\xi$ small and then $n$ large gives part 1.

## One length

Fix $c,c'$ and put $D=1+c'+\theta c$, $\alpha=1/(4D)$ and
$l=\lceil m/\alpha\rceil$. Thus $\lfloor\alpha l\rfloor=m$.
Choose $m_0$ so that for every $m\ge m_0$ we have $l>4$ and (1)
holds with $\delta=\alpha/4$ and $\epsilon=1/8$.
Assume the two bounds in part 2. We may take $n\ge m$, since
otherwise $N<m$.

Among the $q=n-m+1$ starts of complete factors, at most $cm$
have $h_j<m$. These distinct positive integers below $2^m$ give
distinct factors by `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`, the
[[../library/terras_1976_stopping_time_problem/theorem_1_2|residue criterion of Terras]].

Call $j$ low if $h_j<m/2$. At $i=0$ or just after a low time,
$h_i\le(c'+1/2)m+1\le l/4+1$ since $Ty\le2y$. For each such $i$
with $i+l<n$, the interval $[i,i+l]$ contains a low time.
Otherwise all its heights are at least $m/2\ge\alpha l/4$.
Since $(1+\theta c)\alpha\le1/4$, applying (1) to the first $l$
bits of this interval gives $l\le h_i+3l/8\le5l/8+1$, impossible.

In $[0,q)$ the initial stretch before the first low time has length
at most $l$, even if it fills this range. Cut the rest at each low
time. Each piece begins low and has length at most $l+1$, including
the last piece. A piece reaching height $m$ or more uses at least
$m/2$ earlier starts below $m$ because a step raises height by at
most one. Thus at most $2c$ pieces do so. All other pieces together
use at most $cm$ starts. It follows that
$$
    n=q+m-1\le l+2c(l+1)+cm+m-1\le(c+1+4(2c+3)D)m ,
$$
where $l<4Dm+1$ and $D\ge c$. This gives $N<c''m$ with the
coefficient on the right as $c''$.

## The whole word

A periodic tail of period $p$ from time $a$ gives at most $a+p$
factors at any length. Otherwise a repeated state would force such
a tail, so all states are distinct. For arbitrary $c\ge1$ take
$c'=1$ in part 2. For every $m\ge\max(m_0,h_0)$ use the first
$\lceil c''m\rceil+1$ inputs. Since $N=\lceil c''m\rceil$, this
prefix must contain more than $cm$ different factors. They also
occur in the infinite word, proving part 3.
