---
name: theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/refutation_review/grade
title: L579 grade
desc: |
  Grade of the L579 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks, the grader's own re-derivation of the (iii) chain and the (i)
  sparsity, reruns of the author evidence and the reviewer's scripts, the
  verdict refutation-failed found warranted; grade WITHHELD on part (e)
  alone (L379 and L29 read tier 0 at grading), no tier asserted, with the
  conversion condition under which the same report warrants PASS.
tags: []
sources: []
created: 2026-09-18T06:10:00Z
updated: 2026-09-18T06:10:00Z
---

# L579 grade

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.

- **Grade: WITHHELD.** The report meets every structural part of the contract,
  its independence record is clean, and its verdict **refutation-failed** is
  warranted by the grader's own checks; nothing in the claim or the report is
  false. The grade is withheld because report part (e) is not satisfied: two
  load-bearing premises (L379, L29) read tier 0 in the live ledger at filing,
  and the contract says a tier-0 load-bearing citation fails the audit for a
  tier-1 warrant. Under this assignment a PASS would itself be the tier-1
  acceptance, which the law does not allow while (e) is unmet.
- **Tier asserted: none.** Tier 1 declined on (e); tier 2 is not in question
  (no Lean declaration). L579 stays at tier 0.
- **Report graded:**
  `collatz/theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/refutation_review/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; charge: refutation,
  whole-claim; verdict: refutation-failed).
- **Subject:** the paths named below as of 2026-09-18T03:50:30Z, read from a
  read-only worktree of the repository as it stood on that date. Every
  subject read below was pinned to the text of that date. During grading the
  worktree's head advanced from the tree of 2026-09-18T03:50:30Z to its
  child of 2026-09-18T04:19:12Z (L115 work only); between the two the L579
  folder, the three premise cards, `collatz/standing.md`,
  `wiki/verification.md` and `wiki/anatomy.md` were unchanged, so the
  subject and its standing are unchanged. Repository-relative paths (the
  report names them without the `collatz/` wiki-root prefix, as
  `collatz/standing.md` and the pages' own `name:` fields do; the record filed
  on the card should carry the full paths):
  - `collatz/theory/g1_tower/L579_bounded_recycling_exclusion/_index.md`
    (statement field, status proved, tier 0, depends_on L379, L29, L683)
  - `collatz/theory/g1_tower/L579_bounded_recycling_exclusion/_proof.md`
  - `collatz/theory/g1_tower/L579_bounded_recycling_exclusion/evidence/_index.md`
  - `collatz/theory/g1_tower/L579_bounded_recycling_exclusion/evidence/main.py`
  - premises: `collatz/theory/g1_tower/L379_break_rewrite_dissolved/_index.md`,
    `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`,
    `collatz/theory/spine_potential/L683_garcia_tal_floor/_index.md`
    (statement fields).

## Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and model, charge, frozen revision, the read set
  (eight extraction files, their source paths, the two law-page reads), the
  exact claim scope and convention, and the independent code location with
  rerun instructions. Present.
- Attacks: 17 named attacks, each with an outcome. Present.
- Numbered findings: 9, each with severity and load-bearing status. Present.
- (a) Restatement: all six clauses with quantifiers, scope conditions and the
  `[map: T]` convention. Checked against the statement field: faithful,
  including the inventory-scoped asymptotic, the `M = 1` counterinventory, the
  exact `B >= 2 ceil(B/2) - 1` unit, and (vi)'s NOT-claimed clause.
- (b) Checklist verdicts: an explicit verdict on each of the seven canonical
  failure modes, each named pattern, the Collatz-specific 2-adic item, and the
  two neighboring disciplines. Present; no silence.
- (c) Weakest steps: three, re-derived. Present.
- (d) Strongest attack: the (iii) composition, seven routes named, plus the
  (vi) wording attack. Present.
- (e) Dependencies: table of the three premises with row standing on
  2026-09-18T03:50:30Z, consumed content, load-bearing status, and a
  uses-more-than-stated check; the strict-rule outcome is stated. Present.
- Verdict: **refutation-failed**, spelled in full. Present.
- Limitations: six. Present.
- Independence: present (see below).

Subject fidelity: the grader diffed the extraction against the committed bytes
as of 2026-09-18T03:50:30Z. `_proof.md`, `evidence/_index.md` and
`evidence/main.py` are byte-identical; the four extracted statement fields
(L579, L379, L29, L683) are identical to the cards' `statement:` fields after
whitespace normalization; the status/tier/depends_on lines match the cards.
The reviewer's `work/planted/p0_verbatim.py` is byte-identical to the
committed `main.py`.

The consumed-row list is complete: the proof cites L379 (THEOREM U, f-bracket,
anchor convention), L29(i), and L683 only; every other claim named in the
statement (L426, L427, L527, L376's kappa, H1, q_217) is a scope contrast, not
a premise; `depends_on: [L379, L29, L683]` matches.

## Independence check

The report discloses: only the assignment text, the frozen extraction folder,
`wiki/verification.md` in full and `wiki/anatomy.md` "Tiers" were read; the
import lines of `main.py` showed no `tools` import so `tools/` was not read;
no card file, research page, `evidence/verify/` folder, prior report or grade
was opened; no messages, no delegation, no tree search; the worktree and main
checkout were not modified; the reviewer did not author or build on L579,
L379, L29 or L683. The grader confirmed the worktree was clean, at the tree
as it stood on 2026-09-18T03:50:30Z.

Content test: nothing in the report requires excluded material. The report's
knowledge of the prior verification pass is exactly what
`evidence/_index.md` says about it; the report does not mention the card
body's pin of 2026-07-30, its Significance or Roadmap sections, or the verify
folder's README contents (for example its 162-type census), all of which were
outside the read set. The exact `d*` values 17/27/256 are the reviewer's own
computation (`work/attack_dstar.py`), not quoted from anywhere in the corpus.
Independence: met.

## Mathematical check (grader's own, not taken on trust)

Evidence rerun from committed bytes (`main.py` as it stood on
2026-09-18T03:50:30Z, copied into grader scratch, `python3 main.py
out.json`): exit 0, 27 `PASS` lines, `ALL CHECKS PASS`, 0.2 s; counts
28,343 hops, 1,524 orbits, 139 grid types, 7 multi-solution types, 1
in-vivo recurrent pair, longest bounded stretches 3/3/9 against `P + 1` =
26/51/589, six mutation flags true. Matches `evidence/_index.md` and the
report's attack 16.

Reviewer's code rerun: `attack_theoremU_pinch.py` (42,000 hops, 10,756 in the
`2^g > 3^d` case, 0 failures), `attack_sparsity.py` (755 pairs, 0 violations,
180 tight, 368 mutated-bound failures), `attack_telescope.py` (399 prefixes,
0 violations; trivial-cycle witness printed), `attack_pinch_implication.py`
(0 failures), `attack_dstar.py` (author substitutes 17/28/261; exact `d*` in
[17,17], [27,27], [256,256]; `D_0` about 7.1/8.8/13.3; domination boundary
`M = 3` fails, `M = 5` holds). All exit 0. Planted controls: the 13 logs show
`p1..p4` fail exactly their own mutation check, `p5`, `p6`, `p8` fail the three
`d*` pins, `p7` (halved display plus matching pin) exits 0, `p9` fails S5
upper, `p10` fails S5 lower, `p11` fails S3, `p12` exits 0, as the report
says.

Grader's independent script (`grader_checks.py`, kept in scratch at grading
time and not filed here; exact arithmetic, own certified bracket of `log2 3`
at denominator `2^16`, exit 0) re-derived the two most load-bearing steps and
the surrounding facts:

1. **Clause (iii) chain.** `|S| = ceil(M/2)` by direct count and
   `P = |S|^2 G` (25/50/588); strict depth increase needs only the lower leg
   with `m_{n+1} <= M` and `d_n > D_0 = C/(L3-1)`; `D_0 > G` since
   `1/(L3-1) > 1`, so `2^{g_n} < 2^{d_n} < 3^{d_n}` and the upper leg applies
   at every window hop; iteration gives
   `d_{N+k} < L3^k (d_N + log2(M+1)/(L3-1)) < L3^k (d_N + 2 log2(M+1))` with
   `1/(L3-1) < 2` from `2^3 < 3^2`; `P + 1` hops into at most `P` types
   collide; the shared type fixes `g`, so `Delta a = Delta d'`;
   `3^{v_3(mu)} <= mu = m' <= M`; `Delta a <= d_{N+P+1} - 1`; hence
   `2 3^{d_N - 1} < M L3^{P+1}(d_N + 2 log2(M+1))`, which is the display with
   strict inequality and without the `+G` slack. Violation is monotone:
   `f(D+1) = 3 f(D) + M L3^{P+1}(2D + 4 log2(M+1) - 1) + 2MG`, so
   `f(D) > 0` and `D >= 1` give `f(D+1) > 0` (identity verified exactly for
   60 further `D` at each displayed inventory); the least violating `D` is
   therefore a threshold and "no such window exists with `d_N > d*`" follows.
   The author's substitutes (`8/5` for `L3`, `bit_length(M+1)` for
   `log2(M+1)`) enlarge the right side, so the program's value is an upper on
   the exact `d*`: author-substitute values 17/28/261 equal the displayed
   ones; exact `d*` = 17/27/256, each `<=` its display. Report findings 2, 4,
   7 confirmed.
2. **Clause (i) sparsity.** Subtracting the two instances gives
   `2^{a_1} mu (2^{Delta a} - 1) = 3^{b_1} mu' (3^{Delta b} - 1)` with
   `v_3(3^{Delta b} - 1) = 0`, so `v_3(2^{Delta a} - 1) >= b_1 - v_3(mu) = k`;
   `v_3(2^t - 1) = 0` for odd `t` and `1 + v_3(t/2)` for even `t` (LTE at 3
   on `4^s - 1`; verified to `t = 1500`), so `k >= 1` forces
   `2 3^{k-1} | Delta a`, and `k <= 0` makes the display trivial from
   `Delta a >= 1`. Coordinates: `a_1 = a_2` iff `b_1 = b_2`, monotonicity
   fixes the sign, and the sign of `c` never enters. Independent enumeration
   (all `mu, mu' < 40` including even, `a < 50`, `b < 32`, every nonzero `c`
   of either sign, grouped by `(mu, mu', c)`): 1,152 solution pairs, 0
   violations, 390 tight.

Also checked: THEOREM U and the f-bracket `[1 + 1/(2x'+1), 1 + 1/x')` with
left equality iff `g = 1`, re-derived from the `T` definition on 20,000
random anchors (no orbit-to-1 requirement); the (ii) upper leg in both cases
including `2^g > 3^d` (`2^{d'} m' < m + 1`), and the statement's combined
upper in the exact form `2^{d'+1} < 3^d (m+1)`; the L29 transport
(`T`-orbit values are a subsequence of `C`-orbit values, checked on 399
seeds); the trivial cycle `1 -> 2 -> 1` as an anchor tail with hop
`(1,1,1,1,1)`, `f = 4/3`, and `(4/3)^N > N + 1` from `N = 8` on, so the
`log2(N+1)` display needs its pairwise-distinct hypothesis (report finding 1
confirmed; the report's "`N >= 9`" is true, the least such `N` is 8);
`prod_{k<=N}(1 + 1/k) = N + 1`; `alpha = 0.41922`, `1/(L3-1) = 1.70951`,
ratio 4.08, `alpha ceil(M/2)^2` at `M = 3` is 1.677 (below) and at `M = 5`
is 3.773 (above), so "e.g. `M >= 5`" is the correct domination boundary. The
L683 consumption is exactly FLOOR as its statement reads (same map `T`;
anchor values are odd orbit points at distinct times, so the anchor sum is a
sub-sum), with `eps_n = log2(1 + u_n) <= u_n / ln 2` and `u_n < 1/x_{r_{n+1}}`
from the f-bracket.

Report slips found, none affecting the verdict:

- Attack 8 / finding 2 transcribe the recursion coefficient as
  `2D + 2 log2(M+1) - 1`; it is `2D + 4 log2(M+1) - 1` (the script's `lg`
  already stands for `2 log2(M+1)`). Both are positive for `D >= 1`, so the
  monotonicity conclusion is unchanged.
- Attack 5 cites a "supplement with even `mu, mu'`" of 1,152 pairs that is
  not among the retained scripts; the retained `attack_sparsity.py` covers
  odd `mu, mu'` (755 pairs) and reproduces exactly. The grader's own
  even-inclusive enumeration found 0 violations, so the claim the supplement
  supported stands on retained code.
- Subject paths are given without the `collatz/` prefix (disclosed in
  Limitation 4).

The verdict **refutation-failed** is warranted: no clause of the frozen
statement is refuted and no load-bearing proof step is unsupported. The
findings are wording precision (1, 3, 6, 8), one true unwritten step (2), and
information (4, 5, 7, 9).

## Dependency standing (e)

Live ledger reading at filing: the worktree and the main checkout read the
tree of 2026-09-18T03:50:30Z when grading began and its child of
2026-09-18T04:19:12Z when it ended; the child changes only L115 files and
the L115 row of `collatz/lemmas.md`. At both revisions `collatz/standing.md`
reads L379 proved tier 0, L29 proved tier 0, L683 proved tier 2
(`Collatz.L683.claim`); no `standing: stale` marks. The report's frozen
reading is the live reading. L379 (THEOREM U, f-bracket) and
L29(i) are load-bearing in every clause and in (iv)/(v)/(vi) respectively;
L683 is load-bearing for (vi)'s divergent-orbit constant only. Under the
contract, the two tier-0 load-bearing citations fail the audit for a tier-1
warrant. The grader applies the current reading and grants no prospective
tier. The reviewer's observation is accurate and worth recording on the card:
the consumed content of L379 and L29 is elementary and was re-derived
independently in the report and again here, so the bar is the ledger
standing, not mathematical doubt.

## Conditions

1. Tier 1 conversion: if L379 and L29 come to read tier at least 1, with no
   stale mark, in the live ledger, and the L579 subject files at the paths
   above are unchanged from their text of 2026-09-18T03:50:30Z and this
   report is unchanged, then part (e) of this report is
   satisfied and the same report warrants PASS, which is the tier-1
   acceptance under the law. A grader distinct from author and reviewer
   records that conversion against the then-live ledger; the author does
   not.
2. Alternative subject repair, for the author to weigh: the proof could
   re-derive THEOREM U, the f-bracket and the `T`-form of L29(i) in place of
   citing them (each is a few lines from the map definition, as attacks 1, 2
   and 11 show), leaving L683 as the only premise. That changes the frozen
   subject and needs a new review; it does not convert this grade.
3. The record filed on the card cites the report by its path above and the
   subject by date (2026-09-18T03:50:30Z) with `collatz/`-prefixed paths,
   and quotes the verdict word in full.

## Notes for the integrator (outside the reviewer's read set; not grade-bearing)

- The card body's "How to verify" section says the proof assembles (i)-(vi)
  from L379's THEOREM U and L29(i) "alone", while the statement, proof,
  `depends_on` and the card's own "Dependency roles" paragraph also consume
  L683 for (vi). Card-body prose inconsistency; not a claim defect.
- Report findings 1, 2, 3, 6 and 8 name wording repairs to the statement and
  one line to add to the proof (monotone violation). Any such edit changes
  the frozen subject; the standing line must say whether the current text is
  the reviewed text.
