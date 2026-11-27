---
name: theory/g0_cycles/L2963_three_cubic_context_certificates
desc: >-
  Three positive affine cubic certificates on explicit cyclic contexts, with exact fixed divisors, height ceilings and degree-three offset clearings.
tags: []
sources: []
id: L2963
statement: >-
  For the three minimum-rooted 306-row, weight-485 words specified in the proof and retained evidence, the displayed actual-label cubic determinants equal f*c^2*(a*m+b*c)/d with respective (f,a,b,d)=(-5,16133587,18047123,524288), (1,366439,448295,3072), and (27,2005,7181,131072). Their declared two-sided unit contexts give exact fixed divisors G=1327104,1417176,46656 for (a*X+b)/d. The normalized affine forms (a*m+b)/d are positive and nonzero for m>0,c=1, and have subunit two-prime norm on the corresponding rational sources, with exclusion ceilings (d*G-b)/a=695766654829/16133587,4353116377/366439,6115288051/2005. Literal clearing by q changes forcing to q and scales each raw determinant by q^3. These are finite context certificates, not a uniform source selector.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:15:54Z
---

# theory/g0_cycles/L2963_three_cubic_context_certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2963_three_cubic_context_certificates/_proof|_proof]]: Three positive affine cubic certificates on explicit cyclic contexts, with exact fixed divisors, height ceilings and degree-three offset clearings.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the general deductions and identifies its finite inputs. The executable
checks are author checks, not independent verification or formalization.
No solution of L526 is asserted.

**Scope.** Exact finite words and all local rows are reconstructed in the shared evidence. The three matrices use actual interleaved labels with declared windows; their success is not a uniform theorem for all moving words.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/main.py
```

The entry point reconstructs the retained words, symbolic identities,
ordinary controls and declared finite domains. General conclusions use
the written proof; saved output is never an input premise.

## Roadmap

The scoped statement is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/_index|simultaneous nonvanishing, context and source-height supplier]]
for every hypothetical positive ordinary unit cycle remains open.
