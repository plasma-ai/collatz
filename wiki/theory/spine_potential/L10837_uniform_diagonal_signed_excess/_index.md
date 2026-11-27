---
name: theory/spine_potential/L10837_uniform_diagonal_signed_excess
desc: "A uniform original-band price for actual signed exterior excess is an open sufficient estimate."
tags: []
sources: []
id: L10837
statement: |
  With the exact laws, V_K, phi and delta_(K,g) of L10836,
  there exist an integer H0>=1 and C<infinity such that
  sup_(n>=0) sum_(0<=g<n)delta_(K,g)<=C V_K for every K>=0.
  Each law keeps every original v(m)^p and every actual future; no fresh
  residue-complete law is substituted after transport.
status: open
depends_on: [L10836]
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10837_uniform_diagonal_signed_excess

[[theory/spine_potential/_index|..]]

***

**Standing.** Open; no uniform source-charge estimate is proved.

**Dependency roles.** [[theory/spine_potential/L10836_diagonal_source_charge_identities/_index|L10836 defines the signed quantity and proves its sufficient consumer]].

**Significance.** The [[research/spine_potential/late_source_green/diagonal_charge/_index|diagonal source-charge sketch]] states the conditional route to L529 and its remaining arithmetic gap.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py
```

Finite checks prove no uniform estimate and confer no independent tier.

## Roadmap

The uniform bound remains open. Preserve actual ancestry while charging the signed excess; a larger source census alone does not establish it.
