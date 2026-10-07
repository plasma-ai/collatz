---
name: theory/g0_cycles/L238_wedge_census_pin
desc: |
  L238 (certified wedge census pin): the complete list of exponent
  pairs (K, A) available to an m-cycle above the floor X0 = 2^71 - 1
  is, for m = 92..105, exactly
  7/18/35/60/103/173/282/453/737/1187/1903/3044/4868/7795 cells --
  20,665 total, growth -> delta, the m = 92 row exactly seven -- by
  certified-complete enumeration (D1/D2-repaired), two
  implementations cell-for-cell. Conditional on the wedge's graded
  inputs, consumed as printed. Proved; map: shortcut C.
tags: []
sources: []
id: L238
statement: |
  Certified census of W(2^71 - 1) cross-sections (Route 4
  Proposition 4.7, re-certified). Map convention: the shortcut map
  C(n) = n/2 (n even), (3n+1)/2 (n odd). For a nontrivial cycle of C
  write K for its total odd steps, A for its total steps, m for its
  number of local minima, delta = log2(3), eta(K) =
  ceil(K delta) - K delta, and X0 = 2^71 - 1. Conditional on the
  wedge's own graded inputs, consumed as printed: the floor (every
  element of a nontrivial cycle exceeds X0; computational
  provenance), the ladder rows (m <= 100 -> K >= q_43 =
  205632218873398596256, 21'-certified at m = 92 and range-argued to
  100; 101 <= m <= 124 -> K >= q_41 = 77692117359936589403, printed
  row, not 21'-rerun -- L119 carries the m = 92 stall), the SdW
  Lemma-7 bands c_m, r_m with U(K, m) = m c_m 2^(-r_m K), and the
  ceiling K < 1.4784 m delta^m (upper end of the certified
  enclosure; the census is a deliberate superset near the ceiling).
  Then the complete list of exponent pairs (K, A = ceil(K delta))
  with Lambda(K) = eta(K) ln 2 < min(m/X0, U(K, m)) available to an
  m-cycle of C with minimum > X0 is, for m = 92..105, exactly
  7, 18, 35, 60, 103, 173, 282, 453, 737, 1187, 1903, 3044, 4868,
  7795 cells respectively -- 20,665 in total, growth ratio
  N(m+1)/N(m) -> delta^1 = 1.585 (the delta^m cell explosion is
  enumeration-certified: per-cell closure of the wedge is
  non-terminating without a size bound capping m). The m = 92 row is
  exactly seven cells, every K = q_43 plus a small combination of
  one-sided best approximants (upper-side convergent denominators
  q_37 = 4640282259296926456, q_39 = 27444133206411171953, q_41 of
  delta, and the lower-side q_40 = 50247984153525417450, which
  enters only in q_43+q_40+q_37): K = 205632218873398596256
  (q_43), 210272501132695522712 (q_43+q_37), 233076352079809768209
  (q_43+q_39 = 3 q_41), 237716634339106694665 (q_43+q_39+q_37),
  260520485286220940162 (q_43+q_40+q_37), 283324336233335185659
  (q_43+q_41), 287964618492632112115 (q_43+q_41+q_37), each paired
  with A = ceil(K delta) = 325919355854421968365,
  333274029228169241398, 369417277851379941798,
  376771951225127214831, 412915199848337915231,
  449058448471548615631, 456413121845295888664. Corner-cell
  constants (m = 92, K = q_43), certified enclosures: eta in
  [1.284107542e-22, 1.284107543e-22]; Lambda(q_43) = eta ln 2 in
  [8.900755224e-23, 8.900755225e-23] = 2^(-73.250); U(q_43, 92) in
  [1.23474e-13, 1.23475e-13]; c_92 in [0.30576362, 0.30576363];
  T_flip(92) = 2.987e20 (4 s.f.; all seven m = 92 census K's lie
  below it). This is a data pin: it certifies the exact shape of the
  wedge and removes no cells. [map: shortcut C]
status: proved
tier: 0
depends_on: [L119]
created: 2026-07-24T07:13:07Z
updated: 2026-10-07T22:39:44Z
---

# theory/g0_cycles/L238_wedge_census_pin

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L238_wedge_census_pin/_proof|_proof]]: Canonical proof of L238: the wedge frame consumed as printed; the
certified-complete enumeration (proxy grid, D1 fuzz-budget and D2
wraparound certificates, exact interval refilter); the
re-certification record (independent implementations
cell-for-cell, corner enclosures, T_flip(92) correction, gap
bars); the Lemma-4.5 n!-floor scoping with the padding remark;
disclosures.

[[theory/g0_cycles/L238_wedge_census_pin/evidence/_index|evidence/]]: Evidence for L238: both frozen census implementations re-run in
full inside output/ -- route4_exact.py (implementation #1,
D1/D2-repaired; regenerated census byte-identical to the pinned
sha256 of the artifact of record) and census_third.py
(implementation #3, independent code path; kill-test GREEN
banner) -- plus wrapper pins of the per-m counts, the 20,665
total, the seven exact m = 92 (K, A) pairs, and the U-band gap
bar. ~7-8 min; exit 0 = green.

***

## Significance

The census is the duty ledger of the m = 92 endgame: the complete,
exact list of exponent-pair cells the wedge leaves open above the
verified floor, m = 92..105. Everything that prices or kills cells
speaks against this list —
[[theory/g0_cycles/L374_m92_free_kills/_index|L374]] states its six
free kills and its ladder closures against the root-state cells
(k, N) at the spine exponent pairs (j q', j p') of this census, and
consumes the census as its duty ledger. The pin certifies two facts at once:
the exact content of each cross-section (down to the seven exact
(K, A) pairs at m = 92 and the corner-cell constants), and the
delta^m cell explosion — the survivor list is infinite in total, so
per-cell closure of the wedge cannot terminate without a size bound
capping m. It removes no cells: counts and kills are the consumers'
business.

The census cells sit at the junction of the cycle wedge and the
divergence-side economics: the g2_divergence area chapter frames the
same census content narratively (its wedge-census summary,
which names this list the target of any counting-door proposal);
this claim is the minted row that framing points to for any
proof-chain use.

## How to verify

Read `_proof.md`: the frame is consumed as printed (graded inputs
named in the statement), so the mathematical content to check is the
certified-complete enumeration (proxy grid, D1/D2 certificates,
exact refilter) and the elementary padding remark of the Lemma-4.5
appendix. Then run the machine leg: `python evidence/main.py`
(~7-8 min; `--quick` identical — the census is the registered object
and is not scalable). It re-runs implementation #1 in full and
checks the regenerated census artifact byte-identical to the pinned
sha256 of the artifact of record, then re-runs implementation #3
(independent code path) requiring its kill-test GREEN banner, and
independently re-pins the aggregates: per-m counts, the 20,665
total, the seven exact m = 92 (K, A) pairs of the statement, and the
U-band decision-gap bar > 1e-3.

## Standing

Proved at the stated conditionality, tier 0 (recorded by the filing
author; this tree has not independently verified it). The graded
inputs are consumed as printed and never upgraded: the floor is
computational provenance; the m <= 100 ladder rows ride the
21'-certified m = 92 stall ([[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]])
plus a range argument, while the 101..105 rows are printed-statement
grade only; the SdW Lemma-7 bands and the ceiling are printed
formulas evaluated as certified intervals. The ceiling uses the
conservative upper endpoint, so the census is a superset near the
ceiling — cells may die, none are missing. On 2026-10-07 the
statement's m = 92 gloss was corrected from calling q_37, q_39,
q_40, q_41 all upper-side denominators to naming q_37, q_39, q_41
upper-side and q_40 lower-side, per the continued fraction of delta
(p_40/q_40 = 79641170620168673833/50247984153525417450 < delta); the
seven K values are unchanged.

The enumeration itself is certified-complete mathematics: the D1
fuzz-budget certificate ties the proxy error to the spent window
enlargement, the D2 wraparound guard (largest-convergent
best-approximation bound, min ||K theta|| >= 5.75781e-25 over
K <= 2^79) excludes the false-negative channel, every row's Kmax is
asserted below the 2^79 quantifier range, and every filter decision
is an exact-interval certification with the U-band gap bar
2.895275e-03 > 1e-3 (the cor5-side minimum is structurally
~1/N_hits and is a disclosure, not a bar). Two independently coded
implementations agree cell-for-cell on all 14 rows; the corner
enclosures nest. Known warts are disclosed, not repaired:
implementation #1's `min_k` recursion depth is crash-not-wrong on
adversarial moduli it never meets on census inputs, and the frozen
upstream display conventions (up-rounded m/X0, the corrected
T_flip(92) parenthetical) are display-only. The Lemma-4.5 n!-floor
is honestly scoped: verbatim from ESS only at n = p-1, extended to
all n >= 4 by the elementary padding remark in `_proof.md`.

Consumers: [[theory/g0_cycles/L374_m92_free_kills/_index|L374]] (the kills
and ladder closures are stated against root-state cells (k, N) at the
spine exponent pairs of this census). The
g2_divergence chapter's counting-door narrative frames this same
content; the framing informs, this row supports.

**Literature.** Three shelf-held sources sit among the graded
inputs: [[../library/simons_de_weger_2010_mcycles_bounds/_index|the linear-forms
shelf's Simons-de Weger card grounds the Lemma-7 bands c_m, r_m and
the printed ceiling -- consumed as printed formulas evaluated as
certified intervals]] (this census, unlike the W92* chain, does
consume Lemma 7); [[../library/barina_2025_improved_verification_limit/_index|the Barina (2025)
card grounds the floor's computational provenance, its Section 6
coverage of every start below 2^71]]; and
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|the s-unit shelf's
Evertse-Schlickewei-Schmidt card grounds the Lemma-4.5 n!-floor,
consumed verbatim at n = p - 1 and extended by the elementary
padding remark]].

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter names this
claim as the carrier of the route-3 wedge-arrangement frame recorded
in its unexecuted reopenings, against which any reopening must be
minted afresh]].

## Roadmap

- [x] Proved at the stated conditionality: certified-complete
  enumeration (D1/D2-repaired), two independently coded
  implementations agreeing cell-for-cell on all 14 rows, evidence
  green with the regenerated census byte-identical to the artifact of
  record.
- [x] Known warts disclosed, not repaired: implementation #1's `min_k`
  recursion depth (crash-not-wrong off census inputs) and the frozen
  display-only conventions.
- [ ] Tier 0, recorded by the filing author — this tree has not
  independently verified the census, while
  [[theory/g0_cycles/L374_m92_free_kills/_index|L374]] already consumes it as
  its duty ledger.

**Next:**

1. Independent fresh-context adversarial verification of the
   enumeration — the census is load-bearing (L374 states its kills and
   ladder closures against root-state cells at its spine exponent
   pairs), so the tier-1 pass is due.
