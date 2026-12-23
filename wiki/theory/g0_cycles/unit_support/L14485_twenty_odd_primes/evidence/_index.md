---
name: theory/g0_cycles/unit_support/L14485_twenty_odd_primes/evidence
desc: |
  Verify the extra octave by exact affine rows, smaller
  predecessors and individual drops. Check the period
  comparison, candidate primes and radical bound.
tags: []
sources: []
created: 2026-12-23T04:48:40Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/unit_support/L14485_twenty_odd_primes/evidence

[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|..]]

[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/evidence/main.py|main.py]]: ...

***

Run from the repository root with a C++17 compiler available
as `c++`. Allow a few minutes on one core.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14485_twenty_odd_primes/evidence/main.py
~~~

For a check in seconds, add `--quick`. This replaces the
interval $[2^{39},2^{40})$ and depth $30$ by $[2^{21},2^{22})$
and depth $14$. Only the full interval proves the required
finite disjunction. Both modes check the rational logarithm
bounds, determinant, counts of prime candidates per index
and the numerical radical bound.

The helper implements the row split in the [proof](../_proof.md)
and counts each input once. It uses unsigned $64$-bit integers.
The row identity gives $p\le3^j$ and $v<3^j$ by induction.
The initial depth-$30$ images are below $1024\cdot3^{30}<2^{58}$.
For an advance of eleven steps from a value below $2^{57}$,
the result is below $2^{46}3^{11}<2^{64}$. Each multiplication
and addition fits since all terms are nonnegative. The helper
emits every unresolved input, and Python checks that the list
length agrees with the count and tests them directly with
arbitrary precision.

The interpretation of the inverse step, the induction and the
support comparison are on paper. The lower octave inputs of
L13889 are used without rerunning them. The finite evidence
does not test an instance of an additional positive cycle.
