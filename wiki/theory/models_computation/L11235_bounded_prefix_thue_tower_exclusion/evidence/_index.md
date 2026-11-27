---
name: theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/evidence
desc: "Exact varying-tail Pade pairs, all native endpoints, root guards, full prefix denominators and primitive original prices on a finite Fibonacci-directed tower."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T12:26:06Z
---

# theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/evidence

[[theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/_index|..]]

[[theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/evidence/main.py
```

The exact sign words and finite Pade pairs are retained in
`assets/fixtures.json`. Three levels use two fixed 100-letter prefixes
in Fibonacci order, d=200 and K=32,64,128. They reconstruct their
complete finite CRT source and replay every actual native endpoint,
including the terminal one. The check retains the full denominator,
root in (-1,1), nonzero evaluation, conductor, complete original gcd
and primitive precision. These are three finite different sources,
not one infinite source.

The entry point also checks a removable initial power and the empty
prefix case, where the denominator and contact change differently.
Only exact integer and rational comparisons certify the checks;
displayed logarithms are not used. Runtime is ordinarily under a minute.
The all-level exclusion is proved in prose, not by these finite tests.

`assets/thin.json` supplies an additional pair with d=960, c=160,
K=16, m=600 and uniform H=4805. It satisfies the thin rectangular
guard where the specified quadratic uniform guard fails. The pair was
constructed independently: its denominator coefficient maximum is 22,
and both polynomial norms are at most 481, below H. The verifier does
not claim that this certificate attains the stronger pigeonhole
denominator bound B=5. It checks all 18536 native transitions and the
full physical-source price. At the actual polynomial degree 959, the
top numerator coefficient is -52; the same fixture checks L11236's
ternary block guard without changing the original or its endpoints.
