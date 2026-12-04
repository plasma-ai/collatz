---
name: theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction
desc: |
  L12156: Exact terminal congruence and carry recognition.
tags: []
sources: []
id: L12156
statement: |
  For an actual positive-integer h-step shortcut orbit T(n)=(a*n+sigma)/2
  on odd n and n/2 on even n, with odd a>=3 and sigma in {-1,1}, retain
  its original x, total odd count k, prefix of length m and odd count j,
  and terminal segment of length ell and odd count d. Put M=h-m-ell,
  e=k-j-d, with M>=0 and 0<=e<=M, v=T^m(x),
  D_min=(a^e-2^e)/((a-2)*2^M),
  D_max=(a^e-2^e)/((a-2)*2^e), and let C_s be the unsigned terminal carry.
  If D_max-D_min<2^ell, the interval and congruence (TG2)-(TG3) in the
  proof recover the exact endpoint and full original-source carry.
  For arbitrary candidate segments the middle carry-language test in the
  proof is necessary and sufficient for native realizability.
  The width condition always holds for ell=ceil(3(h-m)/8) when a=3,
  and ell=ceil(3(h-m)/5) when a=5.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T06:22:23Z
---

# theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_proof|_proof]]: Exact argument and scoped mathematical limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the exact scope and limitations. No independent review or formal
verification is claimed. This is not a proof or refutation of Collatz,
D16, HIGH, OH, CORE2, AW or the high-height relative continuation.

**Evidence.** The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared construction evidence]]
recomputes the finite certificates using exact integers and rational or
radical bounds. Run its `main.py --phase terminal` from the
repository root with `uv run --no-sync python`. Unbounded conclusions
follow from the written proof, not from the finite cases.

## Roadmap

The [[research/moving_height_block_potential/source_carry_phase/_index|source/carry construction]] identifies the
remaining signed population estimate and the original-source guards it
must retain. The target's global descent gap remains open.
