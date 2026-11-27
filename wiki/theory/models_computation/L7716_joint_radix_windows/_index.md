---
name: theory/models_computation/L7716_joint_radix_windows
title: "Joint radix windows on an arithmetic progression"
desc: "Joint radix windows on an arithmetic progression."
tags: []
sources: []
id: "L7716"
statement: "Let X be uniform among integers in [A,A+N) congruent to r modulo m, where b>=2, m>=1, gcd(m,b)=1 and N>=2m. For two disjoint base-b windows of ell digits at positions t,s with 0<=t and s>=t+ell, put p=b^(t+ell), P=b^(s+ell). Their joint total variation distance from two independent uniform windows is at most each of 2mP/N, 8m/b^t+4P/N, and 8mp/b^s+4P/N+8mp/N. In particular it is at most 20b^(-w) if N>=b^4 m^3 b^(2ell+3w) and P<=N b^(-w), for w>=0. A is unrestricted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Joint radix windows on an arithmetic progression

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7716_joint_radix_windows/_proof|_proof]]: Full author argument and its exact scope.

[[theory/models_computation/L7716_joint_radix_windows/derivation/_index|derivation/]]: Head concentration, exact periodic tails, and common-prefix literal blocks support the finite word-cost obstructions.

***

**Statement.** Let X be uniform among integers in [A,A+N) congruent to r modulo m, where b>=2, m>=1, gcd(m,b)=1 and N>=2m. For two disjoint base-b windows of ell digits at positions t,s with 0<=t and s>=t+ell, put p=b^(t+ell), P=b^(s+ell). Their joint total variation distance from two independent uniform windows is at most each of 2mP/N, 8m/b^t+4P/N, and 8mp/b^s+4P/N+8mp/N. In particular it is at most 20b^(-w) if N>=b^4 m^3 b^(2ell+3w) and P<=N b^(-w), for w>=0. A is unrestricted.

**Standing.** Author-recorded, tier 0; no independent examination or
formalization. The [full proof](_proof.md) contains the current verification
record. This is a certificate-class result, not a resolution of termination.



**Construction consequence.**
[[research/models_computation/automatic_order_compatibility/joint_word_costs/_index|The word-cost construction explains which all-input
comparison link this result changes and the surviving sparse alternative]].

**How to verify.** Read the full proof and its linked derivation. From the
repository root run the shared
[[research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/_index|exact finite calibration entry point]].
Those checks support finite examples only, with their scope stated there.

## Roadmap

The stated proposition is closed at author standing. Constructing a paying
comparison outside this class remains open.
