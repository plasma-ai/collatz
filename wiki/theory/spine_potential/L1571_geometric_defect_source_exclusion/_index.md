---
name: theory/spine_potential/L1571_geometric_defect_source_exclusion
desc: Cofinal complementary windows exclude integer sources for geometric Rudin-Shapiro defects at two native ratios, although these signs have no fixed finite polynomial Mahler system.
tags: []
sources: []
id: L1571
statement: |
  Let kappa>0 be a fixed real number, D={floor(kappa*(11/10)^k):k>=0},
  r_j=(-1)^popcount(j&(j>>1)), and s_j=r_j*(1-2*1_D(j)), j>=0.
  Let q=2^a with a>=1 and let p>q be odd. If q^215>p^202,
  neither coding e_j=(1+sigma*s_j)/2, sigma in {-1,1}, nor any
  finite alteration of any fixed suffix of either coding admits an
  infinite integer chain q*y_(j+1)=p*y_j+(p-q)*e_j.
  This applies to (p,q)=(9,8) and (2187,2048).
  For an unshifted positive integer chain through j+m steps,
  complementary windows at i<j of length m imply
  q^m <= y_i+y_j+1 < 2*(p/q)^j*(y_0+1).
  The sequences 1_D and s are not 2-automatic and cannot be
  components of any fixed finite polynomial system F(X)=A(X)*F(X^2)
  over Q whose components are formal power series over Q.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:32:00Z
updated: 2026-10-29T17:46:22Z
---

# theory/spine_potential/L1571_geometric_defect_source_exclusion

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1571_geometric_defect_source_exclusion/_proof|_proof]]: Exact binary complement identities, irrational phase recurrence, a paid positive-source divisibility contradiction, and the finite-kernel obstruction.

[[theory/spine_potential/L1571_geometric_defect_source_exclusion/evidence/_index|evidence/]]: Exact window brackets, finite binary identities, complete source and parity checks, and numerical and cycle controls for the geometric-defect exclusion.

***

The [complete proof](_proof.md) obtains infinitely many clean dyadic
windows from an elementary irrational-rotation argument. Their lengths
pay the original entry clock and retain one ordinary integer source.
No assertion about a typical orbit or a family of finite sources is used.

This gives a source-exclusion construction beyond fixed finite polynomial
recurrence closure. It complements
[[theory/spine_potential/L1570_dyadic_defect_source_exclusion/_index|L1570's
four-function determinant instrument]]: that result supplies a paid
recurrence for a different, dyadic defect set. Neither result is a premise
of the other. The nonautomaticity argument here explains exactly why the
same fixed polynomial closure cannot encode the geometric defect set.

## Scope and verification

Author-recorded, tier 0. The proof includes both the infinite window
acquisition and the integer-source contradiction, with suffix, finite
alteration and negative-source cases. The [executable evidence](evidence/_index.md)
checks the exact phase inequalities, binary block identities, complete
finite integer trajectories and native parity guards. It also checks the
failed numerical margin at 243/128 and the signed and quinary cycle controls.
Finite checks do not establish the written cofinality argument.

The theorem excludes the specified geometric-defect orderings of the
native pairs. It does not exclude every ordering of either pair, acquire
these orderings from an arbitrary orbit, or resolve a whole pillar or C.
No strict-weakness claim or independent verification is made.

## Roadmap

The stated restricted exclusions and recurrence obstruction are complete.
At 243/128, every sufficiently late defect-free interval has length at
most one tenth of its initial position plus a bounded error; this cannot
pay the entry clock in the displayed complementary-window bound.
An exclusion there requires a further relation across defects or a
different source-value instrument. The broader
[[research/frontiers|arbitrary-source frontier]] also needs acquisition
from actual unrestricted integer histories.
