---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps
desc: |
  Open route: one-sided order-statistic gaps of the carry spectrum at
  the actual multiples x·Delta — the oriented full-modulus comparison
  the p-adic depth wall leaves as sole survivor. Kill condition
  answered negatively at toys: near-target windows are nowhere
  A-independent, x-blind, or rank-determined — an (A, |Delta|)-
  addressed anchor-free shape plus the target's displacement in its
  rank gap. Posed: a one-sided near-target gap bound that never
  evaluates membership.
tags: []
sources: []
status: open
created: 2026-07-31T16:20:00Z
updated: 2026-07-31T16:59:54Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps

[[spine_potential/L526_no_nontrivial_t_cycles/routes/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/carry_spectrum_order_gaps/evidence/_index|evidence/]]: Exact probes for the carry-spectrum order-gap route. probe.py:
exhaustive spectrum census at A <= 11 with L371(ii) bottom controls.
deep_probe.py: K <= 20 rigidity and valuation-decoder target scans.
falsifier_probe.py: the kill-condition battery — 78 cells with
3 <= K < A <= 15, A-independence / phase-blindness / rank-locality
tests, (7,11) twin control. falsifier_audit.py: the anchor
decomposition (run falsifier_probe.py first). All exit 0 from this
location; logs end PROBE_OK / AUDIT_OK.

***

**Status: open.** Tier-0 throughout. The route reads the corner
containment demand as an order-statistic question about the carry
spectrum — the sorted multiset C(A,K) = {S(w) : w a K-in-A word} — in
a neighborhood of the actual multiples x·Delta of the full modulus,
and asks for a ONE-SIDED gap bound there.

## Mechanism

Via L2 (tier 2, read live from `math/lemmas.md`) a cycle at cell
(K, A) is exactly a word w with S(w) = x·Delta for an admissible x, so
the containment demand is: no element of the spectrum equals any
admissible target. Order the spectrum; for each target x·Delta define
its two one-sided gaps — the distances to the nearest spectrum
elements above and below. Containment holds at a target if and only if
both gaps of the half-open kind are nonzero; a proved LOWER bound on
the upper-gap order statistic near the targets, uniform over the
corner window's admissible x (window rows L371/L369, tier 1, at their
stated hypotheses), is an oriented comparison at the full modulus in
exactly the sense the corner_window door's p-adic depth wall leaves
open: no absolute values (the gap is signed one-sided data at the
literal phase), no p-adic decode of the pivot.

## What is verified at toys (evidence/, re-run from this location)

- Exhaustive spectra at all cells with A <= 11 (35–330 elements) pass
  every L371(ii) bottom control exactly: the only values <= 3^K are
  3^K − 2^K and 3^K − 2^(K−1), 3^K itself is absent, and the first
  value above is 3^K + 2^(K−2) (`evidence/probe.py`,
  `evidence/run.log`).
- The bottom ladder is rigid: for every 3 <= K <= 20 at A = K + 5, the
  first seven offsets above 3^K, divided by 2^(K−3), are exactly
  2, 4, 10, 11, 19, 20, 22, and the entire 24-rung prefix is identical
  at (4,9) and (4,11) though the moduli are 431 and 1967
  (`evidence/deep_probe.py`, `evidence/deep_run.log`).
- The oriented signal exists and separates the completions at toys:
  actual targets thread the deeper spectrum with exact one-sided gaps
  (first target gaps 1 and 11 at modulus 431; 3 and 5 at modulus
  1967), and the inhabited 3n−1 twin (7,11) produces exactly 11 zero
  upper gaps at its 11 closure ranks — the twin duty answered
  positively: the statistic is a certificate shape, not a router.
- The kill condition is answered negatively on an exhaustive battery
  of all 78 cells with 3 <= K < A <= 15 (42 forward, 36 twin; 64,826
  spectrum words, 1,496 in-range targets, window 8 per side;
  `evidence/falsifier_probe.py`, summary
  `evidence/falsifier_report.md`): at fixed (K, x) the near-target
  offset vectors differ across A in all 657 comparisons — raw,
  divided exactly by the bottom ladder's normalizer 2^(K−3), and
  anchor-free (384/384 forward–forward, 48/48 twin–twin, 225/225
  cross-sign); all 46 cells admitting two full windows vary with x;
  the vector is not a function of insertion rank (47/47 same-cell and
  111/111 global same-rank groups heterogeneous; all 761 one-unit
  rank-preserving off-target controls change the vector). The twin
  control reproduces exactly its 11 zero upper gaps at
  x in {17, 25, 34, 37, 41, 55, 61, 68, 82, 91, 136}.
- The anchor decomposition (`evidence/falsifier_audit.py`, durable
  aggregates `evidence/falsifier_audit_results.json`): within a fixed
  cell and a fixed insertion-rank gap, the entire raw variation
  across targets is the uniform anchor translation — all 179 pairs in
  the 47 same-cell/same-rank groups differ by exactly one
  coordinatewise constant (the negative target displacement), with
  anchor-free shapes identical. The near-target datum is therefore
  two-layered: an anchor-free local SHAPE that consumes the cell
  address (A, |Delta|) at fixed (K, x), and a scalar displacement
  layer that carries the literal phase inside its rank gap.

## The named risk, stated against the route

The verified-rigid part of the spectrum is exactly the part that cannot
decide the containment: the bottom-ladder offsets are independent of
A, Delta, and the distinguished phase. The route's filed kill
condition — near-target statistics proving equally A-independent and
local — is answered NEGATIVELY on the exhaustive A <= 15 battery
above: the bottom-ladder rigidity does not extend to any tested
near-target window, on either completion. What survives as risk is
sharpened, in two parts. First, finite variation is not a formula:
the battery proves the near-target tables consume the cell address,
not that any non-enumerative mechanism reproduces them — the posed
sub-problem below is untouched. Second, the phase content within a
fixed rank gap is exactly the target's scalar displacement (the
anchor decomposition above), so an instrument that reads only a fixed
rank gap's interior re-derives the displacement tautologically; a
deciding bound must consume the shape layer's cell address AND the
displacement together, and phase-sensitivity claims that reduce to
the displacement alone are empty. Separately, per-candidate
membership at a genuine upper-convergent cell reverts to the
valuation decoder — set the next exponent to v_2 of the current
remainder and subtract — which at full depth is precisely the
p-adic/dynamics interface the corner_window door's seventh amendment
prices as enumeration (`doors/corner_window/padic_depth_wall.md`);
bounded forward scans through x <= 64, 256, 2048 at cells (5,8),
(41,65), (306,485) found no hits and recovered all 11 twin hits, with
failure depth varying in x (maxima 5, 19, 36 terms), so the target
interface does not collapse to a bottom-ladder formula.

## Posed sub-problem (the route's standing obligation)

Prove a one-sided lower bound on the upper-gap order statistic of the
carry spectrum in a neighborhood of the actual multiples x·Delta,
uniform over the corner window's admissible x, by a mechanism that
never evaluates per-candidate membership. First checkpoint: reproduce
the A <= 11 toy gap tables non-enumeratively — any proposed mechanism
must recover the recorded gaps without walking candidates. Kill
condition, checkable at toys: if near-target order statistics prove as
A-independent and local as the bottom ladder, the statistic carries no
cell-address information and the route dies. This condition is
answered negatively through A <= 15 (the battery above): the
statistic does carry cell-address information, in the two-layer form
the anchor decomposition names — a mechanism answering the checkpoint
must produce the (A, |Delta|)-addressed shape layer, not merely the
displacement layer.

## Adjacent in-tree strata, distinguished

The Ostrowski/three-distance stratum (L188, tier 1, with L46/L187) is
the ladder machinery below the strip; this route consumes its bottom
rungs only as controls — the object here is the near-target gap, which
those rows do not address. The unit-defect spectrum of
[[spine_potential/L526_no_nontrivial_t_cycles/routes/order_carrier_omission_path/_index|order_carrier_omission_path]]
is a different object (attainable defects of |S mod Delta|, not gap
order statistics at the multiples). The staircase spectrum window
carriers are L371/L369 (tier 1, read live).

## Lens, twin, fences

Translation-SENSITIVE by construction: the statistic anchors at
x·Delta and moves with the phase — never a magnitude or
translation-invariant summary (the relative_phase_wall's pre-filter is
answered, not evaded). Sign-site: the +1 enters as every carry
monomial of the spectrum's elements. Twin: answered positively above —
zero upper gaps exactly at the closure ranks. The pose bans the
valuation decoder and any invertible-small-modulus read (the p-adic
depth wall binds by construction); non-enumerative by pose (the
interval-cover and counting-saturation walls are engaged only if a
cover is built — none is); no carry form of S-degree <= 2 appears
(carry-collapse gate unengaged). L5/L118/L167 (tier 1): no real
relaxation, no local-blindness violation, no template conclusion — the
demand is an exact integer order statistic.
