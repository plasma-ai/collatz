---
name: theory/models_computation/L9625_component_cycle_transfer/_refutation
title: "Argument for L9625"
desc: "the positive real component does not suffice for cycle transfer."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9625

***

Take (p,k)=(4,2), beta=4, w=1010 and g=1100. The source is the
ordinary terminal cycle displayed twice. Its word polynomial is Y+4;
the target's is Y+2. Thus F_w(4)=8, F_g(4)=6 and their ratio 3/4 is a
unit in Z[1/6]. But D_3=7, and the target phases are

    5/7, 11/7, 20/7, 10/7.

They are positive rational numbers, not ordinary integers. Sending the
chosen component's beta=4 to 3 modulo 7 is not a ring homomorphism.
In L9622's torsion coordinates, the actual evaluation has z=-1, whereas
the positive real component has z=1.

For gcd(p,k)=1, Y^k-2^p is irreducible, and the full quotient embeds in
the chosen field. One way to see irreducibility is that a root has
2-adic valuation p/k; its minimal polynomial has degree divisible by k
when gcd(p,k)=1, so it has degree k. In that coprime setting the stated
S-unit implication is valid when gcd(N,6)=1, by evaluation modulo N.
Alternatively impose the identity in the entire quotient algebra as in
L9624. This counterexample refutes only the unrestricted component rule.
