---
name: research/models_computation/annular_gluing/finite_horizon/record_recycling
title: "Record recycling and exact signed credit"
desc: "A fixed integer orbit defeats decreasing event order; signed credit removes repeated payments but leaves a convergence-equivalent supremum bound."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T10:35:53Z
---

# Record recycling and exact signed credit

***

Use the anchored \(M_t,W_t,X_t\) from
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_proof|the finite-horizon defect proof]].
On consecutive positive events \(t=a,\ldots,b-1\),

\[
\sum_{t=a}^{b-1}X_t=M_b-M_a.
\]

This identity does not bound the number or combined height of runs.
For \(m=29298405119,c=12\), successive run starts include

| Time | Integer |
| --- | --- |
| 0 | 29298405119 |
| 4 | 148323175919 |
| 8 | 375443039047 |

They increase. The same future address \(n_{285}=3077\) is charged by
runs beginning at times \(8,53,74,86,107,110,139\). Later run starts at
times 82 and 86 have addresses 55926479 and 70781951, again increasing.
These are compatible portions of one actual orbit, not independent words.

An exact signed bank can remove this duplication. Define

\[
Q_t=\max_{0\le u\le t}M_u,\qquad B_t=Q_t-M_t,\qquad
Z_t=Q_{t+1}-Q_t.
\]

Then \(B_t\ge0\), \(Z_t\ge0\), and

\[
B_{t+1}=B_t+Z_t-(M_{t+1}-M_t),\qquad
\sum_{t<T}Z_t=Q_T-M_0.
\]

Thus an old record need not be paid twice. The exact finite comparisons are:

| Start | \(c\) | \(\rho\) | Raw positive cost | New-record cost |
| --- | --- | --- | --- | --- |
| 29298405119 | 12 | \(19/10\) | \(299/5\) | \(52/5\) |
| 1136939359903 | 12 | \(17/10\) | \(4/5\) | \(4/5\) |
| 35140604398799008052524135 | 16 | \(19/10\) | \(578/5\) | \(117/10\) |

The middle row uses a different exploratory walk slope and is not an
application of L5007's equivalence. At slope \(19/10\),
\(\sup_t M_t=\sup_t W_t\): every maximum is a walk value, and each
window contains its own starting index. L5007 proves that this supremum
is infinite on any orbit avoiding 1. Hence the remaining bank-height
bound is precisely the unresolved convergence problem, not an arithmetic
payment theorem.

The last pure expanding burst before a future record can be short even
when the waiting distance is long. On the three rows above the maximum
last-burst lengths are respectively 5, 4, 5, while their first far-record
distances are 250, 296, 818. A pure-burst estimate alone has not supplied
a bound on the intervening mixed words. A repair must couple those words
to the same original integer.
