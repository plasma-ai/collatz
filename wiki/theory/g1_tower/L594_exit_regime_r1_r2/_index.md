---
name: theory/g1_tower/L594_exit_regime_r1_r2
desc: |
  L594 (R-1/R-2, the near-critical exit regime — one card, two
  parts): R-1, cofactor vacuity at g = 1 — consecutive mantissas
  across a gap-1 hop are coprime, so cofactor-conditioned local laws
  hold vacuously there and repair nothing; R-2, divergent-side
  self-termination, an explicit conditional on L579(iv): the
  near-critical gap-1 non-increasing-bank regime cannot persist as a
  tail on a divergent orbit, which leaves it infinitely often. Exit
  density is not claimed. Map: T.
tags: []
sources: []
id: L594
statement: |
  R-1/R-2 — THE NEAR-CRITICAL EXIT REGIME (one card, two parts). Setting:
  L577's anchor vocabulary; THEOREM U (L379, tier 1, fenced):
  m′·2^{d′+g} = 3^d·m + (2^g − 1), g = v₂(3^d·m − 1) ≥ 1. The
  near-critical regime of the rank-1 door: g = 1 ∧ m′ ≤ m.
  (R-1) COFACTOR VACUITY AT g = 1 (proved statement). At every anchor hop
  with g = 1 the Mersenne carry is 2^1 − 1 = 1, so the cofactor law
  gcd(m, m′) | 2^g − 1 forces gcd(m, m′) = 1: CONSECUTIVE MANTISSAS ACROSS
  A GAP-1 HOP ARE COPRIME. Consequently every consequence of the cofactor
  law is satisfied IDENTICALLY on gap-1 hops, and no cofactor-conditioned
  local law can price the near-critical regime — read exactly as the
  colon clause that follows, which is all this sentence quantifies:
  adjoining gcd(m, m′) | 2^g − 1 as a per-window or per-stretch
  hypothesis repairs nothing there (the door's refuting witness families
  have g = 1 on every window and satisfy it verbatim). Census fact beside
  the statement (computational evidence, exact integers, regenerated in
  full by the committed evidence at its default census bounds — no census
  fact beyond what that run reproduces is asserted): the cofactor
  identity holds with zero violations on 1,888,645 anchor hops, and the
  mutation control gcd | 2^g + 1 fires.
  (R-2) DIVERGENT-SIDE SELF-TERMINATION (explicitly conditional
  statement; composition of surviving fragments). Conditional on L579(iv)
  (read live at its row): along the door's refuting witness families (the
  per-window family and the iterated near-critical staircase) the bank
  strictly decreases (m_{i+1} < m_i, exact bracket m_1 < m_0 < 4·m_1 per
  hop), so an infinite tail of regime hops (g_n = 1, m_{n+1} ≤ m_n, which
  the witness hops satisfy strictly) on any orbit would have g_n ≤ 1
  and m_n ≤ m_N — a bounded-(g, m) anchor tail, which L579(iv) excludes
  on every divergent orbit — hence, under that conditional and nothing
  stronger, THE CONFIGURATION THAT KILLS EVERY UNCONDITIONAL COST LAW
  (the door's name for this regime, not a clause proved here) CANNOT
  PERSIST ON THE DIVERGENT SIDE — read exactly as the colon clause that
  follows, which is all this sentence quantifies: A DIVERGENT ORBIT
  LEAVES THE NEAR-CRITICAL GAP-1 NON-INCREASING-BANK REGIME INFINITELY
  OFTEN (infinitely many of its hops lie outside the regime).
  (Exit DENSITY is not claimed: L579(iv) yields
  exits infinitely often; arbitrarily long finite near-critical stretches
  remain possible on divergent orbits.) [map: T]
status: proved
tier: 0
depends_on: [L379, L577, L579]
created: 2026-07-30T02:55:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g1_tower/L594_exit_regime_r1_r2

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L594_exit_regime_r1_r2/_proof|_proof]]: Proof of L594: R-1 by one substitution (g = 1 into the carry) on
the cofactor law's one-line derivation from THEOREM U; R-2 by the
witness bracket m′ < m from the near-critical landing
2^{d′−1} < 3^d ≤ 2^{d′}, the eventual constancy of a non-increasing
positive-integer tail, and L579(iv).

[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/_index|evidence/]]: The witness family and the exit census, carried from the rank-1
door: bar_currency_witness.py (the near-critical family's exact
bracket and pd flags) and exit_price_probe.py (THEOREM U and the
cofactor identity on every census anchor hop, the regime/exit
classification, schedules, mutations), with the entry point pinning
R-1's full-corpus census counts.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the exit-price
program whose near-critical regime this claim closes as a tail]].

**Dependency roles.**
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's anchor
vocabulary]] supplies the statement's anchor setting.

## Significance

The two structural facts of the rank-1 door's near-critical regime
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]],
whose repaired clause 1 and refuting-mechanism blocks this card records as
claims): R-1 says the regime is invisible to the cofactor lane — the
cofactor law ([[theory/g1_tower/L428_shared_break_ledger/_index|L428]]'s
`cofactor_divides_carry` lead, cited as machinery) is satisfied vacuously
at `g = 1`, so no cofactor-conditioned LOCAL law can price the regime, and
the cofactor lane's live use is cross-hop arithmetic only; R-2 says the
regime self-terminates on the divergent side — the configuration that
kills every unconditional cost law cannot persist as a tail
([[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](iv)), so the
door's sharpened question is the EXIT price, not the regime's interior.
Exit density is not claimed and remains the open supply side.

## How to verify

[_proof.md](_proof.md) is short: R-1 is one substitution plus the cofactor
law's one-line derivation from THEOREM U
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1,
fenced); R-2 is the witness bracket, a non-increasing positive-integer tail,
and L579(iv). `evidence/main.py` runs the two probes carried from the door —
`bar_currency_witness.py` (the witness family's exact bracket and pd flags,
exact-integer certificates printed per row) and `exit_price_probe.py` at its
default census bounds — and requires R-1's full-corpus census counts to
reproduce exactly (1,888,645 anchor hops, zero violations, the exit
classification, a firing wrong-divisor mutation). The statement's census
clause asserts exactly what this run regenerates and nothing beyond it.

## Current standing

Proved, tier 0. The graded independent review of the current statement
passed and asserted tier 1, and that acceptance is out of force on the
grade's own condition: it requires L379, L577 and L579 to read tier at least
1 with no stale mark ("If any does not, this acceptance is not in force until
it does, and the card says so"), and L577 reads tier 0, because the
independent grade of L577's review, of 2026-12-05, is void. L379 and L579
read tier 1. Nothing in this claim's statement, proof, evidence or record has
changed, and no finding has been made against it: the acceptance comes back
into force when L577 reads tier at least 1 again, and until then this card
states what its other retained records warrant, which is no tier (the two
earlier records below reviewed the statement before its wording correction).
The card cites the grade and asserts no tier of its own. The record is
[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_cycle3/_index|refutation_review_cycle3/]],
a fresh blind refutation-charge whole-claim review of the corrected
statement. Its frozen subject is the `statement:` field of
this card and `_proof.md` as they stood at 2026-10-07T20:58:51Z, with the
evidence program (`evidence/main.py`, `evidence/bar_currency_witness.py`,
`evidence/exit_price_probe.py`) and the statement fields and standing rows
of L379, L577, L579 and L428; the reviewed text is the current text. The
reviewer (independent fresh-context reviewer, model Opus 5.5; `report.md`)
re-derived R-1 from THEOREM U and R-2's witness bracket for every depth,
attacked an infinite regime tail (the trivial cycle, which is convergent)
and the width of the `g = 1` regime, recounted the census on the
accelerated hop map and rebuilt the witness families by backward 3-adic
CRT (`independent_check.py`), and returned **refutation-failed**. The
grader (fresh-context grader, model Opus 5.5, distinct from the author and
the reviewer; `grade.md`) re-derived both parts, reran the evidence program
and the reviewer's leg, graded the report **PASS**, and asserted tier 1 for
L594, "R-1 outright and R-2 as the explicit conditional on L579(iv) that
the statement carries", for the statement as frozen on 2026-10-07. That
scope binds: R-2 stays conditional on L579(iv), read live at its row, and
the warrant covers neither an unconditional R-2 nor any exit density. A
later change to the `statement:` field ends the grade's coverage of the new
text, and a repair of the reviewer's finding F1 (Roadmap) touches reviewed
evidence bytes and is disclosed here when made. The reviewer returned the
report as text and the commissioner filed it verbatim on
2026-10-07T21:09Z, before the grade; the grader confirmed the filed file
byte-identical to the returned text. The reviewer disclosed two exposures,
and the grader ruled each "immaterial; independence stands": the command
that read the premises' standing rows also matched L594's own row
(`proved`, tier 1), which carries no mathematics and was seen after the
subject had been read and the evidence rerun; and a directory listing
showed the names, only, of `refutation_review_cycle1/` and
`refutation_review_cycle2/`, which the assignment's "fresh blind cycle"
already implied. The grade's acceptance holds while L379, L577 and L579
read tier at least 1 with no stale mark; at filing, on 2026-10-07, all
three read proved, tier 1, with no stale mark, so it was in force. L577
reads tier 0 on the grade of 2026-12-05 filed under its own card, so the
acceptance is out of force.

The two earlier records under `evidence/verify/` review the statement as it
stood at 2026-09-17T18:18:48Z, before the wording correction, and warrant no
tier for the current statement. The first,
[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_cycle1/_index|refutation_review_cycle1/]],
is a focused record carrying no tier: the reviewer (fresh-context session,
Claude Fable 5.1) returned refutation-failed, and the grader (separately
spawned fresh-context session, Claude Fable 5.1) recorded WITHHELD on an
isolation boundary -- the reviewer's disclosed over-read of this card's
body -- not on the mathematics, which it found sound. The second,
[[theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_cycle2/_index|refutation_review_cycle2/]],
was the record of standing for that earlier text: on a tightened read set
that excluded this card's body, the first-cycle report and every grade, the
reviewer (fresh-context session, Claude Fable 5.1; `report.md`) re-derived
THEOREM U and R-1, R-2's bracket and tail argument, recounted the census
along the 3n+1 map (`recount_c_map.py`) with the arithmetic checks in
`math_checks.py`, ran four planted controls, and returned
**refutation-failed** -- "Both parts survive: R-1 is a one-line
consequence of THEOREM U ... and holds on every gap-1 hop; R-2's bracket
is proved for every near-critical hop and its conclusion follows from
L579(iv) ... applied at exactly its statement with G = 1, M = m_N"; the
grader (separately spawned fresh-context session, Claude Fable 5.1;
`grade.md`) graded the report **PASS** and asserted tier 1 for L594 as of
2026-09-17T18:18:48Z, "both parts, R-1 outright and R-2 as the explicit
conditional on L579(iv) the statement carries", on the condition that L379,
L577 and L579 read proved at tier 1 with no stale mark at filing. On that
tightened read set the second-cycle reviewer disclosed one incidental
exposure — a `grep` for front-matter keys on the card returned its key lines
(`status: proved`, `tier: 1`, `depends_on: [L379, L577, L579, L428]`,
`created`, `updated`) and three truncated body lines (card lines 67, 121 and
134 as of 2026-09-17T18:18:48Z, fragments of the evidence link description
and of this Current standing section as it then read, recounting the
pre-repair refutation) — which the grader checked against the frozen card
and ruled "immaterial; independence stands"; the record's filing page
states the ruling. At filing L577 and L579 so read, but L379 -- THEOREM U,
load-bearing for both parts -- read tier 0 for want of a retained record of
its own (as of 2026-09-17T18:18:48Z it read tier 1), and L579 was then
lowered for want of a retained record. The condition governed: the
acceptance stayed out of force through 2026-09-18T05:42:56Z. It came into
force when L379 read tier 1 on the regrade of its refutation-charge review
as of 2026-09-18T00:26:09Z, filed under its card at
`wiki/theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/refutation_review/`,
and L579 read tier 1 on the blind re-review as of 2026-09-18T03:50:30Z
(verdict refutation-failed), filed under its card at
`wiki/theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/refutation_review/`;
L577 read tier 1 on its own record. The statement's wording was then
corrected per the cycle-2 reviewer's Findings 2-4 (`report.md`, Findings),
each change pinning the reading under which the reviewer and grader found
the clause proved: R-1's "satisfied VACUOUSLY" to "satisfied IDENTICALLY" (the
cofactor law is a theorem on every hop); R-2's "an infinite tail of such
hops" to an infinite tail of regime hops (g_n = 1, m_{n+1} ≤ m_n), which
the witness hops satisfy strictly; the label "THE CONFIGURATION THAT KILLS
EVERY UNCONDITIONAL COST LAW" fenced as the door's name for the regime, the
sentence read exactly as its colon clause; and "LEAVES ... INFINITELY
OFTEN" glossed as infinitely many hops outside the regime. The corrected
statement was a new revision, reviewed afresh in the third cycle above.
L428 is not in `depends_on`: the proof re-derives the cofactor law it cites
from THEOREM U, so the edge is attribution only, not a consumed premise
(the cycle-2 grader's flag and the first cycle's finding 3; the third
cycle's reviewer and grader found the same); L428 stays cited by name. The
statement's gloss "L379, tier 1" records the ledger as it stood when the
statement was filed, and the ledger reads so now. Row citations read live
tiers: L379 tier 1 (fenced to hop identities), L577 tier 0, L579 tier 1,
L29 tier 1 (inside L579(iv) only), L428 open (attribution).

History, kept for the record and not the warrant for the current text.
The pre-repair card was reviewed twice, both reports only in git history
and neither reading the repaired statement above: the first-cycle
verifier's tracked `memory/report.md` as it stood on 2026-07-30T04:53:38Z
(the sections headed L594), verdict refutation-failed on the pre-repair
statement, a same-chain pass at the pin of 2026-07-30T03:05:25Z (then
`math/g1_tower/L594_exit_regime_r1_r2/`), where R-2 was labeled a proved
statement and the wild-subcorpus census sentence was present -- it found
R-1 proved outright (the substitution
`s(b·2^{d′+g} − a·3^d) = 2^g − 1` re-derived, coprimality at `g = 1`
immediate), R-2 a valid composition conditional on L579(iv) whose
strongest counterattacks (the orbit-dependent choice `M = m_N`; the
infinitely-often quantifier) failed, and the census totals reproduced on a
disjoint direct-anchor route; and the second-cycle verifier's tracked
`REPORT.md` as it stood on 2026-07-30T13:42:54Z (the L594 section), verdict
refuted-as-stated on the pre-repair card AS PRINTED on two defects, graded
in the commissioning chain, not by the author: (1) R-2's proof consumed
L579(iv) load-bearing at tier 0 while the card labeled the result `proved`
-- the composition valid but CONDITIONAL until L579(iv) survived an
independent pass; (2) the exact wild-subcorpus census was not reproducible
from the frozen artifact (its generator absent; the count not numerically
contradicted). Both were removed from the tree, with no copy kept. The
repair executed the conservative branch of both disjunctions: R-2 is
restated in the statement as an explicit conditional on L579(iv) (read
live at its row) and asserts nothing outright; the unreproducible
wild-subcorpus census sentence is deleted, the statement keeping exactly
the counts the committed evidence regenerates (the full-corpus identity
census and the firing mutation control), labeled as such. L579's repaired
card has since survived the post-repair verification's isolated blind pass
refutation-failed, of which no report or grade is retained; it reads tier 1
on the blind re-review as of 2026-09-18T03:50:30Z filed under its own card.
The consequence sentence is pinned to its colon clause's narrow reading in
the statement.

## Roadmap

- [x] Statement (both parts, with the census fact's rung named inside),
  proof, and runnable evidence with pinned census counts filed; the
  rank-1 door's clause-1 repair and refuting-mechanism blocks point here.
- [x] Statement repair per the second-cycle verdict (by the owner): R-2
  explicitly conditional on L579(iv); the unreproducible wild-subcorpus
  census sentence deleted, the reproducible counts kept and labeled.
- [x] Same-chain adversarial verification of the pre-repair statement (run
  at the pin above; survived — R-1 outright, R-2 conditional on L579(iv);
  the broad consequence sentence pinned to its colon clause's narrow
  reading); its report survives only in the git history of
  2026-07-30T04:53:38Z, with no grade retained, and is not a record for
  the repaired statement.
- [x] Independent review of the repaired statement filed under
  `evidence/verify/`: the first cycle as of 2026-09-17T18:18:48Z as a
  focused record (verdict refutation-failed; grade WITHHELD on an isolation
  boundary, no tier), and the second cycle at the same revision as the
  record of standing for that text (verdict refutation-failed; grade PASS
  asserting tier 1, R-1 outright and R-2 as the explicit conditional on
  L579(iv)), with the reviewer's legs as runnable files.
- [x] Tier 1 in force for the statement as of 2026-09-17T18:18:48Z: the
  grade was written conditional on L379, L577 and L579 reading proved at
  tier 1 with no stale mark, so the condition governed; all three read so
  on retained records (L379's regrade and L579's re-review filed under
  their own cards in the landing that set this row to tier 1), in the
  order L577, L579, then L594.
- [x] Reconcile `depends_on`: L428 is attribution only (the proof
  re-derives the cofactor law from THEOREM U), so it is cited by name,
  outside `depends_on`.
- [x] Wording correction per the cycle-2 reviewer's Findings 2-4, a new
  revision of the statement.
- [x] Fresh blind review of the corrected statement, frozen at
  2026-10-07T20:58:51Z, filed as `evidence/verify/refutation_review_cycle3/`:
  verdict refutation-failed; grade PASS asserting tier 1, R-1 outright and
  R-2 as the explicit conditional on L579(iv); L379, L577 and L579 read
  tier 1 with no stale mark at filing, so the acceptance was in force at
  filing.
- [ ] Tier 1 back in force: the cycle-3 acceptance is out of force while L577
  reads tier 0. It needs L577 at tier 1 again (L577's Roadmap), or a grader's
  waiver of the condition.

**Next:**

1. Consumers: the door's exit-price pose (what does the exit hop pay, in
   which currency) composes against this card's regime facts.
2. Open finding F1 (cycle-3 report, confirmed by its grade; evidence only,
   not verdict-bearing): `bar_currency_witness.py` prints `m_0 < 4*m_1` and
   both pd flags without asserting them, so those clauses of
   `evidence/main.py`'s docstring have no failing input. Repair: assert
   `t['m'] < s['m']`, `s['m'] < 4 * t['m']` and both pd flags; the repair
   touches reviewed evidence bytes and is disclosed in Current standing.
3. Open wording flag (cycle-3 grade, for the owner): the "so" in R-2 ties
   the tail bound to the witness bracket, while the bound follows from the
   regime's definition. A repair is a new revision of the statement and
   needs a fresh review before it holds a tier.
4. Possible new claim (cycle-3 grade, for the owner): any infinite regime
   tail is the trivial cycle, so every orbit that never reaches 1 leaves
   the regime infinitely often, unconditionally; filing it needs its own id.
