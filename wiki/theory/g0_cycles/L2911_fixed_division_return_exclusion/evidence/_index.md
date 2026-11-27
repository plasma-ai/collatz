---
name: theory/g0_cycles/L2911_fixed_division_return_exclusion/evidence
desc: "The complete finite conductor remainder, effective tail constants, mechanical swap checks and the four affine cycle controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T18:19:59Z
---

# theory/g0_cycles/L2911_fixed_division_return_exclusion/evidence

[[theory/g0_cycles/L2911_fixed_division_return_exclusion/_index|..]]

[[theory/g0_cycles/L2911_fixed_division_return_exclusion/evidence/main.py|main.py]]: ...

***

The entry point recomputes all 152858 triples in the proof's
finite superset and rejects divisibility for all 66506 positive
conductors. Exact integer comparisons establish the infinite
tail cutoff. Additional bounded checks test the literal carry,
the adjacent swap and the mechanical intercept argument. The
3x-1 cycles through 5 and 17 and the 5x+1 cycles through 13 and
17 are preserved.

Every essential check remains active under optimized Python.
The checker takes seconds and uses negligible memory. It does
not verify the external transcendence estimate or substitute
for the uniform argument, and confers no independent tier.
