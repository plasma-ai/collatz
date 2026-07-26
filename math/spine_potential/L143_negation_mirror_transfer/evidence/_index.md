---
name: spine_potential/L143_negation_mirror_transfer/evidence
desc: |
  Machine evidence for L143: the conjugacy identity on three
  maps, the parity-word correspondence with cross-sign cell
  determinism, the 3n-1 cycles and their mirror images, the
  b-blind transport tables with both verdicts realized, the
  falsifier orbit, mu data-level sanity, and three
  mutation-falsifiability probes. Exact integer and Fraction
  arithmetic; quick ~0.05 s, full ~0.2 s.
tags: []
sources: []
created: 2026-07-23T13:27:56Z
updated: 2026-07-23T15:48:05Z
---

# spine_potential/L143_negation_mirror_transfer/evidence

[[spine_potential/L143_negation_mirror_transfer/_index|..]]

[[spine_potential/L143_negation_mirror_transfer/evidence/main.py|main.py]]:
Seven standalone legs, exact arithmetic: conjugacy of the mirror with the cousin
step data, the parity-word correspondence with the cross-sign determinism lemma,
the realized 3n-1 falsifier cycles, the b-blind transport tables with
non-vacuity, mu involution/bijection sanity, and mutation controls; exit 0 iff
all checks pass.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.05 s, full ~0.2 s) checks, in order: the conjugacy
identity -T_{a,b}(-x) = T_{a,-b}(x), each parity branch determined as
an affine map from two points (proving the branch identity for all x
of that parity) and swept on (3, 1), (3, -1), (5, 1); the parity-word
correspondence,
pointwise (iterates and parities) and cell-exhaustive mod 2^k with
representatives of both signs (cross-sign cell determinism); the three
T-form 3n-1 cycles on Z_{>=1} and their negated members realized as
T-cycles on the negatives; the b-blind count-check transport tables
agreeing cell-for-cell under r -> -r with both verdicts realized; the
falsifier (the T'-orbit of 5 cycles {5, 7, 10}, never 1, and
T'(1) = 1); residue-negation bijectivity and involution (mu cell
sanity); and three mutation probes that must detect failure (a
b-reading check breaks table agreement, an unflipped mirror breaks the
word correspondence, the wrong-map falsifier reaches 1).
