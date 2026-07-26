---
name: g2_divergence/c2/L15_congruence_counting_class/evidence
desc: |
  Machine evidence for L15: backward step structure and level-k
  residue edges vs brute-force integer preimages (both signs), the
  primitive-root anchor fact, the Step-2 word reduction on true tree
  data, the exhaustive level-1 emptiness sweep, and the full
  certificate table re-derived by Bellman iteration and verified by
  exact rational comparison. Exact arithmetic; ~0.3 s quick, ~1.5 s
  full.
tags: []
sources: []
created: 2026-07-23T20:12:05Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/c2/L15_congruence_counting_class/evidence

[[g2_divergence/c2/L15_congruence_counting_class/_index|..]]

[[g2_divergence/c2/L15_congruence_counting_class/evidence/main.py|main.py]]:
Exact-integer/Fraction checks of the backward-step and level-k residue-edge
lemmas against brute-force integer preimages at both signs, 2 as a primitive
root mod 3^k, the Step-2 word reduction on true tree data, level-1 certificate
emptiness by exhaustive search, and the Bellman certificate table at k = 2..4
re-verified term by term with the exact r^q >= beta^p truncation comparisons.
`--quick` ~0.3 s; full ~1.5 s (the m < 200000 sweep).

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.3 s, full ~1.5 s) checks, in order: the backward
step lemma against brute-force preimages of every m < 200000, both
signs; the level-3^k edge relation against actual integer children,
k <= 4, both signs, including that the realized child classes are
exactly the 3 predicted lifts; that 2 is a primitive root mod 3^k for
k <= 8 (the anchor fact of the soundness proof's Step 1); the
exhaustive level-1 emptiness sweep (max min-ratio exactly 1 over
c in [0, 3]^3, e, o <= 6); the certificate table at the witness
compositions (Bellman iteration, term-by-term re-verification,
bit-identical r both signs, exact truncation and r^q >= beta^p
comparisons for every row); and the Step-2 word reduction on
tree_eps(1) data (endpoint distinctness, size bounds, and the
per-element N_c >= W_c induction), both signs, at small compositions
and -- in full mode -- at the k = 2 witness composition (12, 3)
itself, so the reduction is exercised at the composition the table
row actually uses.
