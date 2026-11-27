---
name: theory/spine_potential/L10842_first_progression_member_flat_bound/_refutation
desc: "The actual source 81809 reaches an all-odd next window, exceeding its complete progression mean."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10842_first_progression_member_flat_bound/_refutation

***

**Verification.** Author-recorded integer witness and direct strict
inequality. No eventual band bound with a free constant or paid
exceptional set is refuted.

The original source 81809 lies in B_16. Its first sixteen steps have
eight odd steps and end at 8191. This endpoint has ell(8191)=12,
and its next twelve steps are all odd, ending at 1062881. Thus
lambda_12(8191)=(3/2)^12. Since theta=77/100>0,

```text
phi_theta=[2^(-theta)+(3/2)^theta]/2 < (3/2)^theta,
lambda_12(8191)^theta > phi_theta^12.
```

The progression identity itself is valid. For a fixed a<2^K,
T^K(a+2^K j)=T^K(a)+3^o j, where o is the odd count of its initial
K-bit word. As 3^o is odd, 2^L consecutive j give a complete residue
system of next L-bit parity words. The actual source in B_K selects
j=1. Nothing in that permutation forces this member below the mean.
The witness refutes exactly that memberwise selection step.

The [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence]]
checks both actual integer segments and 1016 finite progression cases.
The [[theory/spine_potential/L10837_uniform_diagonal_signed_excess/_index|source-paid aggregate excess]]
retains exceptional members with their original prices and remains open.
