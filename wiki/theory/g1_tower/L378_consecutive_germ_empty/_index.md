---
name: theory/g1_tower/L378_consecutive_germ_empty
desc: |
  L378 (consecutive germ face empty): on every positive T-orbit,
  consecutive deep points (v >= 2) never form a germ return
  (m' = m) — unconditional, elementary, zero Diophantine input;
  sharp at v >= 2; hence every nontrivial positive T-cycle has >= 2
  deep points. The long-range face is priced, not forbidden: the
  fenced quantum GRQ-R-F rides the page at rate X^{-1/2}. Proved;
  map: T.
tags: []
sources: []
id: L378
statement: |
  On every positive T-orbit (T(x) = (3x+1)/2 for odd x, x/2 for
  even; depth v(x) = v_2(x+1); mantissa m(x) = (x+1)/2^{v(x)}; a
  point is deep iff x is odd and v(x) >= 2), consecutive deep points
  never form a germ return: if x0 is deep and x' is the first deep
  point after it, their mantissas differ (m' != m). Unconditional —
  no acyclicity or distinct-values hypothesis, zero Diophantine
  input, all positive orbits. Sharp at v >= 2: the trivial cycle
  realizes m' = m between consecutive depth-1 points. Consequently
  the consecutive face of the germ-return surface is empty by
  theorem — 100 percent of consecutive deep re-anchoring moves the
  mantissa — and every nontrivial positive T-cycle has at least two
  deep points. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T19:28:30Z
---

# theory/g1_tower/L378_consecutive_germ_empty

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L378_consecutive_germ_empty/_proof|_proof]]: Proof of L378 (consecutive germ face empty): the depth-descent
adjacency at d >= 3, the depth-1 corridor from d = 2 starts, the
endpoint ceiling, the cycle balance bound k <= 2, the two exact
Diophantine kills, and the two-deep-points cycle corollary.

[[theory/g1_tower/L378_consecutive_germ_empty/evidence/_index|evidence/]]: Machine evidence for L378: exhaustive zero-law check over all deep
starts below 2^24, every structural proof step swept exactly, the
two Diophantine kill lanes, the threshold-w fixed-point scan, the
pair identity and germ-return drift floors on a deterministic
battery, and the direct fence check to q = 20000.

[[theory/g1_tower/L378_consecutive_germ_empty/fenced_quantum|fenced_quantum]]: The fenced quantum on the long-range germ face: the continued
fraction fence for log2(3) (kappa = 57 through 1e100) prices every
germ return's drift at Delta > 1/(57 o), forces window length
s > 2^145 above the height 2^295, and yields the re-anchoring rate
law |F| <= 18.14 E X^{-1/2} — a price, never a prohibition.

***

**Significance.** This is the one zero law on the germ-return
surface, and it is bought without Diophantine coin. The tower face of
G1 splits every re-anchoring event into the germ face (mantissa
repeats, m' = m) and the bank face (mantissa moves). Diophantine
inputs — irrationality-measure floors for log2(3) — can only *price*
germ returns (each costs drift Delta > 1/(57 o) inside the fence,
rate X^{-1/2} above height X), and that pricing genre provably cannot
reach a zero law against growing word lengths. The theorem takes the
one exit the obstruction leaves open: a positional, 2-adic reading of
the ledger C_W on the consecutive window, where the corridor
structure (one depth-2 start, a strictly decreasing = 1 mod 4 walk,
a cycle-balance kill) closes the face outright, for every orbit and
every mantissa, with no exhaustion and no fence. The division of
labor on the germ face is thereby exact: consecutive scale is empty
by theorem; long-range scale is priced by the fenced quantum. The
cycle corollary — every nontrivial positive T-cycle has at least two
deep points — is the statement's export to the cycles question.

**Pages.** [_proof.md](_proof.md) carries the corridor proof and the
cycle corollary. [fenced_quantum.md](fenced_quantum.md) carries what
governs the face the theorem leaves alive: the continued fraction
fence (kappa = 57 through 10^100), the fenced germ-return quantum
(new content from word length o = 6), the dip forcing, and the rate
law |F| <= 18.137 E X^{-1/2} — a price, never a prohibition, and
saturated as such.

**How to verify.** The proof is one page of elementary 2-adic residue
arithmetic plus two finite Diophantine checks; no step needs
machinery beyond v_2 and a telescoping product. `evidence/main.py`
checks every structural step on an exhaustive sweep of deep starts
(the corridor law, the endpoint ceiling, the mod-8 depth readings),
runs the two Diophantine kill lanes exactly, exhausts the zero law
itself over all deep starts below 2^24 (below 2^18 with --quick),
scans the threshold-w fixed-point question at bounded ranges for the
open door, and re-derives the fenced-quantum constants (direct fence
check to q = 20000 from a certified enclosure of log2(3), crossover
at o = 6, the rate-law constant 18.137). Exact integer and Fraction
arithmetic throughout.

**Current standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), re-derived from first principles for this corpus and
machine-validated at the bounds `evidence/main.py` states. The statement was
proved in the earlier record by five genuinely distinct mechanisms (walk normal
form; word-grammar ledger-size collision; the mod-4 corridor argument carried
here; ledger pinch; K-indexed case kill with corridor contraction), which
describes it as having survived repeated independent refutation-charged
verification; those alternates are
recorded as approach descriptions only — the corridor proof is the one
re-derived and warranted by this tree. Historical machine exhausts reached all
deep starts below 2^34 and all odd mantissas below 2^31 at depth 2; this tree's
evidence re-runs the exhaust to 2^24 and carries the larger figures as history,
not warrant. The threshold-w >= 3 consecutive closure is open
(F_W-FIXED-POINT-FREE), certified empty for m < 2^31 at w in {3, 4} and m < 2^20
at w = 5 in the earlier record, re-checked here at the bounds the evidence
states — see
[[research/g1_tower/consecutive_germ_empty_l378/doors/v3_all_m_closure/_index|the open
door]]. The long-range zero law is walled by the polynomial-quantum ceiling —
see [[research/g1_tower/consecutive_germ_empty_l378/doors/long_range_zero_law/_index|the
walled door]]. No Lean declaration for this claim exists in this tree.
Author-recorded at tier 0: an independent fresh-context adversarial pass
charged to refute the row is described here as having failed to do so, but no
report, grade or verification record of that pass is retained in this
repository, so it warrants no tier, and the claim stands as author-recorded
until a record is filed under `evidence/verify/`.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim on the return side's germ face: the one zero law of the
collapse — consecutive germ returns empty outright — and the freshness
leg the depth side's self-tuning stream consumes]].

**Scope note for consumers (the anchor stream is not covered).** The zero
law speaks of consecutive DEEP points (`v >= 2`) and does not extend to
consecutive ANCHORS: an anchor of depth 1 is not deep, and equal-mantissa
consecutive anchors occur — exact witnesses `3 → 1` (mantissa 1 frozen;
`d = 2, g = 3`) and `23 → 5` (mantissa 3 frozen; `d = 3, g = 4`), both
consistent with this row (in each the next anchor has depth 1, and for 23
the first deep point after it is 35 with mantissa 9 ≠ 3, exactly as the
statement requires). A consumer needing anchor-stream freshness cites the
priced law instead: the cofactor divides the carry —
`gcd(m, m') | 2^g − 1`, so freezing a mantissa `m` costs gap
`g >= log2(m+1)` — on
[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/_index|L428's
cofactor lead]] (the general window form is inside
[[theory/g1_tower/L381_u2_collar/_index|L381]]'s proof). Readings of this row as
"the anchor stream is forced perpetually fresh" are wrong and were repaired
where they occurred.

## Roadmap

- [x] Proved: the corridor argument closes the consecutive germ face
  unconditionally, for every orbit and every mantissa, with zero
  Diophantine input; the cycle corollary (every nontrivial positive
  T-cycle has >= 2 deep points) is exported.
- [x] Evidence green: every structural step swept exactly, the zero
  law exhausted below 2^24 on this tree, the fenced-quantum
  constants re-derived.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the adversarial pass this card describes left none.
- [x] The long-range face is priced, never forbidden: the rate law
  |F| <= 18.14 E X^{-1/2} on [fenced_quantum.md](fenced_quantum.md);
  the zero-law extension is walled at
  [[research/g1_tower/consecutive_germ_empty_l378/doors/long_range_zero_law/_index|long_range_zero_law]].
- [ ]
  [[research/g1_tower/consecutive_germ_empty_l378/doors/v3_all_m_closure/_index|v3_all_m_closure]]
  — F_W-FIXED-POINT-FREE at thresholds w >= 3, certified empty only at bounded
  ranges (m < 2^31 at w in {3, 4}, m < 2^20 at w = 5).

**Next:**

1. Attack F_W-FIXED-POINT-FREE at w = 3 from the proved w = 2 base
   case — the reduction to a one-variable fixed-point question is
   already on the door, with a zero-shared-code corroboration route.
2. Any long-range zero law must read the ledger C_W through
   something other than per-return Diophantine size floors; the
   walled door states the condition that would justify digging.

## Research

Approaches and exploratory work concerning L378 are collected in
[[research/g1_tower/consecutive_germ_empty_l378/_index|its research collection]].
