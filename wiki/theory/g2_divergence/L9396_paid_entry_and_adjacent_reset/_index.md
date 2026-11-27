---
name: theory/g2_divergence/L9396_paid_entry_and_adjacent_reset
title: "Proper paid entry and an adjacent merger-or-reset"
desc: "Every hypothetical least divergent H2 source has a proper two-strip entry, while the adjacent output has an exact merger-or-reset after its initial odd run."
tags: []
sources: []
id: L9396
statement: |
  For a hypothetical least positive integer n with divergent H2
  shortcut orbit, n=3 mod4 and every tail value is at least n.
  Set m=floor(7(n+1)/8)-1 and x=T^3(n). If n=8k+3,
  (x,m,q,E)=(9k+4,7k+2,9,-8); if n=8k+7,
  (x,m,q,E)=(27k+26,7k+6,27,0), where
  E=q(m+1)-7(x+1). In both cases 0<m<n.
  Independently, for every n=2^r u-1>=3 with r>=1 and u positive odd,
  pay m=n-1. At clock r+2 the literal pair either merges
  at (3^r u-1)/4, when 3^r u=1 mod4, or equals
  (9v+2,v), v=(3^(r-1)u-1)/4>0, when 3^r u=3 mod4.
  In the latter case the source-minus-output odd count is two
  and n+1=2^r(4v+1)/3^(r-1). These are entry results only.
status: proved
tier: 0
depends_on: [L4506]
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:06:10Z
---

# Proper paid entry and an adjacent merger-or-reset

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9396_paid_entry_and_adjacent_reset/_proof|_proof]]: The minimum excludes immediate descent; exact parity calculations give the two strips and the adjacent reset with its original payment.

***

**Standing.** Author-recorded proof, tier 0; no independent or Lean warrant.
The [proof](_proof.md) keeps the original source and its paid output.
Neither entry implies future amplitude recurrence or full-depth control.

**Dependency role.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's envelope characterization makes H2 invariant under finite clock shifts]],
as used in the minimum argument.

**Construction role.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry|The carry sketch continues the adjacent reset on the same ordinary pair]].
Its future supplier remains open.

## Roadmap

The stated entry formulas are proved. The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|evidence checks their literal guards and retained counterexamples]].
