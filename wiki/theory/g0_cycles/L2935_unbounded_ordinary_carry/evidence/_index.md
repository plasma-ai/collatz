---
name: theory/g0_cycles/L2935_unbounded_ordinary_carry/evidence
desc: "Exact ordinary cylinders and native targets for the unbounded-carry family."
tags: []
sources: []
created: 2026-10-27T20:54:00Z
updated: 2026-10-27T20:54:00Z
---

# theory/g0_cycles/L2935_unbounded_ordinary_carry/evidence

[[theory/g0_cycles/L2935_unbounded_ordinary_carry/_index|..]]

[[theory/g0_cycles/L2935_unbounded_ordinary_carry/evidence/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python -O` from the repository root.
It generates the exact source integers from the whole source residue, then
replays every native source and target odd step for $r=1,2,4,8,16,32$,
both with and without the minimum prefix. It checks all affine states,
counts, fixed-modulus carries, the valuation runway, every individual
minimum guard and the projective invariant. It also checks the general
defect recurrence, the first non-one return and native signed and multiplier
controls. It rebuilds the V7 one-lap relations in both declared dictionaries
and the stated whole-fold tests on S1, S2, V7 and the odd-total guard.

No cached success or scratch witness is needed. These finite replays
support the explicit symbolic proof; they do not establish whole-cycle
coverage or independent verification. Expected runtime is a few seconds.
