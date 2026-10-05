---
name: research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/levy_measure_obstruction
title: Why an effective irrationality measure cannot supply the HR lower-growth horn
desc: |
  The exact scope obstruction: an all-1 completion of any bounded
  finite prefix satisfies L328's displayed effective inequality more
  strongly than log_2 3 does while its denominator growth is
  log_2 phi < 1 -- so an effective irrationality measure plus any
  finite certified prefix can never supply the lower-growth horn.
tags: []
sources: []
created: 2026-07-30T23:06:40Z
updated: 2026-07-30T23:06:40Z
---

# Why an effective irrationality measure cannot supply the HR lower-growth horn

***

This is a probe note, not a corpus claim.  It isolates the quantifier mismatch
between L328 and the requested Lévy-type statement.

Fix any finite continued-fraction prefix
\([a_0;a_1,\ldots,a_N]\) whose largest partial quotient is at most \(358\),
and complete it by an all-\(1\) tail:
\[
\beta=[a_0;a_1,\ldots,a_N,1,1,1,\ldots].
\]
Then every partial quotient of \(\beta\) is at most \(A\le358\).  The standard
bounded-partial-quotient estimate gives, for every rational \(p/q\),
\[
\left|\beta-\frac pq\right|>
\frac{1}{(A+2)q^2}\ge \frac{1}{360q^2}>
\frac{1}{360q^{14.3}}.
\]
Thus \(\beta\) satisfies L328's displayed effective irrationality inequality
strictly more strongly than \(\log_2 3\).

After the fixed prefix, its convergent denominators obey the Fibonacci
recurrence \(q_{j+1}=q_j+q_{j-1}\).  Consequently
\[
\lim_{j\to\infty}\frac{\log_2 q_j}{j}=\log_2\varphi<1.
\]
It therefore violates every requested lower bound
\(\log_2(q_j)/j\ge1+\varepsilon\), while agreeing with the prescribed finite
prefix and satisfying the same effective measure.

This does **not** say that \(\log_2 3\) has such a tail.  It proves only that
L328 plus any finite prefix cannot distinguish it from a completion with
subcritical denominator growth.  Any HR proof must use new arithmetic special
to the infinite continued fraction of \(\log_2 3\).
