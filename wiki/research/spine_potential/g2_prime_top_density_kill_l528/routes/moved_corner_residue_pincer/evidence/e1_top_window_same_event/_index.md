---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e1_top_window_same_event
desc: |
  The repaired same-event leg: the five-way equivalence tying A1's
  top-window boundary (R_j = q_j - 1) to the EXACT wrap
  Gamma_j + 2^{-rho_j} in Z_{>0}, the impossibility of the strict
  tied event at every prefix, the one-block countermodel refuting the
  bare-existential sentence, and the rigidity corollary (the boundary
  recurs i.o. on a corner word only if Gamma_inf is a positive
  integer).
tags: []
sources: []
created: 2026-07-31T03:35:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e1_top_window_same_event

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e1_top_window_same_event/FORMULATION|FORMULATION]]: Formulation of the repaired same-event leg: the five-way
equivalence tying A1's top-window boundary R_j = q_j - 1 to the
exact wrap Gamma_j + 2^{-rho_j} in Z_{>0}, the lattice lemma
making the strict tied event impossible at every prefix, and the
one-block countermodel (d,g) = (2,1) refuting the bare-existential
sentence. Candidate proofs, tier 0; exact integer/Fraction
arithmetic.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e1_top_window_same_event/gamma_rigidity.py|gamma_rigidity.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e1_top_window_same_event/same_event_census.py|same_event_census.py]]: ...

***

Contents: `FORMULATION.md` (the five-way equivalence, the strict-event
impossibility, the countermodel, the rigidity corollary, and their
candidate proofs), `same_event_census.py`
(13,632 prefixes over three alphabets, witnesses printed, untied-g
mutation control; exit 0 = green), `gamma_rigidity.py` (zero
top-window events on four separator calibration words with `Gamma_inf`
far from `Z`; exit 0 = green), `assets/same_event_census.json` and
`assets/gamma_rigidity_prefixes.json` (retained finite census and prefix
data). The bare-existential
sentence this leg replaces is refuted by the exact one-block
countermodel `(d,g) = (2,1)` and must not be restored.

The Python scripts in this subdirectory are archived research probes with
no standalone `main.py` or `# evidence: entry` declaration and are not
invoked by the parent `evidence/main.py` or `collatz evidence`.
