---
name: theory/spine_potential/L8976_complete_merger_renewal
desc: "A complete diagonal and norm-defect renewal bounds the fractional Green norm without repeated original-pair charges."
tags: []
sources: []
id: L8976
statement: |
  For p>1 use T, lambda_t, s, ell, R, r, G, v, b_g, d, D_g, delta_g and Q_p
  from L8975, and B_H and the full ordinary-time Green norm M from L8974.
  Put q=p/(p-1) and N_p(a)=sum_(H>=0)2^(H/q)||a 1_(B_H)||_p. Let
  (P_p e)(y)=sum_(R(x)=y)d(x)^p e(x),
  F_p(e)=sum_H 2^(H/q)(sum_(x in B_H)x^(p/4)e(x))^(1/p) and
  J_p(e)=sum_(n>=0)F_p(P_p^n e).
  Then e_g=b_g^p satisfies e_(g+1)=P_p e_g+D_g, and
  sum_g N_p(G^g v)<=J_p(b_0^p)+sum_h J_p(delta_h^p)
  <=J_p(b_0^p)+sum_h J_p(D_h).
  These statements hold as nonnegative extended sums, and for every
  original-source band separately. At p=7/5, summability over source bands
  of the sharper right sides implies M<infinity and L529.
  No uniform source-band bound is asserted.
status: proved
tier: 0
depends_on: [L8975, L8974, L8952]
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8976_complete_merger_renewal

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8976_complete_merger_renewal/_proof|_proof]]: A complete diagonal and norm-defect renewal bounds the fractional Green norm without repeated original-pair charges. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L8975_source_merger_capital_budgets/_index|L8975 supplies normalization and finite source budgets]]; [[theory/spine_potential/L8974_fractional_window_norm/_index|L8974 pays complete ordinary windows]]; [[theory/spine_potential/L8952_finite_norm_excursion_consumer/_index|L8952 gives the direct finite-norm consumer]].

The [complete argument](_proof.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated conditional or structural result is established at author scope. The linked research sketch retains the unresolved full-source estimate.
