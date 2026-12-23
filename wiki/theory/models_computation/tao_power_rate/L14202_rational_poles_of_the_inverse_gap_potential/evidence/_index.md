---
name: theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence
desc: |
  Exact checks of ternary word residues, cyclic gaps, the strict
  cutoff on the incoming gap and the reduction of even denominators.
tags: []
sources: []
created: 2026-12-22T23:04:28Z
updated: 2026-12-22T23:09:01Z
---

# theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence

[[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/_index|..]]

[[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence/main.py --quick
~~~

Allow a few seconds. Both modes use the repository environment
with integer and rational arithmetic and no external data.

For [[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/_proof|the cylinder and cycle formulas (1) and (2)]]
take every nonempty word on gaps one to four through length
five, 1364 words in full mode. Quick mode uses the 84 words
through length three. For each word of length $n$, test every
residue modulo $3^n$ by successive inverse steps. Check that
the legal residue is the one from the composed affine formula
and that starting at $F_w(0)$ terminates at zero.

Compute the rational fixed point from (2). Traverse the cycle
forwards, measuring the exact power of two at each step. Check
the reversed word, the sign, and closure in both directions.
For each $0\le e\le g_1+1$, search gaps one to four from
$2^e z_v$ for the same cycle predecessor.
The required gap decreases by the shift and disappears at equality.

Both modes test 3072 choices of $m,d,h,g$ in (5), with $m$ odd
from $-31$ through $31$, $d\in\{1,5,7\}$, $1\le h\le4$ and
$1\le g\le8$. Compare steps from $m/(2^h d)$ at $g>h$ with steps
from $m/d$ at gap $g-h$. For shorter gaps and equality check
the denominator reduction, including the terminal zero case.
Separate examples test the negative predecessor of $1/5$,
the steps from $1/8$ to $-1$ and its loop, and the terminal
values zero and $-3$.

These tests cover finite identities. They do not establish the
first-arrival bound, divergence or convergence of an infinite
series, or the classification for arbitrary words and addresses.
