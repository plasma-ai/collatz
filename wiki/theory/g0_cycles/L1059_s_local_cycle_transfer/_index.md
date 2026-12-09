---
name: theory/g0_cycles/L1059_s_local_cycle_transfer
desc: "Exact affine and polynomial transfer criteria for rational cycle values, with a corrected three-block elimination and explicit limits on block reduction."
tags: []
sources: []
id: L1059
statement: |
  Put S=Z[1/6]. If x=r/q is reduced and gcd(q,6)=1, then
  S+Sx=(1/q)S and S[x]=Z[1/(6q)]. Thus a reduced rational
  x'=r'/q', with gcd(q',6)=1, is an affine S-expression in x
  exactly when q' divides q, and is a polynomial S-expression
  exactly when rad(q') divides q. Every rotated value and block
  quotient of an odd 3x+1 cycle word belongs to S+Sx.
  The three-block input (2,1),(2,1),(2,2), with full conductor
  295, admits the literal two-block correction (4,2),(2,2),
  with x'=6x-19 and corrected quotients 3(a_0-1)/2,6a_2-9.
  Nevertheless no polynomial S-transfer to any fewer-block word
  with the same totals exists for the primitive word
  (2,1,1,1,1,1,1,5), whose totals are (K,A)=(8,13).
  These criteria and counterexamples concern rational-word
  polynomial expressions; they do not classify operations whose
  domain is restricted to integer cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T18:42:40Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1059_s_local_cycle_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1059_s_local_cycle_transfer/_proof|_proof]]: Localization criterion, exact repair of the forcing -17, and rational-word counterexamples to a universal block merge.

[[theory/g0_cycles/L1059_s_local_cycle_transfer/evidence/_index|evidence/]]: Exact elimination repair, reduced-denominator counterexamples, complete small-cell necklace check, and control cycles.

***

The [proof](_proof.md) isolates the exact algebraic obstruction to one
kind of word surgery. The named elimination defect has an admissible
correction, but that correction has no universal polynomial extension.
The obstruction does not apply automatically to an integer-only rule
using additional divisibility hypotheses or conditional branches.

**Standing.** Author-recorded proof, tier 0, with no external theorem
premise. The finite necklace check supports the additional three-block
example; the two-block counterexample needs no census. No independent
verification or formal proof is claimed.

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1059_s_local_cycle_transfer/evidence/main.py
```

The entry point reconstructs the forcing correction, denominator
obstructions, all shorter-block necklaces in the stated cell, and the
sign and multiplier controls. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|uniform
cycle sketch]] retains the distinction between this algebraic restriction
and an operation on one hypothetical integer cycle.

## Roadmap

The stated affine and polynomial transfer criteria and obstructions are closed at author standing (tier 0; no independent review or Lean formalization). An integer-only operation exploiting additional divisibility or conditional branching in [[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|the uniform cycle sketch]] remains open.
