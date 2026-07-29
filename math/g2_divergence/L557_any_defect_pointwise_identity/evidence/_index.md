---
name: g2_divergence/L557_any_defect_pointwise_identity/evidence
desc: |
  Fresh exact-arithmetic checks for L557: affine sign-site,
  any-defect representative identity, factored units, one- and
  two-defect shapes, power-of-three conductor disjointness,
  subgroup index, and the uniform-alpha DIV coefficient.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-27T15:17:28Z
---

# g2_divergence/L557_any_defect_pointwise_identity/evidence

[[g2_divergence/L557_any_defect_pointwise_identity/_index|..]]

[[g2_divergence/L557_any_defect_pointwise_identity/evidence/main.py|main.py]]:
deterministic exact-arithmetic checks.

[[g2_divergence/L557_any_defect_pointwise_identity/evidence/verify/_index|verify/]]:
Independent second-route attack on the complete L557 any-defect identity row.

***

`main.py` uses Python integers and `Fraction` arithmetic through the shared
`tools.Checker` harness.  `Decimal` at 90-digit precision is used only for
redundant evaluations of the already proved logarithmic coefficient.  Default
mode checks two exhaustive any-defect grids, a deterministic off-grid sample,
the exact two-defect perturbation, the full small S-unit exponent box, unit
subgroups through modulus \(3^{10}\), and all expanding integer
\((\ell,\alpha)\)-pairs through \(\ell=120\).  Quick mode reduces these finite
ranges.

```sh
python evidence/main.py
python -O evidence/main.py
```

The script contains no Python `assert` statements; optimized mode therefore
executes the same checks.  Exit 0 means every stated finite check passes.  The
executable, not a saved transcript, is the evidence, and its finite ranges do
not prove the quantified theorem.
