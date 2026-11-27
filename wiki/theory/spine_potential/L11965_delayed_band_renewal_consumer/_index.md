---
name: theory/spine_potential/L11965_delayed_band_renewal_consumer
desc: "An explicitly paid positive remainder of the transported signed defect yields a delayed renewal with both clocks earlier than the target."
tags: []
sources: []
id: L11965
statement: |
  For the fixed laws mu_K,nu_K of L11963 and b>=0,A>=0 define
  chi=P_q^b(mu_K-A nu_K),
  gamma_J=2^J max_(y in B_J)max(chi(y),0), and
  C(K,b,A)=kappa^K(A+sum_J gamma_J).
  For t>=K+b and K>=1,
  u_t(K)<=A kappa^K sum_J p_K(J)u_(t-K)(J)
         +kappa^K sum_J gamma_J u_(t-K-b)(J).
  Fix 0<q<=1 and K0>=0. If Base(K0)<=M with M>=1, and for every
  K>K0 finite b_K,A_K satisfy C(K,b_K,A_K)<=delta<1 and
  u_t(K)<=M for 0<=t<K+b_K, then u_t(K)<=M for all K,t,
  and L529 follows. Write C0(K,b)=C(K,b,0) for the raw reset cost.
status: proved
tier: 0
depends_on: ["L11956", "L11959", "L11963"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11965_delayed_band_renewal_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11965_delayed_band_renewal_consumer/_proof|_proof]]: Complete author argument for L11965 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11965_delayed_band_renewal_consumer/_proof|the author proof]].

**Dependencies.**

- [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]]: A uniform positive-band multiplier moment forces polynomial repetition and excursion bounds; nonuniform per-band boundedness is equivalent to nondivergence.
- [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]: Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons.
- [[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_index|L11963]]: The exact signed defect retains both complete futures; a same-time domination boundary pays every later comparison.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
