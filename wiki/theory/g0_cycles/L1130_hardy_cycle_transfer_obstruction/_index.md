---
name: theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction
desc: >-
  L1130: the shortcut transfer operator on square-summable positive
  integer coefficients has infinitely many independent fixed vectors
  supported in the known basin of {1,2}. Its identity difference has
  dense nonclosed range, so it has no finite Fredholm index.
tags: []
sources: []
id: L1130
statement: >-
  Let T(n)=n/2 for even positive integers and T(n)=(3n+1)/2 for
  odd positive integers. On H=ell^2(N_{>=1}) let L(e_n)=e_{T(n)}.
  This defines a bounded operator of norm at most sqrt(2).
  The space ker(I-L) contains infinitely many linearly independent
  vectors supported on B={n>=1: T^j(n)=1 for some j>=0}.
  Moreover ker(I-L*)={0}, and the range of I-L is dense and not
  closed in H. In particular I-L is not Fredholm. If T(0)=0 is
  included, the corresponding operator on ell^2(N_{>=0}), identified
  with H^2(D), also has infinite-dimensional fixed space and nonclosed
  range; its adjoint fixed space consists exactly of constants.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T09:25:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_proof|_proof]]: Uniformly short binary inverse trees give square-summable incoming flows. Differences of their root exits are independent fixed vectors; doubling chains prove that the identity difference has nonclosed range.

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/evidence/_index|evidence/]]: Exact finite diagnostics for four binary inverse flows through depth eight: literal paths, boundary identities, norm bounds and independence coordinates, with rational and affine cycle controls.

***

**Significance.** A finite Hardy-space index cannot supply a uniform bound
on the number of positive cycles. The obstruction already occurs among
integers with explicitly known paths to the trivial cycle. It does not
depend on a hypothetical divergent orbit or a nontrivial cycle.

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) constructs the infinite family and proves the
range assertions. The local evidence checks finite truncations and affine
controls by exact arithmetic; it is not an independent review or a proof
of the infinite statement. No Lean proof or priority claim is asserted.

**Scope.** The fixed vectors constructed here are signed and have infinite
support. They are not cycle indicators. Positive polynomial fixed-vector
rigidity remains equivalent to
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/_index|finite-support cycle argument]]
records that equivalence, the failed index supplier, the summability and
positivity repairs, and the one- and two-block calibration failure.

The
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit/_index|Neklyudov index lead]]
motivates the operator being tested. No theorem from that source is a
premise of this construction. This claim rules out a finite Fredholm
interpretation for this operator, rather than auditing the source's
other spaces or results.

## Verification record

The complete argument and the finite diagnostic are author-recorded.
The proof uses elementary integer arithmetic, Hilbert-space duality and
the bounded inverse theorem. Its only infinite limits are accompanied by
explicit square-norm bounds. The diagnostic checks the four roots
indexed by `k=2,4,5,7` through inverse depth eight, and the listed rational,
negative and affine positive controls. There is no independent examination
of the whole statement.

## Roadmap

The stated Fredholm-index and fixed-vector obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Resolving positive finite-support fixed-vector rigidity for [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] via the summability and positivity repairs in [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/_index|the finite-support cycle sketch]] remains open.
