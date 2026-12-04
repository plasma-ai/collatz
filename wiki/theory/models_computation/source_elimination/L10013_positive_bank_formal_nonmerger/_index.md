---
name: theory/models_computation/source_elimination/L10013_positive_bank_formal_nonmerger
desc: "The terminating source 71 has eventual positive carry but no same-clock formal merger with any positive power donor 3^B-1; a terminal invariant makes the exclusion finite."
tags: []
sources: []
id: "L10013"
statement: "Let T(n)=(3n+1)/2 for odd positive n and T(n)=n/2 for even positive n. For a source 3^A-10 write 2^t T^t(3^A-10)=3^(A+o_s(t))+c_s(t), and for a donor 3^B-1 write 2^t T^t(3^B-1)=3^(B+o_B(t))+c_B(t), where o counts odd native steps. A formal merger at clock t means both A+o_s(t)=B+o_B(t) and c_s(t)=c_B(t). For A=4 there is no formal merger at any clock t>=0 with any integer B>=1. The source 71 reaches 1 at clock 65, has its first positive carry at clock 62, and already has canonical rank 16 at clock 52, below its initial canonical rank 32."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T18:05:00Z"
updated: 2026-10-28T18:11:13Z
---

# theory/models_computation/source_elimination/L10013_positive_bank_formal_nonmerger

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10013_positive_bank_formal_nonmerger/_proof|_proof]]: The terminating source 71 has eventual positive carry but no same-clock formal merger with any positive power donor 3^B-1; a terminal invariant makes the exclusion finite.

***

Let T(n)=(3n+1)/2 for odd positive n and T(n)=n/2 for even positive n. For a source 3^A-10 write 2^t T^t(3^A-10)=3^(A+o_s(t))+c_s(t), and for a donor 3^B-1 write 2^t T^t(3^B-1)=3^(B+o_B(t))+c_B(t), where o counts odd native steps. A formal merger at clock t means both A+o_s(t)=B+o_B(t) and c_s(t)=c_B(t). For A=4 there is no formal merger at any clock t>=0 with any integer B>=1. The source 71 reaches 1 at clock 65, has its first positive carry at clock 62, and already has canonical rank 16 at clock 52, below its initial canonical rank 32.


This refutes mandatory eventual positive-bank formal capture, even after
positive carry. It does not refute literal merger or rank payment, both
of which this source exhibits. The exponent 4 is outside the L5511
progression, and the source pays before its carry becomes positive.
No conclusion about a forever-unpaid source in that progression follows.
Nor does this exclude unpriced formal grammar representations with
nonpositive donor exponent.

**Conventions.** For the odd part y of a positive integer n, its
canonical rank is rho(n)=(y+1)(2/3)^v3(y+1). All source and donor
clocks here start at their displayed values; their parity letters
are the actual native letters of those positive integers.


The [proof](_proof.md) is author-recorded, tier 0, with no independent
adversarial verification. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/evidence/_index|common evidence]] recomputes its finite
certificates. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/_index|payment analysis]] states its role and limits in the
conditional fixed-original argument.

## Roadmap

- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
