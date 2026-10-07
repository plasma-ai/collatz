---
name: theory/g0_cycles/L227_w92_cor5_population
desc: |
  L227 (Theorem 4', the m = 92 Cor-5 population): under the stated
  hypotheses C2 (Barina floor X0 = 2^71 - 1), C7 (printed ceiling),
  C8 (ladder stall K >= q'), the Cor-5 wedge slice at m = 92 contains
  exactly nine integers K = m q_43 + n q_42; completeness via the
  unimodular convergent basis and a certified box scan. Lemma-7-free:
  rows 8-9 stay in the population and die under the width test
  (L228). Proved; map: shortcut C.
tags: []
sources: []
id: L227
statement: |
  Theorem 4' (exact Cor-5 population at m = 92; Lemma-7-free). Map
  convention: the shortcut map C(n) = n/2 (n even), (3n+1)/2 (n odd).
  For a 92-cycle of C write K for its total odd steps, A = K + L for
  its total steps, delta = log2(3), eps(K) = ceil(K delta) - K delta,
  q' = q_43 = 205632218873398596256 and q_42 = 127940101513462006853
  (continued-fraction convergent denominators of delta),
  X0 = 2^71 - 1 (the verified floor), theta_cor5 = 92/(X0 ln 2), and
  K_ceil(92) = 1.4784 * 92 * delta^92. Conditional on, consumed as
  stated hypotheses: C2 (every element of a nontrivial cycle exceeds
  X0; computational provenance), C7 (K < K_ceil(92), the SdW printed
  ceiling band), and C8 (K >= q' for any 92-cycle at floor X0, the
  21'-certified ladder stall -- L119). Then the Cor-5 wedge slice
  W92 = { K integer in [q', K_ceil(92)) : eps(K) < theta_cor5 }
  contains EXACTLY nine integers: K = m q_43 + n q_42 for (m, n) =
  (1,0), (6,-8), (3,-3), (8,-11), (5,-6), (2,-1), (7,-9), (4,-4),
  (6,-7), each paired with A = ceil(K delta). Completeness is proved
  by the unimodular convergent basis (q_43, p_43), (q_42, p_42)
  (certified Cramer bounds |m| <= 8.833 < 9, |n| <= 11.60 < 12) plus
  an exhaustive certified box scan over |m| <= 10, |n| <= 14. No
  statement directly invokes SdW Lemma 7 (C7 itself is proved in SdW
  v1.44 through Lemma 16, p. 13, whose proof uses Lemma 7). [map:
  shortcut C]
status: proved
tier: 0
depends_on: [L119]
created: 2026-07-23T16:50:00Z
updated: 2026-10-07T22:39:10Z
---

# theory/g0_cycles/L227_w92_cor5_population

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L227_w92_cor5_population/_proof|_proof]]: Proof of L227 (Theorem 4'): the block ledger (Lemma 1), the pinning
lemma (Lemma 3), and the completeness argument -- unimodular
convergent basis, certified Cramer bounds, exhaustive box scan --
yielding exactly nine integers in the m = 92 Cor-5 wedge slice.

[[theory/g0_cycles/L227_w92_cor5_population/evidence/_index|evidence/]]: Machine evidence for L227: the certified continued-fraction chain
of delta = log2(3) (term extraction, unimodularity, sign
alternation), the corner-cell pinning enclosures, the scan frame
(K_ceil(92), theta_cor5), the Cramer box bounds, the exhaustive
nine-row box scan with certified interval predicates, and the twin
pinning gate (the mirrored machinery admits all three realized
3n-1 cycles).

***

**Significance.** L227 is the population theorem of the m = 92
endgame: it reduces "any 92-cycle at the verified floor" to a finite,
explicit list of nine exponent pairs (K, A). Everything downstream in
the W92* package stands on this list -- the width test
([[theory/g0_cycles/L228_w92_width_kill/_index|L228]]) kills
eight of the nine, the window theorem (L229, the single-window
statement) pins the survivor, and the closing price (L230) prices the
remaining kill. The theorem is deliberately Lemma-7-free: the original
enumeration at this cell discarded two of the nine candidates by SdW's
Lemma 7 U-branch; here rows 8 and 9 stay in the population and die
later under the width test at certified margins, so no claim in this
package invokes Lemma 7 directly (the printed ceiling C7, consumed as a
stated hypothesis, is itself proved in the source through Lemma 7). The
sign anchor Lambda > 0 is likewise not
an input: it is a consequence of the block ledger (Lemma 1 in
[_proof.md](_proof.md)), so the population needs only the three named
pins.

**Conditionality.** C2, C7, C8 are consumed as stated hypotheses --
the theorem is rigorous mathematics given them. C2 (the Barina floor
X0 = 2^71 - 1) enters through theta_cor5; C7 (the SdW printed ceiling
band) caps the scan range; C8 (the 21'-certified ladder stall of
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]) anchors it from
below at q'. The enumeration itself -- the unimodular
basis, the Cramer bounds, the box scan, and the pinning Lemma 3 -- is
unconditional mathematics.

**How to verify.** Re-derive the statement against
[_proof.md](_proof.md): the block ledger (Lemma 1), the pinning lemma
(Lemma 3), the unimodular-basis completeness argument, and the box
scan. Then run the machine leg: `python3 evidence/main.py` (~0.5 s,
BITS = 500; `--bits 700` for the stability rerun). The evidence
certifies the continued-fraction chain of delta from scratch
(term extraction, unimodularity, sign alternation), the corner-cell
pinning enclosures (eps_43, eps_42, Lambda(q')), the scan frame
(K_ceil(92), theta_cor5), the Cramer box bounds, the exhaustive
nine-row scan with certified interval predicates (zero boundary hits
by construction: order predicates raise on straddle), and the twin
gate (the mirrored pinning admits the realized 3n-1 cycles at
(K, A) = (1, 1), (2, 3), (7, 11) -- nothing is excluded).

**Standing.** Proved; the proof is [_proof.md](_proof.md) and the
machine leg is green at both precisions. Every constant of record -- the
nine-row table with its (m, n) decompositions, eps(K) and Lambda_K
enclosures to every printed digit, the box bounds 8.833 and 11.60 --
reproduces from the certified chain. The claim consumes L119 (C8, the
ladder stall) as its only claim-shaped input; C2 and C7 are non-claim
corpus pins named in the statement. The width kill on rows 2-9 is
[[theory/g0_cycles/L228_w92_width_kill/_index|L228]]'s business, not
this page's: L227 asserts the population and nothing about survival.
Author-recorded (tier 0): no independent verification record (paths,
date, scope, verdict) is retained under `evidence/verify/`; the standing
rests on the proof and evidence named here. Disclosure (2026-10-07): the
statement's gloss "No statement consumes SdW Lemma 7" was corrected to
"No statement directly invokes SdW Lemma 7", with C7 named as proved
through Lemma 16 (SdW v1.44, p. 13), whose proof uses Lemma 7; the C2
literature link was moved from the 2020 Barina card, which reaches only
2^68, to the 2025 Barina source, whose Section 6 reports coverage below
2^71.

**Literature.** The two non-claim pins are shelf-grounded:
[[../library/barina_2025_improved_verification_limit/section_6|Barina's 2025
coverage below 2^71 grounds C2's computational provenance]] (Section 6
with Table 10: every positive start below 2^71 reaches 1; computation
not rerun; the 2020 Barina card covers only the range below 2^68 and
does not supply this floor), and
[[../library/simons_de_weger_2010_mcycles_bounds/_index|the linear-forms shelf's
Simons-de Weger card grounds C7, the printed ceiling band capping
the scan range]].

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the opening of the W92* endgame chain: the population
theorem that reduces m = 92 at the verified floor to nine explicit
exponent pairs]].

## Roadmap

The mathematics is closed; the population is proved Lemma-7-free at its
stated conditionality (C2/C7/C8), and survival is L228's business. The
open item is the independent verification record.

- [x] Proved at the stated conditionality (C2/C7/C8).
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [x] Evidence green at both precisions; every constant of record
  reproduces from the certified chain.
