---
name: theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/evidence
desc: |
  Checks the inverse numerator, its uniqueness and packing at fixed
  total, translation of a truncated negative binomial clock, and
  the arithmetic margins in the block comparison.
tags: []
sources: []
created: 2026-12-12T00:20:07Z
updated: 2026-12-12T00:20:07Z
---

# theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/evidence

[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|..]]

[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/evidence/main.py|main.py]]: ...

***

## What is checked

[The program](main.py) checks finite identities in
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778, the law of the tilted minimum]].
It enumerates all compositions of times 1 through 15. It computes
each numerator by summing the terms and then inverts one gap at
a time on the residue it prescribes. It checks uniqueness at fixed
time and length, the upper bound from gaps all one, and the packing
bound at offset at most one with zero through three extra digits.

For block lengths $1\le s\le64$ the program takes the negative
binomial weights up to $6s$ at common denominator $2^{6s}$. For
each shift from 1 through $s$ it checks the bound by the shift times
the peak and equality at shift one. The remaining checks compare
the constants by integer inequalities. For the half moment one needs
$2\sqrt 2>1+\sqrt 3$, equivalent after squaring to $4>2\sqrt 3$.

## How to run

From the repository root with its Python environment run

```sh
.venv/bin/python -O \
  wiki/theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/evidence/main.py
```

The default run takes a few seconds or less and uses only integer
arithmetic and the shared checker. With `--quick` the time bound for
compositions is 9 and the block length bound is 12. The runs check
finite formulas. The estimates at unbounded length and the decoder
are proved on [the proof page](../_proof.md).
