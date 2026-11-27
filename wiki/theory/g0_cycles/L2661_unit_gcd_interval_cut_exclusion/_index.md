---
name: theory/g0_cycles/L2661_unit_gcd_interval_cut_exclusion
desc: "An integral positive ordinary cycle admits no nonzero single-interval prefix cut with unit determinant gcd."
tags: []
sources: []
id: L2661
statement: |
  Let positive odd integers x_i satisfy 3*x_i+1=2^e_i*x_(i+1)
  cyclically, with K positive letters e_i, total A and D=2^A-3^K.
  Let S be a nonempty proper cyclic interval of positions, and let z be
  a nonzero integer such that v_i=e_i+z*(1_S(i+1)-1_S(i)) is positive
  at every position. If gcd(D,2^abs(z)-1)=1, the rational cycle with
  word v is not integral. Repeated presentations are allowed. The
  assertion uses the effective irrationality measure in L328; it does
  not exclude cuts with a nonunit gcd or with several intervals, and
  does not assert that a useful ordinary cut exists.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:55:09Z
---

# theory/g0_cycles/L2661_unit_gcd_interval_cut_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2661_unit_gcd_interval_cut_exclusion/_proof|_proof]]: Integer partition amplitudes force an exponential near-resonance; exact small cells and L328 exclude it.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The finite reduction
and exact tail certificate are replayable; no independent review or Lean
warrant is claimed. The argument is in [_proof.md](_proof.md).

**Dependency role.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the all-denominator effective irrationality bound]]
used only for the tail K>=1201. Its published-Rhin premise and qualified
provenance are inherited, not reverified here.

**Area frame.** [[theory/g0_cycles/_index|The cycle chapter frames ordinary positive-cycle exclusion]].
The [[research/g0_cycles/trace_integrality/cofactor_slices/amplitudes|cut-amplitude argument]]
records the general sign, block and rank laws and the open multi-interval
supplier. This theorem restricts that construction; it does not settle L526.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_slices/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|evidence contract]]
identifies the exact finite cells, enumeration and tail checks.

## Roadmap

The stated exclusion is complete at author standing. General-gcd interval
cuts and successful ordinary multi-interval or multilevel selection remain
open in the linked research.
