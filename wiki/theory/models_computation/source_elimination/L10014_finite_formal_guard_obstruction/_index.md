---
name: theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction
desc: "The blocked parameter set is closed and uncountable, so no finite clopen formal guard cover can cover all nonnegative original parameters; positive-integer avoidance remains open."
tags: []
sources: []
id: "L10014"
statement: "Put A0=121033243190 and D=125524238436. The map j->3^(A0+D*j) on nonnegative integers extends to a homeomorphism Y:Z_2->9+16Z_2 with v2(Y(i)-Y(j))=4+v2(i-j). For the native shortcut word of Y(j)-10 let S_t=sum over even steps s<t of 2^s/3^(o_s). The set U={j in Z_2: S_t<9 for every t} is closed and uncountable. If a nonnegative integer j lies in U, the positive integer orbit of 3^(A0+D*j)-10 tends to infinity. No finite union of clopen parameter guards, each certifying a bounded-length same-clock formal merger with a donor 3^d*Y-1 (integer d) by its finite native words, covers all nonnegative integers."
status: "proved"
depends_on: ["L10001", "L10007"]
tier: 0
created: "2026-10-28T18:05:00Z"
updated: 2026-10-28T18:11:13Z
---

# theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction/_proof|_proof]]: The blocked parameter set is closed and uncountable, so no finite clopen formal guard cover can cover all nonnegative original parameters; positive-integer avoidance remains open.

***

Put A0=121033243190 and D=125524238436. The map j->3^(A0+D*j) on nonnegative integers extends to a homeomorphism Y:Z_2->9+16Z_2 with v2(Y(i)-Y(j))=4+v2(i-j). For the native shortcut word of Y(j)-10 let S_t=sum over even steps s<t of 2^s/3^(o_s). The set U={j in Z_2: S_t<9 for every t} is closed and uncountable. If a nonnegative integer j lies in U, the positive integer orbit of 3^(A0+D*j)-10 tends to infinity. No finite union of clopen parameter guards, each certifying a bounded-length same-clock formal merger with a donor 3^d*Y-1 (integer d) by its finite native words, covers all nonnegative integers.


The remaining arithmetic question is U intersect Z_>=0 empty. Closedness,
uncountability and density do not decide it. This claim does not exhibit
a positive infinite survivor or prohibit methods retaining the exact
positive integer power 3^A.

**Conventions.** The count o_s is the number of odd letters strictly
before clock s. A formal merger means equality of the coefficients
and constants of the two finite affine functions of Y. A formal word
guard uses a bounded finite list of word certificates valid throughout
its 2-adic parameter cylinder; it is not merely an assertion about
positive integers with an unspecified parameter-dependent witness time.


The [proof](_proof.md) is author-recorded, tier 0, with no independent
adversarial verification. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/evidence/_index|common evidence]] recomputes its finite
certificates. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/_index|payment analysis]] states its role and limits in the
conditional fixed-original argument.

## Roadmap

- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
