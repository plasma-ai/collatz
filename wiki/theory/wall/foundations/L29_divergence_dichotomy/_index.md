---
name: theory/wall/foundations/L29_divergence_dichotomy
desc: |
  L29 (divergence dichotomy): a positive charter-map orbit is
  bounded iff eventually periodic; a divergent orbit tends to
  infinity with pairwise distinct values, its 2-adic closure K is
  compact and forward-invariant with unbounded positive trace, and
  its omega-limit set Lambda is nonempty, compact, and fully
  invariant (C(Lambda) = Lambda). 0 lies in Lambda iff the odd
  orbit terms accumulate 2-adically at -1/3. Root of the
  divergence-boundary family. Proved; map: C on Z_2.
tags: []
sources: []
id: L29
statement: |
  C is the charter map, C(n) = n/2 for even n and 3n + 1 for odd
  n, extended to the 2-adic integers Z_2 by the same
  residue-branch formula (each branch is affine on its clopen
  residue class, so C is continuous on Z_2). Let n_0 be a positive
  integer with orbit n_k = C^k(n_0). (i) DICHOTOMY: the orbit is
  bounded iff it is eventually periodic; it is unbounded iff
  n_k -> infinity in the archimedean sense, and in that case all
  n_k are pairwise distinct. Call such an orbit divergent.
  (ii) WORKING OBJECT: for a divergent orbit the 2-adic closure
  K := cl_{Z_2}{n_k : k >= 0} is compact and forward-invariant
  (C(K) subset of K), and K contains every n_k, so K meets Z+ in
  an unbounded set. (iii) INVARIANT CORE: for a divergent orbit
  the omega-limit set Lambda := intersection over m of
  cl_{Z_2}{n_k : k >= m} equals the set of 2-adic accumulation
  points of {n_k}; it is nonempty, compact, and FULLY invariant,
  C(Lambda) = Lambda (both inclusions); moreover
  K = {n_k : k >= 0} union Lambda. Divergence is needed for the
  accumulation-point description: an eventually periodic orbit
  has Lambda equal to its cycle while its finite value set has no
  accumulation points. (iv) DEGENERATE-POINT CRITERION (any
  positive orbit; divergence not needed here): 0 in
  Lambda iff sup_k v_2(n_k) = infinity iff v_2(3u + 1) is
  unbounded as u ranges over the odd orbit terms, iff the odd
  orbit terms accumulate 2-adically at -1/3, the unique x in Z_2
  with 3x + 1 = 0; in that case -1/3 itself lies in Lambda (and
  C(-1/3) = 0) [map: C on Z_2]
status: proved
tier: 1
lean: Collatz.L29.claim
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T20:19:12Z
---

# theory/wall/foundations/L29_divergence_dichotomy

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L29_divergence_dichotomy/_proof|_proof]]: Proof of L29 (divergence dichotomy): (i) by integer pigeonhole,
(ii) by compactness of Z_2 and continuity of C, (iii) by the
subsequence characterization of omega-limit sets with a
compactness pull-back for the reverse inclusion, (iv) by the
most-recent-odd valuation decomposition and the exact congruence
bridge v_2(3u + 1) >= j iff u == -1/3 (mod 2^j).

[[theory/wall/foundations/L29_divergence_dichotomy/evidence/_index|evidence/]]: Machine evidence for L29: the bounded-horn dichotomy shadow, the
exhaustive congruence bridge of the degenerate-point criterion at
every level j <= 18, per-level realizability to j = 60, the
most-recent-odd valuation bookkeeping along thousands of orbits,
the funnel-point identities for -1/3, and the {-1, -2} cycle
under the residue-branch formula.

***

**Significance.** The root of the divergence-boundary family: it fixes
the working object every later claim in the family reasons about. If a
divergent positive orbit exists, its 2-adic closure K is a compact
forward-invariant set meeting Z+ unboundedly, and inside it sits the
omega-limit core Lambda — nonempty, compact, and fully invariant on
both sides. Everything the family says about divergence is structure
theory of this (possibly empty) object; no step here or downstream
assumes any orbit reaches 1. Clause (iv) is the first instance of a
pattern the family hunts: degenerate invariant points of Z_2 are
reachable in the closure only through explicit 2-adic approach loci —
here the funnel -1/3 -> 0, where the orbit's odd terms must themselves
crowd the preimage -1/3 for the closure to touch 0. The analogous
criterion for the 2-adic cycle point -1 (itinerary (10)^infinity,
cycle {-1, -2}) reads the same way: -1 in Lambda iff the odd orbit
terms accumulate at -1, i.e. iff for every j some odd orbit term is
congruent to -1 mod 2^j.

**Conventions.** C is the charter map throughout, on Z+ and on Z_2 by
the same formula; the shared `tools` package fixes the definition
(`collatz_c`). Bounded/unbounded is archimedean (ordinary absolute
value on Z+); closure, accumulation, and limits are 2-adic. Z+ is the
positive integers. v_2 is the 2-adic valuation.

**Scope.** Purely pointwise and elementary: the only inputs are continuity of C
on Z_2, compactness of Z_2, and integer pigeonhole. No Haar measure, no density,
no almost-everywhere statement, and no shift-side fact is transferred to
integers. The claim is conditional structure theory of the divergent case — it
asserts nothing about whether a divergent orbit exists. Note the deliberate
asymmetry in (ii)/(iii): the closure K is only *forward*-invariant, while its
core Lambda is invariant on both sides. K always meets Z+ unboundedly; whether
Lambda must meet Z+ at all is open — that question is the
[[research/wall/foundations/divergence_dichotomy_l29/doors/lambda_meets_z_plus/_index|lambda_meets_z_plus]]
door, not an assumption anywhere.

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
the foundations family's root substrate, not itself a brick: the
working object of the divergence-side kills — the compact closure K
and the fully invariant core Lambda of a hypothetical divergent
orbit — is fixed here, and the chapter's grading of shift-side and
grading-blindness methods reasons about exactly this object]].

**Standing.** Proved (see
[[theory/wall/foundations/L29_divergence_dichotomy/_proof|_proof]]); self-contained —
no dependencies. Machine evidence green in quick and full modes: the
bounded horn's dichotomy shadow, the exhaustive congruence bridge of
(iv) at every level j <= 18, per-level realizability to j = 60, the
most-recent-odd valuation bookkeeping along thousands of orbits, and
the funnel-point identities for -1/3 are all checked in exact integer
arithmetic. The unbounded horn has no computational shadow (no
divergent orbit is known); for (ii)-(iv) the warrant is the proof.
Tier 1: the whole statement as of 2026-09-18 survived an
independent fresh-context refutation-charge review (reviewer:
fresh-context session, Claude Fable 5.1; verdict **refutation-failed**),
graded **PASS** with tier 1 asserted by a separately spawned
fresh-context grader (Claude Fable 5.1); the record — report, grade,
the reviewer's two runnable legs, the grader's spot-check and the
materiality ruling on the read-set exposure — is retained under
[[theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
and this card records the tier citing that grade, asserting none of its
own. Through a defect in the commissioning extraction, since repaired
(the extraction now ends at the Conventions paragraph), the reviewer's
frozen extraction also carried this card's Area frame, Standing, Roadmap
and Research text as it stood on 2026-09-18, including the then-Standing
paragraph's account of an earlier, unretained review; a separately
spawned fresh-context grader (Claude Fable 5.1) ruled that exposure
immaterial on a content test filed with the review record, and the
acceptance stands. The review re-derived all four clauses (including the
reverse inclusion of (iii) and the index-escape step of (iv)), reran the
evidence green in both modes with seven of eight planted controls
caught (the eighth a weakening, expected to pass), and pressed seven
attack legs without refutation — pigeonhole and liminf; compactness and
the continuity modulus of C with sharpness to k = 12; the derived-set
identification and both inclusions of (iii), checked on 360 eventually
periodic 2-adic orbits; the (iv) chain by the geometric-series bridge to
j = 20 and the sup identity on 3006 orbits through 2^200 + 3; statement
edge cases; the evidence rerun; the planted controls. Its three findings
are presentational and not load-bearing. The statement field and
`evidence/main.py` are unchanged since 2026-09-18; `_proof.md` differs
from the reviewed text in one sentence: the closing paragraph of (iv)
was expanded at this filing, after the review of 2026-09-18, to note
that infinitely many distinct odd values occupy infinitely many
distinct indices, so the appeal to (i)'s distinctness is not needed
(the report's Finding 1, confirmed by the grade). This filing also
changed this card's `tier:` line and its body from **Standing** onward
and `evidence/_index.md` (its `verify/` link row and `updated:` stamp
only), and added the `evidence/verify/` pages; the tier attaches to the
bytes of 2026-09-18. This standing rests on that graded review and the
materiality ruling filed with it; no other record is retained under
`evidence/verify/`. The declaration named in the `lean:` field,
`Collatz.L29.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded: tier 1 rests
on the refutation-charge review and its grade recorded above.

## Roadmap

- [x] Tier 1: an independent fresh-context refutation-charge review of
  the whole statement as of 2026-09-18, graded PASS with tier 1
  asserted by a separate grader, is retained under
  `evidence/verify/refutation_review/` with the report, the
  grade, the reviewer's two runnable legs, the grader's spot-check and
  the materiality ruling on the read-set exposure.
- [x] Machine evidence green in quick and full modes; the unbounded
  horn has no computational shadow (no divergent orbit is known) — for
  (ii)-(iv) the warrant is the proof.
- [ ] The record's Finding 2 (presentational): evidence check 6, the
  {-1, -2} cycle under the residue-branch formula, tests nothing in the
  statement field — it shadows the -1 criterion of the Significance
  paragraph. The report's first remedy would name the coverage in the
  statement's convention; this card leaves the statement and its
  convention as reviewed and substitutes the evidence index: either the
  evidence index says so or the check moves to the page that names -1.
  Any edit to `evidence/main.py` is a new revision that Standing must
  disclose, since the tier attaches to the bytes of 2026-09-18.
- [ ]
  [[research/wall/foundations/divergence_dichotomy_l29/doors/lambda_meets_z_plus/_index|lambda_meets_z_plus]]
  (dormant): must the invariant core Lambda of a divergent orbit meet Z+ at all?
  A genuine open question; nothing downstream assumes either answer.

**Next:**

1. The door sleeps until either side gets a tool: a mechanism forcing
   an integer congruence class to recur at every 2-adic depth (yes),
   or a consistent model of a divergent orbit whose odd terms escape
   every fixed residue tower (no).

## Research

Approaches and exploratory work concerning L29 are collected in
[[research/wall/foundations/divergence_dichotomy_l29/_index|its research collection]].
