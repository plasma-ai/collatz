---
name: theory/g0_cycles/L228_w92_width_kill
desc: |
  L228 (Theorem 5', the eight-ninths kill): the Theorem-21' width
  test at the Barina floor kills candidates 2-9 of the m = 92 Cor-5
  population at certified multiplicative margins 62.5x / 24.1x /
  87.8x / 48.0x / 8.2x / 71.9x / 32.15x / 56.06x; candidate 1 =
  (q', p') survives at 5.11x headroom (B1-only 4.758x) -- the corner
  cell is the unique survivor. Rows 8-9 die here Lemma-7-free.
  Proved; map: shortcut C.
tags: []
sources: []
id: L228
statement: |
  Theorem 5' (eight-ninths kill; certified). Map convention: the
  shortcut map C(n) = n/2 (n even), (3n+1)/2 (n odd). Conditional on,
  consumed as stated hypotheses: C2 (the verified floor
  X0 = 2^71 - 1; computational provenance), C7 (the SdW printed
  ceiling band), C8 (the 21'-certified ladder stall K >= q' -- L119),
  and Theorem 21' (L183): for an m-cycle with all elements
  > xbar > 765 at exponent pair (K, ceil(K delta)) and admissible
  window length m2, Lambda_K < W_rep/3 = B1/3 + wsum(K, m2), where
  wsum(K, m2) = Sum_{l=1}^{m2} 1/(2^{v_l} - 1),
  v_l = (l/m) K (delta - 1)/(delta^l - 1), B1/3 = 1/xbar for
  m2 = m - 1, with premise S(m2) log2((162/97) xbar) <= (m2/m) K,
  S(x) = (delta^x - 1)/(delta - 1). At m = 92, xbar = X0, m2 = 91 the
  premise holds at K = q' (certified: 1.9515e20 <= 2.0340e20) and at
  every candidate. The width test kills candidates 2-9 of L227's
  nine-candidate population -- Lambda_K exceeds W_rep/3 at certified
  multiplicative margins 62.5 / 24.1 / 87.8 / 48.0 / 8.2 / 71.9 /
  32.15 / 56.06 -- while candidate 1 = (q', p') survives:
  Lambda(q') = 8.9008e-23 < 4.5450e-22 = 1/X0 + wsum(q', 91), a
  5.11x headroom (B1-only 4.758x). The corner cell is the unique
  surviving exponent pair. All comparisons are certified enclosure
  separations; the margins are multiplicative factors, not bits.
  [map: shortcut C]
status: proved
tier: 1
depends_on: [L227, L119, L183]
created: 2026-07-23T16:55:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L228_w92_width_kill

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L228_w92_width_kill/_proof|_proof]]: Proof of L228 (Theorem 5'): the Theorem-21' width test as consumed, the
certified premise at m2 = 91 and floor X0, the nine-row kill table with
certified enclosure separations, and the survivor analysis at the corner
cell.

[[theory/g0_cycles/L228_w92_width_kill/evidence/_index|evidence/]]: Machine evidence for L228: the Theorem-21' premise certified at all
nine candidates with its printed endpoints, the full kill table
(Lambda_K and W_rep/3 to their printed digits, verdicts as
certified enclosure separations, the eight multiplicative kill
margins, both survivor headrooms), the dominant-term anatomy of
wsum(q', 91), and the twin kill-gate (the mirrored test admits all
three realized 3n-1 cycles at factors 2.5x-4.2x).

***

**Significance.** L228 is the kill step of the m = 92 endgame: of the
nine exponent pairs that
[[theory/g0_cycles/L227_w92_cor5_population/_index|L227]] proves are the only
candidates at
the verified floor, the Theorem-21' width test eliminates eight,
leaving the corner cell (q', p') = (205632218873398596256,
325919355854421968365) as the unique survivor. This is what makes the
m = 92 problem a one-cell problem -- the window theorem (L229) and
the closing price (L230) are statements about that single cell. The
kill is deliberately Lemma-7-free: candidates 8 and 9, which older
enumerations discarded through SdW Lemma 7's U-branch, die here by
direct width certification at margins 32.15x and 56.06x, so Lemma 7
is consumed nowhere in the package. The survivor's B1-only headroom
(certified 4.758x) is the same quantity, by the same formula, as the
ladder stall certificate's printed margin ("4.75x" at three digits)
-- the two computations meet at the same number from independent
implementations.

**Conditionality.** C2, C7, C8 enter through L227's population (the
list being tested);
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's Theorem 21', the
repaired Hercher width bound]] supplies the test itself, invoked at
floor xbar = X0 in its m2 = m - 1 branch. Its premise is not assumed: it
is certified at
K = q' (1.9515e20 <= 2.0340e20, a 4.2% margin in K) and directly at
each of the nine candidates. The margins of record are
multiplicative factors -- Lambda_K / (W_rep/3) -- not bit counts; a
historical unit slip in one frozen record was corrected to factors,
and the factors are what this page's evidence re-derives.

**How to verify.** Re-derive the statement against
[_proof.md](_proof.md): the width test as consumed, the premise
computation, the kill table with certified separations, and the
survivor analysis. Then run the machine leg:
`python3 evidence/main.py` (~1 s, BITS = 500; `--bits 700` for the
stability rerun). The evidence certifies the premise at all nine
candidates with its printed endpoints, every row's Lambda_K and
W_rep/3 = 1/X0 + wsum(K, 91) to their printed digits, every verdict
as a certified enclosure separation (a straddle raises instead of
guessing), the eight kill margins and both survivor headrooms, the
dominant-term anatomy (wsum(q', 91) = 3.0981e-23, v_91 = 74.77), and
the twin gate: the realized 3n-1 cycles sit below the xbar > 765
hypothesis, and the mirrored demonstration at their honest floors
admits all three at factors 2.5x-4.2x -- the mechanism excludes
nothing that exists.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the m = 92
endgame this kill step sits in: the population, the width kill, the
window, and the closing price as one chain]].

**Standing.** Proved; the proof is [_proof.md](_proof.md) and the
machine leg is green at both precisions. Holding at tier 1: an independent
fresh-context refutation review -- the full kill machinery recomputed
from the statement formulas alone (all eight channel margins, the premise
1.9515e20 < 2.0340e20, the 5.11x survivor and 4.758x B1-only headrooms),
premise monotonicity, exact Theorem-21' consumption, and hand-recomputed
twin widths -- failed to refute the claim. The claim consumes L227 (the
population under test),
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119's ladder-stall
certificate]] for C8 via the population's anchoring, and L183's
Theorem 21' as the test; C2 and C7 are non-claim corpus pins named in
the statement. What survives -- the corner cell at 5.11x
headroom -- is exactly the gap that L230 prices: the floor at which
the same test would kill candidate 1 is the closing price
X* = 17233559145553948757361. No record of that verification (revision,
scope, verdict) is retained in this repository; the tier rests on this
card's assertion until a record is filed under `evidence/verify/` or the
tier is revised.

**Literature.** The non-claim pins are shelf-grounded:
[[library/barina_2020_convergence_verification/_index|the cycles shelf's Barina card
grounds C2, the floor the width test invokes directly as
xbar = X0]], and
[[library/simons_de_weger_2010_mcycles_bounds/_index|the linear-forms shelf's
Simons-de Weger card grounds C7, which reaches this page only
through L227's population]].

## Roadmap

Closed -- nothing open; eight of nine candidates die at certified
margins, and the surviving corner cell belongs to L229 and L230.
