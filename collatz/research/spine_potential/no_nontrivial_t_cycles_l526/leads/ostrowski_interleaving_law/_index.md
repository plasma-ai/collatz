---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/ostrowski_interleaving_law
desc: |
  Open lead: the carry spectrum as a two-scale twisted numeration
  system — C(A,K) = 2C(A−1,K) ⊎ (3^(K−1) + 2C(A−1,K−1)) — with the
  merge signature (stratum/level addresses of a near-target window)
  as the candidate address coordinate. The signature reproduces the
  committed two-layer aggregates. The continued-fraction addressing
  hypothesis is unprobed and ill-posed as stated: the needed
  CF-convergent-to-merge-comparison map is the refinement obligation.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T20:35:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/ostrowski_interleaving_law

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Status: open.** Tier-0 throughout. The idea: the sorted carry
spectrum is the value order of a two-scale affine iterated system —
the exact stratification identity (derived independently by three
survey angles, hand-verified at toys)

    C(A,K) = 2·C(A−1,K) ⊎ (3^(K−1) + 2·C(A−1,K−1)),
    equivalently C(A,K) = ⊎_{c>=0} 2^c·(3^(K−1) + 2·C(A−1−c,K−1)),

so a near-target window is produced by MERGING recursive strata, and
the MERGE SIGNATURE — the sequence of stratum/level addresses
supplying each window element — is a candidate exact address
coordinate for the (A, |Delta|)-consuming shape layer that the
carry-spectrum route's battery measured
([[research/spine_potential/no_nontrivial_t_cycles_l526/routes/carry_spectrum_order_gaps/_index|carry_spectrum_order_gaps]]).

## What survived (recorded measurements, tier 0)

Probed at the battery cells with an 8-per-side window generator that
never enumerates words:

- Same-rank consistency: merge signatures are identical within a cell
  across targets at fixed rank gap — 179/179 same-rank pairs — and
  distinct across A in all 657 cross-cell comparisons, reproducing
  from signatures alone the two-layer aggregates recorded durably in
  the route's L526 evidence file
  `collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/falsifier_audit_results.json`.
- Twin duty: the eleven (7,11) closure ranks emerge as exact
  rung-boundary hits of the merge (zero upper gap produced by the
  generator without any membership test), and the forward first
  targets appear as interior insertions with the committed gaps
  (1 and 11 at modulus 431; 3 and 5 at modulus 1967).

## What is NOT established, and the refinement obligation

The continued-fraction addressing hypothesis — that signature
differences between cells at fixed K localize at flip scales
predicted by the convergents of log2 3 interposed between the cells'
address data (sign changes of the stratum-boundary comparison
2^c·3^(K−1−l) vs 2^(c')·3^(K−1−l')) — is UNPROBED, and as originally
posed it is ill-posed: no exact map from CF convergents to merge
comparisons was specified, and a post-hoc correlation would violate
the hypothesis's own pre-registration discipline. The refinement that
re-opens the probe: define the CF-convergent → merge-comparison map
exactly, derive the predicted flip scales from CF data BEFORE looking
at spectra, and quantify (the pre-registered bar: > 90% of signature
differences at predicted scales across all 657 comparisons). A
separate recorded caveat: the corner-regime leg is non-vacuous only
past tiny cells — at (5,8) zero of the 8 in-range targets has a full
window — so any corner-regime reading starts at (41,65) or deeper.

## What would upgrade this lead

The named theoretical target is the K = 2 case: two-monomial spectra
3·2^(q_0) + 2^(q_1), where the merge signature should reduce exactly
to the three-distance theorem for log2 3 with an offset — a complete
proof there would be the first rank-twisted extension of the
three-distance genre on this structure and the induction template
for the band recursion. Any borrow from the published three-distance
/ Ostrowski shelf carries the standing re-proof obligation: the
four-currency exhaustion stands, so a borrowed spacing result must
name its currency and re-prove on the bespoke two-scale structure.

## Lens, twin, fences

Translation-sensitive: the window is anchored at the literal targets
x·|Delta| and the signature is read there (the relative_phase_wall's
pre-filter answered). Sign-site: the +1 enters through the carry
monomials of the spectrum elements the merge orders. Twin: exact
(rung-boundary hits at all eleven closure ranks). The generator never
evaluates per-candidate membership (no decoder; the p-adic depth wall
unengaged); no S-degree <= 2 carry form appears; no real relaxation,
no local-blindness violation, no template conclusion (L5/L118/L167,
tier 0, read live from `collatz/lemmas.md`).
