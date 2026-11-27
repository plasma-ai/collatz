---
name: theory/spine_potential/L8974_fractional_window_norm
desc: "A fractional band norm pays complete windows and admits the transported seed."
tags: []
sources: []
id: L8974
statement: |
  Use the positive shortcut map T, s=1/4, lambda_t(x)=3^o_t(x)/2^t,
  B_H=[2^H,2^(H+1)) intersect the positive integers and
  v(m)=2^v_3(m+1)/(m+1)^(5/4), as in L8963.
  For p>4/3, q=p/(p-1), N_p(a)=sum_(H>=0)2^(H/q)||a 1_(B_H)||_p,
  and phi_u=[2^(-u)+(3/2)^u]/2, one has for 0<=t<=H, H>=1,
  sum_(x in B_H)a(x)lambda_t(x)^(1/4)<=2^(H/q)||a 1_(B_H)||_p phi_(q/4)^(t/q).
  Put ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
  r(x)=lambda_ell(x)(x)^s, (Ga)(y)=sum_(R(x)=y)r(x)a(x) and
  M=sum_(m>=1)v(m)sum_(t>=0)lambda_t(m)^s, the full ordinary-time Green norm.
  Consequently sum_g N_p(G^g v)<infinity implies M<infinity.
  For 4/3<p<200/141 both N_p(v) and N_p(nu) are finite, where nu is
  the complete birth measure of L8963. No all-generation bound or operator contraction is asserted.
status: proved
tier: 0
depends_on: [L8963]
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8974_fractional_window_norm

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8974_fractional_window_norm/_proof|_proof]]: A fractional band norm pays complete windows and admits the transported seed. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L8963_transported_seed_moment/_index|L8963 supplies only the finite transported 59/200 moment]].

The [complete argument](_proof.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated conditional or structural result is established at author scope. The linked research sketch retains the unresolved full-source estimate.
