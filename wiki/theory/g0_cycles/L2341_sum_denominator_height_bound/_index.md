---
name: theory/g0_cycles/L2341_sum_denominator_height_bound
desc: "An open sum-height bound on actual rational cycles above one would exclude globally least constant-height ordinary sources."
tags: []
sources: []
id: L2341
statement: |
  For every integer H>=3 and every primitive cycle z_0,...,z_(n-1)
  of positive rational numbers with odd numerators and a common odd
  reduced denominator delta>1 dividing 2^H+1, suppose all z_i>1
  and 2^alpha_i*z_(i+1)=3*z_i+1, where alpha_i=v2(3*z_i+1)
  and indices are cyclic. Then every alpha_i<=H.
status: open
depends_on: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T08:39:33Z
---

# theory/g0_cycles/L2341_sum_denominator_height_bound

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open; no tier is asserted. The actual reduced denominator is part of the hypothesis. A nontrivial gcd between an unreduced cycle denominator and $2^H+1$ cannot replace it.

**Conditional implication.** [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/sum_height|The sum-height argument]] proves at author standing that this assertion would exclude a globally least primitive nontrivial ordinary source in the constant-height residual. It uses its actual full sum and global least primitive rank. No strict-strength classification relative to that target is claimed.

**Controls.** At $H=2$ the cycle $(19/5,31/5,49/5)$ with word $(1,1,3)$ violates the proposed bound. The natural $5x+1$ analogue is false at $H=3$: $(43/3,109/3,137/3)$ has word $(1,2,4)$ and denominator $3\mid9$.

**How to test.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/_index|The evidence contract]] separates the universal prose arguments from finite checks.
The finite domains and their bounded-period consequences are in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/sum_height|the sum-height research account]]. They do not bound all primitive periods and do not add a height exclusion to the existing residual.

**Weaker sufficient suppliers.** [[theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion/_index|The ordinary repetition theorem]] shows that bounding the primitive sum's number of high letters by ten suffices in the repeated branch, and by eighteen in the primitive branch. These variants are defined in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|the full source sketch]] and remain open. This does not change the stronger statement above.

## Roadmap

The open link is cancellation of the whole positive cycle numerator at unbounded primitive period, jointly with $z_i>1$, a letter greater than $H$, and actual denominator dividing $2^H+1$. The elementary product bound alone does not supply it.
