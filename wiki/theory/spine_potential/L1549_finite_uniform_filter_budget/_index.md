---
name: theory/spine_potential/L1549_finite_uniform_filter_budget
desc: Independent binary block choices impose a finite budget on all bounded-scale integer polynomial filters.
tags: []
sources: []
id: L1549
statement: |
  Fix two distinct binary blocks a,b of equal positive length ell,
  a nonintegral rational r>1, and R>0. Let X(a,b) consist of every
  one-sided independent concatenation of a and b, and let S be the shift.
  There are only finitely many integer polynomials F such that
  F(S)epsilon is binary at every index for every epsilon in X(a,b)
  and |F(r)|<=R. A nonzero such F has F(r)!=0. Consequently the
  positive values F(r)<=1 with F(1)=1 have a positive minimum when
  nonempty. Uniform filtering on this fixed language cannot produce
  arbitrarily small positive scales, including through cumulative
  polynomial compositions that stay admissible on the original language.
  No assertion is made for filters chosen separately for one tape.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:27:29Z
---

# theory/spine_potential/L1549_finite_uniform_filter_budget

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1549_finite_uniform_filter_budget/_proof|_proof]]: Complete author argument with exact integer guards and stated scope.

***

The proof is qualitative and gives no efficient degree bound.
The independent block choices, binary outputs and nonintegral rational
evaluation point are essential to the stated argument.

**Standing.** Author-recorded, tier 0. The exact statement has a complete
author argument in [_proof.md](_proof.md); no independent review or Lean
verification is asserted. Its qualifications apply to every use.

**How to verify.** Read the stated proof and run the finite checks described
in the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/_index|profile-descent research page]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py
```

The finite program is evidence for the specified finite classifications and
witnesses. General parameter assertions rest on the written arguments.

## Roadmap

The stated result is established at author standing. The research page names
the actual-source selection and original-prefix obligations it leaves open.
