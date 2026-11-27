---
name: theory/g2_divergence/L4952_p5_prefix_transport_zero_fibre/_proof
title: "Proof: common-prefix transport isolates the selected zero fibre"
desc: |
  L4952: complete author-recorded argument with its scope and controls.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Proof: common-prefix transport isolates the selected zero fibre

***

Use the conventions of [[theory/g2_divergence/L4952_p5_prefix_transport_zero_fibre/_index|the statement]].

Congruence modulo 2^J forces the same first J shortcut parities for
a-1 and p-1. The terminal-D test completes the literal P5 prefix on p.
The common deposit cancels exactly, giving

```text
t=a-p,       u=a_1-p_1=3^O(t/2^J).
```

The original t remains part of the label. All pairs at t=0 survive, and
u=0 forces t=0, proving rhat_b(0,0)=N_b.

For a prefix crossing j=ceil(b/2), one has j<=J<=j+3 and
2J/3<=O<=3J/4. If t!=0 then |t|<2^b and 2^J divides t, so J<b.
Writing v3 for the valuation of the absolute nonzero integer gives

```text
O <= v3(u) = O+v3(t/2^J)
  < O+(b-J)log_3(2)
  < 2b/3+J/12 <= (17b+7)/24.
```

Also v3(u)>=2J/3>=b/3. For c>=5b/2 and b>=3,
(17b+7)/24<5b/6<=c/3. The nonzero supports cannot intersect.
Only (t,u)=(0,0) contributes to the cross inner product, proving the identity.

For j=ceil(b/5) the same argument uses J<=b/5+19/5 and gives
v3(u)<41b/60+19/60<(41b+20)/60 and v3(u)>=2b/15.
For c>=6b the latter lower bound at c exceeds the upper bound at b
when b>=3. This proves the second assertion.

Write rhat_b=N_b*delta_(0,0)+g_b. The separated g_b supports are
orthogonal, but their common delta component remains. No upper bound for
N_b N_c follows; subtracting it loses the consumer's selected information.
Two singleton bookkeeping past sets aligned with genuine future anchors
(b,a)=(18,393212),(46,86964497809404) give ordered cross count two.
They demonstrate the surviving component, not full P_b membership.

For the signed and quinary blocks the same transport is u=q^O t/2^J.
The common signed deposit cancels too; this algebra is not a ternary
exclusion theorem. All retained counts concern literal ordinary anchors and
preserve their multiplicities. ∎
