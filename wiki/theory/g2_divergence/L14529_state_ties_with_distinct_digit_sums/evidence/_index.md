---
name: theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/evidence
desc: |
  Rational enclosures of the two strict logarithmic margins
  and direct checks of the state and digit differences from eight.
tags: []
sources: []
created: 2026-12-24T03:27:44Z
updated: 2026-12-24T03:30:36Z
---

# theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/evidence

[[theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/_index|..]]

[[theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/evidence/main.py
~~~

Allow a few seconds. Both modes use the standard library and
the repository harness with exact integers and fractions.
The optional `--quick` flag keeps all checks. The inputs are
in the program.

For each logarithm in the [count](../_proof.md) put
$y=(x-1)/(x+1)$ with $x\ge1$. Sum the terms
$2y^i/i$ at odd $i$ through $191$. The omitted sum lies
between zero and $2y^{193}/(193(1-y^2))$ by a geometric series.
Use the lower endpoints for positive terms and the upper ones
for subtracted terms. Check that the thirteen blocks fit, the
rank margin exceeds $0.000078$ and the net counting exponent
exceeds $0.000434$. Iterate the orbit from $8$ for the
six-column example. The rank and counting arguments for
arbitrary widths are on the proof page.
