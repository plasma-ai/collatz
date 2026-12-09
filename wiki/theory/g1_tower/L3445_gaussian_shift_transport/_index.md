---
name: theory/g1_tower/L3445_gaussian_shift_transport
desc: Common functional shifts of the two Gaussian ladders return exactly the original primitive pairings at a shifted window.
tags: []
sources: []
id: L3445
statement: |
  Use h,z,c and the three Gaussian basis pairs of L3442. Write
  F(z,c)=sum_(k>=0) z^k h^(k(k-1))(1+c h^k). For an integer s,
  put z_s=z h^(2s), c_s=c h^s, A_s=z^s h^(s(s-1)), and let P_s
  be the sum of the displayed terms for 0<=k<s if s>=0, or the
  negative sum for s<=k<0 if s<0. Then F(z,c)=P_s+A_s F(z_s,c_s).
  If N>=3, m>=N+3 and m+s>=N+3, let (a',b') be the raw
  evaluation of any pairing U_ij at window m and shifted parameters,
  and (a,b) the same raw pairing at window m+s and original parameters.
  Then (P_s b'+A_s a',b')=h^(-2s)(a,b). Thus the three primitive
  transported pairs are exactly the original primitive pairs at m+s.
  This includes shifts proportional to N and does not assert anything
  about unrelated auxiliary constructions.
status: proved
tier: 0
depends_on: [L3442]
created: 2026-10-26T23:45:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3445_gaussian_shift_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3445_gaussian_shift_transport/_proof|_proof]]: Splitting the convergent series and transporting both multiplier evaluations gives the exact shifted-window identity.

***

**Standing.** Author-recorded proof, tier 0; no independent review is claimed.

**Dependency role.**
[[theory/g1_tower/L3442_gaussian_pencil_height/_index|L3442 defines the
Gaussian multipliers and the constrained pairings used here]]. The result
identifies the full evaluated pairs, not only their error valuations.

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/coefficient_suppliers|supplier comparison]]
uses this identity to avoid treating common shifts as a new family. Other
parameter constructions and root-aware estimates remain open.

**How to verify.** Read [_proof.md](_proof.md). The shared exact evidence runs
from the repository root with
`uv run --no-sync python wiki/theory/g1_tower/L3443_gaussian_short_row_bound/evidence/main.py`.
It checks both coordinates and all primitive contents, including negative
shifts in the stated range. The written proof establishes the all-order law.

## Roadmap

The stated Gaussian shift-transport identity is closed at author standing (tier 0; no independent review or Lean formalization). Constructing genuinely distinct parameter families and root-aware height estimates in [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/coefficient_suppliers|the coefficient-supplier comparison]] remains open.
