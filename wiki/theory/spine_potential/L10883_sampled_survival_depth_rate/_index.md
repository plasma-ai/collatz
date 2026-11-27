---
name: theory/spine_potential/L10883_sampled_survival_depth_rate
desc: "A geometric saving per actual sampled window would imply bounded sample half stopping, but originally labelled propagation remains open."
tags: []
sources: []
id: L10883
statement: |
  For R,gamma and B_H as defined in L10864 put
  A_H(g)=#{z in B_H:gamma(z)>g}. There exist C<infinity, delta>0,H0
  such that A_H(g)<=C2^((1-delta g)H) for every H>=H0 and g>=0.
status: open
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10883_sampled_survival_depth_rate

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No uniform proof or refutation is supplied.

The proposed estimate is open. At any fixed g>1/delta, its right side
is eventually below one. It would therefore bound every large original's
half-descent by a fixed number of actual R samples and imply [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
It also supplies a finite core and, with sufficiently high polynomial age
degree, a finite-source defect supplier of the kind in [[theory/spine_potential/L10864_higher_degree_finite_source_consumer/_index|L10864]].

For g=1 the free parity horizon gives an upper tail with exponent
I=1-h(1/log_2 3)>0. The first extension beyond that law is the
conditional image moment in [[theory/spine_potential/L10867_conditional_inherited_image_moment/_index|L10867]]; even that estimate alone would
not give propagation to all g. The original price, threshold and joint
future cannot be replaced by a new complete source band at each age.
Exact B_8 through B_12 first tests survive; no infinite conclusion follows.

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

Prove or refute the stated estimate while retaining its actual source labels and quantifiers.
