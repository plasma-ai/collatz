---
name: theory/g0_cycles/L7920_large_ordinary_sum_control
desc: "Ordinary sum traces, large rational source values and a signed-trace magnitude floor do not imply a unit half target."
tags: []
sources: []
id: L7920
statement: |
  There exists a positive rational literal 3x+1 cycle with primitive
  odd-value period 1118, total exponent 1772, and changing absolute
  half-height, whose normalized sum trace S is ordinary at every phase,
  whose every value exceeds 3375, and whose every absolute signed trace
  U exceeds 19/10. Writing t=559, a=886, D=2^a-3^t and M=2^a+3^t,
  its reduced denominator is d=M/247>1 and every U has denominator d.
  There is no positive ordinary literal 3x+1 target represented by a
  positive 559-word of total 886. There is a signed ordinary literal
  -3y+d target represented by the word (1 repeated 554 times,4,1,1,2,324).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:59:46Z
---

# theory/g0_cycles/L7920_large_ordinary_sum_control

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7920_large_ordinary_sum_control/_proof|_proof]]: Ordinary sum traces, large rational source values and a signed-trace magnitude floor do not imply a unit half target.

***

The [construction and exhaustive target test](_proof.md) refute the
relaxation that replaces ordinary U by a magnitude floor. The source is
rational at unit forcing and ordinary at its displayed forcing d.

**Standing.** Author-recorded, tier 0. This is not an ordinary unit source
and does not refute L7902. The signed -3 target is explicitly retained.

**How to verify.** Run [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/_index|the exact source-shadow evidence]]; its exact input is the finite S,H,alpha
array, not a saved success report.

## Roadmap

The finite existential claim is complete. A proposed repair must use actual
joint integrality or another stronger premise. Larger size alone is not
established as a sufficient replacement.
