---
name: theory/g0_cycles/L903_inverse_word_entropy_concentration/evidence
desc: |
  Complete geometric exponent sums through four ternary levels
  check the first-arrival bounds and tilted moments. Separate
  bounded word controls verify the actual positive/negative match.
tags: []
sources: []
created: 2026-10-21T07:13:58Z
updated: 2026-10-21T07:13:58Z
---

# theory/g0_cycles/L903_inverse_word_entropy_concentration/evidence

[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|..]]

[[theory/g0_cycles/L903_inverse_word_entropy_concentration/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py`
path from the repository root. Default and `--quick` agree, use
exact integers and `Fraction`, and write nothing. Dependencies are
Python's standard library and `tools.Checker`; expected runtime is
a few seconds. The checks also run under `python -O`.

At each level `m<=4`, the infinite geometric exponent law is
summed exactly by grouping exponents modulo `2*3^(m-1)`. This
checks both tilts `b=1/4,1/3`, two positive representatives of
the negative address, the first-arrival increments, all prefix
ratios and the tilted partition ratio in the moment identity.
The complete residue averages also check the one-third branch
domain factor used in the inverse sketch's norm calculation.

A separate test checks all 1554 exponent tuples with entries
from one through six and lengths from one through four. It
compares actual integrality at the positive and negative roots,
their signs and parity, and their exact difference at every
admissible prefix. That bounded test is not a truncation of the
complete geometric sums. The unbounded concentration and entropy
statements rest on the claim's proof.
