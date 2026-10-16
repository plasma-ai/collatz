---
name: badea_1987_irrationality_certain_infinite_series
title: "Badea (1987): The irrationality of certain infinite series"
desc: |
  An irrationality criterion: sum b_n/a_n is irrational when a_{n+1} >
  (b_{n+1}/b_n)(a_n^2 - a_n) + 1 for all large n, with the reciprocal sums of
  F_{2^n+1} and L_{2^n} as corollaries; it covers lacunary values such as the
  sum of b^(-k^n). Context for the Mahler-value line (Bell–Bugeaud–Coons); not
  consumed.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T17:47:53Z
---

# Badea (1987): The irrationality of certain infinite series

[[_index|..]]

[[badea_1987_irrationality_certain_infinite_series/corollary_1|corollary_1]]: Badea's Corollary 1: a sequence of positive integers with
a_{n+1} > a_n^2 - a_n + 1 for all large n has irrational reciprocal sum,
and the sequence 2, 3, 7, 43, ... shows the strict inequality cannot be
relaxed.

[[badea_1987_irrationality_certain_infinite_series/corollary_4|corollary_4]]: Badea's Corollary 4: the sum over n of the reciprocals of the Fibonacci
numbers F_{2^n+1} is irrational, answering a question of Erdős and Graham.

[[badea_1987_irrationality_certain_infinite_series/corollary_5|corollary_5]]: Badea's Corollary 5: the sum over n of the reciprocals of the Lucas
numbers L_{2^n} is irrational, answering a question of Erdős and Graham.

[[badea_1987_irrationality_certain_infinite_series/proposition|proposition]]: Badea's Proposition: every convergent infinite series of positive
rationals has infinitely many pairwise disjoint subseries whose sums are
irrational.

[[badea_1987_irrationality_certain_infinite_series/theorem|theorem]]: Badea's main Theorem: for sequences of positive integers a_n and b_n with
a_{n+1} > (b_{n+1}/b_n) a_n^2 - (b_{n+1}/b_n) a_n + 1 for every large n,
the sum of b_n/a_n is irrational.

***

Badea, C., The irrationality of certain infinite series. Glasgow Math. J. 29
(1987), 221--228.

The main Theorem states that if (a_n) and (b_n) are sequences of positive
integers with a_{n+1} > (b_{n+1}/b_n) a_n^2 - (b_{n+1}/b_n) a_n + 1 for all
large n, then sum b_n/a_n is irrational; the proof rewrites the sum as a limit
of rationals A_n/P_n with P_n = a_1...a_n and applies Brun's convexity criterion
for irrationality of limits of increasing rational sequences. Corollaries 1-3
are criteria parallel to the earlier ones of Erdos-Straus, Erdos and Sandor,
each gaining something and losing something against them, not recovering them
(Corollary 1: a_{n+1} > a_n^2 - a_n + 1 for all large n forces sum 1/a_n
irrational, and the recursion c_{n+1} = c_n^2 - c_n + 1 shows it is best
possible in a certain sense, since > cannot be replaced by >=), and a
Proposition shows that any convergent series of positive rationals contains
infinitely many pairwise disjoint subseries whose sums are irrational. Section 5
answers the two Erdos-Graham problems: Corollary 4 shows sum_{n>=1} 1/F_{2^n +
1} is irrational and Corollary 5 shows sum_{n>=1} 1/L_{2^n} is irrational, both
by verifying the criterion through Fibonacci identities such as F_{2k+1} =
F_k^2 + F_{k+1}^2 and F_p^2 - F_{p+1}F_{p-1} = (-1)^{p+1}.

Source: <https://doi.org/10.1017/S0017089500006868>. The copy read prints only
its "Published online by Cambridge University Press" footer; the journal's
article page
(https://www.cambridge.org/core/product/identifier/S0017089500006868/type/journal_article,
read 2026-10-02) states "Copyright © Glasgow Mathematical Journal Trust 1987"
and does not mark the article Open Access, every other right reserved.

**Results.**

- [[badea_1987_irrationality_certain_infinite_series/theorem|Theorem]]
  (main result, p. 222): if $(a_n)$ and $(b_n)$ are sequences of positive
  integers with
  $a_{n+1}>(b_{n+1}/b_n)a_n^2-(b_{n+1}/b_n)a_n+1$ for every large $n$, then
  $\sum b_n/a_n$ is irrational.
- [[badea_1987_irrationality_certain_infinite_series/corollary_1|Corollary 1]]
  (p. 224): if $(a_n)$ is a sequence of positive integers with
  $a_{n+1}>a_n^2-a_n+1$ for all large $n$, then $\sum 1/a_n$ is irrational; the sequence $c_1=2$, $c_{n+1}=c_n^2-c_n+1$ has
  $\sum 1/c_n=1$, so the inequality cannot be weakened to $\ge$.
- [[badea_1987_irrationality_certain_infinite_series/proposition|Proposition]]
  (Section 4, p. 225): "Every convergent infinite series of positive
  rationals has infinitely many disjoint subseries with irrational sums."
- [[badea_1987_irrationality_certain_infinite_series/corollary_4|Corollary 4]]
  (p. 227): $\sum_{n\ge1}1/F_{2^n+1}$ is irrational.
- [[badea_1987_irrationality_certain_infinite_series/corollary_5|Corollary 5]]
  (p. 227): $\sum_{n\ge1}1/L_{2^n}$ is irrational, where $L_n$ is the
  $n$th Lucas number.

Corollaries 2 and 3 (pp. 224--225) are further consequences of the Theorem,
parallel to the theorems of Erdős and of Sándor that the paper cites; they
have no result page here.

**Read status.** Claims checked: the statements of the Theorem, Corollaries
1, 4 and 5 and the Proposition were read clause by clause on the printed
pages; the proofs were read for structure only.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** The library's Mahler-value line asks what can be proved about
values of Mahler functions:
[[bell_bugeaud_coons_2015_mahler_numbers/_index|Bell–Bugeaud–Coons]] show that
a Mahler number F(1/b) is not a Liouville number, and
[[reading_routes|the series reading route]] places such value theorems after a
functional equation that a Collatz orbit series would first have to satisfy.
Badea's criterion is an elementary irrationality test for series whose
denominators grow at least quadratically. By Corollary 1 it covers lacunary
values: for integers b, k >= 2 the value at x = 1/b of F(x) = sum_{n>=0}
x^(k^n), which satisfies F(x) = x + F(x^k), is irrational, since a_n =
b^(k^n) has a_{n+1} = a_n^k > a_n^2 - a_n + 1. That is context, not a consumed
result: the criterion gives irrationality only, with no irrationality measure,
and it needs denominators growing this fast, so it says nothing about a general
Mahler value, a Collatz series or an integer origin. No claim or lead cites the
source.
