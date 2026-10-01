---
name: theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a/grade
title: Grade of the L328 refutation-charge whole-claim review
desc: |
  Grade of the L328 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks (the reviewer's over-read of the card body ruled non-voiding),
  the grader's own exact re-derivation of every load-bearing step and
  reruns of the author evidence; grade PASS asserting tier 1 for the
  derivation from Rhin's published Proposition (7), the CF-control form
  and the consumption arithmetic under its stated hypothesis, with filing
  conditions.
tags: []
sources: []
created: 2026-09-18T04:15:00Z
updated: 2026-09-18T04:15:00Z
---

# Grade of the L328 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this grading
assignment; no messages sent or received; nothing delegated; no web access.

- Report graded:
  `collatz/theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/refutation_review_a9fa24a6a/report.md`
- Subject: revision `a9fa24a6a` (`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`),
  read in a read-only checkout whose HEAD is that commit; the subject paths
  are unchanged against it (`git diff a9fa24a6a HEAD --stat` on the claim
  folder, `tools/` and the Rhin library folder is empty). The live checkout
  is at the same revision, so the dependency reading at grading equals the
  frozen one.
- Subject paths (repository-relative, all read by the grader):
  `collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md`,
  `.../_proof.md`, `.../sources_and_sharpening.md`, `.../evidence/_index.md`,
  `.../evidence/main.py`, `.../evidence/assets/wu2000_p82_prop_III_1_1.png`,
  `collatz/library/rhin_1987_pade_effective_measures/proposition.md`, the held
  PDF `collatz/library/rhin_1987_pade_effective_measures/rhin_1987_pade_effective_measures.pdf`
  (PDF pages 5-7 = printed pp. 159-161), `collatz/standing.md` row L328,
  `tools/core/harness.py` (`Checker.finish`), `wiki/verification.md` (whole),
  `wiki/anatomy.md` (Claims, Tiers, Library cards).

## Grade

**PASS.** Verdict accepted as written in the report: **refutation-failed**.

**Tier asserted: 1.** This is a refutation-charge whole-claim review of a
tier-0 claim with no Lean declaration; its verdict is refutation-failed and
the report meets the contract, so under `wiki/verification.md` ("For tier 1,
a PASS grade on a refutation-charge whole-claim review whose verdict is
refutation-failed is that acceptance") this PASS is the tier-1 acceptance.
The card records tier 1 citing this grade and asserts none of its own. Tier 2
is not in reach and is not asserted: no kernel proof exists for L328.

## 1. Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and model, independence facts, frozen commit
  (short and full), repository-relative paths read, explicit not-read list,
  claim scope and the exactness convention (`x^(14.3)` = positive `t` with
  `t^10 = x^143`), location of the independent reasoning and of the check
  code with rerun instructions. Present.
- Independence section: separation from authorship, allowed vs actually read
  material, subject unchanged (commit resolves, diff empty), no excluded
  communication, two disclosed deviations. Present.
- (a) Restatement in the reviewer's own words, quantifiers and convention
  preserved, all four clauses of the statement field covered. Present.
- (b) Checklist verdicts: all seven canonical modes, all twelve named
  patterns, the Collatz-specific 2-adic item, and the two neighboring
  disciplines each carry an explicit verdict or an explicit "not applicable".
  Present and complete.
- (c) Three weakest steps re-derived. Present.
- (d) Strongest attack (source-premise attack) with why it failed, and the
  second strongest (counterexample search). Present.
- (e) Dependencies: consumed rows derived from the frozen bytes (none), the
  subject's own row quoted at `a9fa24a6a`, the external premise and the
  conditional clause identified as hypotheses. Present.
- Attacks (A1-A11), numbered findings (1-7) each with severity and
  load-bearing status, verdict written in full, limitations, and the
  independent check code with rerun line. Present.

No part is missing; nothing in the contract is void.

## 2. Independence check

Facts from the report: fresh context, assignment text only, no messages, no
delegation, no web access, frozen subject unchanged. Two deviations were
disclosed by the reviewer; I resolve them as follows.

**Deviation 1 (over-read of the card body).** The reviewer printed the whole
`_index.md`, which exposed the Significance, Provenance-grade, How-to-verify,
Standing and Roadmap prose that the assignment excluded. I rule this
**non-voiding**, on these grounds:

- The material is committed content of the frozen subject's own claim card,
  not the author's private plans, memory, sibling verdicts or unrelated
  approach information; it was reached by one `cat` of a listed file, not by
  a search.
- Its only verification-flavored content is the author's description of an
  earlier, unretained pass and the assertion that it found nothing. The
  existence and outcome of that pass were already in the allowed set
  (`evidence/main.py` docstring lines 9-11 and `evidence/_index.md`: "the two
  independent harness designs the claim has survived (the author's and a
  fresh-context verifier's)"), so the exclusion could not have kept that
  anchor out. The incremental content is the list of that pass's seams, and
  every one of them (transcription, `H >= 2`, the kappa bracket, the window
  floors) is already enumerated in the allowed statement field.
- The report's content does not depend on the excluded material: every
  attack is derived from the statement, proof, evidence and primary source,
  and I reproduced the load-bearing ones from those files alone (section 3).
  The report shows independent judgment beyond the excluded prose: Findings
  1, 3, 4, 6 and 7 do not appear there, and Finding 5 faults that prose.
- The exposure was disclosed immediately and before any attack was run.

A reader applying the strictest sentence of the law ("If excluded content
reached the reviewer's context, use a fresh reviewer") to the assignment's
own exclusion list would grade WITHHELD instead; I record that reading and
reject it here because the content test the grading assignment sets
("whether its content could only have come from excluded material") is met
with margin, and the exposed text added no anchor the allowed set did not
already carry.

**Deviation 2 (source-fidelity reads).** The Rhin library result page, the
primary's printed pp. 159-161, the two `tools` routines the evidence imports
and `Checker.finish` are required inputs for the commissioned transcription
check and for auditing the evidence program. None is an excluded category
(research, roadmap, another review or grade, another claim's
`evidence/verify/`). Allowed.

Nothing in the report could only have come from excluded material. The
independence requirement is met.

## 3. Mathematical check (grader's own)

I did not take the verdict on trust. Re-derived and recomputed, using my own
script (standard library only; exact integers and Fractions for every
load-bearing comparison; 150-digit decimal for orientation values only):

- **Case A floors.** `2^79 < 3^50`, `3^5 < 2^8`, `3^2050 > 2^3249`,
  `3^205 < 2^327` as exact integers; `3249/2050 - 79/50 = 1/205` and
  `8/5 - 327/205 = 1/205` as exact rationals; `360 q^14.3 >= 360 > 205` for
  `q >= 1`. Case A closes strictly without Rhin. Agrees with A5.
- **Case B hypothesis seam (load-bearing step 1).** Algebraically:
  `p/q > 79/50 > 1` and `q >= 1` give `p > q >= 1`, so `p >= 2` and
  `max(|-p|, |q|) = p`. Exhaustively on a range disjoint from the reviewer's
  (`q <= 3000`, `p in [-10, 3q]`, integer comparisons `50p > 79q`,
  `5p < 8q`): no in-window pair violates `p > q`, `p >= 2`, `H = p`; no
  integer lies in `(79/50, 8/5)`, so `q = 1` is Case A. Agrees with A4 and
  (c)1.
- **Transcription of Rhin (7) (load-bearing step 1, premise side).** I
  rendered printed p. 160 of the held PDF to an image and read it: "Soient
  u0, u1, u2 trois entiers tels que H = max(|u1|,|u2|) >= 2. Alors la forme
  Λ = u0 + u1 log 2 + u2 log 3 vérifie (7) |Λ| >= H^(-13,3). De plus pour
  H >= H0 (H0 effectivement calculable) (8) |Λ| >= H^(-7,616)." The
  threshold clause attaches to (8) only; `u0` is unrestricted; the log is
  natural (p. 159-160 give `μ(log 2) = 4,622...`, Apéry's value for ln 2,
  and the Proposition is introduced "En étudiant log(2/3) et log(4/3)"). I
  also viewed the pinned Wu page image: identical statement, `H > H0` on the
  companion, six polynomials and exponents as quoted. Agrees with A1, A2,
  A3 and Finding 7.
- **Kappa bracket (load-bearing step 2).** With my own bracket of `ln 2`
  from a different series than the evidence's `2 atanh(1/3)` and the
  reviewer's decimal (`ln 2 = sum_{k>=1} 1/(k 2^k)`, 200 terms, tail
  `< 2^-200/201`), the exact integer comparisons
  `8^133 * hi_num^10 < 360^10 * 5^133 * hi_den^10` and
  `8^133 * lo_num^10 > 359^10 * 5^133 * lo_den^10` both hold; `8^133 = 2^399`;
  the value is `359.4357168...`. So `(8/5)^13.3 ln 2 < 360`, `359` fails,
  and the Case B chain
  `|L3 - p/q| = |q ln3 - p ln2|/(q ln2) >= p^-13.3/(q ln2) > 1/((8/5)^13.3 ln2 q^14.3) > 1/(360 q^14.3)`
  has two strict steps. Agrees with A6 and (c)2.
- **CF control and measure on convergents.** Own integer Gauss-map
  continued fraction of `log2 3` (no series, no floats): partial quotients
  `[1,1,1,2,2,3,1,5,2,23,2,2,1,1,55,1]`, denominators
  `1,1,2,5,12,41,53,306,665,15601,31867,79335,111202,190537,10590737,10781274`;
  `q_(k+1)^10 < 360^10 q_k^133` on all 15 consecutive pairs including
  `k = 0`; and the measure on every certified convergent via the sandwich
  lower bound `|L3 - p_k/q_k| > 1/(q_k(q_k + q_(k+1)))`, i.e.
  `360^10 q_k^143 > (q_k(q_k + q_(k+1)))^10`. Agrees with A7, A8, (c)3.
- **Consumption arithmetic.** `P = 10^7980 * 360^100 * 1000002^100 * 2^53`
  has `bit_length - 1 = 29404` and `2^29403 < P < 2^29405`;
  `100 * 13.3 * 6 = 7980` so `log2 P = 100 T`; `T = 294.04328652...`;
  `2^53 * ln2_lo^100 > 1` so `53/100 > log2(1/ln 2) = 0.52876...`. Agrees
  with A9.
- **Evidence program rerun** from the frozen checkout with `PYTHONPATH`
  set to the frozen `tools` (import resolved to that checkout's
  `tools/__init__.py`): `--quick` exit 0,
  `ALL CHECKS PASS (11 checks)`, 0.27 s user; full exit 0, 11 checks,
  1.65 s user; both report 14 certified CF terms. Agrees with A10 and the
  card's reproducibility notes.
- **Planted controls** (scratch copies; checkout untouched): `KAPPA = 359`
  with the kappa leg's literal changed, exit 1; `KAPPA = 359` in the
  measure legs only, exit 0; `MU10 = 130`, exit 0. Agrees with A11 / P1, P5,
  P6 and supports Finding 3.
- **Finding 1 probe.** From the control `q_(k+1) < 360 q_k^13.3` alone, the
  convergent lower bound gives the measure with constant at most `361`
  (`q_k + q_(k+1) < 361 q_k^13.3`), not provably `360`. The reviewer's
  reading (same exponent, constant not preserved) is correct; the
  statement's asserted inequality is the forward form, which is proved, so
  the word "equivalent" is a wording overstatement, not a false proposition
  about the objects.
- **Dependencies.** `grep` over the statement field, `_proof.md`,
  `evidence/main.py` and `evidence/_index.md` finds no claim id other than
  `L328` itself; `L3` occurs only as notation for `log2 3`, defined in the
  statement's first sentence. `sources_and_sharpening.md` links library
  pages only. `depends_on: []` is correct; no premise row is read. The
  external premise Rhin (7) is a published theorem consumed as published,
  read status "claims checked; proof not verified", and that limitation is
  disclosed on the proof, the card and the library page as
  `wiki/anatomy.md` (Library cards) requires.

Assessment of the findings' severities: Findings 1, 2, 6 and 7 are wording
and notation notes; Finding 3 and 4 are correct readings of what the harness
can and cannot test, and the proof already states that the warrant for
infinitely many `q` is Rhin (7); Finding 5 is a real checklist item
("verifier quotations are claims") on the evidence docstring, the evidence
index and the card's Standing prose, from which the card derives no standing
(tier 0 is asserted). None defeats a load-bearing step or the frozen
statement. The verdict refutation-failed is warranted by what I checked.

## 4. Conditions

1. **Filing.** File the report and this grade under
   `collatz/theory/g1_tower/L328_rhin87_effective_measure/evidence/verify/`,
   identifying the subject by revision `a9fa24a6a` and the paths above, with
   reviewer and grader named by role and model only. Retain the reviewer's
   quoted `indep_check.py` as a runnable file beside the report so the
   computational cross-check is not scratch-only. Carry the independence
   ruling of section 2 (the over-read and its resolution) onto the filed
   record.
2. **Standing reconciliation in the same change.** The card records tier 1
   citing this grade and asserts none of its own; the Standing paragraph and
   the Roadmap's open tier-1 item are rewritten accordingly. Repair the
   verifier characterizations without a retained ruling (Finding 5):
   `evidence/main.py` docstring lines 9-11, `evidence/_index.md`, and the
   card's Standing description of the earlier unretained pass must be
   dropped or pointed at the retained record; harness-provenance facts may
   stay.
3. **Scope of the tier.** Tier 1 covers the derivation from Rhin's published
   Proposition (7) to EIM(14.3, 360, 1), the CF-control form, and the
   consumption arithmetic under its stated hypothesis. It does not certify
   Rhin's proof (read status "claims checked; proof not verified") nor the
   u=1 depth-reduction formula, whose provenance the statement places with
   the reduction. Keep both disclosures visible on the card.
4. **Wording repairs (recommended, non-blocking).** Finding 1 ("equivalent
   consumption interface" to "equivalent up to the constant" or "consequence
   form"), Finding 2 (keep the "under the u=1 depth-reduction formula"
   qualifier in the `desc`), Finding 6 (avoid `L3` as notation in the
   statement field). Any such edit changes the card after the reviewed
   revision; the standing line must then say whether the current text is the
   reviewed text, per `wiki/verification.md`.
5. **Dependency reading.** None consumed; verified against the live ledger at
   `a9fa24a6a` at grading. No pending dependency exists, so no prospective
   reading applies.

## Grader spot-check code

Rerun: save as `grader_check.py` and run `python3 grader_check.py`
(standard library only; about one minute, dominated by the exhaustive
`q <= 3000` seam loop). Prints the values quoted in section 3 and ends with
`ALL GRADER CHECKS PASS`; run verbatim at grading, exit 0, 51.6 s user.

```python
from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 150

# Case A window floors, exact integers
assert 2**79 < 3**50 and 3**5 < 2**8 and 3**2050 > 2**3249 and 3**205 < 2**327
assert Fraction(3249, 2050) - Fraction(79, 50) == Fraction(1, 205)
assert Fraction(8, 5) - Fraction(327, 205) == Fraction(1, 205)
assert 360 > 205

# Case B seam: in-window (50p > 79q, 5p < 8q) => p > q >= 1, p >= 2, H = p
viol = [(p, q) for q in range(1, 3001) for p in range(-10, 3 * q + 1)
        if 50 * p > 79 * q and 5 * p < 8 * q
        and not (p >= 2 and p > q and max(abs(-p), abs(q)) == p)]
assert viol == []
assert not any(50 * p > 79 and 5 * p < 8 for p in range(-5, 6))   # q = 1 is Case A

# kappa bracket with an own ln 2 series: ln 2 = sum_{k>=1} 1/(k 2^k)
K = 200
s = sum((Fraction(1, k * 2**k) for k in range(1, K + 1)), Fraction(0))
ln2_lo, ln2_hi = s, s + Fraction(1, (K + 1) * 2**K)
assert Decimal(ln2_lo.numerator) / ln2_lo.denominator < Decimal(2).ln() < Decimal(ln2_hi.numerator) / ln2_hi.denominator
A, B = ln2_hi.numerator, ln2_hi.denominator
Al, Bl = ln2_lo.numerator, ln2_lo.denominator
assert 8**133 * A**10 < 360**10 * 5**133 * B**10          # kappa = 360 valid
assert 8**133 * Al**10 > 359**10 * 5**133 * Bl**10        # 359 invalid
assert 8**133 == 2**399
print("(8/5)^13.3 ln2 =", (Decimal(8) / 5) ** (Decimal(133) / 10) * Decimal(2).ln())

# integer Gauss-map CF of log2 3 (no series, no floats)
def cf_log2_3(n):
    a2, a3, b2, b3 = 0, 1, 1, 0
    out = []
    for _ in range(n):
        j = 0
        while True:
            u, v = (j + 1) * b2 - a2, (j + 1) * b3 - a3
            if u <= 0 and v <= 0: le = True
            elif u >= 0 and v >= 0: le = False
            elif u > 0: le = 2**u <= 3**(-v)
            else: le = 3**v <= 2**(-u)
            if not le: break
            j += 1
        out.append(j)
        a2, a3, b2, b3 = b2, b3, a2 - j * b2, a3 - j * b3
    return out
cf = cf_log2_3(16)
P, Q = [0, 1], [1, 0]
for a in cf:
    P.append(a * P[-1] + P[-2]); Q.append(a * Q[-1] + Q[-2])
conv = list(zip(P[2:], Q[2:]))
print("cf", cf, "\nq_k", [q for _, q in conv])
assert [q for _, q in conv][:10] == [1, 1, 2, 5, 12, 41, 53, 306, 665, 15601]
assert all(q2**10 < 360**10 * q1**133 for (_, q1), (_, q2) in zip(conv, conv[1:]))
for (_, q1), (_, q2) in zip(conv, conv[1:]):                   # measure on convergents
    assert 360**10 * q1**143 > (q1 * (q1 + q2))**10

# consumption arithmetic
prod = 10**7980 * 360**100 * 1000002**100 * 2**53
assert 2**29403 < prod < 2**29405 and prod.bit_length() - 1 == 29404
assert 100 * 133 * 6 == 7980 * 10
assert 2**53 * ln2_lo.numerator**100 > ln2_lo.denominator**100   # 53/100 > log2(1/ln 2)
T = (Decimal(133) / 10) * (Decimal(10)**6).ln() / Decimal(2).ln() + Decimal(360).ln() / Decimal(2).ln() + Decimal(1000002).ln() / Decimal(2).ln() + Decimal(53) / 100
print("T =", T)
assert Decimal("294.03") < T < Decimal("294.05")
print("ALL GRADER CHECKS PASS")
```

Evidence reruns: from the checkout root,
`PYTHONPATH=. python3 collatz/theory/g1_tower/L328_rhin87_effective_measure/evidence/main.py --quick`
and the same without `--quick`; both exit 0 with `ALL CHECKS PASS (11 checks)`
and 14 certified CF terms at `a9fa24a6a`.
