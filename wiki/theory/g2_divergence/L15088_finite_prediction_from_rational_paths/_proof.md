---
name: theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_proof
desc: |
  Two equal states predict the same continuation
  while both runs are correct. A repeated word forces
  a high power of the denominator into a difference.
tags: []
sources: []
created: 2026-12-25T03:28:22Z
updated: 2026-12-25T03:28:22Z
---

# theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_proof

***

For [[theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_index|L15088]]
put $r=p/q$. Recursion gives $r^i h_0\le h_i$
and $h_i+1\le r^i(h_0+1)$. For $V=h_j-h_i$ or
$V=h_j+h_i+1$ let $V'$ move both starts one step.
Then $qV'=pV+(p-q)d$ with $d=s_j-s_i$ or
$d=s_j+s_i-1$, respectively. Since $|d|\le1$,
$q\mid V$ forces $d=0$, and for $d=0$ the test
$q^k\mid V$ reduces to $q^{k-1}\mid V'$. Induction
gives both equivalences.

On a correct interval $[T,U)$ set $J=T+S$. If $U>J$
then two of the states at $T,\ldots,J$ repeat. From
these starts $i<j$ the next $U-J$ digits agree. For
a memory rule first match $\min(m,U-J)$ digits by
pigeonhole and use the rule for the remaining digits.
This also works for $m=0$. Consequently
$$
 q^{U-J}\le h_j-h_i<(h_0+1)r^J.
$$
It follows that $U<A(T+S+H)$, which also holds
for $U\le J$. Split at the $e$ errors. Each of the
$e+1$ intervals, possibly empty, starts at zero or
at the preceding $U+1$. Iterating the strict bound
up to $n+1$ gives the geometric sum.
