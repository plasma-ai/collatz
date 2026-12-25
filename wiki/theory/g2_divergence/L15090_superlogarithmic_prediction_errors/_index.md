---
name: theory/g2_divergence/L15090_superlogarithmic_prediction_errors
desc: |
  Every fixed finite-state predictor makes more than
  logarithmically many errors on each escaping orbit
  and on every infinite positive rational-base path.
tags: []
sources: []
id: L15090
statement: |
  Use the finite-place rational Subspace Theorem and the
  predictors of L15088 with S states and e errors on n digits.
  On positive integer paths at fixed coprime p>q>=2 put
  c=log_p q, H=log_p(h_0+1). As n tends to infinity,
  bounded e implies S+H>=cn-o(n), and S+H=o(n) implies
  e/ln(n/(S+H)) tends to infinity. The latter implication
  holds also on the parities of n distinct successive
  positive integer inputs of the shortcut map starting
  at x_0, with H=log_2(x_0+1).
  [map: shortcut T and positive rational-base paths]
status: proved
tier: 0
depends_on: [L14402, L15088, L15089]
created: 2026-12-25T03:28:22Z
updated: 2026-12-25T03:28:22Z
---

# theory/g2_divergence/L15090_superlogarithmic_prediction_errors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_proof|_proof]]: Test the factor count in each of a sequence of
disjoint intervals with endpoints in a fixed ratio.
The number of errors in each must grow.

***

**On disjoint intervals of proportional length, a
bounded number of mistakes requires many states.**

## Statement

Use positive integer paths of length $n$ at a fixed
coprime ratio $p/q$ with $p>q\ge2$. The predictor in
[[theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_index|L15088]]
has $S$ states and makes $e$ errors. Put $c=\log_p q$,
$H=\log_p(h_0+1)$. As $n\to\infty$, with the start and
predictor allowed to vary between samples,
$$
 \begin{aligned}
 e=O(1)&\ \Longrightarrow\ S+H\ge cn-o(n),\\
 S+H=o(n)&\ \Longrightarrow\
     \frac{e}{\ln(n/(S+H))}\to\infty.
 \end{aligned}
$$
The second implication also holds for the parity word
of $n$ pairwise distinct successive inputs from a
positive integer $x_0$
under $T(2u)=u$, $T(2u+1)=3u+2$, with
$H=\log_2(x_0+1)$. This includes any escaping orbit.

## Standing

Use the finite-place rational Subspace Theorem. All
predictors have fixed output and transition rules on
each sample. A rule with the last $m$ bits as memory
may leave its first $m$ outputs unscored, with $S=2^m$.

## How to verify

See `ratio_predictor` in
`paper/parts/p05_non_reaching_orbits/two_block_words.tex`.
Keep the error threshold fixed while summing over
intervals. Only then let that threshold increase.

## Roadmap

On any infinite positive path, every fixed nonzero
integer linear combination of digit shifts differs
from a specified constant more than logarithmically
often. Solve for the last digit to obtain a memory
rule as in L15088. The bounds leave existence of an
infinite path at $9/8$ open.
