---
name: theory/spine_potential/paid_excursion/L9018_paired_block_floor_dictionary
desc: "The exact positive-integer and real-tail correspondence for AB/BA pairs."
tags: []
sources: []
id: L9018
statement: |
  Let A(t)=3t/2 on even integers and B(t)=(9t+1)/8 on integers
  congruent to 7 modulo 8. For each positive integer t, t has an infinite
  path of pairs AB or BA if and only if there exists tau with floor(tau)=t
  such that for all n>=0, the fractional part of tau*(27/16)^n lies
  in [2/11,3/11], and the integers g_n=floor(tau*(27/16)^n) satisfy
  16*g_(n+1)-27*g_n in {2,3}.
  The carries 2,3 correspond to AB,BA and residues 10,7 modulo 16.
  Each unit interval contains at most one such tau. This correspondence
  asserts neither existence nor absence of a positive infinite path.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:14:39Z
---

# theory/spine_potential/paid_excursion/L9018_paired_block_floor_dictionary

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9018_paired_block_floor_dictionary/_proof|_proof]]: Author proof of L9018 with its native admission hypotheses.

***

Author-recorded result; no independent verification is asserted.
Read [the proof](_proof.md). The statement does not supply the open
uniform source price.

## Verification

From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/admission/evidence/main.py`.
The [[research/spine_potential/paid_excursion/arithmetic/admission/evidence/_index|evidence owner states the exact finite coverage]].
Finite tests do not replace the mathematical proof.

## Roadmap

The stated implication is proved at author standing. The
[[research/spine_potential/paid_excursion/arithmetic/admission/paired_blocks|admission analysis explains the unpaid price and tested repairs]].
