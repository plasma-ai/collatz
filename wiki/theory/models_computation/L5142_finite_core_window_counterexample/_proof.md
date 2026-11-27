---
name: theory/models_computation/L5142_finite_core_window_counterexample/_proof
title: "Complete integer-window certificate"
desc: "Exact horizons, maxima, core avoidance, and the violated G3 inequality for two explicit positive odd integers."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Complete integer-window certificate

Use the definitions in the [claim](_index.md), also displayed in the
[[research/models_computation/coupled_window_refutation/definitions|window conventions]].
This proof is author-recorded finite arithmetic. All maxima below range
over the complete windows.

## First integer

Take \(m=16408062403\). Iterating the odd map gives:

| Window start | Integer | \(H\) | Local \(J\) | \(\lambda\) | Earliest maximizing local time | Valuation sum there |
| --- | --- | --- | --- | --- | --- | --- |
| \(m\) | 16408062403 | 271 | 166 | 455 | 165 | 268 |
| \(Sm\) | 24612093605 | 276 | 171 | 489 | 171 | 276 |
| \(n_T\) | 784520639 | 236 | 148 | 483 | 147 | 231 |

Each height satisfies \(2^H\le n^8<2^{H+1}\) in integer arithmetic.
The cumulative valuation sums at the window exits are

\[
A_{166}=271\le H(m)=271<A_{167}=272,
\]
\[
A_{172}-1=276\le H(Sm)=276<A_{173}-1=277,
\]
\[
A_{320}-A_{172}=233\le H(n_T)=236
<A_{321}-A_{172}=237.
\]

Since every valuation is positive, these exit inequalities determine the
three window lengths. In particular \(T=172\), \(A_T=277\), and
the endpoint window includes all absolute indices \(172\) through \(320\).
Its exit is retained through time \(321\).

Here \(a(m)=1\), so

\[
x(m)=19-10+489-455=43>0.
\]

The smallest state at indices \(0\) through \(172\) is \(20132507\),
attained at index \(151\). Thus the entire required window avoids the
core of positive odd integers at most \(31\). Finally,

\[
\mu_T-\mu_0
=19\cdot172-10\cdot277+483-455
=526>516=3\cdot172.
\]

This verifies both hypotheses and contradicts the conclusion of G3.
The endpoint maximum is unique, at absolute index \(319\), local
offset \(u=147\), where \(n_{319}=3115299761\) and \(A_{319}=508\).
Thus this failure occurs with \(u\le T\), using the actual future
of the same integer.

## Second integer and scope

The same check on \(m=10383226991\) gives:

| Quantity | Value |
| --- | --- |
| \(Sm\) | 15574840487 |
| \(H(m),H(Sm),H(n_T)\) | \(266,270,241\) |
| \(J(m),T,J(n_T)\) | \(164,169,149\) |
| \(n_T,A_T\) | \(1176780959,271\) |
| \(\lambda(m),\lambda(Sm),\lambda(n_T)\) | \(456,492,474\) |
| \(x(m),\min_{0\le t\le T}n_t\) | \(45,20132507\) |
| Endpoint maximizing offset and its valuation sum | \(146,230\) |
| \(\mu_T-\mu_0,3T\) | \(519,507\) |

The starts have a common later tail, so they are not independent
statistical samples. Either counterexample suffices.

For each start, direct integer comparison also gives

\[
n_T^{10}2^{\lambda(n_T)}<m^{10}2^{\lambda(m)}.
\]

The fixed rate \(3\) fails while this endpoint-rank inequality survives.
No modified horizon parameter or enlarged terminal core is tested here.

## Certificate and replay

The shared
[[research/models_computation/coupled_window_refutation/evidence/_index|evidence package]]
retains the two starts, their complete valuation words, and expected
profiles in its assets/integer_witnesses.json. The first word has \(321\)
valuations, the second \(319\); each has total valuation \(514\).

One replay repeatedly divides each actual \(3n+1\) by \(2\), checks the
retained valuation and positive odd next state, and computes all three
maxima from one cumulative prefix. Another computes valuations by the
lowest set bit and constructs each local window separately. Both must
agree with the retained profiles. The check requires all horizon exits,
positive defect, core avoidance, and the strict failed G3 inequality;
it rejects a deliberately corrupted valuation even under optimized Python.
The finite-word criterion of
[[theory/models_computation/L5141_coupled_window_residue_criterion/_index|L5141 gives an additional consistency check]].
The direct integer replay above does not depend on that criterion.
