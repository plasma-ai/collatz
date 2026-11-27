---
name: theory/g0_cycles/L2489_literal_phase_derivative_forcing/_proof
desc: >-
  Argument for L2489, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2489_literal_phase_derivative_forcing/_proof

***

From p dividing D and P_0(3), cyclic transport gives P_j(3)=0
for every j. Differentiate the polynomial identity of L2487 and
evaluate at three:

```text
2^e_j P'_(j+1)(3) = P_j(3)+3P'_j(3)-K3^(K-1).
```

Since K=-1 modulo p, this reduces to the displayed forcing recurrence.
If every derivative vanished, it would say 0=3^(K-1) modulo p,
impossible for p different from three. Thus at least one zero is simple.
For physical polynomial cP_j every term is multiplied by c, including
the forcing. If p divides c, the nonvanishing conclusion is unavailable.
This is exactly where denominator clearing changes the argument.
