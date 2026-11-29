---
name: theory/g2_divergence/L4924_guarded_original_graph_acquisition
title: "An originally paid graph after a depth-three entrance"
desc: "A literal binary cylinder pays one fixed positive source whose graph has slope 17/36 and follows every subsequent depth-two or depth-three unit gap."
tags: []
sources: []
id: L4924
statement: |
  Let T be the positive ternary shortcut map, z=x+1, I=110,
  R_d=1^d0, U=I^4 0 I^2, J9(x)=(x+1)^9/2^(8v2(x+1)),
  G(z)=17z/36-19/9, and M(z)=(334611z+285772)/2097152.
  If the literal parity word of n>0 starts U R_3 11, then
  m=M(n+1)-1 is a positive integer with J9(m)<2^(-16)J9(n).
  At input clock 23 and source clock 4,
  T^4(m)+1=G(T^23(n)+1). If the whole input tail at that cut is
  a concatenation of R_2 and R_3, the same original m diverges
  and has bounded complete future depth D<=18 at every source cut.
  No arbitrary-H2 acquisition is asserted.
status: proved
tier: 0
lean: Collatz.L4924.claim
depends_on: []
created: 2026-10-28T20:50:00Z
updated: 2026-11-25T01:24:40Z
---

# An originally paid graph after a depth-three entrance

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4924_guarded_original_graph_acquisition/_proof|_proof]]: A literal binary cylinder pays one fixed positive source whose graph has slope 17/36 and follows every subsequent depth-two or depth-three unit gap.

***

The [proof](_proof.md) is author-recorded, tier 0. The declaration named in
the `lean:` field, `Collatz.L4924.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as recorded.

## How to verify

Read the proof and, from the repository root, run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact retained evidence]]:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

Finite checks verify the displayed identities and witnesses; they do not
supply an unrestricted infinite continuation.

## Roadmap

The restricted acquisition and whole-language conclusion are proved at author standing. Arbitrary-H2 entrance and continuation remain open in [[research/g2_original_source_carry/primitive_carry_bank/_index|the whole descent sketch]].
