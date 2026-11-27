---
name: theory/g0_cycles/L11646_signed_antipodal_failure
desc: "A complete signed antipodal bank misses an existing smaller native cycle of the same conductor."
tags: []
sources: []
id: L11646
statement: |
  At forcing d=14303, take the native primitive word (1,1,1,1,1,1,1,1,5,2,1,1,1,2,2,1,3,1,1,1,1,1,1,1,1,1,2,2,1,6,1,1,1,5), anchored at its minimum. It has counts (34,54), minimum 463393 and maximum 36714175 and admits a plus-linked equal-count half cut. Its 352 distinct nonzero seeds oddpart(abs(2^r*x_i+s*x_(i+17))) for 0<=i<34, 0<=r<=5 and s in {-1,+1} all close, but none reaches a non-distinguished cycle of lower original lexicographic rank (primitive odd period, maximum). The non-antipodal seed oddpart(x_3+x_29)=8148011 reaches a primitive period-17 cycle of maximum 6435619 after 129 steps, with unchanged unit conductor 14303.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:44:08Z
---

# theory/g0_cycles/L11646_signed_antipodal_failure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11646_signed_antipodal_failure/_proof|_proof]]: A complete signed antipodal bank misses an existing smaller native cycle of the same conductor. Exact proof and finite verification scope.

***

**Statement.** At forcing d=14303, take the native primitive word (1,1,1,1,1,1,1,1,5,2,1,1,1,2,2,1,3,1,1,1,1,1,1,1,1,1,2,2,1,6,1,1,1,5), anchored at its minimum. It has counts (34,54), minimum 463393 and maximum 36714175 and admits a plus-linked equal-count half cut. Its 352 distinct nonzero seeds oddpart(abs(2^r*x_i+s*x_(i+17))) for 0<=i<34, 0<=r<=5 and s in {-1,+1} all close, but none reaches a non-distinguished cycle of lower original lexicographic rank (primitive odd period, maximum). The non-antipodal seed oddpart(x_3+x_29)=8148011 reaches a primitive period-17 cycle of maximum 6435619 after 129 steps, with unchanged unit conductor 14303.

**Conventions.** T_d(x)=oddpart(3x+d). Unit conductor is the reduced common
denominator after dividing native states by d. Original rank uses actual
primitive odd period first and odd maximum second. Only x=d is distinguished.

**Standing.** Author-recorded finite computational proof, tier 0. No independent
review or Lean warrant is claimed. Read [_proof.md](_proof.md).

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/pair_seeds.py`.

The [[research/g0_cycles/nonaffine_words/source_coupling/pair_selection|source-selection analysis]]
explains the consequence for native pair reconstruction and the remaining
ordinary coverage gap. This result does not settle L526.

## Roadmap

The stated finite result is complete at author standing. Uniform ordinary
source selection remains open in the linked research.
