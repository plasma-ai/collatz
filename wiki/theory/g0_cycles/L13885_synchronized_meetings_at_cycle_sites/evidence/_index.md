---
name: theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/evidence
desc: |
  Check the small odd products, the integral grid and the tail comparisons.
tags: []
sources: []
created: 2026-12-15T07:01:55Z
updated: 2026-12-15T07:02:12Z
---

# theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/evidence

[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_index|..]]

[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/evidence/main.py --quick
~~~

The full calculation checks all $2^{23}$ positive odd inputs below
$2^{24}$. It bounds the first descent to a smaller odd integer for
each input above one and verifies the rounded product by induction.
Exhausting 4096 returns before such a descent fails the check.

It also checks 15616 intervals through $2^{512}$ and bounds the tail.
The two integer numerators are $1345551137$ at input $993$ and
$4368996255$ for the integral subtotal. The grid may omit any
candidate improvement. Its initial bound and every retained
alternative are upper bounds separately.

The quick mode checks only the small inputs below $2^{16}$ and the
grid through $2^{64}$, plus the scalar inequalities. Full mode
takes about a minute or less using Python integers, fractions and
the repository tools package. Neither mode substitutes for the
word counts or the distinctness argument in the
[[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_proof|proof]].
