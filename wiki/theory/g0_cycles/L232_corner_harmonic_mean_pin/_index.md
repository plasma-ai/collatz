---
name: theory/g0_cycles/L232_corner_harmonic_mean_pin
desc: |
  L232 (composite C3, harmonic-mean pin / forced spread): at the
  corner cell (q', p') over the C2 floor, Sum 1/x_i over the odd
  elements lies in (3 Lambda(q'), 3 Lambda(q') (1 + 2^-73)), pinning
  the harmonic mean to 7.700928e41 = 2^139.14; hence the maximal
  element is >= 2^139.14. With L229's window the minimal element sits
  below 2^73.87, so any hypothetical 92-cycle at the corner spans at
  least 65 bits internally. Proved; map: shortcut C.
tags: []
sources: []
id: L232
statement: |
  Composite C3 (harmonic-mean pin / forced spread at the corner). Map
  convention: the shortcut map C(n) = n/2 (n even), (3n+1)/2 (n odd).
  For any hypothetical cycle at the corner cell (K, A) = (q', p') =
  (205632218873398596256, 325919355854421968365) with all elements
  > X0 = 2^71 - 1 (conditionality: the corner cell + the C2 floor pin
  ONLY), the reciprocal sum over the K odd elements x_i satisfies
  Sum_{i=1}^{K} 1/x_i in (3 Lambda(q'), 3 Lambda(q') (1 + 2^-73)),
  where Lambda(q') = p' ln 2 - q' ln 3. Hence the harmonic mean
  H = K/(Sum 1/x_i) of the odd elements is pinned to q'/(3 Lambda(q'))
  = 7.700928e41 = 2^139.14 at relative width 2^-73, and the cycle's
  maximal element is >= H > H_min > 7.70092775e41 > 2^139.14 (harmonic
  mean <= max; a strict lower bound prints rounded down). Spread
  clause (adds the window conditionality of
  L229): the minimal element sits below the window's upper end
  1.723356e22 < 2^73.87, so the cycle spans at least 65 bits
  internally (max/min > 2^65). [map: shortcut C]
status: proved
tier: 0
depends_on: [L229]
created: 2026-07-23T17:45:00Z
updated: 2026-10-07T20:18:26Z
---

# theory/g0_cycles/L232_corner_harmonic_mean_pin

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L232_corner_harmonic_mean_pin/_proof|_proof]]: Proof of L232 (composite C3): the ledger identity Lambda(q') =
Sum ln(1 + 1/(3 x_i)) squeezed by ln(1+t) < t and ln(1+t) > t - t^2/2
pins Sum 1/x_i in (3L, 3L(1 + 2^-73)) at the corner over the C2 floor
(0.51/(3(X0+1)) = 7.200e-23 <= 2^-73); harmonic mean 7.700928e41,
maximal element > 2^139.14; with L229's window, >= 65 bits of
internal spread.

[[theory/g0_cycles/L232_corner_harmonic_mean_pin/evidence/_index|evidence/]]: Machine evidence for L232: the pin's certified enclosures (Lambda(q')
> 0, the F1 slack 7.200e-23 <= 2^-73, the pin 7.700928e41 and floor
H_min > 7.70092775e41 (rounded down) > 2^139.14, the 65-bit spread
against the
window end), and the twin gate on exact rationals (17-cycle harmonic
mean 35.75, mirrored ledger identity 2^11/3^7 zero-width, mirrored
enclosure admits; Lemma 1/1' identities on the trivial and all three
twin cycles).

***

**Significance.** L232 turns the corner cell's exactly computed margin
Lambda(q') into a size statement about any hypothetical cycle living
there: the odd elements' harmonic mean is pinned to twenty orders of
magnitude above the verified floor (2^139.14 against a floor of
2^71 - 1), so some element is astronomically large, and — with the
window of [[theory/g0_cycles/L229_w92_window/_index|L229]] bounding the
minimum — the cycle must span at least 65 bits internally. Together
with the both-signs duty
([[theory/g0_cycles/L231_corner_both_signs_duty/_index|L231]]) it is the
corner sign structure any closing argument must respect, and a pin of
the sharpened residue target recorded on L229's
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|m92_residue]]
door.

**Conditionality.** The pin clause consumes the corner cell and the C2
floor pin (the verified floor X0 = 2^71 - 1, computational provenance)
ONLY — no ceiling, ladder, or width input: at the fixed cell the
margin Lambda(q') is an exactly computed number, and the enclosure is
elementary calculus on the ledger identity. The spread clause adds
exactly the conditionality of L229's window (C7, C8, Theorem 21' — via
that claim). `depends_on` is [L229] for the spread clause alone; the
composite corollary L231 is consumed NOWHERE in the proof — the label
"composite C2" on that claim is a historical name, distinct from the
C2 floor pin this claim consumes, and a dependency edge from the pin
to L231 would be false (the two corner composites are siblings, both
children of the pinned cell).

**How to verify.** Re-derive the proof from [_proof.md](_proof.md): the
ledger identity, the two-sided squeeze, the pin, and the spread
arithmetic. Then run the machine leg: `python3 evidence/main.py`
(~0.5 s, BITS = 500; `--bits 700` for the stability rerun). The
evidence certifies the pin's enclosures (Lambda(q') > 0 inside
[8.900755224e-23, 8.900755225e-23], the slack 0.51/(3(X0+1)) =
7.200e-23 <= 2^-73 = 1.059e-22, the pin and floor prints, H_min >
2^139.14, the 65-bit spread against the window end 1.723356e22 <
2^73.87) and the twin gate on exact rationals (nothing is excluded on
the 3n-1 twin: the 17-cycle's harmonic mean 35.75 reproduces from
Sum 1/x = 7708366599/39367553225, the mirrored ledger identity
prod(1 - 1/(3 x_i)) = 2^11/3^7 holds with zero enclosure width, the
mirrored enclosure admits the cycle, and the Lemma 1/1' identities
hold exactly on the trivial cycle and all three twin cycles).

**Standing.** Proved; the proof is [_proof.md](_proof.md) and the
machine leg is green at both precisions. The pin is a size constraint,
not a count reduction: it removes no otherwise-realizable word. The
window's upper end used by the spread clause equals X* + 1 up to the
print's rounding, where X* is the closing floor price recorded on L230,
the w92 closing price claim — the spread clause reads only L229's stated
window, so its dependency set is exactly L229's. On the 3n-1 twin the
mirrored machinery realizes rather than excludes: the identity finds the
realized cycles' harmonic means exactly. Author-recorded (tier 0): no
independent verification record (revision, scope, verdict) is retained
under `evidence/verify/`; the standing rests on the proof and evidence
named here.

**Literature.** [[../library/barina_2025_improved_verification_limit/_index|The
Barina 2025 card grounds the C2 floor pin the pin clause consumes]]
(Section 6 with Table 10, dated 2025-01-15: every positive start below
2^71 reaches 1; computation not rerun; the 2020 report, coverage below
2^68, does not supply this floor) -- its only non-claim input; every
other quantity at the fixed cell is an exactly computed number.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the second corner corollary of the W92* crown: the
harmonic-mean pin forcing at least 65 bits of internal spread on any
hypothetical corner cycle]].

## Roadmap

The mathematics is closed; a size pin at the fixed corner cell, consumed
by the (M92+) target rather than extended here. The open item is the
independent verification record.

- [x] Proved (pin clause: corner cell + C2 floor pin only; spread
  clause: exactly L229's window conditionality).
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [x] Evidence green at both precisions, including the twin gate on
  exact rationals — the mirrored machinery admits every realized 3n-1
  cycle.
