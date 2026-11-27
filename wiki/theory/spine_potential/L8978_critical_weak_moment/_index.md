---
name: theory/spine_potential/L8978_critical_weak_moment
desc: "A critical weak fourth-moment decays polynomially and bounds each exact parity window by a Lorentz norm."
tags: []
sources: []
id: L8978
statement: |
  For t>=1 define F_t^4=max_(0<=k<=t)3^k sum_(j=k)^t binom(t,j)/4^t.
  Then F_t^4<=min(1,9/sqrt(t)). For a>=0 on B_H and 1<=t<=H,
  sum_(x in B_H)a(x)lambda_t(x)^(1/4)<=F_t L_H(a), where
  L_H(a)=2^(H/4)sum_(i=1)^(2^H)i^(-1/4)a_i^* and a_i^* are decreasing masses.
  Uniformly bounded L_H(A_L)/A_L(B_H) for the actual calendar laws,
  for all L and sufficiently large H, would imply L529. That uniform bound is not proved.
status: proved
tier: 0
depends_on: [L8973]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:30:36Z
---

# theory/spine_potential/L8978_critical_weak_moment

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8978_critical_weak_moment/_proof|_proof]]: A critical weak fourth-moment decays polynomially and bounds each exact parity window by a Lorentz norm. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L8973_calendar_window_green_consumer/_index|L8973 supplies the finite-calendar drift consumer]].

The [complete argument](_proof.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated conditional or structural result is established at author scope. The linked research sketch retains the unresolved full-source estimate.
