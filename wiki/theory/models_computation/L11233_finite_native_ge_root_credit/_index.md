---
name: theory/models_computation/L11233_finite_native_ge_root_credit
title: "Explicit binary-GE root credit through 324 source bits"
desc: "Integral row-space forcing on a finite interval gives a common recurrence and an endpoint contradiction for centered sources at most 10^100."
tags: []
sources: []
id: "L11233"
statement: "There are no integers b_0,...,b_2001 and signs h_0,...,h_2000 in {-1,1} with 213<=b_0<=10^100 and 128b_(i+1)=243b_i+115h_i for every 0<=i<2001. Consequently any positive integer source s with bitlen(s)<=324 has at most 2000 consecutive positive integer transitions 128t_(i+1)=243t_i-d_i, d_i in {8,9}, beginning at t_0=s. For every such prefix of length B and r adjacent digit changes, bitlen(t_B^100)-200B+105r>-400000. Here bitlen is ordinary positive-integer binary length; this is a bounded-source result, not a bound for all positive sources."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T07:57:21Z
updated: 2026-10-29T07:57:21Z
---

# Explicit binary-GE root credit through 324 source bits

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11233_finite_native_ge_root_credit/_proof|_proof]]: A saturation index forces a whole interval of row-span relations; recurrence stability extends one bounded endpoint representation to a contradiction.

[[theory/models_computation/L11233_finite_native_ge_root_credit/evidence/_index|evidence/]]: Integer-power comparisons for the row-space interval, endpoint contradiction and physical root bit range.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
ordinary integer endpoints, an integral saturation index, a finite
recurrence-profile argument and an explicitly bounded representation.
No independent examination or Lean proof is held.

**Scope.** Every endpoint belongs to the same integer source. The result
gives explicit credit at each physical inverse root in the stated bit
range, since it holds at every positive source in that range. It makes
no claim about arbitrarily large roots or other Collatz block languages.
The bounded recurrence is used only on its actual finite word; no
periodic extension is assumed.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/theory/models_computation/L11233_finite_native_ge_root_credit/evidence/main.py`.
The executable checks the exact integer comparisons used to force the
row-space interval and the final contradiction, together with the source
bit-range conversion. It does not enumerate sources or replace the
written argument over all binary words.

## Roadmap

The stated finite-source theorem is proved at author standing.
[[research/models_computation/source_arithmetic_tools/logarithms/_index|The source-sensitive arithmetic sketch still needs credit uniform over all roots]].
Its useful-row and complete selected-tuple suppliers remain open.
