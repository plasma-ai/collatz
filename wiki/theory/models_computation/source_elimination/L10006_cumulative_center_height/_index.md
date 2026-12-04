---
name: theory/models_computation/source_elimination/L10006_cumulative_center_height
desc: "A repeated seven-letter block makes the sum of successive pulled-back center heights quadratic while log A is linear; grouping that period repairs this example."
tags: []
sources: []
id: "L10006"
statement: "There is no universal C>0 such that every L5511 positive original and every blocked prefix satisfy sum_i log H(z_i)<=C log A for the successive actual O^kE centers defined as follows: start at the first odd point, use its complete native odd-run length k, follow the center r_k=-(3^k-2^k)/(3^k-2^(k+1)) until its first different letter, then start again at the next odd point; z_i=(2^s*r_k-c_s)/3^(o_s) is pulled back to Y=3^A, and only centers whose exits precede the prefix endpoint are counted. In fact the finite prefixes OOOO(OOEOOOE)^(2M+2), for M>=1, have positive original lifts with sum_i log H(z_i)>=(15M^2+30M)log3 and log A<(14M+52)log2. Each such prefix remains blocked."
status: "proved"
tier: 0
depends_on: ["L5511", "L10001", "L10004"]
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10006_cumulative_center_height

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10006_cumulative_center_height/_proof|_proof]]: A repeated seven-letter block makes the sum of successive pulled-back center heights quadratic while log A is linear; grouping that period repairs this example.

[[theory/models_computation/source_elimination/L10006_cumulative_center_height/evidence/_index|evidence/]]: Exact finite lifts, denominator growth and period grouping for a false cumulative-height charge.

***

There is no universal C>0 such that every L5511 positive original and every blocked prefix satisfy sum_i log H(z_i)<=C log A for the successive actual O^kE centers defined as follows: start at the first odd point, use its complete native odd-run length k, follow the center r_k=-(3^k-2^k)/(3^k-2^(k+1)) until its first different letter, then start again at the next odd point; z_i=(2^s*r_k-c_s)/3^(o_s) is pulled back to Y=3^A, and only centers whose exits precede the prefix endpoint are counted. In fact the finite prefixes OOOO(OOEOOOE)^(2M+2), for M>=1, have positive original lifts with sum_i log H(z_i)>=(15M^2+30M)log3 and log A<(14M+52)log2. Each such prefix remains blocked.

This is a counterexample family to a proposed uniform finite-prefix
charge. The positive original may depend on the length; no fixed
original is asserted to realize every prefix. The single grouped
period has the fixed pullback target 81083/9315 and is itself subject
to a logarithmic shadow bound.

**Dependency roles.** [[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001 supplies the E-sum criterion for blocking]];
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the original progression and original rank]].


**Grouped repair input.** [[theory/models_computation/source_elimination/L10004_changing_center_transport/_index|L10004 supplies the rational separation estimate used for the single grouped target]].

Standing is author-recorded, tier 0. The [proof](_proof.md) and
[executable evidence](evidence/_index.md) have not received an independent
adversarial examination.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/_index|The changing-center sketch]] states
which conditional implication this supplies and which coverage gaps remain.

## Roadmap

- [x] State and prove the scoped result, with replayable author evidence.
- [ ] Obtain independent scrutiny before using this as a settled premise of a
  candidate solution.
