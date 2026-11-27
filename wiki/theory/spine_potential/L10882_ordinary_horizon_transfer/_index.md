---
name: theory/spine_potential/L10882_ordinary_horizon_transfer
desc: "A uniform ordinary-survival horizon comparison would force logarithmic half stopping, but remains open beyond the free parity horizon."
tags: []
sources: []
id: L10882
statement: |
  For positive shortcut T define
  P_H(tau)=2^(-H)#{z in [2^H,2^(H+1)):T^t(z)>z/2 for all 1<=t<=tau}.
  There exist C<infinity,H0 such that
  P_H(tau)<=C P_tau(tau) for every H>=H0 and every integer tau>=H.
status: open
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10882_ordinary_horizon_transfer

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No uniform proof or refutation is supplied.

This estimate (HT) remains open. At the free horizon, the inherited
endpoint bound and the first-word parity bijection give
P_tau(tau)<=C0 2^(-I tau), I=1-h(1/log_2 3)>0. A surviving endpoint
requires more than (tau-2)/log_2 3 odd steps; the binomial upper tail
has the displayed bound, with the fixed shift absorbed in C0.

If HT held, 2^H P_H(tau)<1 once tau>(H+O(1))/I. Since this is an
integer count, every large original would have an ordinary half-descent
in O(log z) steps, proving [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] by repeated half-descents. It would
also force a finite positive cycle core. There is no proved bridge from
HT to sampled survival rates; the set inclusion is false in [[theory/spine_potential/L10878_sampled_ordinary_survival_inclusion/_index|L10878]].

Exact ordinary and sampled counts on complete B_8 through B_12 are
retained as bounded first tests. They are separate populations. No
uniform horizon comparison is obtained from them.

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

Prove or refute the stated estimate while retaining its actual source labels and quantifiers.
