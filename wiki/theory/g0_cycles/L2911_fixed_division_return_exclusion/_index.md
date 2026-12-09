---
name: theory/g0_cycles/L2911_fixed_division_return_exclusion
desc: "A common division exponent in complete one-drop hole returns forces a mechanical word and a small conductor divisor, excluding every such ordinary cycle."
tags: []
sources: []
id: L2911
statement: |
  Put b=2^H and J_H={h in Z:b<=h<2b, h=3 mod4, 3h+1>=4b}.
  Let S(x)=oddpart(3x+1) on positive odd integers. A literal return
  goes from a member of J_H to its first subsequent visit to J_H,
  with every intermediate state below 4b. Fix any integer k>=2.
  Conditional on L328's explicitly qualified effective inequality,
  there is no directed cycle consisting entirely of literal returns
  whose complete exponent words are (1,k,1^r), where r>=0 may vary
  between returns. This holds for every integer H>=0 and k>=2,
  without a bound on r, the number of returns, or the physical period.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2911_fixed_division_return_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2911_fixed_division_return_exclusion/_proof|_proof]]: Hole width forces two adjacent return lengths; their ordered branches give a whole-conductor swap and a complete effective remainder.

[[theory/g0_cycles/L2911_fixed_division_return_exclusion/evidence/_index|evidence/]]: The complete finite conductor remainder, effective tail constants, mechanical swap checks and the four affine cycle controls.

***

**Standing.** Author-recorded, tier 0. The proof uses
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
inequality]], retaining its published-source, proof-unverified
qualification. Its source proof is not rederived here. The finite
remainder is exhaustive only after the uniform reduction in the proof.
No independent review or Lean verification is claimed.

The [[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete
return analysis]] constructs ordinary returns of these forms with
arbitrarily deep old excursions, in both endpoint directions. The
claim excludes their closure when k is common to every return. It
does not bound changing exponents or cover the entire dyadic return
graph, and is not a proof of L526 or a claimed weaker keystone.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2911_fixed_division_return_exclusion/evidence/main.py
```

## Roadmap

The stated common-division return exclusion is closed at author standing (tier 0, inheriting L328's published-source qualification; no independent review or Lean formalization). Handling changing division exponents across the dyadic return graph in [[research/g0_cycles/dyadic_hole_lifting/complete_returns|the complete-return analysis]] remains open.
