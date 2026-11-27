---
name: theory/g1_tower/L3180_equal_clock_horizon
desc: |
  On bounded-increment depth ramps, any two or more equal-clock,
  equal-zero-count macros cover only O(d^(3/2)) letters, uniformly
  in their number and in the number of zeros per macro.
tags: []
sources: []
id: L3180
statement: |
  Let w=product_i 1^d_i 0, with d_0>=1 and
  1<=d_(i+1)-d_i<=h for a fixed positive integer h. Let c_i be
  the start of run i, and c_i<=t<=c_i+d_i. Suppose N>=2 consecutive
  words of length L>=1, starting at t, each contain the same positive
  number q of zeros. Put m=floor(N/2), Z=Nq, and d=d_i. Then
  (mq)^2<=2d+2h(mq), Z<=3(h+sqrt(h^2+2d)), and
  NL<=d+Z(d+1)+hZ(Z+1)/2. Consequently NL=O_h(d^(3/2)), uniformly
  over N,q,L and the starting cut. No bound on the exact valuation
  or primitive coefficient content of an affine image is asserted.
  [map: formal shortcut-T words]
status: proved
tier: 0
depends_on: []
created: 2026-10-26T10:13:00Z
updated: 2026-10-26T10:13:32Z
---

# theory/g1_tower/L3180_equal_clock_horizon

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3180_equal_clock_horizon/_proof|_proof]]: A midpoint curvature bound on first-zero offsets controls the total
zero count and hence the complete length of an equal-clock window.

***

**Standing.** Proved, tier 0: author-recorded. The short
[proof](_proof.md) includes the ending cut and arbitrary positive zero
counts. No independent verification or formalization is claimed.

**Scope.** This is a positional bound. It extends the one-zero window
calculation to macros with any common positive zero count. Increasing
that count or the number of phases does not lengthen these windows
beyond the stated order on the diffuse ramp class. It does not bound
directions whose arithmetic selection supplies additional precision,
nor direction-dependent primitive content.

The convex-offset mechanism is also used in
[[theory/g1_tower/L3101_convex_zero_gap_phase_bound/_index|L3101's bounds on constant-deposit phases]],
but its phase-weight bounds are not needed in this proof. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/_index|signed-return selection problem]]
still needs useful primitive size and nonvanishing after the original
prefix. A window-length bound alone does not settle that problem or L527.

## How to verify

Read the universal argument in the proof. It is a discrete convexity
calculation and requires no computational certificate.

## Roadmap

The stated geometric bounds have no open proof step. Arithmetic gains
outside the nominal window precision remain outside this claim.
