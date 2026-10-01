---
name: theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review_4b32b39b7/report
title: L411 whole-claim refutation-charge review
desc: |
  Refutation-charge whole-claim review of L411 at 4b32b39b7 by a
  fresh-context session (Claude Fable 5.1): eleven attacks with runnable
  legs (a weighted-mediant route to 467,840 concatenations, an interval
  route over all exponents for 11,733 pairs, the known cycles factored
  against the family, an engine probe, a planted control); verdict
  refuted-as-stated: the escape sentence false by the T_{-1} 17-cycle,
  THEOREM TP without a proof; TP itself not disproved; nine findings.
tags: []
sources: []
created: 2026-09-18T21:20:00Z
updated: 2026-09-18T21:20:00Z
---

# L411 whole-claim refutation-charge review

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts are in
  the Independence section at the end.
- Frozen subject revision: `4b32b39b7` (full hash
  `4b32b39b725ee42af9a3d2dfdacdfcc00bab1495`, committed 2026-09-18). The
  commit resolves in the read-only worktree; the extraction's `evidence/main.py`
  and `evidence/_index.md` are byte-identical to the committed files
  (`git show 4b32b39b7:<path> | diff -q`), and the claim folder at that
  revision holds exactly three files: `_index.md`, `evidence/_index.md`,
  `evidence/main.py`. There is no `_proof.md` and no proof-material page.
- Extraction folder read: a frozen extraction folder in scratch, not filed,
  containing `statement.md`, `evidence/_index.md`, `evidence/main.py`,
  `premises/L1_statement.md`, `standing_rows.md`.
- Repository-relative paths the extraction was taken from:
  - `collatz/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index.md`
    (statement field only, as `statement.md`);
  - `collatz/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/_index.md`;
  - `collatz/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/main.py`;
  - `collatz/theory/g0_cycles/L1_cycle_bijection/_index.md` (statement field
    only, as `premises/L1_statement.md`);
  - `collatz/standing.md` (the L1 row, as `standing_rows.md`).
- Law pages read in a read-only worktree at that revision:
  `wiki/verification.md` (whole page) and `wiki/anatomy.md` section "Tiers".
- `tools/` was not needed: `main.py` imports only `sys` and `math.gcd`.
- Not read: the L411 card body, any other card, research pages, any
  `evidence/verify/` folder, any review or grade, any library or campaign page.
  No tree search was run. One exposure is disclosed under Independence.
- Exact claim scope and convention: the whole L411 statement field frozen at
  `4b32b39b7`, from its opening "Conventions:" sentence to its map bracket
  `[map: T_c, both signs, named in-statement]`, with `depends_on: ['L1']`.
- Reviewer code and rerun instructions: all independent code is filed in
  this folder (standard library only, Python 3.13.12); `results.txt` beside
  it is the complete run log. Rerun lines are listed at the end of this
  report.

## Author evidence rerun

Rerun line, verbatim from the assignment, from the extraction's `evidence/`
folder: `PYTHONDONTWRITEBYTECODE=1 python3 main.py --quick` printed
`GREEN: TP gcd bound on 4176 cases (p <= 13, q <= 8, m,n <= 3)` and exited 0.
`python3 main.py --full` printed
`GREEN: TP gcd bound on 20480 cases (p <= 21, q <= 13, m,n <= 4)` and exited 0
in 0.2 s. The program ignores `--quick` (the small grid is its default) and
`--full` selects the large grid, as the assignment says.

What it checks: for every ordered pair of lower Christoffel words with
`p, q >= 1` in the grid, Farey-adjacent, with `D(u) D(v) > 0` and
`|D(u) D(v)| >= 2`, and for both `c`, every `u^m v^n` with `m, n` in range, the
predicate `gcd(|rho|, |D|) <= |D| // 2` with exact integers. Since `D` is odd,
`|D| // 2 = (|D| - 1)/2` and the predicate is exactly "`D` does not divide
`rho`" (finding 4); so the program tests the right predicate with no boundary
defect. It cannot pass while a grid case fails. It can pass while the theorem
is false outside its grid, because it is a finite check.

## (a) Restatement

Convention: `T_c(x) = (3x + c)/2` for odd `x`, `x/2` for even `x`,
`c in {+1, -1}`, on the integers (no domain restriction is stated). The parity
word of an orbit writes 1 at odd values and 0 at even. For a word `w` of length
`N` with `B` ones, `D(w) = 2^N - 3^B` and
`rho_c(w) = c * sum_{k : w_k = 1} 3^{(ones strictly after k)} 2^k`; the
periodic orbit with word `w` starts at `x_0 = rho_c(w)/D(w)`; `w` is an
integer cycle word iff `D(w) | rho_c(w)`. The lower Christoffel word of slope
`p/q`, `gcd(p, q) = 1`, is `w_i = floor((i+1)p/(p+q)) - floor(ip/(p+q))`,
`0 <= i < p+q`.

Theorem TP as stated: for every pair `u, v` of lower Christoffel words with
`|p_1 q_2 - p_2 q_1| = 1`, `D(u)` and `D(v)` of the same sign,
`|D(u) D(v)| >= 2`, and for every `m, n >= 1` and both `c`:
`gcd(rho_c(u^m v^n), D(u^m v^n)) <= |D(u^m v^n)|/2`. Consequence sentences:
no rotation of any `u^m v^n` is an integer cycle word; "the known cycles
escape exactly through the |D| = 1 Catalan fence"; "the exclusion is
floor-free (no value bound enters)". Engine sentence: `gcd(rho_c(w), D(w))`
divides "the splitting form `X(u, v)`" at every factorization `w = uv`
(`X` undefined). Then an inventory paragraph ("COMPLEMENTARY COVERAGE,
recorded not warranted") and a consumption-instruction paragraph
("SOURCE-DECLARED CAVEATS, binding on consumption"), both naming objects that
are defined nowhere in the subject.

## Attacks run

1. **Definitions, cycle equation, indexing** (`defs_check.py`). Simulated
   `T_c` on rationals with odd denominator (parity in `Z_2`) from
   `x_0 = rho_c(w)/D(w)` for 3000 random words and both signs: parity word and
   return to `x_0` agreed in every case. The indexing
   `2^N x_N = 3^B x_0 + c sum_{w_k = 1} 3^{(ones after k)} 2^k` is correct.
   Outcome: no defect.
2. **Christoffel formula** (`defs_check.py`). For all coprime `p, q < 40`: `p`
   ones, `q` zeros, starts with 0, ends with 1, cyclically balanced; slope 3/5
   gives `00100101` (the standard lower word). Under the statement's own
   formula the slopes `0/1` and `1/0` (`gcd(0,1) = gcd(1,0) = 1`) give the
   trivial words `0` and `1`. Outcome: formula correct; trivial words are
   admitted by the statement and omitted by the evidence (finding 5).
3. **Known cycles** (`defs_check.py`, `known_cycle_factor.py`,
   `known_cycle_powers.py`). `T_{+1}`: `{2, 1}`, word `01`, `D = 1`. `T_{-1}`:
   `{1}`, word `1`, `D = -1`; `{10, 5, 7}`, word `011`, `D = -1`; the
   eleven-element cycle `17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34`, word
   `11110111000`, `D = -139`, `rho_{-1} = -2363`, `x_0 = 17`. Exhaustively
   over all rotations, all cuts and all powers `W^k`, `k <= 6`: no rotation of
   any known cycle word or its power is `u^m v^n` with both blocks powers of
   lower Christoffel words and the pair in TP's family. For `01` and `011`
   every factorization pairs `D = +1` with `D = -1` (excluded by the same-sign
   clause, not by the fence clause). For the 17-cycle word there is no such
   factorization at all, and no rotation of it is balanced, so a block `u^m`
   or `v^n` (a factor of a balanced periodic word) cannot contain a full period
   of `W^k`; hence `m|u|, n|v| <= 10` and only `k = 1` needs checking.
   Outcome: the known cycles are not counterexamples; the "escape" sentence is
   false as written (finding 2).
4. **Rotation invariance and the `|D|/2` bound** (`defs_check.py`). For all
   words of length `<= 12`, `gcd(rho, D)` is the same at every rotation
   (proof: `rho' = (3^{w_0} rho + c w_0 D)/2`, `D` odd, `3` does not divide
   `D`), and "`D | rho`" and "`gcd <= |D|/2`" are exact opposites in every
   case (`D` odd and `3` not dividing `D` when `B >= 1`, so any proper divisor
   is `<= |D|/5`). Outcome: "integrality at one rotation forces it at all"
   holds; the order of the pair is immaterial (`v^n u^m` is a rotation of
   `u^m v^n`); the bound is equivalent to, not stronger than, non-integrality
   (finding 4).
5. **Independent reproduction, route A** (`route_a_mediant.py`), a different
   primitive from the author's `rho` summation: with exact `Fraction`s,
   `x(u^m v^n) = (x_u Q + x_v P)/(P + Q)` where `P = 2^{m|u|} D(v^n)`,
   `Q = 3^{n b_v} D(u^m)`, `D(u^m v^n) = P + Q`; the bound holds iff `x` is not
   an integer. Grid `p <= 60`, `q <= 40`, `m, n <= 8`, plus `(1, n)`, `(m, 1)`
   up to 40 and `(2, n)`, `(m, 2)` up to 24, plus the trivial words: 2924
   unordered same-sign Farey-adjacent pairs (97 involving a trivial word),
   467,840 concatenations. Sign lemma (`P`, `Q` same sign) held in all; `x`
   strictly between `x_u` and `x_v` in all; **0 integer values**. The largest
   `gcd(rho, D)` seen was 7. Outcome: no counterexample far beyond the author's
   grid.
6. **Independent reproduction, route B, all exponents at once**
   (`route_b_interval.py`), primitive: integer orbit simulation. Lemma (proved
   in (c) below): for same-sign `D(u), D(v)` and all `m, n >= 1`, `x(u^m v^n)`
   lies strictly between `x_u` and `x_v`. So an integer cycle word `u^m v^n`
   would give a `T_{+1}`-periodic integer strictly between `x_u` and `x_v`
   (`c = -1` is the mirror image `y -> -y`). For all 11,733 same-sign
   Farey-adjacent pairs with `p <= 120`, `q <= 80` (trivial words included) I
   enumerated every integer strictly between `x_u` and `x_v` (75,769 integers,
   largest `|y| = 18189`) and iterated `T_{+1}` on each until it returned to
   `y` or entered a cycle not containing `y`. **196 periodic integers were
   found, all on the known cycles**: `1` (word `10`), `-5`, `-7` (words `110`,
   `101`), and the eleven points of the mirrored 17-cycle (`-17` lies in 12
   pair-intervals, `-82` in 16). None has a word that is a rotation of a power
   of any `u^m v^n` (attack 3). Outcome: TP holds for every one of these pairs
   for ALL `m, n >= 1` and both signs; and the family's trapping intervals
   contain the known cycles, so no hypothesis clause keeps them out -- only the
   word check does.
7. **Very unbalanced exponents** (`fence_and_grid.py` part (c)): on the 12
   pairs with the widest `|x_u - x_v|` in the author's full grid, `(1, n)`,
   `(m, 1)` up to 300, `(k, k)` up to 120, `(2, n)`, `(m, 2)` up to 150:
   12,240 cases, **0 integer values**. Outcome: no counterexample.
8. **The `|D(u) D(v)| >= 2` clause** (`fence_and_grid.py` part (a)). With the
   trivial words admitted, the same-sign Farey-adjacent pairs with
   `|D(u) D(v)| = 1` are exactly `(0, 01)` and `(1, 011)` (the only Christoffel
   words with `|D| = 1` are `0, 1, 01, 011`, by the elementary solution of
   `2^N - 3^B = +-1`). On both pairs the bound holds for all `m, n <= 40`, and
   by the interval reduction for all `m, n`: the only periodic integers in
   `(0, 2)` and `(-10, -1)` are `1`, `-5`, `-7`, whose words have length 2 and
   3, while `|0^m (01)^n| >= 3` and `|1^m (011)^n| >= 4`. Without the trivial
   words the clause never fires (the author's grid: 0 hits). Outcome: the
   clause is inert; it excludes nothing that fails (finding 2).
9. **Proof attempt for the whole theorem** (reasoning; supported by
   `interval_growth.py`). See (c) and (d). Outcome: I could prove TP for every
   pair involving a trivial word (elementary monotonicity, given below), and
   reduce TP for each fixed pair to a finite orbit check, but I could not make
   the reduction uniform: along the Stern-Brocot path to the critical slope
   `sigma = 1/(log_2 3 - 1) ~ 1.70951` the trapping intervals grow without
   bound (pair `12/7, 53/31`: 17,569 integers up to `|y| ~ 18189`; pair
   `359/210, 665/389`: 10,740,120 integers up to `|y| ~ 1.1e7`, and the
   widths keep growing). A uniform proof must certify that arbitrarily large
   integers are not `T`-periodic with a family word -- a case of the cycle
   conjecture on `Z`. No proof exists in the subject and I found none.
10. **The ENGINE clause** (`engine_probe.py`). `X(u, v)` is undefined in the
    subject, so the clause cannot be checked as stated. The natural candidate
    `X = rho_u D_v - rho_v D_u` satisfies it: for all 1,835,012 factorizations
    of all binary words of length `<= 16`, `gcd(rho(uv), D(uv)) | X`. Proof:
    let `l^a` exactly divide `g = gcd(rho(uv), D(uv))`; from
    `rho(uv) = 3^{b_v} rho_u + 2^{|u|} rho_v` and
    `D(uv) = 2^{|u|} D_v + 3^{b_v} D_u`, modulo `l^a`:
    `2^{|u|} 3^{b_v} X = (3^{b_v} rho_u)(2^{|u|} D_v) - (2^{|u|} rho_v)(3^{b_v} D_u)
    == (-2^{|u|} rho_v)(-3^{b_v} D_u) - (2^{|u|} rho_v)(3^{b_v} D_u) = 0`, and
    `l` does not divide 6 (`g` is odd and `3` does not divide `D` when
    `B >= 1`; when `B = 0`, `X = 0`). Outcome: the candidate engine is a true
    lemma, but it does not give TP (finding 3).
11. **Evidence teeth and planted control** (`planted_control.py`,
    `fence_and_grid.py` part (b)). The author's `rho_d` gives `rho(01) = 2`,
    `rho(011) = 10`, `rho(17-cycle word) = -+2363`, matching my independent
    values, and its check fires on each of these integer words. Forcing one
    real grid case (`u = 001`, `v = 01`, `m = n = 1`) to report `D | rho` made
    the unmodified `main()` print `FAIL C1: u=1/2 v=1/1 c=+1 m=1 n=1`, `RED`,
    and return 1. Grid structure: 232 ordered pairs (116 unordered), 4176 cases
    = 2 signs x 232 x 9; 1900 distinct words; 856 distinct rotation classes
    (the tested quantity is rotation- and sign-invariant). Outcome: the program
    has teeth on its grid; its case count overstates distinct checks about
    fivefold (finding 4).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": **present**. TP asserts "for ALL
  m, n >= 1" and every pair from a finite grid with `m, n <= 4`. Finding 1.
- Induction that presupposes termination: **inapplicable** (no argument).
- Probabilistic or averaging heuristics presented as proofs: **inapplicable**.
- Circular use of a statement equivalent to the claim: **not present** in the
  text; note that TP is itself a thin-family case of the cycle conjecture on
  `Z`, so any future proof must avoid assuming that conjecture.
- Exceptional sets dropped from density arguments: **inapplicable**.
- Finite verification cited as more than base-case coverage: **present**. The
  only evidence is a finite grid, and the statement calls the result a
  THEOREM. Finding 1.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: **inapplicable**.

Named patterns:

- Model-class transport instead of entailment: **inapplicable**.
- Uniformity over an infinite family asserted from finitely many instances:
  **present**. The gcd bound is asserted uniformly in the pair `(u, v)` and in
  `(m, n)` from 20,480 instances. Finding 1.
- Extremal claims audited in the claim's own units: **applied**. I tested the
  exact predicate `D | rho` (equivalently the bound) in exact integer and
  rational arithmetic; the `|D|/2` bound is the wrong unit (the automatic bound
  is `|D|/5`), see finding 4; no extremal sentence is otherwise present.
- Consequence sentences are claim surfaces: **applied; one fails**. "Hence no
  rotation of any `u^m v^n` is an integer cycle word" follows from TP (attack
  4) and is conditional on it. "The known cycles escape exactly through the
  |D| = 1 Catalan fence" is **false** (finding 2). "The exclusion is
  floor-free" is **unverifiable** (finding 6).
- Carry hypotheses actually used by a quantified argument: **inapplicable**
  (no argument), but noted: the same-sign clause is what makes the trapping
  interval exist; the fence clause is inert (finding 2).
- A composition inherits its unproved premises: **applied**. The inventory
  paragraph names unverified imports (UK-2's Rhin import, a literature pass
  owed). None is consumed by TP as far as the subject shows; nothing in the
  subject composes them. Finding 7.
- Reproducibility notes are claims: **applied; pass with a qualification**.
  The rerun lines reproduce `GREEN`, exit 0, and the stated counts 4176 and
  20480; the counts are inflated by the vacuous sign loop and by rotations
  (finding 4).
- Verifier quotations are claims: **inapplicable to the reviewer** (the
  subject carries no verifier quotation; the card's standing text is outside
  my subject).
- Verdict words spelled in full: **applied** (see Verdict).
- Certified-bracket functions fail loudly: **inapplicable** (exact
  arithmetic; no caps in the author's program; my route B's cap was never hit).
- A harness leg with no failing input is decoration: **pass**. The failing
  input is any `u^m v^n` with `D | rho`; the planted control shows the RED
  path.
- A gate that reads caches instead of re-running is defective: **pass**. The
  program regenerates everything; no cache.
- Collatz-specific, 2-adic conjugacy misuse: **not present**. The cycle
  equation is used only for the exact rational `x_0`, whose 2-adic orbit is
  its integer orbit when `x_0` is an integer (attack 1). The one place the
  distinction matters -- an integer `x_0` in the trapping interval -- is where
  the theorem's difficulty lives (finding 1).

Neighboring disciplines: no statistical inference occurs; the finite check's
actual coverage is stated in finding 1 and finding 4.

## (c) Weakest steps, re-derived

1. **The theorem's uniform quantifier, with no argument.** The subject offers
   no step to re-derive. I attempted the derivation myself. Interval lemma:
   with `x_u = rho_u/D_u`, `x_v = rho_v/D_v`, `A = 2^{m|u|}`, `B = 3^{m b_u}`,
   `C = 2^{n|v|}`, `E = 3^{n b_v}`, `rho(u^m) = x_u (A - B)`,
   `rho(v^n) = x_v (C - E)`, `rho(u^m v^n) = E rho(u^m) + A rho(v^n)`, and
   `D(u^m v^n) = AC - BE = A(C - E) + E(A - B)`; hence
   `x(u^m v^n) = (x_u Q + x_v P)/(P + Q)` with `P = A(C - E)`, `Q = E(A - B)`.
   `A - B` has the sign of `D_u` and `C - E` that of `D_v`, so under the
   same-sign hypothesis `P, Q` have one sign and `x(u^m v^n)` is strictly
   between `x_u != x_v` (distinct primitive words have distinct periodic
   points). This reduces TP for one pair to: no `T_{+1}`-periodic integer
   strictly between `x_u` and `x_v` has a cycle word that is a rotation of a
   power of some `u^m v^n`. That is a finite check per pair (attack 6), but the
   intervals grow without bound along the approach to `sigma` (attack 9), and
   they already contain the known cycles, so the step "and no such periodic
   integer exists for any pair" is exactly a case of the open cycle
   conjecture. This step is unproved and is the load-bearing gap.
2. **Trivial-word pairs (which the evidence omits) -- proved by the reviewer.**
   `(0, 0^q 1)`, `q >= 2`: `D > 0`, so a counterexample is a positive
   `T_{+1}`-cycle with `q` (once `m + q`) zeros between consecutive ones; its
   odd elements satisfy `o' = (3o + 1)/2^{q+1} <= (3o + 1)/8 < o` for
   `o >= 1`, so they strictly decrease around the cycle -- impossible.
   `(1, 01^p)`, `p >= 3`: `D < 0`, so a counterexample is a positive
   `T_{-1}`-cycle with `p` (once `m + p`) ones between consecutive zeros; with
   `g(x) = (3x - 1)/2`, `g^k(x) - 1 = (3/2)^k (x - 1)`, the odd element `e`
   following each zero satisfies `e >= 3` (`e = 1` is fixed and never becomes
   even) and `e' - 1 = ((3/2)^k (e - 1) - 1)/2 > e - 1` for `k >= 3`, so they
   strictly increase around the cycle -- impossible. Both are value-bound
   arguments; the statement's "floor-free" sentence does not describe them.
3. **The fence clause and the "escape" sentence.** Re-derived in attacks 3 and
   8: the `|D(u) D(v)| >= 2` clause removes exactly `(0, 01)` and `(1, 011)`,
   on which the bound holds anyway; the known cycles `{1, 2}` and `{5, 7, 10}`
   are outside the family by the same-sign clause; the 17-cycle is outside it
   only by its word, while sitting inside the family's intervals. The sentence
   is wrong on both counts.

## (d) Strongest attack

The strongest attack was route B (attack 6) combined with the growth
measurement (attack 9): I tried to turn the gcd statement into a proof and
found that the theorem's own hypotheses trap the candidate cycle point in the
interval `(x_u, x_v)`, that this interval contains the known cycles for many
pairs (so any proof must use the word structure, not size or gcd alone), and
that its width is unbounded over the family. This did not refute TP -- every
periodic integer found lies on a known cycle whose word is not in the family,
and 467,840 + 12,240 exact concatenation checks plus the all-exponent check on
11,733 pairs found no integer value -- but it shows the theorem is a genuine
open statement of Collatz-cycle type, not a consequence of the stated
conventions or of the undefined engine. The refutation of the statement field
that did succeed is exhibited in finding 2 with the exact witness (the
eleven-element `T_{-1}` cycle through 17, `D = -139`, mirror `-17` inside the
interval of `u = 011`, `v = 01011011011`).

## Findings

1. **No proof exists for THEOREM TP; the finite grid is base-case coverage
   only.** Severity: high. Load-bearing: yes -- this is the claim's only
   content. The claim folder at `4b32b39b7` has no proof page; the statement
   asserts a uniform bound over infinitely many pairs and all `m, n >= 1`; the
   evidence covers `p <= 21, q <= 13, m, n <= 4`. Checklist modes: "finite
   verification cited as more than base-case coverage", "uniformity over an
   infinite family asserted from finitely many instances", "almost all
   upgraded to all". The reviewer's own attempt (attacks 6 and 9) shows the
   theorem is equivalent, pair by pair, to the absence of `T`-periodic integers
   with family words in intervals that contain the known cycles and grow
   without bound; TP is implied by the finiteness-of-cycles conjecture on `Z`
   and is not provable by anything in the subject. **TP is not disproved**: no
   counterexample exists in any range I searched, and I expect it to be true.
   Warranted standing: open (conjecture) with finite evidence, tier 0 at most;
   the word THEOREM is unwarranted.
2. **The consequence sentence "the known cycles escape exactly through the
   |D| = 1 Catalan fence" is false; the `|D(u) D(v)| >= 2` clause is inert.**
   Severity: medium. Load-bearing: no (TP's truth is unaffected), but it is a
   claim surface of the frozen statement and it fails with an exact witness.
   Witness: the eleven-element `T_{-1}` cycle through 17 (word `11110111000`,
   `D = -139`) is a known cycle inside the map bracket, `|D| != 1`, its mirror
   `-17` lies in the family's trapping interval for 12 pairs with `p <= 120`
   (e.g. `u = 011` (2/1), `v = 01011011011` (7/4), interval `(-72.9, -10)`),
   and it is not a counterexample only because no rotation of any power of its
   word is `u^m v^n`. Further, the fence clause excludes exactly the pairs
   `(0, 01)` and `(1, 011)`, on which the bound holds for all `m, n`; the
   cycles `{1, 2}` and `{5, 7, 10}` are excluded by the same-sign clause.
   Nothing escapes "through" the fence.
3. **The ENGINE clause cannot be checked: `X(u, v)` is undefined.** Severity:
   medium. Load-bearing: no (it is not used by anything in the subject). The
   natural candidate `X = rho_u D_v - rho_v D_u` does satisfy
   `gcd(rho(uv), D(uv)) | X` at every factorization (reviewer's proof, attack
   10). But the engine bounds the gcd by a fixed `|X(u, v)|`, whereas TP needs
   `D(u^m v^n)` not to divide `rho` also when `|D(u^m v^n)| <= |X|` (e.g.
   `u = 01`, `v = 01011`: `X = -48`, `D(uv) = 47`), and attack 6 shows that
   gcd and size alone cannot decide the pairs whose intervals contain periodic
   integers. If a different `X` is meant, the subject does not say.
4. **Vacuous and inflated quantifiers.** Severity: low. Load-bearing: no.
   `rho_{-1}(w) = -rho_{+1}(w)`, so `gcd(rho_c, D)` does not depend on `c` and
   "both signs" adds nothing; the evidence's sign loop doubles its count. The
   tested quantity is rotation-invariant, so the 4176 "cases" are 856 distinct
   rotation classes (1900 distinct words); the `|du dv| < 2` branch never
   fires in the grid. The bound `<= |D|/2` is equivalent to "`D` does not
   divide `rho`" (`D` odd, `3` not dividing `D`, so the automatic bound is
   `|D|/5`); the "Hence" is an equivalence, and the assignment's remark that
   the bound is stronger than non-integrality does not hold.
5. **The statement admits the trivial words `0` and `1`; the evidence omits
   them.** Severity: low. Load-bearing: no. Under the stated formula, slopes
   `0/1` and `1/0` are Christoffel words, and the family contains
   `(0, 0^q 1)`, `q >= 2`, and `(1, 01^p)`, `p >= 3`. The bound holds on all
   of them for every `m, n` (reviewer's elementary proof, (c) step 2; numerics
   in routes A and B), so this is a coverage gap in the evidence, not a
   falsity. The fence clause is meaningful only once these words are admitted.
6. **"The exclusion is floor-free (no value bound enters)" is unverifiable.**
   Severity: low. Load-bearing: no. There is no exclusion argument to inspect.
   Every argument the reviewer could make (trivial pairs; per-pair interval
   reduction) uses value bounds, and attack 6 shows any proof must use the word
   structure of the trapped periodic points.
7. **Undefined inventory in the statement field.** Severity: low. Load-bearing:
   no. UK-1, UK-2, the `a^m b^k` classification, the Rhin import and its "22x
   slack", the support law, the all-alphabet theorems, "54 classes", "tree
   T_e", `Psi_a`, `Psi_b`, "88 replayable Pillai certificates",
   Halbeisen-Hungerbuhler 1997 Lemma 9 and "the Knight neighborhood" are named
   and none is defined, stated or evidenced in the subject. The two paragraphs
   are recorded inventory and consumption instructions, not assertions of
   L411; they should not be read as claims of this card, and the statement
   field is not self-contained while they stand in it.
8. **Notation.** Severity: trivial. The letter `n` is used both for the word
   length in the conventions and for the exponent in TP.
9. **Premise L1 is declared but not consumed.** Assignment-list observation.
   The statement is written entirely for `T_c` with its own conventions; the
   cycle equation is derived from them (attack 1), and no clause uses the
   `C <-> T` bijection, the shared odd elements, or the no-nontrivial-cycles
   equivalence. `T_{+1}` restricted to the positive integers is L1's shortcut
   map, which is the only point of contact.

## (e) Dependencies

- Proof-cited rows: none (there is no proof).
- Declared premise L1 (`depends_on`): `standing_rows.md` at `4b32b39b7` reads
  `| L1 | cycle bijection | g0_cycles | proved | 1 | Collatz.L1.claim |`:
  status proved, tier 1, no stale mark shown. Not consumed by any clause of
  L411 (finding 9), so nothing of L411's validity rests on it; even if it were
  consumed, it stands at tier 1. No tier-0 load-bearing citation exists.
- Definitional material: all conventions are self-contained and well-defined
  without any other claim (attack 1, attack 2).
- Dependency reading used: the frozen `standing_rows.md`; I did not check the
  live ledger (outside my read set). The reading is the same under the frozen
  row for L1 that I also saw in the frozen `collatz/standing.md` (disclosed
  below).

## Verdict

**refuted-as-stated.**

Exact defect: the frozen statement field asserts "THEOREM TP" over an infinite
family with no proof anywhere in the subject and only base-case finite
coverage (finding 1, a demotion-on-sight checklist failure), and its
consequence sentence "the known cycles escape exactly through the |D| = 1
Catalan fence" is false by the exact witness of the eleven-element `T_{-1}`
cycle through 17 (finding 2).

Mathematical standing of the inequality TP itself, in the law's own words:
**proof absent; statement unresolved.** TP is **not disproved**: no
counterexample exists in the author's grid, in 467,840 + 12,240 exact
concatenation checks far beyond it, or for all exponents on 11,733 pairs; it is
implied by the finiteness-of-cycles conjecture on `Z`, and I expect it to be
true. It is proved here only for the pairs involving a trivial word.

Why not refutation-failed: the law defines that verdict as "the claimed proof
survives the commissioned attacks"; there is no claimed proof, and the
checklist mode "finite verification cited as more than base-case coverage" is
present. Recording refutation-failed would let a finite check warrant tier 1
for an open statement.

Recommended standing to record: status open (conjecture) with finite
evidence, tier 0; remove or repair the false "escape" sentence; define
`X(u, v)` or drop the ENGINE sentence; move the inventory and caveat
paragraphs out of the statement field or define their terms; if the finite
check is retained, describe it as base-case coverage and extend it to the
trivial words.

## Limitations

- I could neither prove TP for the non-trivial pairs nor disprove it; the
  verdict on the inequality is "unresolved", as stated above.
- The extraction did not carry L411's own status, tier or standing row, though
  its header and the assignment said it would; I obtained them only through
  the exposure disclosed below.
- I did not consult any literature (Halbeisen-Hungerbuhler 1997, Rhin, Pillai)
  and cannot assess the inventory or caveat paragraphs beyond noting that they
  are undefined in the subject.
- Counterexample searches are finite: route A to `p <= 60, q <= 40,
  m, n <= 8` (plus unbalanced exponents), route B to `p <= 120, q <= 80` for
  all exponents; nothing beyond those ranges is certified by computation.
- Route B's "no counterexample" for a pair relies on the interval lemma (proved
  in (c)) and on the exhaustive word check for powers `k <= 6` together with
  the balance argument for the 17-cycle word; for `01`, `011`, `0`, `1` the
  argument is that their only Christoffel factors are `0, 1, 01, 011`, whose
  pairs are all outside the family.
- I did not verify the live ledger standing of L1 at filing (outside the read
  set); the frozen row is tier 1.

## Independence

- Fresh context: this session received only the assignment text, the
  extraction folder, and the two law pages named there. It had no author
  context, no messages, no delegation, and no other agent's output.
- Material actually read: the five extraction files listed above;
  `wiki/verification.md` in full and `wiki/anatomy.md` "Tiers" in the
  read-only worktree; the author's `main.py` executed unchanged in the
  extraction folder; nothing under `tools/` was needed or read.
- Frozen subject unchanged: `4b32b39b7` resolves; the extraction's
  `evidence/main.py` and `evidence/_index.md` are byte-identical to
  `git show 4b32b39b7:<path>`; the frozen card's statement field contains the
  extraction's opening and closing sentences (checked by `grep -c` for two
  fixed strings, count 2); the claim folder at that revision has no proof page.
- Exposure disclosed: while confirming the subject, my `git show ... | grep`
  printed the frozen card's front-matter lines `status: proved` and `tier: 0`
  and L411's own row of the frozen `collatz/standing.md`
  (`| L411 | theorem tp christoffel exclusion | g0_cycles | proved | 0 | |`),
  which the contract places outside the reviewer's subject. This happened
  after every attack had run and every finding was drafted; nothing in this
  report derives from it except the remark, under finding 1, that the card
  labels the claim proved, which restates what the statement's own word
  THEOREM already says. No other line of the card body was read. I request
  the grader's materiality ruling.
- No search of the tree was run; no other card, research page,
  `evidence/verify/` folder, review or grade was opened.
- The reviewer is identified by role and model only.

## Rerun instructions (reviewer code)

All filed in this folder, standard library only; `results.txt` is the log of
the runs reported above. From the repository root, with `R` this folder and
`M` the author evidence:

```
R=collatz/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review_4b32b39b7
M=collatz/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/main.py
python3 $R/defs_check.py
python3 $R/route_a_mediant.py 60 40 8
python3 $R/route_b_interval.py 120 80
python3 $R/engine_probe.py 16
python3 $R/known_cycle_factor.py
python3 $R/known_cycle_powers.py
python3 $R/fence_and_grid.py $M
python3 $R/planted_control.py $M
python3 $R/interval_growth.py
```

Author evidence: from
`collatz/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence`,
`PYTHONDONTWRITEBYTECODE=1 python3 main.py --quick` (GREEN, 4176 cases,
exit 0) and `python3 main.py --full` (GREEN, 20480 cases, exit 0).
