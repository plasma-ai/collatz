---
name: theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/evidence
desc: |
  Check the extremal families and the effect of changing the cut.
tags: []
sources: []
created: 2026-12-16T20:32:28Z
updated: 2026-12-16T20:39:35Z
---

# theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/evidence

[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|..]]

[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/evidence/main.py --quick
uv run --no-sync python wiki/theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/evidence/main.py
```

The full run checks positive triples for $2\le A\le128$,
negative triples for $5\le a\le512$ and both repeated families
for $2\le k\le64$, $1\le m\le16$. It checks all three changes
of cut with the first positive gap or the middle negative run in
$[5,512]$. Quick mode uses respective upper limits 16, 20, 8,
4 and 20. Expect five passing checks. These computations use
exact integer iteration. The proof of the limiting bounds is on
paper.
