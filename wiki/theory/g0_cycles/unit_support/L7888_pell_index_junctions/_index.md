---
name: theory/g0_cycles/unit_support/L7888_pell_index_junctions
desc: |
  Odd Pell deflation dependencies require two powerful junctions with squarefree parts covered by neighboring indices.
tags: []
sources: []
id: L7888
statement: |
  Let 3n_i+1=2^a_i*n_(i+1) be a nontrivial positive ordinary cycle of
  k distinct pairwise-coprime odd states. Suppose every row has full odd
  Pell index j_i>1, and adjoin its fundamental deflation
  3u_i+1=2^a_i*v_i. Put N_i=val(n_i), U_i=val(u_i), V_i=val(v_i),
  and let q_i be the squarefree part of n_i. All vectors use primes away
  from 2 and 3. Every dependence of the added columns modulo the original
  incidence span satisfies lambda_(i-1)*V_(i-1)-lambda_i*U_i=kappa_i*N_i.
  Unless all lambda vanish, none vanishes. A coefficient change at i
  requires q_i to divide rad(j_(i-1)*j_i); a sign change requires q_i
  to divide rad(gcd(j_(i-1),j_i)). Dependence requires at least two
  coefficient changes and at least two powerful states. Consequently the
  added columns are independent if at most one state is powerful, or if
  at most one q_i divides rad(j_(i-1)*j_i). In particular independence
  holds when all j_i are powers of one fixed odd prime. In these cases
  the augmented away-prime kernel is Q*(1,...,1,0,...,0), the full ratio
  rank is 2k, and any nonempty prime-balanced multiset of accepted integer
  weight-one products has length kt and exponent total At for an integer
  t>0, where A=sum a_i. Shared-prime sources and later generations are
  outside the assertion.
status: proved
tier: 0
depends_on: [L7884]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:06:53Z
---

# theory/g0_cycles/unit_support/L7888_pell_index_junctions

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7888_pell_index_junctions/_proof|_proof]]: Endpoint parity, retained-prime valuations and coefficient signs give the exact first-layer restrictions.

[[theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence/_index|evidence/]]: Recompute exact junction and charge tests, literal controls, changed conductors and separately conditional support lists.

***

**Standing.** Author-recorded, tier 0; no independent review or target
proof is claimed. The [proof](_proof.md) resolves restricted cases of the
all-odd first-layer exception. Mixed-index cyclic compatibility remains open.

**Dependency roles.**
[[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_index|L7884 supplies literal odd deflation and endpoint prime loss]].
The incidence and balanced-mean argument is included here; its other
first-layer cases are treated by
[[theory/g0_cycles/unit_support/L7885_deflation_incidence_mean/_index|L7885's fundamental-row and even-index propagation]].

**How to verify.** Read the proof and run, from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence/main.py

The local vector test is finite, not a realization of a periodic orbit.
This theorem uses no support-enumeration completeness premise. The shared
evidence separately labels its L7856-dependent support lists as conditional.

## Roadmap

The stated proposition is complete at author standing. The remaining
simultaneous Pell, successor and scalar-character constraints are stated in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/augmentation_constraints|the augmentation analysis]].
