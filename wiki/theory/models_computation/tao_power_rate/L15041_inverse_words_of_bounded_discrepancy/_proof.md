---
name: theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_proof
desc: |
  Count the words between two lines and concatenate them.
  Apply the weighted block bound to the upper estimate.
tags: []
sources: []
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_proof

***

For [[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
## Counts

For a fixed word the last state is
$2^H3^{-n}(y-U_H)$. It is a ternary unit exactly when
$\nu_3(y-U_H)=n$. The previous states are then units by
the forward formulas. Thus the word is legal on a fraction
$3^{-n}$ of the units, also when $n=0$. Each condition is
fixed by the first $n+1$ trits. At $n>0$ the mean over
roots with only the last bit and count prescribed is
$3^{-n}\binom{H-1}{n-1}$. Stirling gives the upper bound
on the minimum. For almost every root use Markov with a
multiplier $2^{\sqrt H}$ and sum the exceptions over all
$H,n$. If $C$ stays bounded on a subsequence, runs of
zeros have bounded length since $p$ is bounded below.
Avoiding one fixed longer run at disjoint locations loses
an exponential factor under independent bits of parameter
$p$. All words with $n$ ones have probability $2^{-H H_2(p)}$,
so the same loss applies to the mean.

Read a constant profile in L14148 backwards. At a positive
odd unit each positive time $j$ has state above the root
and at most $2^j3^{-J_j}$ times that root. Consequently
each term in the offset is below $1/3$. Both this bound
and the legality of the word transfer to ternary units
by choosing an ordinary representative. Prepend $l$ doublings
with $2^l\ge H/(3\eta)$, $l=O_\eta(\log H)$, using duration
$H-l$ and the same count after the doublings. The resulting
offset is at most $\eta$, at cost $o(H)$ in the logarithm.

Divide the length into blocks of size in $[m,2m]$ with $m$
large and fixed. At boundaries require $J_j=\lfloor pj\rfloor$.
The frequency in a block of length $b$ differs from $p$ by
at most $1/b$. Use the previous estimate at each successive
root with offset at most $\eta/2$ and at least
$2^{b(f(p)-\epsilon/2)}$ choices. The multiplier $2^b3^{-r}$
at count $r$ is at least two uniformly for large $m$, since
$p_* \log_2 3<1$. The offset contributions sum geometrically
and the discrepancy is at most $2m+1$.

For a prescribed residue reserve $18k$ moves with $k$ ones,
where $k=O(1+d)$ is sufficiently large in L14505, with
modulus $3^d$ and $d\ge1$. The ordinary representative at
this join is taken modulo $3^{k+d}$. Use the adjusted
frequency and offset allowance $\eta/4$ on the preceding
blocks. The discrepancy increases by $O(k)$ and the
exponent loses $o(H)$. The contribution of the last offset,
at most $k/3$ before scaling, is exponentially small.
Letting $\epsilon$ decrease proves sufficiency for any
diverging allowance when no residue is imposed.

## Dimension

For the all-root upper bound fix $C$ and cut at multiples
of a separate length $b$. A full block then has count
$r=pb+O(C)$. Use L14301 at each list of counts, with unit
weights, replacing 0 by $E$ and 1 by $EO$. Every legal word
is in one prescribed offset class. Each block contributes
at most $\max(1,\binom br3^{-r})$ apart from the common
factor $2^{o_b(H)}$. The short remainder costs at most
$2^b$. There are at most $(b+1)^{\lceil H/b\rceil}$ lists.
Send $H$ to infinity before $b$.

At $p<p_*$ use blocks of length $m$ indefinitely, choosing
among the retained words uniformly at each current root.
A prefix fixes all completed blocks. The mass of a depth
$j$ cylinder is at most $2^{-m\lfloor j/m\rfloor(f(p)-\epsilon)}$
for $0<\epsilon<f(p)$. This gives the lower dimension by
covering with cylinders. For the converse apply the
all-root upper estimate to the at most $2C+1$ possible
integer totals with allowance $2C$ about their actual
frequency, then take a countable union over integer $C$.

To reach $p_*$ choose frequencies tending up to it and
increasing block lengths for which at least one choice
always exists with the offset and multiplier bounds.
Repeat each stage until total length exceeds the next
block size by a factor at least the stage number. Even
inside blocks the frequency thus tends to $p_*$. Finally,
at almost every root use the unrestricted mean
$3^{-n}\binom Hn$ for every total simultaneously as above.
Cover paths with frequencies within $\delta$ of $p$ from
a given threshold onward. Take the union over thresholds
and let $\delta$ decrease to zero for the dimensional
upper bound.
