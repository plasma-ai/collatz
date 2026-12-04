---
name: theory/g0_cycles/L2718_monotone_carry_target_preservation/_refutation
desc: "A terminating positive carry normalization can destroy every literal target in the lower box beneath its terminal vector."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# theory/g0_cycles/L2718_monotone_carry_target_preservation/_refutation

***

Take f=1, alpha=(1,1,1,5), H=(0,1,2,3), and

```text
R=(1,2,4,8),  q=(0,1,2,3),  G=(1,2,4,8).
```

All four physical values R_i/2^q_i are 1. Each physical exponent
alpha_i+q_(i+1)-q_i is 2, so this is a literal periodic unit input.
At edge 2 the normalization takes z=1. It produces

```text
Rbar=(1,2,4,7),  Gbar=(1,2,2,11).
```

Every Gbar_i lies in {1,...,2^alpha_i}, so no further positive carry
is available. If a positive literal W were below Rbar, then W_0=1.
The first three exact literal transitions force W_1=2, W_2=4 and
W_3=8, contradicting W_3<=7. This refutes even the weaker promise
of another literal target somewhere below the terminal vector.

A signed correction restores the original target by raising the last
coordinate from 7 to 8. Its last two forcing coefficients change by
+2 and -3, respectively. Thus the obstruction does not preclude a signed
repair; it invalidates the decreasing-potential proof for unrestricted
repair. Testing acceptance before normalization also avoids destroying
this already accepted input, but supplies no target for an unknown source.
