---
name: theory/spine_potential/L11977_residue_green_moment_limits
desc: "An early collision criterion and finite Haar Green variance do not supply the late atomic comparison."
tags: []
sources: []
id: L11977
statement: |
  Use T,f_t,H_n,kappa,mu_K,nu_K as in L11969 and J(y)=floor(log_2 y).
  For the uniform parity-residue law of T and 0<q<1/2,
  E[f_s f_t]=kappa(2q)^s kappa(q)^(t-s) for s<=t, and
  E[H_infinity^2]=(1+kappa(q))/[(1-kappa(q))(1-kappa(2q))].
  If pi_s is the law of the horizon image modulo 2^s, put
  D_s=2^s sum_r pi_s(r)^2-1 and P_low=mu_K({J(Y)<s}).
  For A(1-P_low)>1, the inequality
  D_s<= [A(1-P_low)-1]^2/[(kappa(2q)/kappa(q)^2)^s-1]
  implies <mu_K,f_s><=A<nu_K,f_s>.
  For the tilted horizon law, D_s>=2^s[p^2+(1-p)^2]^K-1,
  p=3^q/(1+3^q). For any fixed finite law on distinct integers,
  its squared density norm modulo 2^m eventually equals
  2^m times the sum of its atom masses squared. Thus the separate
  atomic-density norm is not uniformly bounded in m, despite the
  finite Haar Green second moment.
status: proved
tier: 0
depends_on: ["L11959"]
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# theory/spine_potential/L11977_residue_green_moment_limits

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11977_residue_green_moment_limits/_proof|_proof]]: Complete author argument for L11977 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11977_residue_green_moment_limits/_proof|the retained proof]].

**Dependencies.** These are author premises at their recorded scopes.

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
