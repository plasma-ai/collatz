---
name: theory/g2_divergence/L885_signed_lift_parent_continuation/evidence
desc: |
  Actual positive finite orbit checks of forward and predecessor criteria,
  the exact periodic exit depth and signed-lift bounds, with retained
  long realizers and controls of failed local and growing-word recentering.
tags: []
sources: []
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# theory/g2_divergence/L885_signed_lift_parent_continuation/evidence

[[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|..]]

[[theory/g2_divergence/L885_signed_lift_parent_continuation/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g2_divergence/L885_signed_lift_parent_continuation/evidence/main.py`
from the repository root. This executes the relevant maintained
functions in the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows/_index|source-window evidence]].
It imports no cached output and writes no file. Explicit checks remain
active under Python optimization.

Full mode uses all positive unimodular parent pairs with A_i<=8,
repetition counts 1,2,3 and the depth boundaries
{0,1,A_u-1,A_u,max(0,A_v-2),A_v-1,A_v}. This gives 585 actual
positive realizations. Quick mode uses A_i<=5 and gives 207.
The checker constructs each start, iterates its actual shortcut
branches, and compares the next parent blocks and periodic-prefix
exit depth with the theorem. It also tests both positive predecessor
existence criteria. Both conductor signs occur.

A separate grid constructs complete actual contexts w_i w^r, for
both parent choices, r=1,2,3 and the same parent-coordinate limit.
There are 210 full-mode and 84 quick-mode contexts. The checker
iterates every branch, verifies the selected predecessor exists and
checks its exact 3-adic requirement and lift floor. It does not infer
the past of a specified infinite orbit from predecessor existence.

Both modes replay the six retained long positive realizers, including
their exact signed lifts, maximality and physical addresses. They also
check the universal renewal-family congruence, two members of that
family, cropping to the last two copies and 38 actual short-recentering
controls with exit length at most 3, new word length at most 4 and
new repetition count at most 2. The universal rejection of bounded
local recentering is a separate proof on the research page; these
finite controls do not establish it or a divergent counterexample.

Expected runtime is a few seconds. The universal continuation theorem
rests on the exact Wronskians and divisibility proof, not the grid.
