---
name: theory/g0_cycles/shifted_gcd/L10105_fixed_depth_near_balance
title: "L10105: Mechanical controls defeat every fixed-depth residue floor"
desc: "Primitive positive rational cycles with unbounded minimum satisfy every fixed bounded-depth local floor while their return denominator remains uncancelled."
tags: []
sources: []
id: L10105
statement: "For every integer L>=1 and real F>0, there are infinitely many coprime pairs 0<n<m with m odd such that the return word t_j=13+floor((j+1)n/m)-floor(j*n/m) has D=2^(T+8m)-3^T>0, gcd(D,N_m)=1, and every rational cyclic coordinate u_j>F. Each u_j also exceeds the least positive representative of its combined congruences from the next L and preceding L returns. Its literal-unit construction is a primitive positive rational 3x+1 cycle of 2T phases, minimum greater than one, common reduced denominator D, and shifted gcd G=6. Here T=sum t_j and N_m is the recurrence numerator of L2760."
status: proved
tier: 0
depends_on: ["L2759", "L2760"]
created: 2026-10-28T05:29:58Z
updated: 2026-10-28T05:49:39Z
---

# L10105: Mechanical controls defeat every fixed-depth residue floor

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10105_fixed_depth_near_balance/_proof|_proof]]: Rotation cancellation and bounded discrepancy produce primitive rational controls above every fixed local residue floor.

***

The statement concerns a bounded-depth relaxation of ordinary integrality.
The rational value itself need not be an integer even when it exceeds every
least positive residue allowed by that relaxation. Future and past depth
count return letters, not literal physical phases. The proof allows any
fixed additional bound F on the coordinates.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|L2759 supplies the two literal return paths and their exchanged endpoints]];
[[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 supplies the unique cyclic rational values and exact local valuations]].
The mechanical cancellation argument is a specialization of
[[theory/g0_cycles/shifted_gcd/L2734_rotation_defects/_index|the full-rotation unit-defect mechanism]],
re-derived in the proof for this return recurrence.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies the
infinite family. No independent review or Lean warrant is claimed.

**Evidence and scope.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/_index|The exact closing-depth evidence]]
retains the checked inputs and replays the finite claims. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|The closing-depth sketch]]
states the remaining ordinary closing gap.

## Roadmap

The stated result is complete at author standing. Arbitrary mixed
nondivisibility and the global shifted-gcd bound remain open.
