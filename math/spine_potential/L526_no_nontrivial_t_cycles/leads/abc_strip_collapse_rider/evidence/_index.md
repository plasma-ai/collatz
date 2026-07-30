---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/abc_strip_collapse_rider/evidence
desc: |
  Exact radical identity rad(2^A 3^K |Delta|) = 6 rad(|Delta|) on all
  360 signed triples in the A <= 24, K <= 15 box; tenth-power-exact
  strip comparisons for the eta-reparameterized bound; the twin
  fixture (minus-orientation cell (2,3) with |Delta| = 1, T = 9,
  minimum 5 — inhabited, not violated); illustrative-constant floor
  compositions showing the excluded range collapses without an
  explicit constant; and the 542-line primary-source scope audit of
  the one refereed abc-to-Collatz conditional.
tags: []
sources: []
created: 2026-07-30T03:28:07Z
updated: 2026-07-30T03:32:21Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/abc_strip_collapse_rider/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/abc_strip_collapse_rider/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/abc_strip_collapse_rider/evidence/literature_note|literature_note]]: Scope audit of the refereed abc-to-Collatz conditional against its
primary TeX source: the theorem covers the all-but-one-odd
finite-sequence stratum with a non-effective cutoff and does not
state the all-cell strip inequality.

[[spine_potential/L526_no_nontrivial_t_cycles/leads/abc_strip_collapse_rider/evidence/output.txt|output.txt]]: The run's recorded output: 360/360 radical identities exact, all
strip implications exact, twin fixture reproduced, illustrative
kill ranges (K <= 406 at c = 1/100 with the 2^71 floor; empty at
c = 10^-100).

[[spine_potential/L526_no_nontrivial_t_cycles/leads/abc_strip_collapse_rider/evidence/probe.py|probe.py]]: Exact-arithmetic check of the radical identity on every signed
triple in the declared box, the eta-reparameterized implication
from lower bound to strip by exact tenth-power comparison, the
twin fixture, and the floor-composition ranges at declared
constants.

[[spine_potential/L526_no_nontrivial_t_cycles/leads/abc_strip_collapse_rider/evidence/proof_audit|proof_audit]]: The frozen formulation of the strip lemma, the correct abc quality
reparameterization, the floor premise held as a separately named
conditional input, and the audit trail of each derivation step.

***

What this folder establishes: the radical identity behind the strip lemma is
exact on every signed triple in the declared box (360/360), the
eta-reparameterized implication from the abc lower bound to the strip
collapse holds by exact tenth-power comparison at every checked instance,
and the twin fixture reproduces the minus-orientation cell (2, 3) with
|Delta| = 1, T = 9 and minimum 5 — the abc-permitted configuration is
inhabited on the minus sign, certifying the shrinkage-only reading. The
floor compositions at declared illustrative constants show the excluded
K-range collapsing as the constant shrinks, which is the ineffectivity fence
in numbers. Rerunning probe.py regenerates output.txt; committed outputs
carry no evidentiary weight on their own.
