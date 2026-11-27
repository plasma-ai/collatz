---
name: theory/g1_tower/L3316_binary_perturbed_clock/evidence
desc: Exact finite variable-gap sources, full prices, tail orders and cyclic-bank controls for the perturbed-clock construction.
created: 2026-10-28T01:34:13Z
updated: 2026-10-28T01:34:13Z
---

# theory/g1_tower/L3316_binary_perturbed_clock/evidence

[[theory/g1_tower/L3316_binary_perturbed_clock/_index|..]]

[[theory/g1_tower/L3316_binary_perturbed_clock/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3316_binary_perturbed_clock/evidence/main.py`
from the repository root. Runtime is a few seconds. There are no
cached witnesses, external inputs or quick mode.

The program reconstructs five binary patterns: zero, digit-sum parity,
alternation, seven-term blocks, and a specified arithmetic bit pattern.
For each it takes the first local minimum at or after 24, 48 and 96,
searching only through 120. It checks integral coefficient division,
all intervening product coefficients, positive evaluations, the exact
first shifted tail orders, the full original coefficient price and
the rational form of the stated margin inequality. The seed-seven,
minus-sign cycle and multiplier-five cyclic forms retain their roots.

These fifteen instances do not prove cofinal selection or the
all-sequence theorem. Those assertions use the written proof.
