---
name: theory/g0_cycles/L11653_native_residue_descent_cell
desc: "Every native cycle in the complete length-20 word cell with three 5s and seventeen 1s has a certified lower original-rank target."
tags: []
sources: []
id: L11653
statement: |
  Let w be any word of length 20 with exactly three entries 5 and seventeen entries 1. Put D=2^32-3^20 and d=D/gcd(D,C(w)); let X be its whole positive native odd integer cycle at forcing d. Then X has primitive period 20, avoids 1, and admits a whole positive odd integer target at the same forcing which avoids 1 and has smaller original lexicographic rank (primitive odd period, maximum). The complete 57-necklace certificate set gives 42 targets by two-clock lag interpolation, 14 by nonnegative conductor-unit carry rows, and one by signed conductor-unit carry rows. Each carry target is the repetition (3,1,1,3,1,1,3,1,1,1)^2 and has actual primitive period ten. This is a statement about this finite native-forcing cell only.
status: proved
tier: 0
depends_on: ['L11649', 'L11651']
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:57:18Z
---

# theory/g0_cycles/L11653_native_residue_descent_cell

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11653_native_residue_descent_cell/_proof|_proof]]: Exact argument and scope of L11653.

***

**Statement.** Let w be any word of length 20 with exactly three entries 5 and seventeen entries 1. Put D=2^32-3^20 and d=D/gcd(D,C(w)); let X be its whole positive native odd integer cycle at forcing d. Then X has primitive period 20, avoids 1, and admits a whole positive odd integer target at the same forcing which avoids 1 and has smaller original lexicographic rank (primitive odd period, maximum). The complete 57-necklace certificate set gives 42 targets by two-clock lag interpolation, 14 by nonnegative conductor-unit carry rows, and one by signed conductor-unit carry rows. Each carry target is the repetition (3,1,1,3,1,1,3,1,1,1)^2 and has actual primitive period ten. This is a statement about this finite native-forcing cell only.

**Standing.** Author-recorded proof, tier 0.
The [[theory/g0_cycles/L11653_native_residue_descent_cell/_proof|complete argument]] carries the stated scope.
No independent verification or Lean warrant is claimed.

**Scope.** A complete finite first test of the conditional construction. Native admission and ordinary admission are kept distinct.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/_index|evidence contract]] separates exact certificate
replay from bounded discovery. It reads no scratch file or cached success.

## Roadmap

The statement is proved at author standing.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/_index|ordinary-source sketch]] records the remaining target
selection and original-rank obligations; it supplies no uniform coverage.
