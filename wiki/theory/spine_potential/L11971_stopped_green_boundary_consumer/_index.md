---
name: theory/spine_potential/L11971_stopped_green_boundary_consumer
desc: "Clocks chosen separately for each comparator preserve a complete earlier-time induction and have an exact finite dual."
tags: []
sources: []
id: L11971
statement: |
  Use B_K,beta_K,f_t,H_n,G^n,P_q as in L11969 with q=1/4.
  For a clock tau:B_J->{0,...,H-1}, define
  R(J,tau)=2^(-J)sum_(x in B_J)f_tau(x)(x)delta_(T^tau(x)(x))
  and C(J,tau)=2^(-J)sum_(x in B_J)H_tau(x)(x).
  Fix finite positive Gamma_J and an integer K0>=0 with
  G(K)<=Gamma_K for every K<=K0.
  Suppose each K>K0 admits H>=1 and a finite list a_i>=0,J_i,tau_i
  such that P_q^H beta_K<=sum_i a_i R(J_i,tau_i),
  0<=C(J_i,tau_i)<=Gamma_J_i, G^H(K)<=Gamma_K, and
  G^H(K)+sum_i a_i[Gamma_J_i-C(J_i,tau_i)]<=Gamma_K.
  Then G^n(K)<=Gamma_K for every n,K and L529 follows.
  For a fixed finite reference set with G^(H-1)(J)<Gamma_J, the
  dual feasibility condition for a nonnegative boundary price eta is
  2^(-J)sum_(x in B_J)max_(0<=c<H)[H_c(x)+f_c(x)eta(T^c(x))]<=Gamma_J.
  All clocks act on the unchanged, fully priced reference integers.
status: proved
tier: 0
depends_on: ["L11956"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11971_stopped_green_boundary_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11971_stopped_green_boundary_consumer/_proof|_proof]]: Complete author argument for L11971 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11971_stopped_green_boundary_consumer/_proof|the retained proof]].

**Dependencies.** These are author premises at their recorded scopes.

- [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]]: A uniform positive-band multiplier moment forces polynomial repetition and excursion bounds; nonuniform per-band boundedness is equivalent to nondivergence.

**Significance.** [[research/spine_potential/late_source_green/stopped_green/_index|The complete source-paid Green sketch]]
locates this claim, its controls, and the remaining all-band input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/stopped_green/evidence/_index|the exact evidence scope]].
From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/stopped_green/evidence/main.py
```

## Roadmap

The [[research/spine_potential/late_source_green/stopped_green/residual_supplier|residual-source supplier]] remains open.
No quantitative converse from L529, original valuation-weight estimate,
or weaker-keystone classification is asserted.
