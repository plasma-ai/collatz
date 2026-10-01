---
name: theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle1/grade
title: Grade of the L594 whole-claim review
desc: "Grade of the first-cycle L594 review by a separately spawned fresh-context session (Claude Fable 5.1): every contract part present and nothing false found, but the disclosed over-read of excluded card prose leaves one independence fact unmet; grade WITHHELD, no tier asserted, a fresh reviewer required."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# Grade of the L594 whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.

- Report graded:
  `collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle1/report.md`
  (674 lines, read in full).
- Subject: L594 at revision `bfff36c3`
  (`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read from the read-only
  checkout, a read-only worktree at that commit; the live
  checkout's HEAD was the same commit at grading time, so the frozen and
  live dependency readings coincide.
- Review type: refutation-charge whole-claim review seeking tier 1 (L594 has
  no Lean declaration; this is not a fidelity audit).
- Reviewer's verdict: **refutation-failed**.

## Grade: WITHHELD

Nothing in the report is false and every contract part is present, but one
required independence fact is unmet by the reviewer's own disclosure: the
reviewer read beyond the commissioned read set, and the material it read is
excluded content under the contract. The contract's rule for that case is
categorical ("If excluded content reached the reviewer's context, use a
fresh reviewer"), so this report cannot be the tier-1 acceptance. Details
under Independence below.

## Tier assertion

Declined. No tier is asserted on this report. The claim card at `bfff36c3`
carries `tier: 1` on its own prose record (the card itself says no report,
independent legs or grader judgment are filed under its `evidence/verify/`);
this grade neither confirms nor revokes that standing, which remains the
owner's call.

## (1) Contract check — all parts present

- Subject block: reviewer role and model, frozen revision (short and full),
  repository-relative paths with reading depth, exact claim scope (both
  parts, consequence sentences, the "not claimed" fence), convention (L577
  anchors on T, THEOREM U, regime definition, divergence per L29/L579),
  independent reasoning location, code location and rerun instructions.
  Present.
- Independence section: separation from authorship, allowed material
  actually read, frozen subject unchanged, exposure disclosed. Present.
- (a) Restatement: present; I re-mapped it against the `statement:` field
  and it preserves every quantifier and scope condition (R-1 for every
  gap-1 hop; the consequence sentence pinned to its colon clause; the
  census sentence scoped to what `main.py` regenerates; R-2 conditional on
  L579(iv); the bracket claimed only on the witness families; the tail
  argument; no density claimed).
- (b) Checklist verdicts: every canonical mode, the Collatz-specific 2-adic
  item, and every named pattern carries an explicit disposition. The
  "verifier quotations" item is marked "not checked — disclosed rather than
  judged" with a reason (the quoting prose is outside the statement scope
  and the quoted reports are not filed anywhere at `bfff36c3`); I accept
  that as an explicit inapplicability mark, not silence.
- (c) Weakest steps: three, re-derived. Present.
- (d) Strongest attack: present, with the reason it failed.
- (e) Dependencies: table with role, status/tier, load-bearing flag, and
  use-within-statement check; dependency reading named
  (`collatz/standing.md` at `bfff36c3`, frozen = live); stale marks checked
  (only L302, L303, neither cited); pending grades checked. Present.
- Numbered findings (six), verdict spelled in full, limitations,
  independence facts: present.
- Reviewer's computational leg: reproduced in full in the report's appendix
  with its output; not filed under `evidence/verify/` because the assignment
  permitted writing only to the report path. This is a filing condition on
  any future acceptance, not a contract omission of the report.

## (2) Independence check — one required fact unmet

Delegation and messages: the report states nothing was delegated, no
messages were sent or received, no broad tree search was run, and no files
were written under either checkout. Nothing in the report's content
contradicts this.

Read set: the report discloses that its first read printed the whole
`collatz/theory/g1_tower/L594_exit_regime_r1_r2/_index.md`, while the
assignment allowed only that file's `statement:` field and conventions. I
read the same file. The over-read exposed the card's "Significance", "How to
verify", "Current standing" and "Roadmap" sections. "Current standing"
narrates two earlier review cycles of this claim: their verdicts, the two
pre-repair defects, the first cycle's strongest counterattacks (the
orbit-dependent choice M = m_N; the infinitely-often quantifier; a
direct-anchor census route), and the assertion that R-1 survived both cycles
outright and the composition is valid. "How to verify" and "Significance"
explain why the claim should be true and why it matters.

Under the contract's exclusions this is excluded content on three counts:
motivating narrative and explanations of why the claim should be true;
prior verdicts on the subject; and prior-cycle attack routes, which the
contract permits only when "deliberately included for a second independent
cycle" with a disjointness requirement, neither of which happened here. The
reviewer classified the exposure as an isolation defect against its
assignment and asked the grader to decide. The contract leaves no discretion
on the point: "Read only allowed material while blind"; "contaminated
context cannot be cured by agreement with the author"; "If excluded content
reached the reviewer's context, use a fresh reviewer; merely closing the
channel afterward does not restore independence."

Whether the content could only have come from excluded material: the
report's attacks 4 and 5 are exactly the two counterattacks the exposed
prose names, and its computational leg uses the same primitive (a direct
anchor recurrence) the exposed prose attributes to the first cycle's
disjoint route. The report's other attacks (the eventual-constancy discharge
via 2^a − 3^b = 1, the d′ = ⌈d·log₂3⌉ − 1 regime landing, the three planted
controls, the cache-gate check) do not appear in the exposed text and are
the reviewer's own. So the report is not a copy of excluded material, but
its verdict agrees with the prior verdicts it had read and two of its
attack routes and its reproduction primitive coincide with the exposed ones.
That is the situation the isolation rule exists to prevent, and it is why
the grade is WITHHELD rather than PASS. It is not FAIL: no coverage gap or
defect in the claim was found.

An owner's ruling resolving the isolation boundary (accepting the card's
own committed prose as within-subject material) would be the only route by
which this report could be reconsidered; that ruling is not the grader's to
make.

## (3) Mathematical check — nothing false found

I did not take the verdict on trust. Checks performed against the frozen
files at `bfff36c3`:

**Re-derivation of THEOREM U** (the setting). For x = 2^d·m − 1 with m odd:
T(x) = 3·2^{d−1}·m − 1, so the depth drops by one per odd step; after d odd
steps the value is 3^d·m − 1, even; after g = v₂(3^d·m − 1) halvings the
value x′ = (3^d·m − 1)/2^g is odd with an even predecessor, hence an anchor;
x′ + 1 = 2^{d′}·m′ gives m′·2^{d′+g} = 3^d·m + 2^g − 1. Matches L379's
"every hop" sentence and L577(D).

**R-1 (load-bearing step 1).** gcd(m, m′) divides m′·2^{d′+g} − 3^d·m =
2^g − 1; at g = 1 it divides 1. The proof's reduced-fraction form is the same
statement. No hypothesis beyond m, m′ odd and positive is used. Sound.

**R-2 tail step (load-bearing step 2).** If hops n ≥ N all have g_n = 1 and
m_{n+1} ≤ m_n, then g_n ≤ 1 and m_n ≤ m_N for all n ≥ N on consecutive
anchors. L579(iii) opens "Let G, M ≥ 1 be integers" and (iv) reads "No
divergent positive T-orbit has an infinite anchor tail on which g_n ≤ G and
m_n ≤ M" with those free integers, so G = 1, M = m_N is a legitimate
instance for each orbit. Contradiction for divergent orbits; hence for a
divergent orbit, for every N some hop n ≥ N lies outside the regime. This is
"infinitely often" in the only reading the proof needs. Sound; the
conditional's antecedent is L579(iv), which stands proved, tier 1, unmarked
at `bfff36c3`.

**R-2 witness bracket.** With g = 1 and 2^{d′−1} < 3^d < 2^{d′}
(3^d is never a power of two): m′ = (3^d·m + 1)/2^{d′+1} < m/2 + 2^{−(d′+1)},
so m′ ≤ (m − 1)/2 < m; and m < m′·2^{d′+1}/2^{d′−1} = 4·m′. Sound. My own
script (third route, distinct from both the author's T-walk with depth
arrays and the reviewer's anchor recurrence: walk T value by value, detect
anchors as odd values with an even predecessor, and test the R-2 bracket on
six members of every residue class realizing a near-critical gap-1 hop, not
only the least m) confirms: THEOREM U and gcd(m, m′) | 2^g − 1 on 1,015,694
hops over seeds below 60,000, coprimality on all 478,916 gap-1 hops among
them; the bracket m′ < m < 4·m′ and m′ ≤ (m − 1)/2 for d = 1..120 on all six
class members; and 2^{d′+1} − 3^d = 1 only at (d, d′) = (1, 1) for
d < 200, d′ < 320, confirming the reviewer's Finding 4 (a regime tail forces
m = 1 and the anchor 1). Exit 0.

**Evidence reruns.** From a byte copy of the frozen `evidence/` folder (the
worktree is read-only): `python3 main.py` exit 0, `RESULT GREEN`, all five
pinned counts reproduce (1,888,645 anchor hops; 1,354,874 generalized exits;
790,842 / 197,827 / 366,205), `wrong_divisor_plus` fires 202,674 times,
`no_identity_or_scope_failures` PASS, `theorem_u_checks` = 1,888,645. The
reviewer's appendix script, extracted verbatim from the report: exit 0,
`RESULT MATCH` on all five counts, 533,771 regime hops, no gap-1 hop with
m′ = m. The "Expected runtime: minutes" note is loose (18 s here, as the
reviewer found); no count depends on it.

**Reviewer's factual claims spot-checked and confirmed:** `.gitignore` line
252 ignores `**/evidence/**/output`; `exit_price_probe.py` line 262 is the
live cofactor check `if carry % s:` and line 266 the wrong-divisor control;
the corpus definition at lines 125–154 matches the reviewer's copy;
`bar_currency_witness.py` line 128 prints the bracket without asserting it
and line 125 prints the pd flags (Finding 1 stands); `main.py` lines 7–11
overstate that probe's checks; L379's statement ends with the fence sentence
the reviewer quotes (Finding 5 stands); `depends_on` lists L428, which stands
open with no tier, while the proof re-derives the cofactor law in one line
and cites L428 only as machinery (Finding 3 stands; not an (e) citation).

**Dependency reading at grading:** `collatz/standing.md` at `bfff36c3`
(frozen = live HEAD): L379 proved / 1; L577 proved / 1; L579 proved / 1;
L29 proved / 1; L428 open, not consumed; L594 proved / 1 (card's own prose
record). Stale marks only on L302 and L303. No pending grade visible.

## Conditions and path forward

1. A fresh reviewer is required for any tier-1 acceptance of L594 at
   `bfff36c3`. Its assignment should supply a frozen extraction of the
   `statement:` field, `_proof.md` and `evidence/` — not the whole card file
   — so the over-read cannot recur, as the contract's "read a frozen
   extraction" rule intends.
2. If the owner wants this cycle's work credited, its assignment may
   deliberately include this report's attack list (attacks 1–15) and require
   structurally different attacks and a different reproduction primitive
   (this report and the exposed first-cycle description both use a direct
   anchor recurrence).
3. The fresh reviewer's computational leg must be filed under the claim's
   `evidence/verify/` at acceptance, per the recomputation requirement.
4. Alternatively, an owner's ruling that the card's own committed prose is
   within-subject material would resolve the isolation boundary for this
   report; absent that ruling, this grade stands.
5. The report's mathematical content is sound and may be kept as a focused
   record carrying no tier. Its six findings are for the owner: (1) the
   witness probe's bracket and pd lines are printed, not asserted, and
   `main.py`'s docstring overstates them; (2) "leaves ... infinitely often"
   admits a stricter transition reading than the proof supports; (3) L428 in
   `depends_on` is a machinery citation of an open claim; (4) R-2's
   conditional is dischargeable by the eventual-constancy step plus
   2^{d′+1} − 3^d = 1, which would be a new claim, not an in-place upgrade;
   (5) THEOREM U's warrant on divergent orbits comes through L577(D) and
   direct re-derivation, not L379's fenced sentence; (6) the "minutes"
   runtime note is loose.
6. Flag, outside this grade's scope: the card's present `tier: 1` rests on
   its own prose record with no filed report, legs or grader judgment, as
   the card itself states.

## Grader's read set

At `bfff36c3`: `wiki/verification.md` (whole); `wiki/anatomy.md` §Tiers;
`collatz/theory/g1_tower/L594_exit_regime_r1_r2/_index.md`, `_proof.md`,
`evidence/_index.md`, `evidence/main.py`, `evidence/bar_currency_witness.py`
(whole), `evidence/exit_price_probe.py` (lines 1–20, 125–160, 260–340,
905–1000, 1080–1105 via search); `statement:` fields of L379, L577, L579
(L579's (iii)–(iv) and closing fences in full); `collatz/standing.md` rows
for L29, L379, L428, L577, L579, L594 and a search for "stale";
`collatz/lemmas.md` rows for the same claims; `.gitignore` lines 250–254.
The report at the path above, whole. No research page, roadmap, other
review or grade, or `evidence/verify/` directory was read. Nothing was
delegated; no messages were sent or received; nothing was written under
either checkout.
