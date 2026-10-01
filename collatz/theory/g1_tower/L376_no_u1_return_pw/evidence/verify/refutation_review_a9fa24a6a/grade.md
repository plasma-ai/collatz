---
name: theory/g1_tower/L376_no_u1_return_pw/evidence/verify/refutation_review_a9fa24a6a/grade
title: Grade of the L376 refutation-charge whole-claim review
desc: |
  Grade of the L376 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks with a ruling on the disclosed exposure, the grader's own
  third-route enclosure of log2(3) and re-derivation of LEMMA PW, LEMMA D
  and the chain, reruns of the author evidence and the reviewer's leg;
  grade PASS, the tier-1 acceptance once L328 stands at tier at least 1
  with no stale mark, in the order L328 then L376, with filing conditions.
tags: []
sources: []
created: 2026-09-18T04:00:00Z
updated: 2026-09-18T04:00:00Z
---

# Grade of the L376 refutation-charge whole-claim review

***

**Grader:** separately spawned fresh-context session, Claude Fable 5.1.
Independence facts: distinct from the author and from the reviewer; given
only this grading assignment; no messages received or sent; no delegation;
no other review, grade or research page read.

**Report graded:**
`collatz/theory/g1_tower/L376_no_u1_return_pw/evidence/verify/refutation_review_a9fa24a6a/report.md`
with its independent leg `independent_check.py`, its recorded output
`independent_check_output.txt`, and the planted-control copies under
`plants/` beside it (temporary location; see condition 1).

**Subject:** L376 (THEOREM NO-U1-RETURN-PW) at revision `a9fa24a6a`
(`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`), paths
`collatz/theory/g1_tower/L376_no_u1_return_pw/_index.md` (the `statement:`
field is the claim), `_proof.md`, `coverage.md`, `evidence/_index.md`,
`evidence/main.py`; dependency `collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md`
(statement field and `status`/`tier`/`depends_on` lines); standing rows
`| L328 |` and `| L376 |` of `collatz/standing.md`. At grading,
`git diff a9fa24a6a HEAD -- <paths>` is empty and the worktree is clean, so
the frozen bytes are the bytes read.

## Grade

**PASS.** The report meets the full contract, its independence holds, and its
verdict **refutation-failed** is warranted by the checks below.

## Tier

**Tier 1 is not asserted at the standing recorded at a9fa24a6a.** Clause (b)
of the frozen statement is load-bearing on L328, which stands at tier 0 with
`depends_on: []` and no review record, and the contract's part (e) rules
that a tier-0 load-bearing citation fails the audit. The statement labels the
consumption in the clause itself ("consuming the L328 depth law
eim(14.3, 360, 1)") and lists L328 in `depends_on`, so nothing conditional
is presented as unconditional, but the clause is a consumed premise, not an
explicit hypothesis, and the tier is a whole-statement tier.

**Conditional acceptance.** This PASS is the tier-1 acceptance of the whole
statement of L376 at the moment L328 stands at tier at least 1 with no
`standing: stale` mark in the live ledger, in the order L328 first, then
L376, recorded on both cards. No new review of L376 is needed for that step:
the reviewer verified, and I confirm from `_proof.md` section 3, that the
proof consumes exactly L328's statement field (the two-sided strict measure
|L3 - p/q| > 1/(360 q^{143/10}) for all integers p and all q >= 1, applied
once at (p, q) = (N', O) with O >= 1) and nothing about its derivation.

Every other sentence of the statement — E >= 1, clause (a) with both of its
forms, the kappa = 57 integer-optimality sentence, the Coverage sentence in
both forms with the "strictly wider" inclusion, and the clause-(a) half of
the Benchmark sentence — consumes no ledger row and survived the review under
the full contract. Until L328 is promoted, the card stays at tier 0 and its
standing prose may record this graded review and the scope it warrants.

## Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and model, independence facts, frozen
  revision (short and full), the read set path by path, the exact claim
  scope and convention (`[map: T]`, the `statement:` field including its
  consequence sentences), the independent leg's location and rerun line.
- Independence section, with one exposure disclosed (ruled on below).
- (a) Restatement: preserves the quantifiers (every such pair; all p, all
  q >= 1 in L328's measure; O <= Q_57 in clause (a)), the scope conditions
  (N >= 1, X_f >= 1, both ends anchors, m_B = m_A) and the convention.
  I re-mapped it against the statement field: the six items are the
  statement's six sentences, with no strengthening or omission.
- (b) Checklist verdicts: all seven canonical modes, the Collatz-specific
  2-adic item, and all twelve named patterns carry an explicit verdict or an
  explicit not-applicable; the two neighboring disciplines are addressed.
- (c) Weakest steps: three re-derivations (LEMMA PW with the k = 0 corner,
  LEMMA D, the chain and constants).
- (d) Strongest attack: the fence between q_14 and q_217, attacked by
  re-derivation and by a structurally different computational route
  (convergents plus Legendre, `decimal` enclosure); a secondary
  counterexample search with its own walker.
- (e) Dependencies: the consumed-row list (L328 only) is derived from the
  frozen statement and proof, and I confirm it: the statement names only
  L328; `_proof.md` names L328 as premise and L377 as successor;
  `coverage.md` names no row. The reading used (frozen ledger = HEAD at
  filing, L328 tier 0, no stale mark) and the load-bearing analysis per
  sentence are recorded. No dependency is pending; no assignment defect.
- Attacks run, numbered findings (six), verdict spelled in full,
  limitations, independence facts: all present.
- Reproducibility of the reviewer's own record: the leg is standard-library
  Python with a rerun line; I reran it at a9fa24a6a and it printed 26 `[ok]`
  lines and `ALL CHECKS PASS`, exit 0 (15.6 s here).
- The record names roles and a model only; it contains no person, seat,
  session or harness identifier.

## Independence check

The reviewer discloses one exposure: displaying `_index.md` whole exposed
the card's "Current standing" prose, which recounts that earlier independent
passes occurred and that no record of them is retained. Ruling: **not a
contamination.** The claim card is the claim's canonical page and is inside
the exact subject; its standing prose is committed corpus text, not the
author's private plans, memory, motivating narrative, or a sibling verdict.
It contains no mathematical content beyond `_proof.md` and `coverage.md`, no
attack, and no verdict detail that could steer a review. The report's
content bears this out: its structurally distinct legs and its novel
finding (a_267 = 75 missing from the exceedance list, which no page of the
subject states) could only come from independent work on the allowed set.
The reviewer read nothing else outside the allowed set, delegated nothing,
and received nothing. For future assignments, the statement field should be
extracted by a targeted command or frozen into the assignment text so this
exposure does not recur; that is hygiene, not a defect here.

## Mathematical check (not taken on trust)

I re-derived the two load-bearing steps and reran the evidence.

**LEMMA PW.** For 1 <= q < q_K, k = max{j : q_j <= q} gives q_k <= q <
q_{k+1} and k <= K - 1. For L3, a_1 = 1 gives q_0 = q_1 = 1, so k >= 1 and
the classical k = 0 exception never arises. Lagrange's law gives
|q alpha - p| >= |q_k alpha - p_k| for every integer p; the complete-quotient
identity |q_k alpha - p_k| = 1/(alpha_{k+1} q_k + q_{k-1}) with
alpha_{k+1} < a_{k+1} + 1 and q_{k-1} <= q_k gives
|q_k alpha - p_k| > 1/((a_{k+1} + 2) q_k) >= 1/(kappa q_k); dividing by q
and using q_k <= q gives |alpha - p/q| > 1/(kappa q^2), strict. With K = 217
and max{a_1..a_217} = 55, kappa = 57 on 1 <= q < q_217, i.e. O <= Q_57.
Correct. The reviewer's Legendre reduction is also valid: if
57 q^2 |L3 - p/q| <= 1 then q^2 |L3 - p/q| < 1/2, so p/q in lowest terms is a
convergent p_k/q_k with k <= 216 and q = d q_k, whence
q^2 |L3 - p/q| >= q_k^2 |L3 - p_k/q_k| = 1/c_k > 1/57, a contradiction.

**LEMMA D and the chain.** With y = x + 1: an odd step gives
y' = (3x + 3)/2 = 3y/2 exactly; an even step gives y' = (y + 1)/2 =
(y/2)(1 + 1/y). Telescoping, y_N = y_0 3^O 2^{-N} P; mantissa return gives
y_N/y_0 = 2^{d_B - d_A}; so 2^{N'} = 3^O P. x_0 odd forces O >= 1; E = 0
gives 2^{N'} = 3^O, impossible (also when N' <= 0); so E >= 1 and P > 1,
Lambda = N' ln2 - O ln3 = ln P > 0. Even-step y_i >= X_f + 1 gives
Lambda < E/(X_f + 1). Lambda = O ln2 |N'/O - L3| > ln2/(kappa O^{mu-1}) from
a measure at (N', O). Hence log2 X_f < (mu - 1) log2 O + log2 kappa +
log2 E + log2(1/ln2), and log2(1/ln2) = 0.528766 < 53/100. Clause (a):
(mu, kappa) = (2, 57) on O <= Q_57; clause (b): (14.3, 360) from L328's
statement. E <= N - 1 < N + 2 gives the second form. Coverage: with all
values > 2^F take X_f = 2^F; the (N+2)-form contrapositive follows, and the
E-form follows from X_f + 1 < 57 O E/ln2; the (N+2)-region lies strictly
inside the E-region because E < N + 2 and 2^{-0.53} = 0.6926 < ln2 = 0.6931.
kappa-optimality: c_13 > 56 means |L3 - p_13/q_13| < 1/(56 q_13^2), so 56
and every smaller integer fail at q_13 while 57 holds on the whole fence.

**Third-route computation** (grader's own; shares no primitive with the
author's `tools.core.exactlog` or the reviewer's `decimal`): log2(3) enclosed
by exact fixed-point atanh series (ln2 = 2 atanh(1/3), ln(3/2) = 2 atanh(1/5),
2400 bits, floor and tail errors bounded by integer counts), converted to an
exact rational enclosure of width about 2^{-2389}; continued fraction by
common prefix of both ends minus one digit, agreed to index 681. Results:
q_13 = 190537, p_13 = 301994, q_14 = 10590737; the exact integer comparison
2^301994 > 3^190537 holds; max{a_1..a_217} = 55 exactly at {14, 46};
a_218 = 100, a_230 = 964, a_243 = 88, a_267 = 75, a_330 = 2436,
a_528 = 3308; the exceedances of 55 on indices 218..330 are exactly
(218, 100), (230, 964), (243, 88), (267, 75), (330, 2436), confirming
Finding 2; q_217 and Q_57 have 107 digits and exceed 10^100; every
c_k < 57 for k <= 216; the sandwich a_{k+1} + q_{k-1}/q_k < c_k < a_{k+1} + 2
holds for k = 1..216; max(a_{k+1} + 2) over k <= 216 is 57;
c_13 = 56.39439064... (in (56.3943, 56.3944)), c_45 in (55.7533, 55.7534),
c_45 < c_13; direct sweep 57 q |q L3 - p| > 1 for all q <= 200000;
log2(1/ln2) = 0.528766 < 0.53; clause-(a) benchmark 46.226030 in
(46.2259, 46.2261); clause-(b) benchmark 294.0433 in (294.03, 294.05);
2^{-0.53} < ln2. LEMMA D by my own walker over all equal-mantissa anchor
pairs from odd seeds below 3000 within 600 T-steps: 4453 pairs, identity
2^{N'} = 3^O P exact in every case, E >= 1, side law 2^{N'} > 3^O,
smallness P <= (1 + 1/(X_f + 1))^E, and (X_f + 1) ln2 < 57 O E on all.

**Evidence program.** `evidence/main.py` rerun verbatim from the frozen
bytes with the repository `.venv`: full mode exits 0 with
`ALL CHECKS PASS (14 checks)` in 3.6 s here; the reproducibility notes
hold. Planted controls: I diffed the reviewer's P1, P3 and P5 copies against
the frozen `main.py` and they are exactly the edits described; P1
(57 -> 56 in the sweep) fails check 3 and exits 1; P5 (leg 9's clause
constant 57 -> 1) passes all 14 checks, confirming Finding 3.

**One transcription slip in the report, not verdict-bearing.** Sections (b)
and (d) write c_13's bracket as (56.3944, 56.3944 + 10^-4) and
(56.3944, 56.3945). The exact value is c_13 = 56.39439064..., so the
correct interval at that resolution is (56.3943, 56.3944); the report copied
its own four-decimal display as an interval end. The reviewer's code checked
(56.393, 56.395), which holds, as do 56 < c_13 < 57 and the card's 56.394.
No conclusion of the report or of the claim moves.

## Dependency standing at grading

| Row | Standing at a9fa24a6a (`collatz/standing.md`, HEAD at grading) | Load-bearing in L376 |
|---|---|---|
| L328 | proved, tier 0, no stale mark, `depends_on: []` | Clause (b) and the clause-(b) half of the Benchmark sentence only |

Part (e) fails for clause (b) at this standing; it passes for every other
sentence of the statement, none of which cites a row.

## Conditions

1. The integrator files the report, `independent_check.py`,
   `independent_check_output.txt` and this grade under
   `collatz/theory/g1_tower/L376_no_u1_return_pw/evidence/verify/`, keeping
   the report's subject revision, paths, scope and verdict; the `plants/`
   copies are scratch and need not be retained (Appendix B of the report
   records the recipe).
2. The card records this review and grade by role and model, asserts no
   tier of its own, and stays at tier 0 while L328 is at tier 0. Its
   standing prose may state that the whole statement survived a graded
   refutation-charge review at a9fa24a6a and that promotion waits only on
   L328's standing.
3. When L328 reaches tier at least 1 with no stale mark, L376 is promoted to
   tier 1 citing this grade, in the order L328 then L376, recorded on both
   cards; no new review of L376 is required for that step. If L328 is
   instead refuted or returns to open, L376 becomes stale per the standing
   rules, and the surviving-fragment proof for the clause-(a) sentences is
   this record, which does not by itself discharge the whole-claim debt.
4. When filing, correct the two c_13 interval sentences in the report to
   (56.3943, 56.3944), as an in-place edit that changes no verdict.
5. The non-load-bearing findings 2 and 4 (the omitted a_267 = 75 in
   `_proof.md` section 1 and `coverage.md` section 4; the "at natural E"
   wording in `coverage.md` section 3) are corrections for the maintainers
   to make on the source pages; they do not alter the frozen statement or
   this grade.

## Grader's read set

Read: the report and its beside-files; `wiki/verification.md` (whole);
`wiki/anatomy.md` "Tiers"; the L376 pages and evidence listed under Subject;
L328's `statement:` field and its `status`, `tier`, `depends_on` lines;
`collatz/standing.md` header and the L328 and L376 rows. Executed as a black
box: `evidence/main.py` and the reviewer's leg. Not read: research pages,
roadmaps outside the L376 card, other claims' reviews or grades,
`collatz/lemmas.md`, L328's proof or evidence, the `tools/` source, any file
of L377 or L381.

## Appendix — grader's spot-check code

Standard library only; run with `<repo>/.venv/bin/python grader_spot.py`
(Python 3.12, about 10 s, exit 0 iff all checks pass).

```python
"""Grader spot check for L376 at a9fa24a6a. Third route: log2(3) enclosed by
exact fixed-point atanh series (ln2 = 2 atanh(1/3), ln(3/2) = 2 atanh(1/5)),
no tools.core.exactlog, no decimal. Then CF, fence facts, c_k brackets,
LEMMA D identity by an independent walker, benchmark by 60-digit decimal."""
from fractions import Fraction
from decimal import Decimal, getcontext
import sys

S = 2400  # bits of fixed point (~722 digits)
ONE = 1 << S

def atanh_series_bounds(inv, S):
    """bounds on sum_{n>=0} 1/((2n+1) inv^(2n+1)) scaled by 2^S: (lo, hi)."""
    lo = 0
    n = 0
    count = 0
    while True:
        den = (2 * n + 1) * inv ** (2 * n + 1)
        term = ONE // den
        if term == 0:
            break
        lo += term
        count += 1
        n += 1
    hi = lo + count + 2  # each floor lost < 1 ulp; tail < 2 ulp
    return lo, hi

l3_lo, l3_hi = atanh_series_bounds(3, S)   # atanh(1/3) = ln2/2
l5_lo, l5_hi = atanh_series_bounds(5, S)   # atanh(1/5) = ln(3/2)/2
L_lo = 1 + Fraction(l5_lo, l3_hi)
L_hi = 1 + Fraction(l5_hi, l3_lo)
assert L_lo < L_hi

def cf(fr, limit):
    out = []
    n, d = fr.numerator, fr.denominator
    while d and len(out) < limit:
        a, r = divmod(n, d)
        out.append(a); n, d = d, r
    return out

cl, ch = cf(L_lo, 900), cf(L_hi, 900)
k = 0
while k < min(len(cl), len(ch)) and cl[k] == ch[k]:
    k += 1
A = cl[:k - 1]
assert len(A) - 1 >= 530

P = [0, 1]; Q = [1, 0]
for a in A:
    P.append(a * P[-1] + P[-2]); Q.append(a * Q[-1] + Q[-2])
p = P[2:]; q = Q[2:]

ok = True
def chk(name, cond):
    global ok
    print(('  [ok] ' if cond else '  [FAIL] ') + name)
    ok &= bool(cond)

chk('q_13 = 190537, p_13 = 301994, q_14 = 10590737', q[13] == 190537 and p[13] == 301994 and q[14] == 10590737)
chk('exact integers: 2^301994 > 3^190537', 2 ** 301994 > 3 ** 190537)
chk('a_1..a_217 max 55 exactly at {14, 46}', max(A[1:218]) == 55 and [j for j in range(1, 218) if A[j] == 55] == [14, 46])
exceed = [(j, A[j]) for j in range(218, 331) if A[j] > 55]
print('  exceedances of 55 on indices 218..330:', exceed)
chk('a_218 = 100, a_230 = 964, a_243 = 88, a_267 = 75, a_330 = 2436, a_528 = 3308',
    (A[218], A[230], A[243], A[267], A[330], A[528]) == (100, 964, 88, 75, 2436, 3308))
chk('q_217 has 107 digits, > 10^100; Q_57 = q_217 - 1 has 107 digits',
    len(str(q[217])) == 107 and q[217] > 10 ** 100 and len(str(q[217] - 1)) == 107)

def c_br(j):
    d1, d2 = abs(q[j] * L_lo - p[j]), abs(q[j] * L_hi - p[j])
    return 1 / (q[j] * max(d1, d2)), 1 / (q[j] * min(d1, d2))
cs = [c_br(j) for j in range(217)]
chk('all c_k < 57 for k <= 216 (fence measure via convergents + Legendre)', all(c[1] < 57 for c in cs))
chk('c_13 in (56.3943, 56.3944) and 56 < c_13 < 57 (56 fails at q_13, 57 holds)',
    Fraction(563943, 10**4) < cs[13][0] and cs[13][1] < Fraction(563944, 10**4) and cs[13][0] > 56 and cs[13][1] < 57)
chk('c_45 in (55.7533, 55.7534) and c_45 < c_13', Fraction(557533, 10**4) < cs[45][0] and cs[45][1] < Fraction(557534, 10**4) and cs[45][1] < cs[13][0])
chk('sandwich a_{k+1} + q_{k-1}/q_k < c_k < a_{k+1} + 2 for k = 1..216',
    all(A[j + 1] + Fraction(q[j - 1], q[j]) < cs[j][0] and cs[j][1] < A[j + 1] + 2 for j in range(1, 217)))
chk('max_{k<=216} (a_{k+1} + 2) = 57', max(A[j + 1] + 2 for j in range(217)) == 57)
bad = 0
for qq in range(1, 200001):
    pp = round(qq * L_lo)
    d = min(abs(qq * L_lo - pp), abs(qq * L_hi - pp), abs(qq * L_lo - pp - 1), abs(qq * L_hi - pp - 1), abs(qq * L_lo - pp + 1), abs(qq * L_hi - pp + 1))
    if 57 * qq * d <= 1:
        bad += 1
chk('direct sweep q <= 200000: 57 q |q L3 - p| > 1 for all q', bad == 0)

getcontext().prec = 60
def lg(x): return Decimal(x).ln() / Decimal(2).ln()
c53 = -Decimal(2).ln().ln() / Decimal(2).ln()  # log2(1/ln2)
chk(f'log2(1/ln2) = {c53:.6f} < 0.53', c53 < Decimal('0.53'))
ta = lg(10**6) + lg(57) + lg(10**6 + 2) + Decimal('0.53')
tb = Decimal('13.3') * lg(10**6) + lg(360) + lg(10**6 + 2) + Decimal('0.53')
chk(f'benchmark (a) = {ta:.6f} in (46.2259, 46.2261)', Decimal('46.2259') < ta < Decimal('46.2261'))
chk(f'benchmark (b) = {tb:.4f} in (294.03, 294.05)', Decimal('294.03') < tb < Decimal('294.05'))
chk('2^-0.53 < ln2 (E-form region strictly wider)', Decimal(2) ** Decimal('-0.53') < Decimal(2).ln())

def T(x): return (3 * x + 1) // 2 if x % 2 else x // 2
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
pairs = idbad = ebad = sidebad = smallbad = clausebad = 0
LN2_HI = Fraction(2 * l3_hi, ONE)  # upper bound on ln 2
for seed in range(3, 3000, 2):
    orb = [seed]; x = seed
    while x != 1 and len(orb) <= 600:
        x = T(x); orb.append(x)
    anc = {}
    for i, v in enumerate(orb):
        if v % 2:
            d = v2(v + 1); m = (v + 1) >> d
            anc.setdefault(m, []).append((i, d))
    for m, lst in anc.items():
        for a in range(len(lst)):
            for b in range(a + 1, len(lst)):
                (i0, d0), (i1, d1) = lst[a], lst[b]
                seg = orb[i0:i1 + 1]
                N = i1 - i0; O = sum(1 for v in seg[:-1] if v % 2); E = N - O
                Xf = min(seg)
                Pr = Fraction(1)
                for v in seg[:-1]:
                    if v % 2 == 0: Pr *= 1 + Fraction(1, v + 1)
                Np = N + d1 - d0
                pairs += 1
                if Fraction(2) ** Np != Fraction(3) ** O * Pr: idbad += 1
                if E < 1: ebad += 1
                if not (Fraction(2) ** Np > 3 ** O): sidebad += 1
                if Pr > (1 + Fraction(1, Xf + 1)) ** E: smallbad += 1
                if E >= 1 and (Xf + 1) * LN2_HI >= 57 * O * E: clausebad += 1
chk(f'LEMMA D walker: {pairs} pairs, identity/E>=1/side/smallness/clause(a) all hold',
    pairs > 500 and idbad == 0 and ebad == 0 and sidebad == 0 and smallbad == 0 and clausebad == 0)
print('GRADER SPOT CHECK:', 'ALL PASS' if ok else 'FAILURES')
sys.exit(0 if ok else 1)
```

Output at a9fa24a6a: every line `[ok]`, exceedances printed as
`[(218, 100), (230, 964), (243, 88), (267, 75), (330, 2436)]`, 4453 pairs,
`GRADER SPOT CHECK: ALL PASS`, exit 0.
