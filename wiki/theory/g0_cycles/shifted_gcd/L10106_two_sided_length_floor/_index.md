---
name: theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor
title: "L10106: Two-sided ordinary residues force at least 111457 returns"
desc: "A uniform weighted CRT floor strengthens the mixed-return length bound without settling closing."
tags: []
sources: []
id: L10106
statement: "For a nonempty cyclic sequence of positive odd ordinary integers z_j and integers t_j>=11 satisfying 2^(t_(j+1)+8)*z_(j+1)=3^t_j*z_j+1, put m=len(t), T=sum t, and u_j=2^(t_j+5)*z_j. Every 3^t_j*z_j is at least 68419308663, every u_j is at least 16874602496, and 0<(T+8m)*ln(2)-T*ln(3)<m/68419308663. Consequently m>=111457. The aggregate pair (m,T)=(111457,1524296) satisfies this last strict scalar inequality; no ordinary cyclic sequence is asserted at that pair."
status: proved
tier: 0
depends_on: ["L2765"]
created: 2026-10-28T05:29:58Z
updated: 2026-10-28T05:49:39Z
---

# L10106: Two-sided ordinary residues force at least 111457 returns

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_proof|_proof]]: A finite CRT minimum with an elementary tail combines with exact logarithm intervals.

***

The bound counts returns in the stated traversal; it does not identify
that count with the number of blocks in a primitive literal cycle. A
necessary scalar inequality admitting an aggregate pair does not supply
an ordinary solution.

**Dependency role.** [[theory/g0_cycles/shifted_gcd/L2765_mixed_closing_length/_index|L2765 supplies the odd-integer recurrence and product identity]].
The [proof](_proof.md) adds the preceding-return congruence, retains its
exponential weight, and gives the exact finite logarithm certificate.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant
is claimed. The unbounded alphabet tail is elementary; no external
logarithmic lower bound is used.

**Evidence and scope.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/_index|The exact closing-depth evidence]]
retains the checked inputs and replays the finite claims. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|The closing-depth sketch]]
states the remaining ordinary closing gap.

## Roadmap

The stated result is complete at author standing. Arbitrary mixed
nondivisibility and the global shifted-gcd bound remain open.
