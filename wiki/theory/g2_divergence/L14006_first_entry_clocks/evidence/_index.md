---
name: theory/g2_divergence/L14006_first_entry_clocks/evidence
desc: |
  Compare first visits and signed sums over strict
  prefixes by exact integer and rational arithmetic.
tags: []
sources: []
created: 2026-12-16T16:31:24Z
updated: 2026-12-16T16:31:24Z
---

# theory/g2_divergence/L14006_first_entry_clocks/evidence

[[theory/g2_divergence/L14006_first_entry_clocks/_index|..]]

[[theory/g2_divergence/L14006_first_entry_clocks/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14006_first_entry_clocks/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14006_first_entry_clocks/evidence/main.py --quick
~~~

Both modes take under a second on the test machine. The full
run takes all first visits through twelve shortcut steps.
Quick mode takes seven. For each of four sets the direct
count uses every start through the largest target times
two to the power of the step limit. The inverse count uses
strict prefixes and the two signed visits in (7) of the
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|proof]].
It keeps the start, site, date and odd count. Both counts
also give exact reciprocal weights by site and cost for
$(1,1),(0,1),(2,3)$. The shortcut cutoff applies even at
zero odd cost. These checks do not test infinite sums or
the asymptotic estimates.
