---
name: research/wall/wallb/excursion/m1g_reduction_legs_l288/doors/minus_mirror
desc: |
  Dormant door: the c = -1 mirrors of RX2/RX3. The minus-side
  cheap-letter towers would live at +1 mod 3^L (run form
  x_j = 2^j 3^(L-j) t + 1) and the minus-side relaxation
  self-loop at +1 mod 3^k. Probe data replays the mirror run
  exactly at L <= 8; nothing is claimed. Pushing this to claim
  grade means restating and proving the mirror forms with their
  own sharpness controls.
tags: []
sources: []
status: dormant
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T21:15:07Z
---

# research/wall/wallb/excursion/m1g_reduction_legs_l288/doors/minus_mirror

[[research/wall/wallb/excursion/m1g_reduction_legs_l288/doors/_index|..]]

***

**The fence.** RX2 and RX3 are stated at c = +1 only. The mirror
arithmetic at c = -1 is transparent — a letter-1 predecessor of odd
x under U_- is (2x + 1)/3, needing x == +1 (mod 3), so the towers
sit at +1 mod 3^L with run form x_j = 2^j 3^{L-j} t + 1 and the
level-k relaxation would carry its weight-1 self-loop at
+1 mod 3^k — but none of it is claimed. The sign scope is a
deliberate fence, not an oversight: the plus side is where the
all-ones question lives (its all-r reading is resolved negatively
from r = 22; the minus diagonal is settled by its unique all-ones
ride), so the mirror carries no program weight.

**What exists.** A data-grade probe on the evidence suite of
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]] replays
the mirror run x_j = 2^j 3^{L-j} t + 1 exactly for L <= 8 at
t in {2, 4, 6}, with the run-maximality boundary (the run continues
past L iff 3 | t) and an off-tower control. Probe only; the fence stands.

**What closing would take.** Restate RX2/RX3 at c = -1 with proofs
(the arithmetic above, made honest), their own sharpness controls,
and a reason to care — nothing downstream consumes the mirror,
which is why this door is dormant rather than open.
