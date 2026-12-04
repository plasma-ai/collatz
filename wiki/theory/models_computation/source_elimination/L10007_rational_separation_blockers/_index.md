---
name: theory/models_computation/source_elimination/L10007_rational_separation_blockers
desc: "A positive-dimensional blocked 2-adic set obeys uniform logarithmic rational separation, including a localized first-exit version; it contains no rational source."
tags: []
sources: []
id: "L10007"
statement: "Let s>0 satisfy 2^(-3s)+2^(-4s)=1, and let H(P/Q)=max(|P|,Q) for coprime integers P,Q with Q positive odd. There exists a subset E of 9+16Z_2 of Hausdorff dimension at least s such that every Y in E satisfies S_t(Y-10)<9 for all native shortcut clocks t and v2(Y-P/Q)<=8 log2 H(P/Q)+23 for every such rational P/Q. Here S_t=sum over E steps at s<t of 2^s/3^(o_s), where o_s counts prior O steps. More generally, for any native blocked prefix w of length m>=4 compatible with 9+16Z_2, choose M>=0 with S_w+4/(mu_w*(3/2)^M)<9, where mu_w=3^(o_w)/2^m. The cylinder w O^M contains a positive-dimensional blocked subset satisfying the same inequality with additive constant m+M+19."
status: "proved"
depends_on: ["L10001"]
tier: 0
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# theory/models_computation/source_elimination/L10007_rational_separation_blockers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10007_rational_separation_blockers/_proof|_proof]]: A positive-dimensional blocked 2-adic set obeys uniform logarithmic rational separation, including a localized first-exit version; it contains no rational source.

***

Let s>0 satisfy 2^(-3s)+2^(-4s)=1, and let H(P/Q)=max(|P|,Q) for coprime integers P,Q with Q positive odd. There exists a subset E of 9+16Z_2 of Hausdorff dimension at least s such that every Y in E satisfies S_t(Y-10)<9 for all native shortcut clocks t and v2(Y-P/Q)<=8 log2 H(P/Q)+23 for every such rational P/Q. Here S_t=sum over E steps at s<t of 2^s/3^(o_s), where o_s counts prior O steps. More generally, for any native blocked prefix w of length m>=4 compatible with 9+16Z_2, choose M>=0 with S_w+4/(mu_w*(3/2)^M)<9, where mu_w=3^(o_w)/2^m. The cylinder w O^M contains a positive-dimensional blocked subset satisfying the same inequality with additive constant m+M+19.

The cylinder estimate and E-sum law are supplied by [[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001]].

The [proof](_proof.md) is author-recorded, tier 0; it has not received independent adversarial verification.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|The continuation argument]] places this claim in the conditional fixed-original C sketch. [[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/_index|Its common executable evidence]] checks the stated finite witnesses; it does not establish an open universal premise.

## Roadmap

- [x] Retain the exact scoped argument and its required witnesses.
- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
