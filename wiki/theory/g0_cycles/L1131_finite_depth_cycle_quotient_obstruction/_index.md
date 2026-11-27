---
name: theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction
desc: >-
  L1131: quotienting the positive-integer shortcut transfer by any
  closed invariant subspace of a fixed finite generalized fixed-space
  depth still leaves infinitely many fixed classes and nonclosed range.
tags: []
sources: []
id: L1131
statement: >-
  On the complex Hilbert space H=ell^2(N_{>=1}), let L(e_n)=e_{T(n)},
  where T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n, and put A=I-L.
  For every integer r>=1 and every closed L-invariant subspace
  N contained in ker(A^r), let B be the induced bounded operator on H/N.
  Then ker(I-B) is infinite dimensional, and ran(I-B) is dense and
  nonclosed in H/N. In particular I-B is not Fredholm.
status: proved
tier: 0
depends_on: [L1130]
created: 2026-10-24T13:06:49Z
updated: 2026-10-24T13:06:49Z
---

# theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_proof|_proof]]: Four-step binary inverse branches give a bounded right inverse away from multiples of three. Generalized preimages force infinitely many quotient fixed classes, while the remaining chains prevent closed range.

[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/evidence/_index|evidence/]]: Exact finite diagnostics for the four-step inverse branches, balanced integer prefixes, affine cycle controls and observation-kernel witness.

***

**Significance.** Removing fixed incoming flows cannot restore a finite
Fredholm cycle count for this transfer. The obstruction persists when the
removed space is allowed any fixed finite depth of generalized fixed vectors.
The theorem is uniform in that depth and makes no assumption about the
existence of nontrivial cycles.

**Dependency roles.**
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130 supplies
infinitely many independent fixed vectors in the known trivial basin]].
The [proof](_proof.md) constructs a bounded right inverse on the integers
not divisible by three, then uses generalized preimages to force infinitely
many fixed classes in the quotient. A direct range decomposition supplies
the nonclosed-range assertion.

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean proof is claimed. The finite diagnostics check literal inverse branches
and the related research controls; they do not prove the infinite statement.

**Scope.** The theorem concerns closed invariant subspaces contained in
$\ker(A^r)$ for a fixed finite $r$. It does not exclude arbitrary closed
invariant quotients, altered transfer operators, or arbitrary non-diagonal
topologies. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/boundary_quotients|boundary-quotient analysis]]
records the stronger range restriction, necessary operator growth, monotone
weight obstruction, and the separate need to preserve complex linear
independence of cycle sums. Those results do not prove L526.

## Roadmap

The stated quotient obstruction has a complete author-recorded proof.
A different quotient would need an explicit cycle-span faithfulness argument
and a kernel bound; neither is supplied by this theorem.
