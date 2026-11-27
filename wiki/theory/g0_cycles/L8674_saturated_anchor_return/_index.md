---
name: theory/g0_cycles/L8674_saturated_anchor_return
desc: "L8674: Open uniform decrease of critical negative anchors after imposing the exact ternary valuation necessary for closure."
id: L8674
statement: >-
  For every t>=1, set B=2^t-1. On nonzero odd integers, an
  unreflected edge sends z to (3z+B)/2^b with b=v_2(3z+B),
  omitting a zero numerator; reflection to its negative is permitted
  only if b>=t+1. For every positive odd a with 3a<B and
  v_3(a)=v_3(B), every finite unreflected path from -a followed
  by one permitted reflection to -d has 0<d<a.
status: open
depends_on: []
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8674_saturated_anchor_return

[[theory/g0_cycles/_index|..]]

***

This is an unproved uniform sufficient supplier. The extra valuation
is necessary for every integer closed walk by
[[theory/g0_cycles/L8671_two_sheet_signed_difference/_index|L8671]], so
it is not a discretionary exclusion of a bad test case.
[[theory/g0_cycles/L8673_unrestricted_anchor_return/_index|L8673 refutes
the assertion with this restriction removed]].

If the statement holds, every odd-reflection closed walk would have a
critical vertex of the required valuation. Traversing to successive
reflections strictly decreases its positive critical magnitude, which
is impossible on a closed walk. This proves a conditional implication,
not its antecedent. The resulting exclusion addresses only the
two-sheet common-odd-part class in the whole cycle problem.

## Evidence and standing

Open, without a tier. [[theory/g0_cycles/L8672_finite_signed_return_exclusion/_index|L8672
proves the complete finite restriction $1\le t\le20$]] at author
standing. At $t=14$ the formerly offending edge has least eligible
starting magnitude 39 and ends at magnitude 21. No uniform proof,
no uniform graph-finiteness claim, and no weaker-keystone standing is asserted.

## Roadmap

Prove the return inequality from the literal signed rows and valuation,
or produce a saturated counterexample. A replacement invariant must
retain those arithmetic conditions. The
[[research/g0_cycles/shared_integer_values/cyclic_algebra/signed_returns|signed-return
research page]] states the exact first failure and the complete repaired
tests; merely enlarging the finite range does not close the uniform gap.
