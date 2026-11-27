---
name: theory/spine_potential/paid_excursion/L9011_primitive_repetition_avoidance_control
desc: "A native computable 2-adic primitive chain avoids the large repetitions needed by terminal pricing."
tags: []
sources: []
id: L9011
statement: |
  There exists a computable, not eventually periodic native-three
  2-adic code assembled from pairs PQ and QP, where P=110 and Q=1
  are primitive words, with lambda_(4j)=(27/16)^j. For every repeated
  primitive-letter prefix U V^s, s>=2, put a=|U|, r=|V|,
  N=a+sr and t=(s-1)r, with lengths here in primitive letters.
  If the bit length of U V is at least 768, then 8t<2N+1.
  No ordinary positive integer source is asserted.
status: proved
tier: 0
depends_on: [L8998, L9003]
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:43:22Z
---

# theory/spine_potential/paid_excursion/L9011_primitive_repetition_avoidance_control

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9011_primitive_repetition_avoidance_control/_proof|_proof]]: Proof of L9011.

***

**Dependency roles.**
[[theory/spine_potential/paid_excursion/L8998_computable_repetition_price_avoidance/_index|L8998 supplies the computable native code and its repetition avoidance]];
[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 fixes primitive letters]].
The [[theory/spine_potential/paid_excursion/L9010_repeated_primitive_terminal_price/_index|terminal repeated-block price]] remains valid on
actual positive realizations. The retained finite control realizes
2048 primitive letters at one large positive integer; that moving
finite realizer is not substituted for the infinite 2-adic source.

## Verification

Author-recorded proof, with the dependencies stated below; no independent
verification tier or whole-target conclusion beyond the stated implication
is asserted. Read [the argument](_proof.md). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]] retains its open integer-height supplier.
