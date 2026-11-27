---
name: theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_proof
desc: |
  Complete author-recorded argument for L8851.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:47:00Z
---

# theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_proof

***

## Construction

Let theta=log2(3)-1>0. Choose a cycle W_r through b with every
K>=max(h,r), for each r>=1. Its total dyadic clock N_r is positive.
For its internal banks define the finite number

```text
H_r=max_internal[log2(m/b)-theta*(local cumulative K)],
```

including the initial bank, so H_r>=0. Set c=H_1. If a copy of W_r
starts after a cumulative clock P, its excess relative to the original
source envelope is at most H_r-theta*P. Each further copy decreases
this upper bound by theta*N_r.

Choose a finite positive repetition count R_1 so that
theta*R_1*N_1>=H_2-c. Inductively, having chosen earlier counts, choose
finite R_r>=1 so that the total clock P_(r+1) after stage r satisfies
theta*P_(r+1)>=H_(r+1)-c. This is possible because N_r>0.
Then the first copy at every stage obeys the envelope with this same c,
and every later copy at that stage does too. All cycles begin and end at
the same b, so concatenation introduces no bridge or new toll.

Each stage is finite and every edge in stage r has K>=r. Therefore
K tends to infinity along the concatenation. Every edge retains its
original D>=h, floor and ordinary positive integer banks and tolls.
The source is the one fixed integer b.

## Exact scope

The contrapositive is the asserted necessary consequence of G_h. It
does not bound the mean K uniformly over all banks or all cycles, and
does not exclude any particular single cycle repeated forever. A
fixed repeated cycle fails K_i tending to infinity. Excluding bridges
between distinct banks cannot substitute for this fixed-bank case.
No existence of the assumed cycle family is asserted.

The envelope argument uses theta>0. Its cycle concatenation is general
and does not itself distinguish the positive-three map from native
minus or five controls. Such controls require their own edge signs,
multipliers and floor margin; no exclusion follows from this lemma alone.
