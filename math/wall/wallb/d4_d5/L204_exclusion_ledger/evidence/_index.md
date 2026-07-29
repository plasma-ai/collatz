---
name: wall/wallb/d4_d5/L204_exclusion_ledger/evidence
desc: |
  Machine evidence for L204: word<->class bijection for all six
  (q, c) at K <= 12, killer-family replays at members ~2^186,
  realization-class enumerations, disjointness, the exact 36-row
  ledger with deep-tail costs, AP-tail positivity in natural and
  logarithmic form, the growing-threshold non-escape, general-q
  anchors with twin transport, and the Farkas sign facts.
tags: []
sources: []
created: 2026-07-24T02:20:26Z
updated: 2026-07-28T10:09:56Z
---

# wall/wallb/d4_d5/L204_exclusion_ledger/evidence

[[wall/wallb/d4_d5/L204_exclusion_ledger/_index|..]]

[[wall/wallb/d4_d5/L204_exclusion_ledger/evidence/main.py|main.py]]: Exact
integer/Fraction legs: bijection all six (q, c), family replays at ~2^186, class
enumerations, disjointness, the 36-row ledger, AP-tail positivity, the E_g
non-escape, general-q anchors with twin transport, Farkas signs; exit 0 iff all
checks pass.

[[wall/wallb/d4_d5/L204_exclusion_ledger/evidence/verify/_index|verify/]]:
Adopted keeper harness from the fresh-context whole-row
verification of L204 (charged to refute; verdict
refuted-as-stated): the compound EVEN3X1 slice is one class mod
2^(t+3) with union density 2^-(t_min+2) against the displayed
figures, which the z-parameter set carries; plus the
surviving-clause attacks (four-family ledger, robustness,
frontier) and the author-evidence rerun. Exit 0 = all legs pass,
including the checks encoding the refutation.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.2 s, full ~0.6 s) checks, in order: the vendored
word calculus verified in-file -- the word<->class bijection by full
enumeration for all six (q, c) in {3, 5, 9} x {+-1} at sampled
k <= 12, and the window identity x_k 2^k = q^o x_0 + c_w on members
~2^180; the four killer-family replays at grid templates with members
~2^186 (words, exact nu2 profiles, anchor endpoint congruences);
realization-class identities and the K = 1 compound EVEN3X1 slice and
union by full enumeration at small depth; disjointness both
structurally at grid scale and by full four-union enumeration on a
window; the exact 36-row ledger (per-family densities, the closed
form d_total = 2^-(K+m+6)(2 + 2^(1-K)), deep-tail positivity and
decrease), with the table written to `output/ledger_summary.md`
(courtesy snapshot, zero evidentiary weight); AP-tail positivity
instances (exact counts, logarithmic mass, interval band); the
growing-threshold non-escape (exact per-dyadic-block AP counts for
the E_g density, bounded prefix vs surviving tail per layer);
general-q anchors at q in {3, 5, 9} with the twin transport and
matched layer densities; and the Farkas combination sign facts by
integer power comparison. Full mode widens the bijection sample to
k = 12, the family grid to five templates, and the AP-tail and
disjointness enumerations.
