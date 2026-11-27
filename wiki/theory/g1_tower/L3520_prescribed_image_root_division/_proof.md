---
name: theory/g1_tower/L3520_prescribed_image_root_division/_proof
title: "Proof: Prescribed image isometry and paid root division"
desc: The odd linear coefficient makes each prescribed image an isometry; division by a retained integer root loses all evaluated contact.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Proof: Prescribed image isometry and paid root division

***

The polynomial divided difference of E has integral coefficients, and

```text
V(x)-V(y)=(x-y)(p^L+2^J (E(x)-E(y))/(x-y)).
```

The second factor is odd, proving the isometry. Reducing an integer root modulo two gives a odd, since V=z+1 modulo two. Dividing V=(z-a)Q and reducing in F_2[z] gives (z+1)Q=z+1, so Q=1. In particular Q takes odd values even when V vanishes exactly at the bank.

Synthetic division of P coefficientwise in x proves integrality of Qlit and the asserted image. Since P(2/p,a)=0 and px-2 is primitive, elementary polynomial division and Gauss's lemma give its integral factorization by px-2. The same fact follows by multiplying out rational-root division and comparing primitive contents.

Write P=sum_j P_j(x) z^j. The z^k coefficient of Qlit is sum_(j>k) P_j(x) a^(j-k-1). At weight b, the contribution from P_j is at most j b^(j-1) times its x coefficient norm. Summing and using j<=D gives W(Qlit)<=D W(P)/b. No formal contact statement for Qlit is inferred from the division.

## Verification record

Author-recorded proof; the finite evidence is an internal check and confers no independent tier. No external value theorem is imported.
