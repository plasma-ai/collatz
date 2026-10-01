---
name: theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/grade
title: Grade — L594 at bfff36c3, whole-claim refutation-charge review
desc: "Grade of the second-cycle L594 review by a separately spawned fresh-context session (Claude Fable 5.1): contract complete, the isolation rulings, the grader's own re-derivation and reruns; grade PASS, tier 1 asserted for L594 at bfff36c3 (R-1 outright, R-2 as the explicit conditional on L579(iv)) with filing conditions."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# Grade — L594 at bfff36c3, whole-claim refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Independence facts: distinct from the author and from the reviewer; given
only this grading assignment; no part in authoring L594, its proof, its
evidence, or the rank-1 door; no exchange with the author or the reviewer.
Date of grading: 2026-09-17.

## Subject and inputs

- **Frozen subject:** commit `bfff36c3` (`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`),
  read from a clean read-only worktree at that commit. Repository-relative
  paths: `collatz/theory/g1_tower/L594_exit_regime_r1_r2/_index.md` (front
  matter lines 1–54; body lines 55–192 read by the grader only for the
  independence check and the filing conditions), `_proof.md` (whole),
  `evidence/_index.md`, `evidence/main.py`, `evidence/bar_currency_witness.py`,
  `evidence/exit_price_probe.py` (helpers, seed corpus, anchor detection,
  `build_events`, `scheduled_prefix`, `mandatory_schedules`, `main`);
  premise `statement:` fields and `standing.md` rows of L379, L577, L579,
  L428, L29; `lean/Collatz/Core.lean` lines 1–19; `wiki/verification.md`
  (whole) and `wiki/anatomy.md` (Tiers; the `depends_on` and `verify/`
  conventions). To resolve the second-cycle question the grader also read
  the L594 card and proof at the card's cited first-cycle pin `70354aa1`
  (then at `math/g1_tower/L594_exit_regime_r1_r2/`), and the
  `evidence/verify/_index.md` of L579 for the filing layout only.
- **Live checkout at grading:** the same commit `bfff36c3`;
  `git diff bfff36c3 HEAD -- collatz/standing.md collatz/theory/g1_tower/L594_exit_regime_r1_r2 collatz/theory/g1_tower/L579_bounded_recycling_exclusion`
  is empty. The frozen and live dependency readings coincide.
- **Report graded:** the report titled "L594 — second independent cycle,
  refutation charge" by a fresh-context session, Claude Fable 5.1, verdict
  **refutation-failed**, with Appendix A (`recount_c_map.py`,
  `math_checks.py`, planted controls A–D). It is delivered beside this grade
  for filing under `collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/`.
- **Reviewer's allowed set (per the assignment):** the card's front matter
  through its `statement:` field (not the body), `_proof.md`, the
  `evidence/` folder, the `statement:` fields and standing rows of cited
  premises, `lean/Collatz/Core.lean`, and the two law pages.

## 1. Contract completeness — complete

Every part of the report contract is present and identifiable:

- **Subject block:** reviewer role and independence facts; commit and
  repository-relative paths with reading depth; exact claim scope and
  convention (map T, plus lane, L577 anchor vocabulary, THEOREM U, the
  regime g = 1 ∧ m′ ≤ m, the census clause pinned to `main.py` at default
  bounds); code location and rerun instructions.
- **Independence section:** separation from authorship, material actually
  read, frozen subject unchanged (commit resolves, worktree clean, live
  checkout identical), excluded communication (none), and an immediate
  disclosure of one incidental grep exposure and one assignment gap.
- **(a) Restatement:** both parts in the reviewer's words with quantifiers,
  scope conditions (witness families only for the bracket; divergent
  positive T-orbits; conditional on L579(iv) read live; no density) and
  the convention preserved. Checked against the frozen statement: faithful.
- **(b) Checklist verdicts:** all seven canonical failure modes and all
  twelve named patterns plus the Collatz-specific 2-adic item carry an
  explicit verdict; inapplicable modes are marked; the two neighboring
  disciplines are addressed.
- **(c) Weakest steps:** three re-derived (THEOREM U from the map; R-1; the
  R-2 bracket and tail with the exact L579(iv) instantiation G = 1,
  M = m_N and the infinitely-many-anchors fact).
- **(d) Strongest attack:** four routes with why each failed, including a
  concrete near-miss (seed 9 breaks the bracket outside its scoped family)
  and four planted controls showing the gate can fail.
- **(e) Dependencies:** table with the reading (standing at `bfff36c3`, equal
  to live), tier and stale check per row, and the (e)/not-(e)
  classification with reasons; the conditional form of R-2 confirmed as
  exposed in the statement.
- **Verdict** written in full: refutation-failed. **Limitations** stated.
  Independent code reproduced in full with rerun lines.

Assignment item 7 (a second cycle's assignment supplies the first cycle's
attack routes) was not met by the assignment; the reviewer disclosed this.
Resolution is under section 2.

## 2. Independence — the report stayed within the allowed set

- **Disclosures, ruled on.** (i) The `grep -n '^[a-z_]*:'` on the card
  exposed the key lines `status: proved`, `tier: 1`,
  `depends_on: [L379, L577, L579, L428]`, `created`, `updated`, and three
  truncated body lines (card lines 67, 121, 134). The grader checked those
  line numbers against the frozen card: the disclosure is accurate. The
  fragments carry no mathematics beyond what the statement says (R-2 is
  conditional on L579(iv)) and no verdict content beyond the fact, already
  implicit in a "second cycle" assignment, that a prior pass existed. The
  reviewer read no further and independently checked L579's standing as (e)
  requires. **Ruling: immaterial; independence stands.** (ii) The
  `grep stale` on `standing.md` showed the rows of L302 and L303, which are
  not premises. It exposed two IDs and a status word, nothing about L594's
  chain. **Immaterial.**
- **No content requires excluded material.** Every finding traces to the
  statement, `_proof.md`, the evidence programs, or the premise
  `statement:` fields (Finding 8 uses L579(ii)/(iii) from L579's statement).
  The report shows no knowledge of the card body: not the first-cycle pin,
  the batch pass, the pre-repair statement, the deleted wild-subcorpus
  census sentence, the Standing prose, or the rank-1 door's own pages. The
  reviewer identified "the door's refuting witness families" only through
  the constructions in `bar_currency_witness.py` and the probe's
  `near_critical_staircase`, and said so under Limitations.
- **Frozen subject unchanged.** The grader confirmed the commit resolves,
  the worktree is clean at it, and the live checkout is at the same commit
  with no diff on the subject or `standing.md`.
- **Second-cycle question (assignment item 7), resolved by the grader.**
  L594's card at `bfff36c3` records no filed report, leg or grade under
  `evidence/verify/` (the folder does not exist); its Standing prose says
  the tier rests on the card's prose alone. The prose's "first cycle" reads
  bytes at pin `70354aa1`. The grader compared those bytes: at that pin the
  card lived at `math/g1_tower/L594_exit_regime_r1_r2/_index.md`, R-2 was
  labeled "proved statement" (not "explicitly conditional"), and the
  statement carried the later-deleted wild-subcorpus census sentence. So
  the review graded here is the first whole-statement review of the
  repaired bytes at `bfff36c3`, and the only one with a report. Against the
  attacks the card's prose records for the first cycle ("the
  orbit-dependent choice M = m_N; the infinitely-often quantifier"; a
  census reproduction on "a disjoint direct-anchor route"), this report's
  routes 1, 2 and 4 (bracket-scope attack with the seed-9 witness;
  trivial-cycle regime tail showing divergence is necessary; planted
  controls) are structurally new, and its (c)3 and Finding 3 also cover the
  two recorded first-cycle attacks. Its census leg (3n+1-map walk,
  halving-run anchor detection, no THEOREM U, no score arrays) is
  structurally disjoint from the author's probe (T-array suffix scan);
  disjointness from the unfiled first-cycle leg cannot be established
  because that leg was never filed. None of this gates the grade: the
  tier-1 acceptance under the law requires one valid PASS on a
  refutation-charge whole-claim review, and multi-cycle reliability is not
  asserted here.
- **Minor discrepancy, immaterial.** The report gives the `main.py` runtime
  as about 2.5 minutes; on the grader's machine it was 18 seconds. Runtime
  is machine-dependent and no claim rides on it.

## 3. Mathematical core — the grader's own re-derivation and reruns

The two load-bearing steps are R-1's coprimality and R-2's bracket-plus-tail.
The grader re-derived both from `_proof.md` and the premise statements,
then ran fresh code (Appendix, below) and the committed evidence.

**Step A — R-1.** THEOREM U on any hop reads
m′·2^{d′+g} − 3^d·m = 2^g − 1. Any common divisor s of m and m′ divides the
left side, so s | 2^g − 1 on every hop, for every g. At g = 1 this is s | 1,
hence gcd(m, m′) = 1. The proof's route through m′/m = b/a in lowest terms
reaches the same display and is correct; the direct argument needs no
lowest-terms step. The colon clause follows: because gcd(m, m′) | 2^g − 1 is
a theorem on every hop, adjoining it as a per-window or per-stretch
hypothesis removes no hop from any window, in particular none from a
gap-1 window, so it cannot separate the witness families from anything.
The clause is true and holds beyond g = 1 (the reviewer's Finding 2 on the
word "vacuously" is a wording point, not a defect). Grader's checks: 0
failures of THEOREM U, of s | 2^g − 1, and of gap-1 coprimality on 273,945
literal T-hops (all odd seeds below 30,000 plus 300 random 64-bit odd
seeds), by a streaming T-iteration that shares no code with the probe or
the reviewer's recount.

**Step B — R-2.** *Bracket.* On a hop with g = 1 whose landing depth is
d′ = ⌈d·log₂ 3⌉, both inequalities 2^{d′−1} < 3^d < 2^{d′} are strict (3^d is
odd). From m′·2^{d′+1} = 3^d·m + 1: the right side is < 2^{d′}·m + 1 ≤
2^{d′+1}·m, so m′ < m; and 3^d·m = m′·2^{d′+1} − 1 < m′·2^{d′+1} while
3^d·m > 2^{d′−1}·m, so m < 4·m′. Exactly the proof's two displays. The
bracket is claimed only on the witness families, which have this landing
depth by construction (`bar_currency_witness.py`'s `build` picks the least
odd m with v₂(3^d·m + 1) = d′ + 1; the probe's staircase iterates
d ↦ ⌈d·log₂ 3⌉ with gaps 1). Grader's checks: the bracket, g = 1, the
landing depth, THEOREM U and coprimality hold for the least-m family at
every d = 1..300 (orbit-realized for d ≤ 60), for the nine-depth staircase
[3, 5, 8, 13, 21, 34, 54, 86, 137] realized by an independent bit-by-bit
lift (369-bit seed), and for all 14,358 naturally occurring hops with g = 1
and d′ = ⌈d·log₂ 3⌉ in the sampled orbits — the last a check the reviewer
did not make. The bracket fails on regime hops outside that scope (seed 9:
d = 1, m = 5, d′ = 3, m′ = 1; seed 27: (d, m) = (2, 7) → (5, 1) and
(2, 71) → (6, 5)), so the statement's scoping is load-bearing and correct,
as the reviewer's Route 1 found. *Tail.* If every hop from index N on lies
in the regime, then g_n = 1 and m_{n+1} ≤ m_n for n ≥ N, so m_n ≤ m_N: an
infinite anchor tail with g_n ≤ 1 and m_n ≤ m_N. Such a tail exists to speak
of because every positive T-orbit has infinitely many anchors (an odd run
of depth d ends after d steps, since v₂(T(x) + 1) = v₂(x + 1) − 1 at odd x;
a halving run ends at an odd value). L579(iv), read at its statement with
G = 1 and M = m_N (G, M range over all integers ≥ 1, introduced in (iii)),
excludes exactly this tail on every divergent positive T-orbit. Hence a
divergent orbit has infinitely many hops outside the regime — the
statement's conclusion, in the generalized-exit reading the evidence uses
and the statement's own parenthesis ("L579(iv) yields exits infinitely
often") supports. The proof's tail argument uses only non-increase, so the
statement's antecedent ("along the witness families the bank strictly
decreases") is stronger than needed; the conclusion is proved for the
regime as stated (the reviewer's Finding 3 records this correctly). The
trivial cycle 1 → 1 is a regime hop forever, so divergence is the one
hypothesis the argument cannot drop, and it enters only through L579(iv).
No density is claimed; none follows.

**Dependency reading (grader's own, at `bfff36c3` = live).** L379 proved,
tier 1, not stale — load-bearing (THEOREM U). L577 proved, tier 1 —
anchor vocabulary and the run law. L579 proved, tier 1, not stale —
load-bearing in R-2 through (iv); the statement exposes the conditional.
L428 open, no tier — attribution only: the proof re-derives the cofactor
law from THEOREM U in one line, so validity does not rest on it; not an (e)
citation. L29 proved, tier 1 — named only as where L579(iv) consumes
divergence; not consumed by L594 directly. No tier-0 load-bearing
citation. No conditional conclusion is presented as unconditional.

**Reruns.**

- `python3 main.py` from a scratch copy of the frozen `evidence/` folder:
  `bar_currency_witness.py` exit 0 (five rows, `m_0 < 4*m_1 is True` on
  each); `exit_price_probe.py` exit 0 with every probe check PASS;
  `PASS pinned:anchor_hops = 1888645`, `generalized_exits = 1354874`,
  `exit_class:g_ge_2_only = 790842`, `exit_class:joint = 197827`,
  `exit_class:bank_increase_g1 = 366205`;
  `PASS mutation:wrong_divisor_plus fires=202674`; `RESULT GREEN`; exit 0.
  The regenerated results file records 100,554 completed orbits and the
  staircase schedule with `expected_depths` [3, 5, 8, 13, 21, 34, 54, 86,
  137], `parity_exact` true, `generalized_exits` 0. The census clause of the
  statement reproduces exactly.
- The reviewer's Appendix A scripts, extracted from the report and run
  unmodified: `recount_c_map.py` prints `anchor_hops 1888645 failures 0
  exits 1354874 {'g_ge_2_only': 790842, 'joint': 197827,
  'bank_increase_g1': 366205} gcd>1 exits 202661 plus-control fires 202661`
  and `MATCH_PINNED True` (about 1 s); `math_checks.py` prints the four
  quoted lines exactly (162,979 hops, 0 and 0 failures; the seed-9 regime
  witness; no g = 1 hop with m′ = m below 20,000; family d = 1..120 True;
  staircase True, 369 seed bits). The report's quoted outputs are accurate.
- Planted controls A and B re-created by the grader in scratch copies:
  A (pinned `anchor_hops` set to 1,888,644) gives `FAIL pinned:anchor_hops`,
  `RESULT RED`, exit 1; B (`carry % s` changed to `(carry + 2) % s`) gives
  `FAIL no_identity_or_scope_failures`, `RESULT RED`, exit 1. The gate can
  fail as the report says.
- Finding 7's arithmetic is confirmed structurally: `scheduled_prefix`
  passes the shared `mutations` counter into `build_events`, so schedule
  hops feed `wrong_divisor_plus` (202,674 = 202,661 census exits with
  gcd > 1 plus schedule hops). The statement says only "fires"; no
  mismatch.

## 4. Grade: PASS

The report meets the full contract, its independence record is sound
after the rulings above, its verdict of refutation-failed is warranted, and
the grader's own re-derivation and reruns agree on every load-bearing step:
R-1 is a one-line consequence of THEOREM U on every gap-1 hop; R-2's bracket
is proved on exactly the scoped families and its conclusion follows from
L579(iv) applied at its statement with G = 1, M = m_N; the census clause
regenerates from the committed evidence and from a structurally different
recount; every premise on which validity rests stands proved at tier 1 with
no stale mark at the frozen and live revision. The reviewer's nine findings
are wording, harness-quality or informational; none refutes a clause or
defeats a step, and the grader concurs with each classification.

## 5. Tier asserted: 1

Under the tier law and the verification contract ("For tier 1, a PASS grade
on a refutation-charge whole-claim review whose verdict is refutation-failed
is that acceptance"), this PASS is the tier-1 acceptance for L594 at
`bfff36c3`. The grader asserts **tier 1** for L594 — both parts, R-1
outright and R-2 as the explicit conditional on L579(iv) the statement
carries — on the record of this report and this grade. The card records
the tier citing this grade and asserts none of its own.

**Conditions for filing** (the tier assertion stands on the record being
filed as below; none changes the mathematics):

1. File under `collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/`
   at the integrating commit: the reviewer's report, this grade, and the
   reviewer's two computational legs as runnable files
   (`recount_c_map.py`, `math_checks.py`, taken verbatim from Appendix A),
   with an `_index.md` and a run sheet in the pattern of L579's
   `evidence/verify/` giving the exact rerun lines from the repository
   root, the expected output lines quoted above, and the structural
   disjointness of the recount from the author's probe. The grader's check
   script in the Appendix below may be filed beside them as a third leg.
2. Identify the subject by git identity only: commit `bfff36c3` and the
   repository-relative paths, as both records already do. In the filed
   copies, remove the machine-local worktree and checkout paths and the
   `scratch/` locations from the report's Subject and Independence blocks
   (replace with "a read-only worktree at the commit"), and keep the
   reviewer's runtime remark as machine-dependent or drop it. Roles and
   models only: "reviewer: fresh-context session, Claude Fable 5.1";
   "grader: separately spawned fresh-context session, Claude Fable 5.1".
   No seat, session or harness names.
3. Reconcile the card's Standing prose in the same change: replace "no
   report, independent legs or grader judgment are filed ... the row's
   own tier rests on this card's record" with a citation of this report
   and grade by revision and path, quoting the verdict refutation-failed
   and the tier-1 acceptance; state that the reviewed text is the current
   text. Correct the sentence that says the first-cycle pass at pin
   `70354aa1` verified R-2 "as exactly the explicit conditional on L579(iv)
   it states": at that pin (then `math/g1_tower/L594_exit_regime_r1_r2/`)
   R-2 was labeled "proved statement" and the wild-subcorpus census
   sentence was present; that pass assessed the pre-repair bytes and may be
   kept as history, not as the warrant for the current text.
4. Do not edit the statement or proof in the same change. Any later wording
   repair from the reviewer's Findings 2–4 moves the bytes off the reviewed
   subject and must be recorded as a new revision whose standing line says
   whether the current text is the reviewed text.
5. Verify at filing that `standing.md` still shows L379, L577 and L579
   proved at tier 1 with no stale mark, and that the ledger is regenerated
   after the card change.

**Flags for the integrator, not conditions on this grade.**

- `depends_on: [L379, L577, L579, L428]` books an edge to L428 that the
  proof does not consume (it re-derives the cofactor law from THEOREM U and
  cites L428 as attribution). Under the anatomy page's `depends_on` rule,
  a decorative edge is a defect; the owner should either drop L428 from
  `depends_on`, keeping it as bare-id prose, or document a substantive
  consumption. The reviewer's Finding 5 asked for exactly this check.
- The reviewer's Finding 1 (the `m_0 < 4*m_1` line and pd flags in
  `bar_currency_witness.py` are printed, not asserted) is a harness-quality
  gap the owner may close by adding the assertions; the statement's
  bracket rides on the proof, not on that print.

## Appendix — grader's independent check script and observed output

Standard library only. Run with `python3 grader_checks.py`; about ten
seconds. Written fresh for this grade; shares no code with the evidence
programs or the reviewer's appendix.

```python
# Grader's independent re-derivation checks for L594.
from math import gcd
import random

def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

def T(x):
    return (3*x + 1)//2 if x % 2 else x//2

def t_hops(seed, cap=10**6):
    """Stream T-anchor hops (d, m, g, d', m') by literal T iteration.
    Anchor = odd value at time 0 or preceded by an even value."""
    x = seed; prev_even = True; t = 0
    cur = None  # (time, x) of current anchor
    while True:
        if x % 2 == 1 and prev_even:
            if cur is not None:
                t0, a = cur
                d = v2(a+1); m = (a+1) >> d
                d2 = v2(x+1); m2 = (x+1) >> d2
                g = t - (t0 + d)
                yield d, m, g, d2, m2
            cur = (t, x)
            if x == 1:
                return
        prev_even = (x % 2 == 0)
        x = T(x); t += 1
        if t > cap:
            raise RuntimeError("cap")

def ceil_log2_pow3(d):
    """d' = ceil(d*log2 3) by exact integer comparison."""
    return (3**d - 1).bit_length()   # least k with 3^d <= 2^k

# --- Step 1: THEOREM U and R-1 on literal orbits, odd seeds < 30000 plus random large seeds
hops = 0; bad_u = 0; bad_r1 = 0; bad_bracket_nc = 0; nc_hops = 0; regime_bracket_fail = []
for seed in list(range(1, 30000, 2)) + [random.Random(594).randrange(1, 2**64) | 1 for _ in range(300)]:
    for d, m, g, d2, m2 in t_hops(seed):
        hops += 1
        assert g == v2(3**d*m - 1) >= 1
        if m2 * 2**(d2+g) != 3**d*m + (2**g - 1):
            bad_u += 1
        if (2**g - 1) % gcd(m, m2) != 0:
            bad_u += 1
        if g == 1 and gcd(m, m2) != 1:
            bad_r1 += 1
        if g == 1 and d2 == ceil_log2_pow3(d):
            nc_hops += 1
            if not (m2 < m < 4*m2):
                bad_bracket_nc += 1
        if g == 1 and m2 <= m and not (m < 4*m2) and len(regime_bracket_fail) < 3:
            regime_bracket_fail.append((seed, d, m, g, d2, m2))
print(f"[1] hops={hops} THEOREM_U/cofactor failures={bad_u} R-1 failures={bad_r1}")
print(f"[1] near-critical-landing hops (g=1, d'=ceil(d log2 3)) = {nc_hops}, bracket m'<m<4m' failures = {bad_bracket_nc}")
print(f"[1] regime hops violating m<4m' (bracket NOT claimed there): {regime_bracket_fail}")

# --- Step 2: the per-window family by 2-adic inverse, d = 1..300, all clauses exact
def family_seed(d):
    dp = ceil_log2_pow3(d)
    mod = 2**(dp+1)
    m = (-pow(3**d, -1, mod)) % mod          # 3^d m == -1 mod 2^(d'+1); m odd automatically
    assert m % 2 == 1
    if v2(3**d*m + 1) != dp + 1:              # exactly one of m, m+mod has exact valuation d'+1
        m += mod
    assert v2(3**d*m + 1) == dp + 1
    return m, dp

ok_all = True
for d in range(1, 301):
    m, dp = family_seed(d)
    assert 2**(dp-1) < 3**d < 2**dp            # strict both sides (3^d is never a power of two)
    g = v2(3**d*m - 1)
    x2 = (3**d*m - 1) >> g
    d2 = v2(x2 + 1); m2 = (x2 + 1) >> d2
    ok = (g == 1 and d2 == dp and m2 * 2**(d2+1) == 3**d*m + 1
          and m2 < m < 4*m2 and gcd(m, m2) == 1)
    ok &= 2*(3**d*m + 1) <= 2*(2**dp*m + 1) < 2**(dp+2)*m      # m' <= (2^d' m+1)/2^(d'+1) < m
    ok &= 3**d * 4 * m2 > m2 * 2**(dp+1) - 1                    # m = (m' 2^(d'+1) - 1)/3^d < 4 m'
    if d <= 60:   # literal orbit realizes the hop
        h = next(iter(t_hops(2**d*m - 1)))
        ok &= h == (d, m, 1, dp, m2)
    ok_all &= ok
print(f"[2] per-window family d=1..300: every clause (g=1, landing d', THEOREM U, m'<m<4m', coprime, orbit-realized for d<=60): {ok_all}")

# --- Step 2b: staircase by brute affine lift of the parity word
depths = [3]
for _ in range(8):
    depths.append(ceil_log2_pow3(depths[-1]))
word = []
for d in depths:
    word += [1]*d + [0]
L = len(word); x = 0
for k in range(L):
    for bit in (0, 1):
        c = x | (bit << k); y = c; good = True
        for j in range(k+1):
            if (y & 1) != word[j]:
                good = False; break
            y = T(y)
        if good:
            x = c; break
    else:
        raise AssertionError(k)
seed = x if x else 2**L
st_ok = True
it = t_hops(seed)
for de in depths[:-1]:
    d, m, g, d2, m2 = next(it)
    st_ok &= (d == de and g == 1 and d2 == ceil_log2_pow3(d) and m2 < m < 4*m2 and gcd(m, m2) == 1)
print(f"[2b] staircase depths {depths}: 8 hops all near-critical with bracket and coprime: {st_ok}; seed bits {seed.bit_length()}")

# --- Step 3: trivial cycle is a regime hop forever (divergence hypothesis necessary)
g = v2(3*1 - 1); x2 = (3 - 1) >> g
print(f"[3] hop 1->1: d=1 m=1 g={g} x'={x2} m'={(x2+1)>>v2(x2+1)} : regime hop (g=1, m'<=m) repeating forever on a non-divergent orbit")
```

Observed output at `bfff36c3`:

```text
[1] hops=273945 THEOREM_U/cofactor failures=0 R-1 failures=0
[1] near-critical-landing hops (g=1, d'=ceil(d log2 3)) = 14358, bracket m'<m<4m' failures = 0
[1] regime hops violating m<4m' (bracket NOT claimed there): [(9, 1, 5, 1, 3, 1), (27, 2, 7, 1, 5, 1), (27, 2, 71, 1, 6, 5)]
[2] per-window family d=1..300: every clause (g=1, landing d', THEOREM U, m'<m<4m', coprime, orbit-realized for d<=60): True
[2b] staircase depths [3, 5, 8, 13, 21, 34, 54, 86, 137]: 8 hops all near-critical with bracket and coprime: True; seed bits 369
[3] hop 1->1: d=1 m=1 g=1 x'=1 m'=1 : regime hop (g=1, m'<=m) repeating forever on a non-divergent orbit
```
