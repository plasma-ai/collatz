---
name: models_computation/L70_negation_pairing_law/evidence
desc: |
  Machine evidence for L70: exhaustive word transport (l <= 18),
  exhaustive state transport with the exceptional class, the
  fixed-class inventory and the 2^(l-1) instance (l <= 16),
  full-precision set surgery and count identity (l <= 20), the
  boundary deviation law against brute-force mod-2^j counts
  (l <= 24, j <= 8) with all 12 recorded m = 3 cells and the m = 5
  sign-flip pattern pinned, and three mutation-falsifiability
  probes. Exact integer arithmetic; quick ~0.1 s, full ~50 s.
tags: []
sources: []
created: 2026-07-23T18:05:00Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L70_negation_pairing_law/evidence

[[models_computation/L70_negation_pairing_law/_index|..]]

[[models_computation/L70_negation_pairing_law/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.1 s, full ~50 s): exhaustive word
transport (l <= 18) and state transport with the exceptional class (l <= 16),
the full-precision set surgery and count identity (l <= 20), the boundary
deviation law against brute-force mod-2^j counts (l <= 24, j <= 8) with the 12
recorded m = 3 cells and the m = 5 sign-flip pattern pinned, and three
mutation-falsifiability probes.

***

Entry point: `main.py` (see the claim page for what each leg checks
and measured runtimes); `util/pairing.py` holds the claim-local
machinery -- the level-doubling construction of extension states
through the affine prefix identity, 64-bit state packing, the
involution and the mod-2^j reductions on packed codes.
