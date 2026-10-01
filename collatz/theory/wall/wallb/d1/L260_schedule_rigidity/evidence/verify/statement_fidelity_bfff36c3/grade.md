---
name: theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity_bfff36c3/grade
title: "Grade: L260 whole-statement fidelity audit"
desc: "Grade of the L260 whole-statement fidelity audit by a separately spawned fresh-context session (Claude Fable 5.1): contract, independence and the grader's own re-map and recomputation; grade PASS on the review, tier 2 declined at bfff36c3 and no tier asserted, with the partial-kernel-warrant standing form and two routes to a future tier 2 prescribed."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# Grade: L260 whole-statement fidelity audit

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; received only this
grading assignment, the law pages, the report, and read access to the
frozen subject.

- **Report graded:**
  `collatz/theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity_bfff36c3/report.md`
  (on filing, re-cite the report and this grade by their repository
  paths under `evidence/verify/`; the scratch path is not the citation).
- **Subject:** revision `bfff36c3` (full
  `bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read from the read-only
  checkout at that commit (`git rev-parse HEAD` confirmed;
  `lean/` tree `d700c72a23bd29d940896ca10852f6a16a55ec95`; toolchain
  `leanprover/lean4:v4.32.0-rc1`). Paths:
  `collatz/theory/wall/wallb/d1/L260_schedule_rigidity/_index.md`
  (`statement:` field), `lean/Collatz/Wall/L260_ScheduleRigidity/`
  `{Statement,Words,Tables,Fidelity,Proof}.lean`, `lean/Manifest.json`
  (L260 record), `collatz/standing.md` and `collatz/lemmas.md` L260 rows.
- **Grade:** **PASS.**
- **Report verdict, as graded:** **refuted-as-stated** for the fidelity
  assertion "the declaration `Collatz.L260.claim` renders the card's
  whole statement faithfully". Not a refutation of any mathematical
  sentence: no Lean conjunct and no card sentence was shown false.
- **Tier:** **tier 2 declined** at `bfff36c3`. No tier is asserted by
  this grade (see Tier below).

## 1. Contract check

Every required part is present and identifiable.

| Part | Where in the report | Verdict |
| --- | --- | --- |
| Subject block: role, independence facts, frozen revision, paths, claim scope and convention, code location | "Subject", "Read set", "Independent checks and code" | present |
| Independence section | "Independence", "Independence facts" | present; see 2 |
| (a) Restatement in the reviewer's words | "(a) Restatement" | present; quantifiers, fences, convention preserved |
| (b) Checklist verdicts, item by item | "(b) Checklist verdicts" | present: 7 canonical modes, the Collatz-specific 2-adic item, and all 12 named patterns each carry an explicit verdict or an explicit not-applicable |
| (c) Weakest steps, up to three | "(c) Weakest steps" | present: three, each re-derived |
| (d) Strongest attack | "(d) Strongest attack" | present, with exact witnesses (file, line range, card clause) |
| (e) Dependencies and standing reading | "(e) Dependencies" | present: vacuous (`depends_on: []`, manifest `depends: []`, no claim id in the statement); standing row at `bfff36c3` quoted |
| Attacks | "Attacks run" 1-5 | present |
| Numbered findings | "Findings" 1-6 | present, each with severity, load-bearing status and witness |
| Verdict spelled in full | "Verdict" | present |
| Limitations | "Limitations" | present |

One soft point, not a void: the reviewer's Python leg is scratch-only and
its "paste the script from this session" rerun line is not actionable.
The fidelity verdict does not rest on that computation; it rests on the
textual mapping of `Statement.lean` against the statement field, which
the contract allows without executable evidence. The grader's own
recomputation (section 3, appendix) replaces that leg for the record.

## 2. Independence check

- Reviewer identified by role and model only; fresh context; no
  messages, delegation, sub-agents or web access; frozen subject
  resolved and unchanged; nothing edited. Accepted on the report's
  disclosures; nothing in the report's content could only have come from
  excluded material.
- **Disclosed overreach, ruled non-contaminating.** The reviewer printed
  the whole `_index.md` rather than the `statement:` field alone, so the
  Significance, Scope, Standing and Roadmap prose reached its context.
  Ruling: this does not void the review. (i) The card is the frozen
  subject page itself, public corpus content, not the author's private
  plans or sibling verdicts. (ii) The one piece of author advocacy that
  bears on this audit, the four "delivery nuances", is also stated in the
  allowed `Fidelity.lean` header (lines 22-27) and `Statement.lean`
  header, so the exposure added no fidelity information the allowed set
  lacked; the grader verified this. (iii) The Standing paragraph's
  summaries of earlier reviews concern the mathematics, not the Lean
  rendering, and cannot have supplied any finding: every finding is
  derived from `Statement.lean` against the statement field. (iv) The
  findings run against the author's fidelity assertion, not with it.
  (v) The overreach was disclosed immediately and its effect stated.
- Minor overreach (the `Proof.lean` module docstring): a table of
  contents; no proof body read; no effect.
- The grader read the card body too, for this ruling and for the tier
  decision; the grader is not blind under the contract and read no
  research, roadmap targets, other claims or other reviews.

## 3. Mathematical check (grader's own)

**Re-map of `Collatz.L260.claim`.** `theorem claim : L260.statement`
(`Proof.lean` 704-727); `statement` (`Statement.lean` 236-244) is the
conjunction of 23 named parts in the manifest's `pretty` order. The
grader read every part's hypotheses and conclusion and the vocabulary
(`TInt`, `RealizesWord`, `wordK`, `wordC`, `wordD`, `xwQ`, `affineA`,
`infPrefix`, `AgreesTo`, `RealizesInf`, `oddCount`, `wordsUpTo`, the
five tables) and mapped each against the statement field:

- Rendered at equal or greater strength, conventions intact:
  `compositeIdentity` (T1, cleared, q- and c-uniform), `fixedPointUnique`
  (T1), `residueInjective` + `realizerExists` (T1 bijection legs),
  `rigidity` (T1, at `s = 0`, all integers; the card's eventual form is
  the instance at `T^s x`), `supercriticalKill` (T2 kill, q-uniform for
  odd `q >= 3`), `signKillBothSigns`, `sigmaInvolution` (T2-sigma),
  `tightFamily` (T3, all `l >= 3` versus the card's caps),
  `phaseUniformFloor`, `oddStepExact`, `growthLedger` (T3),
  `censusNegSound`/`Attained`, `censusPosSound`/`Attained` (T2 census,
  fenced `wordsUpTo 12`), `censusQ5`/`Q9` `Sound`/`Attained` (T4, fenced
  `wordsUpTo 8`). No conjunct carries a hypothesis the card lacks;
  `w != []`, `Odd q`, `Odd c`, `1 <= x`, `3 <= l` are the card's own
  conditions. `RealizesWord` reads the parity before each step;
  `AgreesTo` reads letter `w[i mod p]` at step `i`; `oddCount x j`
  counts odd values at steps `0..j-1`. `wordC` unrolls to the card's
  closed form `sum q^{k_i} 2^i`.
- Rendered as a residue tower: `companionCongruence` for T1's "unique
  2-adic realizer" (nuance iii). Accepted, as the reviewer accepted it;
  the `Z_2` sentence itself is not a conjunct, and this is recorded as a
  rendering choice, not a defect.
- Weaker as a conjunct, closed by the conjunction: `defectFloor` is the
  unreduced `2^l <= (q^k - 2^p) x + c_w`. The grader re-derived the
  card's lowest-terms form from `companionCongruence`: with
  `-D = g d`, `c_w = g a`, `g` odd (it divides odd `D`),
  `2^l | g (d x + a)` gives `2^l | d x + a`, and `x, d, a >= 1` gives
  `2^l <= d x + a`. Entailed; matches report Finding 3.
- **Not rendered (card to Lean), confirmed by the grader against
  `Statement.lean`:**
  1. The T3 PER-WINDOW COROLLARY from "over any N-step window" through
     "maximal block 60 (the constructed prefix, never again)": no
     conjunct mentions a block, segment, window, `N`, `alpha`, a defect
     count, its limit, or the 1447/60 exhibit. `block_cap` (`Proof.lean`
     614) and `defect_pigeonhole` (651) exist outside `claim`; the
     tiling and composition are not formalized (`Fidelity.lean` 482-496,
     items 2 and 4, says so). Report Finding 1 confirmed.
  2. The rational sign sentences: T2 "so `x_w < 0`", T4 "`q^k > 2^p`
     forces `x_w^{(q)} < 0`", T2-sigma "`sign(x_w(c)) = c sign(2^p -
     3^k)`". The only conjuncts mentioning `xwQ` are `fixedPointUnique`
     and `sigmaInvolution`. The sentences are proved in `Proof.lean`
     239-283 (`xwQ_neg_of_supercritical`, `xwQ_pos_of_subcritical`,
     `xwQ_pos_of_supercritical_neg`, `xwQ_neg_of_subcritical_neg`) but
     are not part of the named declaration. Report Finding 2 confirmed.
  3. The negation-conjugacy sentence and the `c = -1` inhabitation,
     rendered as `c = +1` at negative integers; the identity
     `TInt 3 1 (-x) = -TInt 3 (-1) x` is not a conjunct. Report
     Finding 4 confirmed; low.
- **Extra conjunct (Lean to card):** `seventeenCycleCells`
  (`wordD 3 w17 = -139`, `3^7 - 2^11 = 139`); the statement field has
  `3^7 = 2187 > 2048 = 2^11` but not `-139`. True, strengthening, not
  misrepresenting. Report Finding 5 confirmed.
- Axioms: manifest record `["propext", "Classical.choice",
  "Quot.sound"]`, no `sorryAx`, no `Lean.ofReduceBool`. Read from the
  generated view; not re-generated by a build in this grade.

**Recomputation (exact integers, grader's own route: card closed forms,
words enumerated by length, orbits iterated directly).** `q = 3`,
`p <= 12`: 8190 words; negative integer quotients `c_w/D` exactly
`{-1, -5, -7, -10, -17, -25, -34, -37, -41, -55, -61, -68, -82, -91,
-136}`, each realizing its word for three periods, each word
supercritical; positive quotients `{1, 2}` (plus `0` for the all-zero
word, excluded by the Lean's `0 < ...` hypothesis), each word
subcritical. `q = 5`, `p <= 8`: negatives `{-1, -2}`; `q = 9`:
`{-1, -2, -4}`. `c_w(1,1,0) = 5`, `D = -1`, `x_w = -5`. `w17` has
`k = 7`, `p = 11`, `D = -139`; the `T`-orbit of `-17` closes in 11
steps on the negatives of `{17, 25, 34, 37, 41, 55, 61, 68, 82, 91,
136}`, matching `negTable`. `T(-x) = -T_{3,-1}(x)` on `1..5000`.
`sign(x_w(c)) = c sign(2^p - 3^k)` for every word with `k >= 1`,
`p <= 10`, both signs. Tight family exact at `l = 3..20`; phase floor
`2^l <= x + 10` on `1..5000`. `gcd(c_w, 3^k - 2^p) = 5` for the word
`(1,1)`, the report's Finding 3 example. All agree with the tables and
parts in `Tables.lean` and `Statement.lean` and with the report's
Attack 5. Script in the appendix.

**Verdict warranted.** The tier law requires that the declaration
"faithfully renders the claim's whole statement" and says a declaration
proving only a fragment is a partial kernel warrant whose card "keeps
its evidence-earned tier and its standing prose explicitly names the
covered scope". The card's own carve-out ("prose-side of the kernel
delivery") is exactly that naming of scope; it does not remove the
per-window corollary, its defect-count bound, or its exhibit from the
statement field, and consequence sentences are claim surfaces under the
checklist. The reviewer's verdict follows from the law as written, and
Finding 2 stands independently of how the carve-out is read.

## 4. Grade path

PASS: the report meets the contract in every part; the reviewer's
independence is established and the disclosed overreach is ruled
non-contaminating; the mathematical core (the clause map in both
directions and the pinned numerics) checks out on the grader's own
re-map and recomputation; the verdict refuted-as-stated for the
fidelity assertion is warranted. Not FAIL: no finding in the report is
false and no coverage gap would reverse the verdict. Not WITHHELD: no
required contract or independence fact is unmet.

## 5. Tier

- **Tier 2 declined** for L260 at `bfff36c3`. The kernel proof plus
  this audit do not warrant it: the audit's verdict is refuted-as-stated
  for whole-statement fidelity, so the tier-2 branch of the tree is not
  satisfied. The card's `tier: 2` and its standing sentence "rendering
  the whole statement faithfully, confirmed by a non-author statement
  audit" are not supported by this audit and should be revised.
- **No tier asserted by this grade.** This was a fidelity audit of the
  Lean rendering, not a whole-claim refutation review of the
  mathematics, so a PASS here is not a tier-1 acceptance. Under the
  partial-kernel-warrant rule the claim keeps its evidence-earned tier
  with the covered scope named. The integrator determines that tier from
  the retained verification record under the contract. For the
  integrator's information: at `bfff36c3`, `evidence/verify/` holds only
  the blind reproduction leg (`main.py`) and its index; the card's
  Standing describes earlier independent reviews but no report or grade
  record is retained, so a tier-1 assertion needs its own graded record.

## 6. Conditions and notes for filing

1. Revise the L260 card's standing to the partial-kernel-warrant form:
   the declaration `Collatz.L260.claim` covers the 23 named parts (T1
   realizer, bijection legs, residue tower, rigidity; T2 kill and fenced
   censuses; T2-sigma kill both signs and involution; T3 unreduced
   floor, tight family, phase floor, odd step, growth ledger; T4 fenced
   censuses; the S5 cell datum). Not covered: the T3 per-window
   corollary and window exhibit (Finding 1), the three rational sign
   sentences (Finding 2), the negation-conjugacy identity (Finding 4).
   Regenerate `collatz/lemmas.md` and `collatz/standing.md` from the
   corrected source.
2. Two routes to a future tier 2, each needing a fresh fidelity audit
   at its own revision (this grade is about `bfff36c3` only): (a) add
   the missing conjuncts, for which the sign sentences already exist as
   theorems in `Proof.lean` and the per-window corollary would need the
   block/segment composition and the exhibit formalized; or (b) move
   the per-window corollary and exhibit out of the statement field into
   their own claim or the proof page, leaving a statement the
   declaration renders whole, and package the sign sentences.
3. The non-author clean-checkout Lean gate (`lake exe cache get`,
   `lake build`, `lake exe audit --check`) was run by neither reviewer
   nor grader (read-only checkout). It is the tier law's requirement at
   any future promotion; the axiom set in this grade is read from the
   generated manifest.
4. The reviewer's scratch Python leg carries no evidentiary weight; the
   grader's recomputation below is the retained spot-check and is a
   translation check, not claim evidence.
5. Dependency reading used: (e) vacuous; `collatz/standing.md` at
   `bfff36c3` row `| L260 | schedule rigidity | wall | proved | 2 |
   Collatz.L260.claim |`; no other claim's standing was consumed.
6. On filing, strip the scratch path from the report citation and cite
   the report and this grade by repository path and the subject by
   revision `bfff36c3`, per the git-identity convention.

## Appendix: grader recomputation script (Python 3, standard library)

```python
from fractions import Fraction
from itertools import product
from math import gcd

def T(q, c, x):
    return (q * x + c) // 2 if x % 2 else x // 2

def cw(q, w):                 # card: sum over one-positions i of q^{k_i} 2^i
    p = len(w)
    return sum(q ** sum(w[j] for j in range(i + 1, p)) * 2 ** i
               for i in range(p) if w[i])

def D(q, w):
    return 2 ** len(w) - q ** sum(w)

def realizes_inf(q, c, x, w, reps=3):
    for i in range(len(w) * reps):
        if (x % 2 == 1) != bool(w[i % len(w)]):
            return False
        x = T(q, c, x)
    return True

def census(q, P):
    neg, pos = {}, {}
    n = 0
    for p in range(1, P + 1):
        for w in product((0, 1), repeat=p):
            n += 1
            c, d = cw(q, w), D(q, w)
            assert d % 2 == 1 and d != 0
            if c % d == 0:
                x = c // d
                (neg if x < 0 else pos)[x] = w
                assert realizes_inf(q, 1, x, w)
                sup = q ** sum(w) > 2 ** p
                assert (x < 0) == sup
    return n, sorted(neg), sorted(pos)

n, neg, pos = census(3, 12)
print("q=3 p<=12 words", n, "neg", neg, "pos", pos)
print("q=5 p<=8", census(5, 8)[1], " q=9 p<=8", census(9, 8)[1])
w110 = (1, 1, 0)
print("c_w(110)", cw(3, w110), "D", D(3, w110), "x_w", Fraction(cw(3, w110), D(3, w110)))
w17 = (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)
print("w17 k", sum(w17), "p", len(w17), "D", D(3, w17), "2^11-3^7", 2**11 - 3**7)
orb, x = [], -17
for _ in range(11):
    orb.append(x); x = T(3, 1, x)
print("orbit from -17 closes", x == -17, "members", sorted(-v for v in orb))
print("negation conjugacy on 1..5000",
      all(T(3, 1, -x) == -T(3, -1, x) for x in range(1, 5001)))
ok = True
for p in range(1, 11):
    for w in product((0, 1), repeat=p):
        if sum(w) == 0: continue
        for c in (1, -1):
            xw = Fraction(c * cw(3, w), D(3, w))
            ok &= (xw > 0) == (c * D(3, w) > 0)
print("sign(x_w(c)) = c sign(2^p-3^k), k>=1, p<=10:", ok)
def agree_len(x, w, cap=200):
    l = 0
    while l < cap and (x % 2 == 1) == bool(w[l % len(w)]):
        x = T(3, 1, x); l += 1
    return l
print("tight l=3..20", all(agree_len(2**l - 5, w110) == l for l in range(3, 21)))
print("phase floor 1..5000", all(2 ** agree_len(x, r) <= x + 10
      for x in range(1, 5001) for r in [(1,1,0),(1,0,1),(0,1,1)]))
print("gcd(c_w, 3^k-2^p) for (1,1):", gcd(cw(3, (1, 1)), -D(3, (1, 1))))
```

Expected output: 8190 words; negatives `[-136, -91, -82, -68, -61,
-55, -41, -37, -34, -25, -17, -10, -7, -5, -1]`; positives `[0, 1, 2]`;
`q=5` `[-2, -1]`; `q=9` `[-4, -2, -1]`; `x_w = -5`; `D(w17) = -139`;
orbit closes with the eleven members listed above; every remaining line
`True`; gcd `5`.
