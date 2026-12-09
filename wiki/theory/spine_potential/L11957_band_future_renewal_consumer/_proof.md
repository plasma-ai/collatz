---
name: theory/spine_potential/L11957_band_future_renewal_consumer/_proof
desc: "Complete author argument for L11957 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L11957_band_future_renewal_consumer/_proof

***

The parity bijection gives u_t(K)=kappa^t for t<=K, by L11959. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
For 0<q<1 strict concavity of x^q gives
(1+3^q)/2<2^q, while at q=1 equality holds. Thus kappa<=1.
At the horizon define the probability

```text
p_K(J)=sum_(E in B_K, J(Y_E)=J) 3^(q o_K(E))/(1+3^q)^K.
```

The asserted comparison is exactly

```text
u_(K+s)(K) <= A_K kappa^K sum_J p_K(J)u_s(J).             (FF)
```

The sum is finite and every destination band has its actual future.
Let M=max(1,U0). Induct on t. At t=0 all u_0(K)=1. For K<=K0 the
base applies. For K>K0 and t<=K the free horizon applies. Otherwise
s=t-K<t, so all the terms u_s(J) are at most M by the induction
hypothesis, including destinations J>K. The right side of (FF) is at
most delta M. This proves the bound for every K at the next time.
Equivalently, W_t=sup_K max_(r<=t)u_r(K) is finite before applying
the induction: K>=t is free and only finitely many smaller K remain.

Apply L11956. This is a conditional proof, not a proof of (FF).
Native minus fails the finite base at its expanding cycles; native five
has kappa_5(q)>1, so its free horizon cannot furnish this bounded base
for the induction. The identities themselves also hold for those maps.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.
