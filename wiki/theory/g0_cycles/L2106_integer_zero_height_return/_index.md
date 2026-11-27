---
name: theory/g0_cycles/L2106_integer_zero_height_return
desc: "Ordinary integer rounding preserves the small-endpoint return cone through zero heights and proves the least-lift descent threshold."
tags: []
sources: []
id: L2106
statement: |
  Let n>=1, let H_0,...,H_n be nonnegative integers with H_0,H_n>0,
  and let alpha_i>=1, beta_i=alpha_i+H_(i+1)-H_i>=1, with
  alpha_(n-1)>H_(n-1). Suppose U_i are integers, odd when H_i>0
  and even when H_i=0, satisfying
  2^alpha_i U_(i+1)=3U_i-(2^H_i-1), U_0=r>0, U_n=-s<0,
  0<3r<2^H_0-1 and 0<3s<2^H_n-1. For every positive integer Y
  and integer sequence X_i with X_0=2^H_0 Y+r and
  2^alpha_i X_(i+1)=3X_i+1, one has X_n<=3Ys and X_n/2^H_n<Y.
  In every literal paired lift of L2105, X_i=x_i for i<n and
  X_n=2^H_n x_n; hence its physical light endpoint satisfies x_n<Y.
  Writing that endpoint as nu Y+eta and b for the least positive
  ordinary lift supplied by L2105, one has nu<1 and b>eta/(1-nu).
  This is a local return theorem; it asserts neither source closure
  nor selection of a shorter cycle.
status: proved
tier: 0
depends_on: [L2105]
created: 2026-10-26T08:59:22Z
updated: 2026-10-26T08:59:22Z
---

# theory/g0_cycles/L2106_integer_zero_height_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2106_integer_zero_height_return/_proof|_proof]]: Entry before the first zero, an integer residual invariant, and the scaled closing boundary prove local ordinary-value descent.

[[theory/g0_cycles/L2106_integer_zero_height_return/evidence/_index|evidence/]]: Exact finite checks of integer cone entry, zero-height rounding, physical endpoints and long pump lifts.

***

The [proof](_proof.md) retains the actual integer coordinate while using a
rational reference only for entry into the cone. Its integer residual is the
step that permits zero intermediate heights. The final coordinate is scaled;
confusing it with the physical endpoint changes the conclusion.

**Standing.** Author-recorded proof, tier 0. No independent verification is
claimed. The result closes the ordinary-lift form of the zero-passage gap in
[[research/g0_cycles/coupled_height_excursions/_index|the coupled excursion sketch]].
It does not establish the stronger real-reference inequality at three.

**Dependency role.** [[theory/g0_cycles/L2105_local_integer_return_residue/_index|L2105 supplies existence and sufficiency of the complete positive ordinary lift class]],
which is used to conclude the least-representative inequality from local
descent. The proof rederives its entrance estimate, shared with L2103.

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2106_integer_zero_height_return/evidence/main.py`.
The [evidence specification](evidence/_index.md) states the finite scope.

## Roadmap

The local statement has a complete author argument. The
[[research/g0_cycles/coupled_height_excursions/seed_returns|seed decomposition]]
shows its precise cycle consequence and retains the failed extension through
earlier non-seed height reversals. Global target selection remains open.
