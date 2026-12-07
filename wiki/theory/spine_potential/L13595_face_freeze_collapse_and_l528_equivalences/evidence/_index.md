---
name: theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/evidence
desc: |
  Exact integer and rational checks for L13595: telescoping step product,
  multiplicative base-invariance of tameness, pd-anchor recurrence,
  clearance bound Q_u <= 5 a_u, and uniform tameness of eventually
  periodic orbits on n = 1..200 (n = 1..50 under --quick).
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/evidence

[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|..]]

[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/evidence/main.py
uv run --no-sync python wiki/theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/evidence/main.py --quick
```

## What is checked

Using exact integer and `fractions.Fraction` arithmetic (no floating
point), [main.py](main.py) verifies on every positive integer orbit
`n = 1..200` (`n = 1..50` with `--quick`):

- **Telescoping step product:** exact equality of
  `x_(r+L)` with `x_r * 3^(O_r(L)) / 2^L * prod_(odd) (1 + 1/(3 x_t))`
  from Lemma 0 / clause (a).
- **Exact multiplicative base-invariance:** `3^(O(r+L)) / 2^(r+L) == (3^(O_r(L)) / 2^L) * (3^(O(r)) / 2^r)` across orbit windows.
- **pd-anchor recurrence and clearance bound:** existence of pd anchors
  with `Q_u <= 5 a_u` (computed over a certified periodic horizon where
  every tail score lies strictly below the attained suffix maximum).
- **Eventually periodic properties (clause (b)):** `3^(O_cyc) < 2^P`,
  uniform tameness `3^(O(t))/2^t <= max_(0 <= s < k_0 + P) 3^(O(s))/2^s`
  on `T_(0,W_0) = Z_(>=1)`, and cyclic pd anchors witnessing `H2`,
  `Bdd`, and `ACT_(C^(i))` (`i = 1, 2, 3`).

## What is not checked

Finite orbit checks do not establish `L683` (`FLOOR`), `L527`, or `L528`,
and do not test divergent orbits; the logical equivalences across all
positive integers are established by the written proof.
