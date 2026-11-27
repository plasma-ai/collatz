---
name: theory/models_computation/L11857_bounded_native_difference_corrections
desc: "Alternating native first differences cannot be converted to native paths by uniformly bounded integer corrections on the same clock."
tags: []
sources: []
id: L11857
statement: |
  Let B>=0 be real and N>=1 an integer. If integers b_0,...,b_N
  satisfy |b_n|<=B and (-1)^n+8*b_(n+1)-9*b_n belongs to {0,1}
  for every 0<=n<N, then 9^(N-1)<=17*(B+1)*8^(N-1).
  Consequently no uniform bound on integer corrections can convert
  every finite first-difference path of 8*g_(n+1)=9*g_n+epsilon_n,
  with positive integer g_n and epsilon_n in {0,1}, into another
  such native recurrence on the same clock. The obstructing finite
  paths can all have alternating input digits and hence avoid 000.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:08:08Z
updated: 2026-10-29T07:08:08Z
---

# theory/models_computation/L11857_bounded_native_difference_corrections

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11857_bounded_native_difference_corrections/_proof|_proof]]: Backward summation forces incompatible integer corrections on two consecutive alternating phases; every finite obstruction has a positive native source.

[[theory/models_computation/L11857_bounded_native_difference_corrections/evidence/_index|evidence/]]: Exact bounded-correction games and fixed positive alternating sources for eight correction budgets.

***

**Standing.** Author-recorded proof and exact finite checks. No independent
verification or exclusion of an infinite native source is asserted.

The first difference K_n=g_(n+1)-g_n is a positive integer, smaller than
g_n, but satisfies

    8K_(n+1)-9K_n=epsilon_(n+1)-epsilon_n.

Thus an integer correction K_n+b_n would have to satisfy the recurrence
in the statement on an alternating input. The theorem blocks this proposed
descent with a uniformly bounded correction. It leaves source-dependent
corrections with unbounded size, changes of clock, and other descents open.

The [proof](_proof.md) constructs an ordinary positive source for every
finite alternating obstruction window. Its rational comparison sequence
is used only to analyze corrections, never as the integer source.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/carry_boundary|signed carry-boundary alternative]]
retains the full finite digit row instead of a bounded correction. Its
global escape step is still open. This obstruction does not settle L9577
or the complete boundedness target L529.

Run `uv run --no-sync python wiki/theory/models_computation/L11857_bounded_native_difference_corrections/evidence/main.py`
for the finite checks. The proof is analytic; those checks are not an
all-height native stopping theorem.

## Roadmap

The bounded-correction assertion is closed at author standing. The separate
carry-boundary escape problem and native exclusion remain open; no claim
that this obstruction is strictly weaker than the whole boundedness target
has been independently examined.
