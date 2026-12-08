---
name: theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence
desc: |
  Pure-Python exact integer verification suite for L13730 checking q = 3..6
  Bareiss matrix-tree counts, modular-carry additivity, cyclotomic wrap
  divisibility, exhaustive deg 2..7 feedback-polynomial period exclusion,
  a - alpha d / 2 > 3 for d = 8..50, and exact algebraic depth-15 counts.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence

[[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_index|..]]

[[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs pure-Python exact integer
and 60-digit `mpmath.iv` checks to verify:

1. Clause (a): exact `q = 3..6` Bareiss outgoing-Laplacian matrix-tree
   completion counts (`2, 4, 40, 1088 >= 2^(M/100)`), exact algebraic
   distinct linear-recurrence prefix count `1,431,655,766` at $r = 15$,
   and exact inequalities `51786089316940116301645262741463247932844432416828284731392 > 2^195`
   and `5295144788736 < 2^(-204) * 2^247`.
2. Clause (b): exact modular-carry additivity (vanishing mixed second
   difference in two non-bisected equal-weight guards) and exact lowest
   $2$-adic valuation separation $v_2(v(g) - v(g')) = E(g_{< j}) + a$ on
   representative depth-10 guards.
3. Clause (c): exact verification of $a - \alpha d / 2 > 3$ for all
   $d = 8..50$, cyclotomic $\Phi_k(S) = S^{k/2} + 1$ divisibility check on
   $k = 4, 8$, and exhaustive verification of all invertible polynomials
   of degrees $q = 2..7$ over $\mathbb{F}_2[x]$ confirming that every
   nonsquarefree, nonprimitive, or common-degree-factor polynomial has
   homogeneous (and $F(1) = 1$ affine) period $\le M/2$.

## What the run cannot show

To keep default verification under 5 seconds, [main.py](main.py) verifies
exact small-order Bareiss counts, modular-carry additivity, exhaustive
feedback-polynomial exclusions ($q = 2..7$), and all algebraic inequalities
live. The full depth-15 C/LLVM replays — the `1350`-bit all-word four-block
streaming join (`4.29B x 4.40B` records, $\approx 120\text{s}$), the
43-bit uniqueness scan (`2.18B` leaves), the 256-trail order-9 Bareiss
family (`135M` inside-cut prefixes), the 36-bit slice, and the `2.15B`
structured 49-bit screens ($\approx 93\text{s}$ combined) — were
independently verified separately.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence/main.py
```
