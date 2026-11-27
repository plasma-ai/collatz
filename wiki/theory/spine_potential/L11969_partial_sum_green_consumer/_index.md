---
name: theory/spine_potential/L11969_partial_sum_green_consumer
desc: "An actual partial-sum comparison pays a Green renewal and yields nondivergence; the comparison is still an input."
tags: []
sources: []
id: L11969
statement: |
  Use T(x)=x/2 for even x and (3x+1)/2 for odd x,
  B_K=[2^K,2^(K+1)), beta_K=2^(-K)1_(B_K),
  f_t(x)=(3^o_t(x)/2^t)^q, H_n=sum_(t<n)f_t,
  G^n(K)=<beta_K,H_n>, and G(K)=sup_n G^n(K).
  P_q pushes along T with weights 2^(-q) on even inputs and (3/2)^q on odd inputs.
  For 0<q<1 put kappa(r)=(1+3^r)/2^(1+r),
  mu_K=kappa(q)^(-K)P_q^K beta_K, p_K(J)=mu_K(B_J),
  nu_K=sum_J p_K(J)beta_J. Fix theta>=1, 0<delta<1 and K0>=0.
  Let C>=1/[(1-delta)(1-kappa(q))], Gamma_K=C theta^K,
  and A_K=delta theta^(-1)kappa(q+log_2 theta)^(-K).
  If G(K)<=Gamma_K for K<=K0 and
  <mu_K,H_n><=A_K<nu_K,H_n> for every K>K0,n>=1,
  then G^n(K)<=Gamma_K for every K,n, hence L529.
  The maximum and first repetition index of an original m are
  O(m^[6(1+q+log_2 theta)/(5q)]).
  At q=1/4, theta<2^(1/4) also implies
  sum_(m>=1)(m+1)^(-5/4)sum_(t>=0)f_t(m)<infinity;
  no factor 2^v3(m+1) is included.
status: proved
tier: 0
depends_on: ["L11956", "L11959"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11969_partial_sum_green_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11969_partial_sum_green_consumer/_proof|_proof]]: Complete author argument for L11969 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11969_partial_sum_green_consumer/_proof|the retained proof]].

**Dependencies.** These are author premises at their recorded scopes.

- [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]]: A uniform positive-band multiplier moment forces polynomial repetition and excursion bounds; nonuniform per-band boundedness is equivalent to nondivergence.
- [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]: Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons.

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
