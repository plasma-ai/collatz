---
name: theory/models_computation/L7726_sparse_residual_collision/_proof
title: "Sparse finite fits fail global unit descent: proof"
desc: "Author-recorded argument with its exact domain, guards and limitations."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-12-09T06:46:49Z
---

# Sparse finite fits fail global unit descent: proof

***

This is the author-recorded proof of [[theory/models_computation/L7726_sparse_residual_collision/_index|L7726]].

The exact two coordinate parameter arrays are in the shared asset
`five_state_parameters.json`. A negative entry denotes an absent path,
never a negative cost. Each coordinate consists, in order, of two active
seed vectors, three target-row transition arrays, and the active final
row. Each transition row has the reference reset cost first, followed by
the three incoming active costs. The reference has initial value zero,
zero self loops, no incoming active edges and absent final price. The
isolated fallback starts at cost nine, adds nine per subsequent trit and
has final price zero. The output is the minimum of all present final
paths, with the stipulated override at one.

Ordinary integer evaluation of the retained arrays checks every one of
the 43 stated native inequalities. It also gives the displayed failing
edge. These finite arithmetic checks suffice for the finite assertions;
the following identity explains an infinite family of forgotten tails.

For an MSB-first min-plus evaluator, a low word
\(w=(d_0,\ldots,d_{m-1})\), written low trit first, has terminal row
\(r_w=oM_{d_0}\cdots M_{d_{m-1}}\). Associativity gives
\(F(W+3^mA)=r_wv(A)\) for positive \(A\), away from the override.
The equality uses the full row, including reference and fallback entries.

For \(w=(2,0,2,0)\) and \(v=(2,2,0,0)\), values 20 and 8 at width
four, direct exact min-plus multiplication gives equal rows in each
coordinate:

\[
(4,\infty,7,7,36),\qquad(\infty,8,8,\infty,36).
\]

Therefore the two outputs agree for every positive top \(A\). At \(A=3\)
the source and target are 263 and 251, joined by the actual halted path

```text
263, 395, 593, 890, 445, 668, 334, 167, 251.
```

Both endpoint tuples are \((4,8)\). Strict lexicographic descent on every
native edge would imply strict descent between these endpoints, a
contradiction. This uses one positive integer along its entire path;
the displayed same-top identity is not claimed to describe a Collatz path
for every \(A\).

For context, the earlier stored sparse tuple with cost-five fallback has
the same identity, with rows \((6,6,4,20)\) and \((4,6,6,20)\), and
values \((6,6)\) at these endpoints. Its arrays remain in the original
min-plus evidence home. The shared replay checks both exact identities.
Neither identity excludes changing the support, costs, guard or state
count. Binary return words cannot be applied directly to ternary matrices;
nor can MSB forward vectors replace the terminal rows used here.


## A support-changing unit-composition fit

The second parameter array `unit_composition_parameters.json` uses exactly
the same reference/active/fallback conventions. Every finite cost is again
between zero and four. Exact evaluation checks all 43 native inequalities
and strict endpoint descent along each of the following actual paths:
\(263\to^+251\), \(446\to^+425\), and \(500\to^+244\).
Their full native values are in `unit_composition_paths.json`, and every
value is prime to three. The middle path starts at the actual unit entry
of 297; a unit-only rank need not pay a raw edge from the nonunit 297.

For this second array, direct evaluation gives
\(F(67)=F(101)=(6,0)\), although \(T(67)=101\). It pays every smaller
native unit source greater than one, and fails exactly 70 of the 191 unit
sources in the existing literal packet. These finite checks are replayed
from the arrays, not taken from stored solver output. The two terminal
rows on the low words 2020 and 2200 are distinct; this second array
avoids that specific residual collision, while all-input descent remains
unproved. This statement is about two explicit tuples, not every tuple in
the template.
