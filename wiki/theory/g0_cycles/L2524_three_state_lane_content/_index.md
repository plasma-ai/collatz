---
name: theory/g0_cycles/L2524_three_state_lane_content
desc: >-
  L2524: Three actual stable observations recover the full true D-part on the entire odd two-mark (17,27) lane family.
tags: []
sources: []
id: L2524
statement: >-
  Let ell>=5 be odd and prime to three. Use the (17,27) mechanical
  base, first lane U=(0,0,1) at phase one and a second binary lane
  with exactly two distinct marks at phase fifteen and period ell.
  Let f be its literal balanced forcing, h_0=f, h_1=sigma(2h_0),
  h_2=sigma(2h_1), K=51ell, E=81ell, D=2^E-3^K and
  g=gcd(D,P_f(3)). With Pcal_3 as in L2522, gcd(D,Pcal_3)=g<D.
  More precisely, writing A=3^17, B=2^27, D=H(3)S and
  P_f=HR_0 by L2512, gcd(S,R_0(3)) divides B-A and
  g<=H(3)(B-A)<D. The content identity retains every prime power,
  including primes shared between H(3) and S.
status: proved
tier: 0
depends_on: [L2512, L2519, L2522]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:41:37Z
---

# theory/g0_cycles/L2524_three_state_lane_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2524_three_state_lane_content/_proof|_proof]]: Full argument location and exact author scope for L2524.

***

The proof covers both possibilities for whether the last second-lane
position is marked. The exact next-carry boundary is 298+V_(j-1),
so the closing shift contributes a term that cannot be discarded.
Two fixed eliminations reduce every possible extra residual prime
to a completely factored resultant. Certified root orders exclude
all nontrue candidates; the squarefree B-A controls the remaining
powers. No equidistribution or coprime-polynomial heuristic is used.

L2512 gives the exact factor and its anchor norm, L2519 gives both
actual carries, and L2522 supplies the full-g and common-root consumer.
The entry-only estimate already excludes integrality in this family.
This is a uniform certificate bound on that family, not a reduction
of all possible cycles to it and not a proof of L526.

The [proof](_proof.md) identifies the complete argument and its scope.

**Dependency roles.** [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]] gives the exact factor and its anchor norm; [[theory/g0_cycles/L2519_uniform_binary_lane_carries/_index|L2519]] gives both actual least carries; [[theory/g0_cycles/L2522_coupled_pencil_consumer/_index|L2522]] gives full-divisor retention and the common-root criterion.

**Standing.** Author-recorded, tier 0. No independent review or whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

No gap is asserted in this stated result. The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole-target sketch]] retains the general strict supplier and its exact missing input.
