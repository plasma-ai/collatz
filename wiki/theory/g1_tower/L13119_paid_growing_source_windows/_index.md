---
name: theory/g1_tower/L13119_paid_growing_source_windows
title: "Automatic paid growing source windows"
desc: "Consecutive complete even blocks admit a linearly growing paid two-channel window on the unchanged original source."
tags: []
sources: []
id: L13119
statement: |
  Fix one positive shortcut orbit and a complete even-block start time
  T0=L_0+E_0. Let a be the sum of every earlier complete deposit and
  3^G its least denominator. For successive complete even blocks put
  T_j=L_j+E_j, nu_j=v3(2^r_j-1), lambda=log2(3)/2,
  m_j=L_j-G+j-nu_j and c_j=T_j-ceil(lambda*m_j). Whenever the next
  k=1+floor(T0/8) complete blocks exist, the integer
  t0=min(v2(C+a),min_{0<=j<k}(c_j-j)) satisfies t0>=floor(T0/8),
  where C=x0+1 is unchanged. Thus both the window length and its paid
  starting binary precision grow with T0. No bound on its final
  primitive norm or cofinal H1 gain is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:19:30Z
---

# Automatic paid growing source windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13119_paid_growing_source_windows/_proof|_proof]]: Complete author argument with original source, full content and explicit scope limits.

***

**Standing and verification record.** Author-recorded, tier 0. The
complete [proof](_proof.md) and retained exact tests support the stated
scope. No independent whole-statement review, formal verification or
solution of L527 is claimed.

**Role.** This discharges window affordability in the growing simultaneous-source construction; it does not pay the final denominator or coefficient norm.

**How to verify.** Read the proof and its explicit premises, then run
from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/main.py
```

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|shared exact evidence contract]]
states the finite domains, full source witnesses, arithmetic and limits.
The infinite deductions rest on their written proofs, not finite tests.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/source_image_prices|complete source-image price sketch]]
keeps the cofinal original-price estimate open at its exact scope.
