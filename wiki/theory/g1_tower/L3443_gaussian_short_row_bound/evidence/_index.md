---
name: theory/g1_tower/L3443_gaussian_short_row_bound/evidence
desc: Exact actual-image, full-index control, shifted-pair and original-bank window tests.
tags: []
sources: []
created: 2026-10-26T23:45:00Z
updated: 2026-10-27T00:03:55Z
---

# theory/g1_tower/L3443_gaussian_short_row_bound/evidence

[[theory/g1_tower/L3443_gaussian_short_row_bound/_index|..]]

[[theory/g1_tower/L3443_gaussian_short_row_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3443_gaussian_short_row_bound/evidence/main.py
```

The driver reconstructs all inputs using exact integers, rational numbers and
python-flint. It imports the retained L3442 Gaussian formulas and the L3440
character minimizer under the short-coset research evidence owner. It checks
actual three-pairing images at N=3,4,6,8,12, m=2N, including unimodular HNF
witnesses, the full odd index, first-row bounds, original-bank errors and
matching-full-index bank-one controls. Shift tests use N=3,4,6, m=3N and
s=-N,N,2N, including all three pairings and both coordinates.

The related repair checks reconstruct common contents at N=3,4,6,8, bilateral
cutoffs 2,4,8, the bounded-character rational example, and original-bank affine
windows starting at s=1,2,4 with n=10s. These support the research account,
not a cofinal escaping-height conclusion. The run takes seconds on ordinary
hardware. The optional standard quick flag leaves these modest grids intact.
No saved output or private path is read. Failures remain failures under
`python -O`. These are author checks, not independent review.
