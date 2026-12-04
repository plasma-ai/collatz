---
name: theory/models_computation/source_elimination/L10009_positive_height_cap
desc: "The original-coordinate cap H<=A^32 fails before any formal merger on j=68, although that same original later pays."
tags: []
sources: []
id: "L10009"
statement: "For every j>=0 put A=121033243190+125524238436*j and x_0=3^A-10. Write 2^t*x_t=3^(o_t)*3^A+c_t along its native shortcut orbit, and let tau be its first clock with c_t>0, if one exists. At every t>=tau with no formal equal-coefficient merger with any terminal 3^(A+d)-1 at or before t, the original-coordinate height H_t=max(c_t,3^(o_t)) is at most A^32."
status: "refuted"
depends_on: ["L5511", "L10001"]
tier: 0
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# theory/models_computation/source_elimination/L10009_positive_height_cap

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10009_positive_height_cap/_refutation|_refutation]]: The original-coordinate cap H<=A^32 fails before any formal merger on j=68, although that same original later pays.

***

For every j>=0 put A=121033243190+125524238436*j and x_0=3^A-10. Write 2^t*x_t=3^(o_t)*3^A+c_t along its native shortcut orbit, and let tau be its first clock with c_t>0, if one exists. At every t>=tau with no formal equal-coefficient merger with any terminal 3^(A+d)-1 at or before t, the original-coordinate height H_t=max(c_t,3^(o_t)) is at most A^32.

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the original progression]]. [[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001 supplies the formal merger interpretation]].

The [refutation](_refutation.md) is author-recorded, tier 0; it has not received independent adversarial verification.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|The continuation argument]] places this claim in the conditional fixed-original C sketch. [[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/_index|Its common executable evidence]] checks the stated finite witnesses; it does not establish an open universal premise.

## Roadmap

- [x] Retain the exact scoped argument and its required witnesses.
- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
