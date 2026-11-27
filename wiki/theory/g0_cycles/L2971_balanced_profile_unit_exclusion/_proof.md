---
name: theory/g0_cycles/L2971_balanced_profile_unit_exclusion/_proof
desc: "The balanced coprime phase profile has conductor D and admits only the trivial positive ordinary unit cycle."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2971_balanced_profile_unit_exclusion/_proof

***

**Verification record.** Complete author-recorded argument with exact author evidence; no independent tier is claimed.

For D=1 the gcd assertion is immediate. For D>1 use the following modular argument. No global height premise is needed.

Choose integers
u,v with Ku+Av=1 and let gamma=2^u3^v mod D. Both 2 and 3 are units
mod D, gamma^K=2 and gamma^A=3. Hence

    S=3^(K-1) sum_(r=0)^(K-1) gamma^(-r)
     =3^(K-1) gamma/[2(gamma-1)]  mod D.

The element gamma-1 is a unit: a prime dividing it and D would force
2=gamma^K=1. Thus gcd(D,S)=1. An ordinary unit source requires D=1.
If A>=3, 3^K=2^A-1=7 mod8 is impossible; the only case is (A,K)=(2,1),
m=1. This conclusion needs no global height bound and makes no claim of
priority.

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|portable driver]] reconstructs the stated finite inputs, native controls and clearing costs from the tree.
