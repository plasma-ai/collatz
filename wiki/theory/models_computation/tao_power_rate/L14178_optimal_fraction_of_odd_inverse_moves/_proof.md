---
name: theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves/_proof
desc: |
  Reverse strict first visits below the threshold. At
  equality concatenate qualifying walks and bound the
  fraction of roots permitting the resulting words.
tags: []
sources:
  - "D. Applegate and J. C. Lagarias, Lower bounds for the total stopping time of 3x+1 iterates (2003), sections 3 to 5"
created: 2026-12-22T19:47:27Z
updated: 2026-12-22T19:47:27Z
---

# theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves/_proof

***

For [[theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves/_index|L14178]]
use $T(2v)=v$, $T(2v+1)=3v+2$. It preserves the positive
integers prime to three. The two inverse moves on this set
are exactly the ones in the statement.

## Common length

Take $\max(0,\alpha)<p<p_*$ and $n=\lfloor pH\rfloor$.
For each root $y$ choose $2\le g\le5$ such that
$2^gy\equiv4,7\bmod9$ and $z=(2^gy-1)/3>y$.
Try $2,4$ for $y\equiv1\bmod3$ and $3,5$ otherwise. The two
residues differ by multiplication by four, which cycles
$1,4,7$. For $y=1$ use $g=4$. Now $z$ is odd and prime to
three, and its next $g$ steps reach $y$ with one odd move.

By L14148 at $z$ with constant profile $(n-1)/(H-g)$, all
sufficiently large $H$ give an odd source prime to three
reaching $z$ in $H-g$ steps with $n-1$ odd steps, staying
above $z$ until arrival. The ratio remains in a compact
subinterval of $(0,p_*)$, uniformly in $g$. Appending the last
$g$ steps gives a first visit to $y$. All sites are distinct
since a repetition would give an earlier visit. Reverse the
path to finish.

## The limiting fraction

Suppose a bound $D$ works at $p_*$. Concatenate qualifying
walks until the length first reaches $N$ or more. The resulting
length $m$ is in $[N,N+D)$ with at least $p_*m$ odd moves.

A fixed word with $j>0$ odd moves determines one invertible
target class modulo $3^j$ by the affine formula. Equivalently
compose its inverse branches to get $(2^my-b)/3^j$. Integrality
of this expression implies every intermediate congruence by
reducing successively modulo $3,3^2,\ldots,3^j$, since two
is invertible. The first odd move forces $3\nmid y$. Each
integral odd inverse step from a positive site stays positive.
Changing the target by $3^j$ shifts the source by $2^m$.
Exactly two of the three lifts modulo $3^{j+1}$ therefore
give a source prime to three. All intermediate sites then
have the same property by forward invariance.

Among invertible classes modulo $3^{N+D+1}$ the fraction
allowing this word is $3^{-j}$. The concatenations cover all
classes, so
$$
 1\le\sum_{m=N}^{N+D-1}\sum_{j=\lceil p_*m\rceil}^m
                       \binom mj3^{-j}\ll D/\sqrt N.
$$
The first term of each inner sum is $O(m^{-1/2})$ by Stirling
and the equation for $p_*$. The successive ratios are at most
$(1-p_*)/(3p_*)<1$. This contradicts fixed $D$ as $N$ grows.
