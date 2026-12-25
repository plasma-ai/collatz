---
name: theory/g2_divergence/L15088_finite_prediction_from_rational_paths
desc: |
  Exact residue tests give a length bound with any
  finite budget of prediction errors. The rule may
  use finitely many states or a fixed memory window.
tags: []
sources: []
id: L15088
statement: |
  Fix coprime p>q>=2, positive integers h_0,...,h_n
  and bits s_0,...,s_(n-1) satisfying
  q h_(i+1)=p h_i+(p-q)s_i for 0<=i<n. For i<j with
  i>=0 and j+k<=n the length-k words at i and j
  agree iff q^k divides h_j-h_i, and are complementary
  iff q^k divides h_j+h_i+1. Let A=log_q p, H=log_p(h_0+1).
  A deterministic S-state predictor making e errors as
  below satisfies n+1<(A(S+H)+1)(A^(e+1)-1)/(A-1).
  [map: positive rational-base paths]
status: proved
tier: 0
depends_on: []
created: 2026-12-25T03:28:22Z
updated: 2026-12-25T03:28:22Z
---

# theory/g2_divergence/L15088_finite_prediction_from_rational_paths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_proof|_proof]]: Two equal states predict the same continuation
while both runs are correct. A repeated word forces
a high power of the denominator into a difference.

***

**A fixed number of prediction errors gives a finite
bound on the length of an integral path.**

## Statement

Use $q h_{i+1}=p h_i+(p-q)s_i$ for $0\le i<n$ with
coprime $p>q\ge2$, positive integer heights and binary
digits. Let $i<j$ and $j+k\le n$. Agreement of the
two words of length $k$ is equivalent to
$q^k\mid h_j-h_i$. Complementation is equivalent to
$q^k\mid h_j+h_i+1$.

A deterministic machine outputs one bit from its
current state, reads the actual bit and updates
using it and the state. Both maps are fixed during
the path. Use $S$ states. Alternatively allow a rule
from the last $m$ digits with the first $m$ unscored,
and put $S=2^m$. Put $A=\log_q p$, $H=\log_p(h_0+1)$.
For $e$ prediction errors,
$$
 n+1<(A(S+H)+1)\frac{A^{e+1}-1}{A-1}.
$$
For a fixed integer linear relation on consecutive
digit windows with nonzero last coefficient and fixed
target, solve for the last bit. Predict zero if the
solution is neither bit. Every error of this memory
rule is a failure of the relation.

## Standing

[[../library/subbarao_2026_prediction_at_nine_eighths/prediction|Subbarao]]
proves the two equivalences and gives a finite memory
bound at $9/8$. The general ratio and state formulation
separate agreement from complementation.

## How to verify

See `ratio_exact_tests` and `ratio_prediction_finite`
in `paper/parts/p05_non_reaching_orbits/two_block_words.tex`.
Only complete windows count.

## Roadmap

For $9/8$ the [[../library/subbarao_2026_prediction_at_nine_eighths/minimum|minimum]]
tests the endpoint too. A finite collection of minima
does not decide whether an infinite path exists.
