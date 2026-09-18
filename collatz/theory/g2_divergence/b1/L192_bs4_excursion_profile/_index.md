---
name: theory/g2_divergence/b1/L192_bs4_excursion_profile
desc: |
  L192 (extremal regime-I excursion profile): the corridor of
  L189(2) read as a kill-only instrument -- every divergent positive
  Syracuse orbit must satisfy max_{j<p} R_j > p^(5/6)/((4947/1000)
  x_0) at every p, a running max against a growing curve, so record
  excursions must recur at multiplicative cadence forever. A
  NECESSARY pre-gate for any described divergence candidate: it is
  sign-blind by shape and can only kill, never admit. Proved;
  map: Syr.
tags: []
sources: []
id: L192
statement: |
  Syracuse map on odd positive integers: Syr(n) = (3n + 1)/2^{v(n)}
  with v(n) = v_2(3n + 1); along the orbit x_0, x_1, ... write v_j
  for the j-th block valuation, e_j = v_0 + ... + v_{j-1} (e_0 = 0),
  and R_j = 3^j/2^{e_j} = 6^{D_j} (exact rational; the D_j display
  is never used as a real number -- every load-bearing comparison is
  between rationals by integer cross-multiplication). Every
  divergent positive Syracuse orbit satisfies, for EVERY p >= 1,
  the excursion demand max_{j<p} R_j > p^(5/6)/((4947/1000) x_0),
  display: sup_{j<p} D_j >= (5/6) log_6 p - log_6(4.947 x_0). The
  demand is a running max against a growing curve: within any block
  window [p, lambda p] (lambda > 1) the demanded max multiplies by
  lambda^(5/6), so new record excursions must keep arriving at
  multiplicative cadence, forever. Scope: this is a NECESSARY
  condition on divergent positive Syracuse orbits only -- the
  demand-curve shape is stated on R_j, which exists for every
  (a, b) block map, so satisfying the demand admits nothing.
  [map: Syr]
status: proved
tier: 0
depends_on:
  - L189
created: 2026-07-23T21:41:19Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L192_bs4_excursion_profile

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L192_bs4_excursion_profile/_proof|_proof]]: Proof of L192 (extremal regime-I excursion profile): a two-line
extraction from L189's corridor part (2) -- the demand inequality
is that theorem's conclusion verbatim, and the multiplicative
cadence is the elementary scaling of the curve p^(5/6).

[[theory/g2_divergence/b1/L192_bs4_excursion_profile/evidence/_index|evidence/]]: Machine evidence for L192: every T(p) demand-table cell certified
as an enclosure of (1000/4947) p^(5/6) by integer
cross-multiplication, the cadence constants 10^(5/6) and 6^(5/6)
as enclosures with the exact slope identity (T(6p)/T(p))^6 = 6^5,
the worked kill index p*(703, 3) = 11,243,492 (minimality +
assembled contradiction + seed monotonicity), and the 27-orbit
anchor sanity (max ratio exactly 3^32/2^44, clearing the weak
p = 41 demand). 9 checks, exact arithmetic, no floats.

***

**Significance.** This claim proves nothing beyond
[[theory/g2_divergence/b1/L189_regime1_window_discrepancy/_index|L189]] --
every constant is that theorem's, and [_proof.md](_proof.md) is a
two-line extraction from its corridor part (2). Its value is as an
INSTRUMENT: the corridor restated as a tabulated, checkable demand
curve that any described divergence candidate must exhibit, with
explicit constants and cadence. It is the divergence-side bar: a
candidate itinerary family, band, LP-feasible schedule, or
self-similar excursion pattern that fails the demand at ANY p is
dead, unconditionally.

## The bar

Every divergent positive Syracuse orbit satisfies, for EVERY p >= 1
(L189(2), certified form):

    max_{j<p} R_j  >  p^{5/6} / ((4947/1000) x_0),
    display:   sup_{j<p} D_j  >=  (5/6) log_6 p - log_6(4.947 x_0),

with the analytic-boundary constant 3 e^{1/2} = 4.94616... (certified
rational stand-in 4947/1000; relative slack < 1.7e-4). The demand is
a running max against a GROWING curve, so it recurs: within any block
window [p, lambda p] (lambda > 1) the demanded max multiplies by
lambda^{5/6} -- new record excursions must keep arriving at
multiplicative cadence, forever.

## The table

The x_0-normalized demand is T(p) = (1000/4947) p^{5/6}: the bar
reads max_{j<p} R_j * x_0 > T(p). The D-demand display is
(5/6) log_6 p - 0.8923 - log_6 x_0 (log_6 4.947 = 0.8923; subtract
log_6 x_0 = 1.8394 for x_0 = 27). Decimals are displays; the defining
inequality is the integer form of L189(2).

| p (blocks) | T(p) = demanded max R * x_0 | D-demand (x_0 = 1) | D-demand (x_0 = 27) |
| --- | --- | --- | --- |
| 10^2 | 9.383 | 1.250 | -0.590 |
| 10^3 | 63.92 | 2.320 | 0.481 |
| 10^4 | 435.5 | 3.391 | 1.552 |
| 10^5 | 2.967e3 | 4.462 | 2.623 |
| 10^6 | 2.021e4 | 5.533 | 3.694 |
| 10^8 | 9.383e5 | 7.675 | 5.836 |
| 10^10 | 4.355e7 | 9.817 | 7.977 |
| 10^12 | 2.021e9 | 11.959 | 10.119 |
| 10^15 | 6.392e11 | 15.171 | 13.332 |

**Cadence rows:** per decade of p the demand multiplies by
10^{5/6} = 6.8129 (D-demand +1.0709); per factor 6 of p, by
6^{5/6} = 4.4510 (D-demand +5/6 exactly -- the slope 5/6 is the
theorem's exponent). Anchor sanity: the 27 orbit's certified 41-block
max is R = 3^32/2^44 (~105.33, D ~ 2.60) against a demand of only
0.165 at p = 41 -- small-p demands are weak; the bar's teeth are
asymptotic.

## Use as a divergence-side bar

Any candidate that describes a divergent-orbit certificate must
EXHIBIT this profile: its described prefix-ratio running max must
dominate T(p)/x_0 at every p. Failing at ANY p is a kill (L189(2) is
unconditional on divergent positive orbits). Worked kill shapes: a
candidate confined to all-window |D| <= 3 with seed x_0 <= 703 dies
by block p* = 11,243,492 (exact-Fraction certificate in the machine
leg); any candidate whose excursion records grow slower than
p^{5/6}/(4.947 x_0) -- polylog records, or records at additive
rather than multiplicative cadence -- dies at the explicit crossing
index. The bar is checkable on finite certificate descriptions: it
needs only the candidate's claimed excursion profile, not its
realization.

**Honesty: kill-only, never admit.** Divergence is twin-agreeing
terrain -- the bar's SHAPE is stated on R_j, which exists for every
(a, b) block map; the +1-specific content of L189 enters through the
packing consumption, not through the demand curve's shape. A
sign-blind candidate can therefore satisfy the bar without being a
3n+1 object: the bar is a NECESSARY pre-gate only. It can only kill,
never admit; the all-ones anchor bar remains the admission test (the
anchor bar's home in the earlier record's five-door layout has no
rebuilt page; the pin stands plain-text at recorded standing). As a
declared elaboration beyond the rider of record: any admission test
must consume sign-specific structure the bar does not see.

**How to verify.** [_proof.md](_proof.md) is the two-line extraction
from L189(2). `evidence/main.py` certifies every T(p) cell of the
table as an enclosure by integer cross-multiplication, the two
cadence constants as enclosures with the slope exactness identity
(T(6p)/T(p))^6 = 6^5, the worked kill index p*(703, 3) = 11,243,492
with the assembled contradiction, and the anchor-sanity facts on the
27 orbit (max ratio 3^32/2^44, clearing the weak p = 41 demand).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L192 as the bad-set lane's kill-only instrument: L189's corridor
tabulated as the excursion demand every divergence candidate must
meet]].

**Standing.** Proved by extraction in [_proof.md](_proof.md): the bar
is L189(2) verbatim with the quantifier read as an instrument;
nothing new is proved. Author-recorded (tier 0): no independent
verification record (subject revision, paths, verdict, grade) is
retained under `evidence/verify/`; what is retained there is the
reviewer's display-audit harness, described below. This card
describes a fresh-context refutation review that matched the filed
page to the alias row (the demand inequality, the cadence content,
the necessary-only scope lifted into the statement, and the demand
table cell-for-cell against the page of record); verified the
two-line extraction against L189 -- whose review from the same round
is likewise described on its card without a retained record, so that
premise reads tier 0 too -- with no circularity; confirmed both
evidence modes green with mutation probes convicting red and fast;
and mounted an original attack recomputing ALL 27 table cells by a
different method, including the 18 D-demand display cells the
primary evidence does not certify, plus the cadence and log_6
display constants and the on-page slack claim (decided true at
1.691e-4) -- zero discrepancies. One rider-fidelity finding is
folded in: the verbatim-mandated honesty rider's closing clause (the
all-ones anchor bar as the admission test) is restored above, with
the filing author's abstraction kept as a declared elaboration. The
review's display-audit harness is retained verbatim under
[[theory/g2_divergence/b1/L192_bs4_excursion_profile/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Roadmap

The delivered bar, its certified table, and the described scrutiny
are folded into the standing prose. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none; the retained reviewer harness there is
  a leg, not a report.
- [ ] The admission side has no rebuilt page: the all-ones anchor
  bar -- the admission test the rider names -- stands plain-text at
  recorded standing.

**Next:**

1. Run the bar against described divergence candidates (band
   confinements, sub-p^(5/6) record schedules, LP-feasible or
   self-similar excursion patterns) -- a kill at any p is
   unconditional and checkable on the candidate's finite
   description.
2. Rebuild the all-ones anchor bar's page, so the admission test the
   honesty rider names stops standing plain-text.

## Research

Approaches and exploratory work concerning L192 are collected in
[[research/g2_divergence/b1/bs4_excursion_profile_l192/_index|its research collection]].
