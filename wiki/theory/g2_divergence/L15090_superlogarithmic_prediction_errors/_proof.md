---
name: theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_proof
desc: |
  Test the factor count in each of a sequence of
  disjoint intervals with endpoints in a fixed ratio.
  The number of errors in each must grow.
tags: []
sources: []
created: 2026-12-25T03:28:22Z
updated: 2026-12-25T03:28:22Z
---

# theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_proof

***

For [[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_index|L15090]]
at most $ke$ length-$k$ factors touch an error.
In any other factor the starting state determines
the digits. For a memory rule use the first
$\min(m,k)$ bits instead. Therefore the ordinary
count and hence the count up to complementation
are at most $S+ke$. At $k=\lfloor\alpha n\rfloor$
for $0<\alpha<1-c$, use
[[theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement/_index|L15089]].
If $e\le E$ for fixed $E$, this gives
$S+H\ge cn-E\alpha n-o(n)$. Let $\alpha$ decrease
after taking limits.

Fix an integer $B>1/c$. A segment $[t,Bt)$ with at
most $E$ errors has initial height cost
$\log_p(h_t+1)\le H+(1-c)t$. By the first implication,
$$
 S+H\ge (Bc-1)t-o(t)
$$
as $t$ tends to infinity. Thus every sufficiently large
power $t$ of $B$ satisfying $t\ge 2(S+H)/(Bc-1)$,
$Bt\le n$, gives more than $E$ errors on that segment.
Under $S+H=o(n)$ there are $\log_B(n/(S+H))+O_E(1)$
such disjoint segments. Sum first, then let $E$ grow.

For the shortcut map take $B=2$, $a=\log_2(3/2)$,
$b=(1+a)/2<1$. By $x_t+1\le(3/2)^t(x_0+1)$,
$\log_2 x_t\le bt$ whenever $t\ge H/(b-a)$.
Suppose there are at most $E$ errors on $[t,2t)$.
If $S\le k=\lfloor\alpha t\rfloor$, there are at most
$(E+1)k$ different length-$k$ factors there.
Write $\theta=\log_2 3$. The bounds of
[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]]
exclude this on any unbounded sequence of such
intervals for sufficiently small fixed $\alpha>0$.
Indeed the limiting lower count per input is at most
$(E+1)\alpha$. The case $1-\alpha$ is impossible
for small $\alpha$. Otherwise the first inequality
there gives $j\le1+(E+1)a/\theta$, and the second
requires $(1+j\theta)(E+1)\alpha\ge1-b$. Choose
$\alpha$ violating the latter for every such $j$.
Take powers of two $t$ with $2t\le n$ and
$t\ge\max\{H/(b-a),S/\alpha\}$. After discarding
bounded $t$, sum over the $\log_2(n/(S+H))+O_E(1)$
remaining intervals and let $E$ grow.
