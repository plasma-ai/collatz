---
name: theory/g0_cycles/L11493_native_terminal_output_exclusion
title: "Exclusion of terminal outputs in the numerator-content chart class"
desc: "For T(x)=x/2 on even integers and (3x+1)/2 on odd integers, no nonterminal positive integer cycle admits a finite closed terminal-output schedule of charts F(t)=-b+rho(t+a), a,b in P of L11491, with rho>0 rational of positive integer prime-to-six content, native transports satisfying both affine coefficients, zero-clock point switches, nonnegative clocks, and positive total source clock."
tags: []
sources: []
id: L11493
statement: "For T(x)=x/2 on even integers and (3x+1)/2 on odd integers, no nonterminal positive integer cycle admits a finite closed terminal-output schedule of charts F(t)=-b+rho(t+a), a,b in P of L11491, with rho>0 rational of positive integer prime-to-six content, native transports satisfying both affine coefficients, zero-clock point switches, nonnegative clocks, and positive total source clock."
status: proved
tier: 0
depends_on: ["L11491", "L11492"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# Exclusion of terminal outputs in the numerator-content chart class

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11493_native_terminal_output_exclusion/_proof|_proof]]: Author-recorded argument, precise premises, and exact computational reduction.

***

The target output is `(1,2)`. Output clocks may total zero; the exclusion is
stronger than the positive-output-clock case. The content need not divide
the source determinant. The proof uses all-scale anchor uniqueness, native
run-end separation, and a directly checked finite basin through 304641.

This theorem supplies terminal exclusion, not a productive output. The
remaining construction needed for L526 is stated on the research owner.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. The proof records its external premises and finite reductions.
Run the shared exact evidence from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/native_boundary_occupation/evidence/main.py
```

The [evidence contract](../../../research/g0_cycles/native_boundary_occupation/evidence/_index.md)
states coverage and limitations. Passing it does not verify the analytic proof
or its published premises.

## Roadmap

The stated proposition has a complete author-recorded argument in
[_proof.md](_proof.md). The
[[research/g0_cycles/native_boundary_occupation/_index|research sketch explains its role and the remaining output supplier]].
