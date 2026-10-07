---
name: research/models_computation/bounded_excess_fragments_l115/doors/refute_the_fragments
desc: |
  Walled door: the refutation program against the fragment family —
  independent brute-force and state-DP recounts, semantic raw-orbit
  sweeps in all four rigs, an actual-window attack on the block
  superset behind the (ii) certificates, exactness of the crossing
  J1, threshold extremality, and witness re-realization by
  independent bit-lifting. Every prong terminated in a
  re-derivation; the one delta found is the recorded j = 1
  ledger-base convention, not a defect. The program missed the
  clause (ii) defect over num/den > 2 that a later independent
  review found, since repaired.
tags: []
sources: []
status: walled
created: 2026-07-23T19:40:00Z
updated: 2026-10-07T21:08:44Z
---

# research/models_computation/bounded_excess_fragments_l115/doors/refute_the_fragments

[[research/models_computation/bounded_excess_fragments_l115/doors/_index|..]]

***

**Walled** (honest judgment: an adversarial program with
independent implementations terminated in re-derivations on every
prong; no walling theorem exists or is expected — the claim is
itself the theorem).

**The attack surface.** The claim's exposed edges and the designs
run against them:

- **Counting.** Independent brute-force enumeration of S_E(k),
  Shed_E(j), Esc_E(j) over all 2^k parity words (own nu from exact
  powers) at k <= 18, and an independent state DP at k <= 40, both
  against the certified tables — any mismatch refutes (i). All
  rows matched.
- **Semantics.** Raw-orbit recounts over all residues mod 2^k in
  all four rigs (m, b) — the class-level reading of (i) is an
  instance claim and a single class with a mismatched excess
  history refutes it. Matched at every row with j >= 2; the only
  delta is at j = 1, where a raw count of "words dipping at level
  1" gives 1 (the word "0") while the certificate records
  Shed_E(1) = 0 — the ledger-base convention (the cocycle starts
  at g_1, the level-1 death is the separate 1/2 term of the death
  ledger), recorded on the claim page's Conventions block. The
  anti-coverage argument uses only jump levels j > J1 = 18409.
- **The block superset.** The (ii) certificates quantify over the
  L+1 interval blocks of
  [[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]](i),
  not over actual windows. Two designs press this: membership
  (generate the actual driving word far out — m = 3 to level 3600,
  m = 5 to 1900 — and check every length-L window is in the block
  list) and column sums (compute truncated column sums over actual
  length-512 windows at hundreds of positions and check each lies
  inside the committed [mincol, maxcol]). A single violation
  refutes the certificates. None found.
- **The crossing.** P(18409) holds and P(18408) fails, re-verified
  both as the integer-cleared form and via exact rational
  comparison — J1 = 18409 is exact, not an estimate. The monotone
  step 19 * 500^2 > 20 * 483^2 is a single integer check.
- **Threshold extremality.** For every recorded (m, E) pair the
  certified rational is the extreme passing one: the next tighter
  threshold in the producer's ladder genuinely fails. This kills
  silent slack in the bracket table.
- **Witnesses.** The balanced ray's realizing classes recomputed
  by independent bit-lifting on the raw maps in all four rigs
  (matching at k = 40), and the all-ones escape levels recomputed
  from nu alone.

**Judgment.** The program found no soft spot at the shipped
horizons: the counting layer is verified three ways (matrix DP,
word enumeration, raw orbits), the window certificates survived an
attack on their quantification set, and the anti-coverage chain is
a finite sequence of exact integer inequalities each re-verified
independently. A refutation would need an error in the proof's
own steps, in
[[theory/models_computation/L497_m3_survival_growth_floor/_index|the L497
floor]] or
[[theory/models_computation/L498_m3_survival_upper_bound/_index|the L498
decay bound]] themselves (each tier 1 on its own graded
refutation-charge review) or a failure beyond the verified
horizons, which the all-k proofs close by induction, not sampling.

**What the program missed.** As of 2026-09-18 an independent
fresh-context refutation-charge review refuted clause (ii) as it
then stood, on its upper implication over num/den > 2 (witness
m = 3, L = 512, E = 2, num/den = 3, k = 1: the hypothesis holds,
while S_2(1) = 1 > 3 (2/3)^512); the prongs above tested only the
recorded cells, all at num/den <= 2. The clause now quantifies the upper implication over
1 < num/den <= 2, which every certified cell satisfies. No record
of this program is retained in this repository: it is research
narrative and warrants no tier. As of 2026-10-07 L115 reads tier 0:
the governing grade of its fourth refutation-charge review,
[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/_index|evidence/verify/refutation_review_4/]],
found one clause of the repaired statement refuted as stated and
asserted no tier.
