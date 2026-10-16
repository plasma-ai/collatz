---
name: ringer_2026_local_gap_statistics_telescoping_normality/corollary_1_2
title: "Corollary 1.2: the prime series is normal under Kuperberg's conjecture"
desc: |
  Claims that, under the positive-comparison prime-tuples hypothesis of
  Theorem 1.1 with parameter at least one over log B, the series of p_n over
  B to the n is normal to base B, so that Kuperberg's conjecture would imply
  the irrationality of the series of p_n over 2 to the n; unreviewed,
  conditional.
created: 2026-09-17T07:45:00Z
updated: 2026-10-07T20:53:39Z
---

***

**Source.** Corollary 1.2, p. 3 of the manuscript dated 11 September 2026,
read from the text layer; the proof is claimed in Section 3.3 (finite Abel
transformation) from
[[ringer_2026_local_gap_statistics_telescoping_normality/theorem_1_1|Theorem 1.1]],
and the derivation of the hypothesis from Kuperberg's conjecture in Section
5.4 (pp. 19--20). Standing: claimed, unreviewed; no step was checked here.

## Statement (p. 3)

"Under the arithmetic hypothesis of Theorem 1.1, for every integer $B\ge2$
with $1/\log B\le\kappa$ and every nonzero rational periodic sequence
$c_n$, the series $\sum_{n\ge1}c_np_nB^{-n}$ is normal to base $B$. In
particular, $\kappa\ge1/\log2$ implies the normality, and hence
irrationality, of $\sum p_n2^{-n}$. Kuperberg's conjecture suffices."

Here the arithmetic hypothesis is the positive-comparison condition (19)
for the prime profile with parameter $\kappa$, implied by the averaged
one-sided Hardy–Littlewood condition $(\mathrm{AHL}_\kappa)$ of equation
(16). Normality to base $B$ means that every finite base-$B$ digit word
occurs in the expansion with its expected frequency; a normal number is
irrational, since a rational number has an eventually periodic expansion.

## The hypothesis and Kuperberg's conjecture (Section 5.4, pp. 19--20)

The paper quotes Kuperberg's Conjecture 1.3, equation (7), as its display
(22): absolute $K,\epsilon>0$ such that every admissible set of distinct
shifts $E\subset[0,(\log x)^2]$ with $|E|\le(\log\log x)^3$ satisfies

$$
\Bigl|\sum_{n\le x}1_{n+E\subset\mathcal P}
-\mathfrak S(E)\int_2^x(\log t)^{-|E|}\,dt\Bigr|\le Kx^{1-\epsilon}.
$$

Subtracting at $2X$ and $X$ and inserting the raw error into the
weighted sum (16) gives
$E_X\ll G_X\,X^{-\epsilon}\sum_j\binom{j-1}{L-1}\binom{S}{j}
\le X^{-\epsilon}\exp(O_\kappa((\log\log X)^2))\to0$, so every fixed
$(\mathrm{AHL}_\kappa)$ follows. The paper adds (p. 20) that "the same
calculation requires less than a fixed power saving": for fixed $\kappa>0$
and $A>40\kappa$, the main term of (22) with error
$O_A(x\exp\{-A(\log\log x)^2\})$, uniformly over admissible sets
$E\subset[0,(\log x)^2]$ with $|E|\le(A/2)\log\log x$, already gives
$(\mathrm{AHL}_\kappa)$ at that $\kappa$, enough for the qualitative
conclusions. The exact statement of the conjecture is Conjecture 1.3 of
V. Kuperberg (2023), *Sums of singular series with large sets and the tail
of the distribution of primes*.

## The base-2 case

The case $B=2$, $c_n\equiv1$ is the statement that
$S=\sum_{n\ge1}p_n/2^n$ is normal to base $2$, hence irrational. The
manuscript therefore claims the implication

$$
\text{Kuperberg's Conjecture 1.3}\implies S\notin\mathbb Q,
$$

and more (normality, and the same for every base $B\ge2$, each base giving
a different number). The conjecture is unproved, so even full acceptance
of this claim would leave the irrationality of $S$ open. Land's manuscript claims the same implication by a different
argument
([[land_2026_conditional_proof_irrationality_prime_series/theorem_2|Theorem 2]]);
the two use different specializations of the conjecture, and Ringer
writes that "No implication between the two specialized local hypotheses
is claimed" (p. 5).

## Formal statement, as reported

The repository's audit listing prints Lean theorem types with the
conjecture as an explicit premise (`KuperbergConj13 → …`), for the
classification theorem and for a rational-independence headline; the
author's `VERIFICATION.md` reports a successful local build and axiom
audit and states that kernel validity "alone does not establish that a
statement models the intended mathematics." No Lean statement was compared
with this corollary here, and the package is not part of any accepted
closure in this repository.

**Bears on.** Context for the
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/signed_presentation_inequality/_index|signed presentation inequality lead]]'s
normality-class obligation (Q), as the
[[ringer_2026_local_gap_statistics_telescoping_normality/_index|source card]]
explains; not consumed.
