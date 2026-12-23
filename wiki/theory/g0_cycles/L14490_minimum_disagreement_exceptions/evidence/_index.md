---
name: theory/g0_cycles/L14490_minimum_disagreement_exceptions/evidence
desc: |
  Enumerate marked cuts through three disagreements and test
  all rotation pairs for each surviving exponent word.
tags: []
sources: []
created: 2026-12-23T04:41:00Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14490_minimum_disagreement_exceptions/evidence

[[theory/g0_cycles/L14490_minimum_disagreement_exceptions/_index|..]]

[[theory/g0_cycles/L14490_minimum_disagreement_exceptions/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14490_minimum_disagreement_exceptions/evidence/main.py
~~~

Both modes take a few seconds or less. The optional flag
`--quick` runs the same enumeration. The program uses Python
integers and the repository checker. It verifies the three
counts per row of the first [proof table](../_proof.md) and
the full dictionary of exceptions with the least repair count,
core and pair in lexicographic order. The gap inequality and
the length cutoff are proved on paper.
