---
name: theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/report
title: 'L63 (quantified drift floor): refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L63 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): all five clauses re-derived --
  the identity by the additive integer route, the packing cap and its
  headline constant in their own units for every k and every start
  n_0 <= 200000, the (iii) and (iv) displays, the 3n-1 mirror -- the author
  evidence rerun with two planted controls; verdict refutation-failed, four
  findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T13:45:00Z
---

# L63 (quantified drift floor): refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; no authorship or collaboration on L63; no messages received
  during the review; no delegation; read set limited to the frozen extraction,
  the two law pages and the shared `tools/` package (details under
  Independence).
- **Frozen subject:** the paths named below as of 2026-09-18 (the read-only
  review worktree held the repository as it stood on that date, clean
  tree).
- **Extraction folder:** a frozen extraction folder in scratch outside the
  repository (not filed; the subject is the paths below as they stood on
  2026-09-18), containing exactly `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `standing_rows.md`. There is
  no `premises/` folder, consistent with the statement's empty
  `depends_on`.
- **Repository-relative paths the extraction names as its sources:**
  - statement, Conventions and Scope paragraphs:
    `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`
    (statement.md's header says the Scope paragraph was cut from
    that path as it stood on 2026-09-18);
  - proof: `theory/wall/drift/L63_quantified_drift_floor/_proof` (the page's
    own `name:` field), i.e.
    `collatz/theory/wall/drift/L63_quantified_drift_floor/_proof.md`;
  - evidence: `theory/wall/drift/L63_quantified_drift_floor/evidence` with
    `main.py` (the index page's `name:` field), i.e.
    `collatz/theory/wall/drift/L63_quantified_drift_floor/evidence/{_index.md,main.py}`;
  - standing row: `collatz/standing.md`, row L63 as of 2026-09-18.
- **Exact claim scope and convention:** the whole statement field of L63,
  clauses (i)-(v), with the Conventions paragraph (charter map C; C-side
  counting; `M_p = 6^{D_p}`; exact real logs with rational or integer
  certificate forms; headline cap shape `E_p <= 1/2 + (1/6) log k_p`) and the
  Scope paragraph ((i) an identity; (ii)-(iv) consume distinctness only;
  nothing bounds `D_p` above; `(100)^inf` is the itinerary of `n_0 = 1`;
  `n_0 = 2^25 + 1` rides `(100)^12` exactly; L10 informative only).
- **Read set:** the five extraction files above; `wiki/verification.md` and
  the `Tiers` section of `wiki/anatomy.md` in the worktree; in the worktree's
  `tools/` package: `tools/__init__.py`, `tools/core/harness.py` (`Checker`,
  `evidence_parser`), `tools/core/maps.py` (the charter map `collatz_c`,
  `c_step` and its `b=-1` twin).
- **Not read:** the L63 card file itself (Standing, Status, History, Roadmap),
  any other claim card (L10, L29, L31, L44), any research page, any
  `evidence/verify/` folder, any review or grade, any other part of the tree.
  No tree search was run.
- **Reviewer code and rerun:** `independent.py`, filed in
  `collatz/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/`
  (`python3 independent.py`, about 29 s; it places the repository root,
  resolved from its own location, on `sys.path` and imports
  `tools.collatz_c` and `tools.c_step`; its one failing line was the
  reviewer's own mis-stated residue conjecture, corrected in
  `residue_fix.py`, see attack 7), `planted_a.py` and `planted_b.py`
  (planted-control copies of the author's `main.py`, run with
  `PYTHONPATH=<worktree>`, transcripts in `planted_a.py.log`,
  `planted_b.py.log`), all filed flat in that folder.
- **Author evidence rerun:**
  `cd <extraction>/evidence && PYTHONPATH=<worktree> python3 main.py --quick`
  (`<worktree>` the read-only worktree of the repository as it stood on
  2026-09-18) gave `ALL CHECKS PASS (30 checks)`, exit 0; without `--quick`,
  `ALL CHECKS PASS (41 checks)`, exit 0, 1.19 s wall (the index's "full ~2 s"
  holds). `main.py` imports only `sys`, `fractions.Fraction`, `math` (via
  `__import__`) and `tools.Checker`, `tools.evidence_parser`; no claim id is
  imported or consulted.

## Independence

Fresh context: this session was created for the review and received only the
assignment text. I did not author, co-author or discuss L63 or any page that
builds on it. During the review I received no messages and sent none, and I
delegated nothing. The only material read is listed above; nothing outside the
extraction, the two law pages and `tools/` was opened, and no search of the
tree was run. The frozen subject stayed unchanged: the worktree still held the
repository as it stood on 2026-09-18 and its status is clean; the extraction's
files are what I read. No excluded communication or search exposure occurred.
One assignment-text error (below, Limitations) was noticed from the frozen
bytes themselves.

## (a) Restatement

Fix the charter map C (halve an even integer, send an odd `n` to `3n + 1`).
Take any orbit `(n_j)` of positive integers under C and a cut `p >= 0`. Among
the steps `j = 0, ..., p - 1`, let `k_p` be the number with `n_j` odd and `e_p`
the number with `n_j` even, so `k_p + e_p = p`. Put `alpha = log 2 / log 6`,
`D_p = k_p - alpha p`, `M_p = 3^{k_p} / 2^{e_p}`, which equals `6^{D_p}`, and
`P_p = prod_{j < p, n_j odd} (1 + 1/(3 n_j))` (a rational, `1` when `k_p = 0`),
`E_p = log P_p >= 0`. Logs are natural (the proof uses `log(1 + x) <= x` and
`H_m <= 1 + log m`).

- (i) For every positive orbit and every `p`: `n_p = n_0 M_p P_p` exactly; so
  `M_p >= 1/(n_0 P_p)` and `D_p >= -(log n_0 + E_p)/log 6`.
- (ii) If the odd-step values `n_j` (`j < p`, `n_j` odd) are pairwise distinct
  (true at every `p` on an orbit with no repeated value, in particular a
  divergent one), then `P_p <= C(k_p) := prod_{i=1}^{k_p} (1 + 1/(3(2i - 1)))`
  as an exact rational inequality, and `E_p <= 1/2 + (1/6) log k_p` when
  `k_p >= 1`; `E_p = 0` when `k_p = 0`.
- (iii) Under the same hypothesis, for every `p` with `k_p >= 1`:
  `k_p >= alpha p - (log n_0 + 1/2 + (1/6) log k_p)/log 6`; hence
  `k_p / p >= alpha - O(log p / p)` with those constants (depending on `n_0`),
  and in the limit the liminf density edge `alpha` follows.
- (iv) Under the same hypothesis:
  `D_p >= -(log n_0 + 1/2 + (1/6) log k_p)/log 6` for `k_p >= 1`, and
  `D_p >= -(log n_0)/log 6` when `k_p = 0`; so the prefix discrepancy of a
  divergent positive orbit is bounded below by a constant minus a logarithm of
  `p`. Consequently no divergent positive orbit has an itinerary whose prefix
  discrepancy decays linearly. The word `(100)^inf` has
  `D_{3m} = m(1 - 3 alpha) < 0` (because `2^3 = 8 > 6`), each finite prefix of
  it is the itinerary prefix of some positive integer, yet it is the itinerary
  of no divergent positive orbit.
- (v) For the mirror map (odd `m -> 3m - 1`), the odd-step factor is
  `1 - 1/(3 n_j)`, so `P_p^- <= 1`, with `P_p^- < 1` exactly when `k_p >= 1`;
  the floor `1/(n_0 P_p^-)` is `>= 1/n_0`, strictly greater once `k_p >= 1`;
  the boundary `M_p = 1/n_0` is attained (orbit of 8: `8, 4, 2, 1`,
  `M_3 = 1/8`). Under `3n + 1` the multiplier may fall below `1/n_0` by at most
  the logarithmic budget of (ii) [on orbits where (ii) applies]; under
  `3n - 1` it cannot fall below `1/n_0` at all.

Conventions: C-side counting; `M_p = 6^{D_p}`; exact logs with certificate
forms; the headline cap shape is what consumers use. Scope: (i) is an identity;
(ii)-(iv) need distinctness only; no upper bound on `D_p` is claimed;
realizability of the germs of `(100)^inf` is real (`n_0 = 1` realizes the whole
word; `n_0 = 2^25 + 1` rides `(100)^12` exactly); L10 is informative only.

## Attacks run

1. **Telescoped identity (i) by a structurally different route.** Computed
   the classical additive form
   `n_p 2^{e_p} = 3^{k_p} n_0 + sum_r 3^{k_p - 1 - r} 2^{e(j_r)}` with
   integers only, checked it equals `n_p 2^{e_p}` and that the Fraction
   product `P_p` equals that integer over `3^{k_p} n_0`, for all
   `n_0 <= 3000` over 150 cuts and for the 63728127 ride over 400 cuts.
   Outcome: no mismatch. The identity `M_p = 6^{D_p}` re-derived:
   `6^{k - alpha p} = 6^k 2^{-p} = 3^k 2^{k - p} = 3^k / 2^e`; numerically
   confirmed for `k, e < 50`.
2. **Packing majorization.** Sorted distinct odd positives satisfy
   `m_i >= 2i - 1` (the `i` smallest of them are `i` distinct odd positives,
   the largest at least the `i`-th odd number); `m -> 1 + 1/(3m)` is strictly
   decreasing on `m > 0`; hence `P_p <= C(k_p)`, with equality exactly when
   the odd values are `{1, 3, ..., 2k_p - 1}`. Exhaustive exact sweep over all
   `n_0 <= 20000`, every cut up to the first repeated odd value, 400 steps:
   `max P_p / C(k_p) = 1`, and the equality set is exactly the windows whose
   odd values are `{1}` or `{1, 3, 5}` (84 `(n_0, p)` pairs, `k in {1, 3}`);
   the orbit of 3 attains `C(3) = 128/81` at `p = 8, 9, 10` (`k = 3`). Note
   this equality occurs at `p = 8` although `n_8 = 4 = n_5` repeats: the
   per-window hypothesis concerns odd-step values only, and those are still
   distinct there. Outcome: holds; the tightness witness is correct at
   `k_p = 3`, not `k_p = 4` (see Limitations for the assignment text).
3. **Odd-harmonic reduction and the classical input, in their own units.**
   `S_a = 1 + sum_{i=2}^a 1/(2i - 1) <= 1 + sum_{i=2}^a 1/(2(i - 1)) = 1 + H_{a-1}/2`
   termwise since `2i - 1 > 2i - 2`. `H_m <= 1 + log m` for `m >= 1` by
   `1/j <= int_{j-1}^j dx/x` for `j >= 2` (equality at `m = 1`). Then for
   `k >= 2`, `E_p <= S_k/3 <= 1/2 + (1/6) log(k - 1) <= 1/2 + (1/6) log k`;
   `k = 1`: `E_p <= 1/3 <= 1/2`; `k = 2`: `S_2/3 = 4/9 <= 1/2 + (log 2)/6`.
   Machine: `C(k)^6 <= LB(e^3) k` exactly for `k <= 1500` (LB from 20 series
   terms); `log C(k) <= 1/2 + (1/6) log k` for `k <= 10^6` with minimum margin
   `0.2123` at `k = 1`; the S-chain margin `1/2 + (1/6) log k - S_k/3` has
   minimum `1/6` at `k = 1` and increases; `H_m <= 1 + log m` for
   `m <= 10^6`, slack 0 at `m = 1`; the constant
   `log C(k) - (1/6) log k` is `0.269` at `k = 10^6`, well under `1/2`.
   Outcome: the headline constant `1/2` holds for every `k >= 1` with slack at
   least `0.21`; the cited classical step is correct including `m = 1, 2`.
4. **Headline and density-edge displays on all starts, not four rides.**
   Exact sweep `n_0 <= 20000` and float sweep `20000 < n_0 <= 200000`, every
   distinct-window cut: minimum of `1/2 + (1/6) log k_p - log P_p` is
   `0.2123` (orbit of 1, `p = 1`); minimum slack of the (iii) display
   `k_p - [alpha p - (log n_0 + 1/2 + (1/6) log k_p)/log 6]` is `0.1185`;
   the `k_p = 0` floor `D_p >= -(log n_0)/log 6` has minimum slack `0`
   (attained at powers of two reaching 1). Hand instance: orbit of 3,
   `p = 7`, `k = 2`: bound `1.751 <= 2`. Outcome: no violation.
5. **O-notation in (iii) as a claim surface.** `k_p <= p` gives
   `log k_p <= log p`, so the error term is
   `(log n_0 + 1/2 + (1/6) log p)/(p log 6)`, which is `O(log p / p)` with a
   constant depending on `n_0` only through the displayed `log n_0`; the
   statement shows the constants, so the family dependence is exposed. The
   limit `p -> inf` gives `liminf k_p/p >= alpha` on any orbit with no
   repeated value (on such an orbit `k_p >= 1` for all large `p`, since a
   positive integer cannot halve forever). Outcome: correct; no hidden
   uniformity claim.
6. **Whether (iv)'s exclusion needs more than (i) + (ii).** It needs
   (i), (ii), `k_p <= p`, and that a divergent orbit repeats no value (a
   repeated value in a deterministic orbit is a cycle, so a
   non-eventually-periodic orbit has none). If `D_p <= -c p` for large `p`
   with `c > 0`,
   then `D_p >= -(A + (1/(6 log 6)) log p)` fails for large `p`; for
   `n_0 = 2^25 + 1` and the `(100)^inf` slope the floor exceeds the line from
   `p = 196` on. Equivalent direct route: `1 <= n_p = n_0 6^{D_p} P_p <=
   n_0 6^{D_p} e^{1/2} p^{1/6} -> 0`. Certificate: `1 - 3 alpha < 0` iff
   `3 log 2 > log 6` iff `8 > 6`. Outcome: nothing beyond (i) + (ii) is used.
7. **Germ realizability sentences.** The orbit of 1 has itinerary
   `(100)^inf` with `P_{3m} = (4/3)^m`, `n_{3m} = 1`, `D_{3m} = m(1 - 3 alpha)`
   (checked `m <= 29`). The length-`3m` prefix `(100)^m` is realized exactly
   by `n_0 = 1 (mod 4^m)` (checked `m <= 7`; my first guess `mod 2^{2m+1}` was
   the class of the length-`3m+1` prefix `(100)^m 1` and was my error, not the
   claim's); `2^{2m+1} + 1` rides `(100)^m` and not `(100)^{m+1}` for
   `m = 1..40`; the first 42 symbols of the orbit of `2^25 + 1` are
   `(100)^12 101 000`, so it rides `(100)^12` exactly, its window has
   `k = 12`, `e = 24`, twelve distinct odd values `3^m 2^{25-2m} + 1`,
   `P <= C(12)`, `n_36 = 2 * 3^12 + 1`. Also, the only positive orbit with
   full itinerary `(100)^inf` is `n_0 = 1` (`n_{3m} - 1 = (3/4)^m (n_0 - 1)`
   forces `4^m | n_0 - 1` for all `m`), so the exclusion of divergent
   realizations is consistent with everything realizable. Outcome: all
   sentences correct.
8. **(v) strictness and the orbit of 8.** For every `3n - 1` orbit with
   `n_0 <= 10000` and 300 cuts, exact: `P^- <= 1`; `P^- < 1` iff `k_p >= 1`;
   `n_p = n_0 M_p P^-`; `M_p >= 1/n_0`; `M_p > 1/n_0` and
   `1/(n_0 P^-) > 1/n_0` whenever `k_p >= 1`; the equality set
   `M_p = 1/n_0` is exactly `{(2^a, a)}`, which includes `(8, 3)`. Outcome:
   correct; the boundary is attained only at pure-halving cuts ending at 1,
   as the statement says.
9. **Gloss sentence of (v) read literally.** Orbit of 1 (`3n + 1`), `p = 6`:
   `M_6 = 9/16 = 0.5625`, while the (ii) budget floor would be
   `1/(n_0 C(2)) = 27/40 = 0.675`; so "may dip below `1/n_0` by at most the
   logarithmic budget of (ii)" fails on a non-distinct window. Outcome: the
   sentence is correct only with (ii)'s distinctness hypothesis imported
   through the words "of (ii)"; recorded as Finding 1 (not load-bearing).
10. **Evidence program: coverage and planted controls.** Read every leg
    against the index prose; the descriptions match the code (rides 27, 703,
    plus 871 and 63728127 in full mode; odd-harmonic reduction to `10^3` /
    `10^4`; mirror orbits 5, 7, 17, 8; corrupted-data probe). All arithmetic
    is `Fraction`/integer; `LB(e^3)` is used in the safe direction. The
    harness recomputes everything and reads no cache. Planted control (a):
    weakened the headline constant to `1/4` (checks `P^12 <= e^3 k^2` and
    `3^{12k} n_0^{12} k^2 e^3 >= 2^{12e}`); result `ALL CHECKS PASS
    (41 checks)`, exit 0. Planted control (b): replaced the cap's `2i - 1` by
    `2i + 1`; result exit 1, the tightness leg alone failing
    (`P = 128/81`, odd values `(3, 5, 1)`), all ride legs still passing.
    Outcome: the identity leg can fail (author's own probe), the tightness leg
    guards the cap's exact form, but the headline-shape and density-edge legs
    on the chosen rides do not test the constant `1/2` (Finding 2).

## (b) Checklist verdicts

- "almost all" upgraded to "all": not present; every clause is quantified
  over every positive orbit and every cut, with the distinctness hypothesis
  stated where used. Pass.
- Induction presupposing termination: no induction on termination; the
  telescoping is over a fixed finite window. Inapplicable.
- Probabilistic or averaging heuristics as proofs: none. Inapplicable.
- Circular use of a statement equivalent to the claim: none; L31 is derived,
  not consumed; the L44 identity is verified in one line. Pass.
- Exceptional sets dropped from density arguments: the "density" in (iii) is a
  per-orbit step density with an explicit error term, not a density over
  integers; no set is dropped. Pass.
- Finite verification cited as more than base-case coverage: the claim page
  rests the universal statements on the proof; the harness's finite legs are
  described as checks on data, and the index says the classical step is not
  machine-checked. Pass, with Finding 2 recording that two legs are weaker
  than their names suggest.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: none; every object is an integer orbit. Inapplicable.
- Model-class transport instead of entailment: inapplicable (no axiom or
  certificate classes).
- Uniformity over an infinite family asserted from finitely many instances:
  the (iii) `O(log p/p)` constant depends on `n_0` through the displayed
  `log n_0`; the display makes this explicit; the cap `C(k)` is proved for all
  `k` analytically. Pass.
- Extremal claims audited in the claim's own units: `P = C(3) = 128/81`
  checked as exact rationals; the equality set of `P_p = C(k_p)` enumerated;
  the mirror boundary `M_3 = 1/8` and its full equality set `{(2^a, a)}`
  computed exactly. Pass.
- Consequence sentences as claim surfaces: (iii) "hence `k_p/p >= alpha -
  O(log p/p)`" holds (attack 5); (iv) "Consequently no divergent positive
  orbit realizes a word whose prefix discrepancy decays linearly" holds
  (attack 6); "(100)^inf ... is the itinerary of no divergent positive orbit"
  holds; (v) "The +1 system may dip below `1/n_0` by at most the logarithmic
  budget of (ii)" holds only with (ii)'s hypothesis carried by the reference
  (Finding 1). Pass with one low-severity precision finding.
- Carry hypotheses actually used: (ii)-(iv) state distinctness; the (v) gloss
  relies on the reference "of (ii)" to carry it (Finding 1). Pass with that
  note.
- A composition inherits its unproved premises: no ledger row is consumed;
  the one external input, `H_m <= 1 + log m`, is classical and re-derived
  here (attack 3). Pass.
- Reproducibility notes are claims: rerun line executed verbatim; exit 0 in
  both modes; timings within the stated bounds; index leg descriptions match
  the code. Pass.
- Verifier quotations are claims: none inside the reviewer's subject.
  Inapplicable here (grader's check).
- Verdict words in full: this report writes refutation-failed and
  refuted-as-stated in full. Pass.
- Certified-bracket functions fail loudly: no bracketing or capped iteration;
  the one-sided `LB(e^3)` is used only in the direction that implies the
  claimed inequality. Inapplicable.
- A harness leg with no failing input is decoration: the corrupted-data probe
  shows the identity leg fails on wrong data; plant (b) shows the tightness
  leg fails on a wrong cap; plant (a) shows the headline-shape and
  density-edge legs pass with a wrong constant on the chosen rides
  (Finding 2, low, not load-bearing).
- A gate that reads caches is defective: `main.py` recomputes every quantity
  on each run. Pass.
- 2-adic conjugacy misuse (Collatz-specific): every statement is about
  integer orbits; the word-germ discussion separates shift-level
  realizability of finite prefixes from integer orbits explicitly, and the
  exclusion is stated for divergent integer orbits only. Pass.
- Neighboring disciplines: no statistical inference is made (correlated
  samples not at issue); each computational check is matched to its coverage
  above (attack 10).

## (c) Weakest steps, re-derived

1. **The cap `P_p <= C(k_p)`.** Let the distinct odd-step values in the
   window be sorted `m_1 < ... < m_k`. The `i` numbers `m_1, ..., m_i` are
   distinct odd positive integers, so the largest, `m_i`, is at least the
   `i`-th odd positive integer `2i - 1`. Since `x -> 1 + 1/(3x)` decreases on
   `x > 0`, each factor `1 + 1/(3 m_i) <= 1 + 1/(3(2i - 1))`, and the product
   of positive factors preserves the inequality. Equality needs every
   `m_i = 2i - 1`. Exhibited by `{1}` and `{1, 3, 5}`; my sweep found no other
   equality configuration below `n_0 = 20000`.
2. **The log chain to `1/2 + (1/6) log k`.** `log(1 + x) <= x` gives
   `E_p <= (1/3) S_k`. For `i >= 2`, `1/(2i - 1) < 1/(2i - 2)`, so
   `S_k <= 1 + (1/2) H_{k-1}`. For `m >= 1`, `H_m <= 1 + log m` by comparing
   `1/j` with `int_{j-1}^{j} dx/x`. So for `k >= 2`,
   `E_p <= (1/3)(1 + (1/2)(1 + log(k - 1))) = 1/2 + (1/6) log(k - 1) <= 1/2 + (1/6) log k`.
   For `k = 1`, `E_p <= 1/3 < 1/2`. The margin is at least `1/6` in the
   S-chain for all `k` and at least `0.21` for the actual `log C(k)`.
3. **Linear decay excluded.** On a divergent orbit, values never repeat, so
   (ii) applies at every cut, and `k_p >= 1` for large `p`. Then
   `D_p >= -(log n_0 + 1/2)/log 6 - (1/(6 log 6)) log p` (using
   `k_p <= p`). Any word with `D_p(w) <= -c p` for all large `p` and some
   `c > 0` has `D_p(w)` below this floor for large `p`, so no divergent orbit
   can have itinerary `w`. For `(100)^inf`, `c = (3 alpha - 1)/3 > 0` because
   `8 > 6`.

## (d) Strongest attack

The strongest attack aimed at the headline constant in the claim's own units:
find any `k >= 1` with `C(k)^6 > e^3 k` (equivalently any distinct-window cut
with `log P_p > 1/2 + (1/6) log k_p`), which would refute clause (ii)'s
displayed bound as stated. The extremal configuration is the smallest odd
values, so I computed `C(k)` exactly and compared `C(k)^6` with a rational
lower bound of `e^3` for `k <= 1500`, then the float margin to `k = 10^6`, and
independently swept every start `n_0 <= 200000` at every cut before a repeated
odd value. The minimum margin is `0.2123`, at `k = 1` (`log(4/3) = 0.2877`
against `0.5`), and the margin grows with `k` toward `0.5 - 0.269 = 0.231`.
Analytically the S-chain margin is `1/6` at `k = 1` and its increments
`(1/6) log(k/(k - 1)) - 1/(3(2k - 1))` are positive, so the bound holds for
every `k`. The attack failed: the constant `1/2` has uniform slack; it is not
sharp, and the claim does not say it is.

The secondary attack (attack 9) found that the last sentence of (v), read
without the hypothesis of (ii), is false on the orbit of 1 (`M_6 = 9/16` is
below the (ii) budget floor `27/40`). It succeeds only against a reading the
statement does not intend: the sentence refers to "the logarithmic budget of
(ii)", and (ii) is explicitly conditional on distinct odd-step values, which
the Scope paragraph repeats. So it is a precision finding, not a refutation.

## (e) Dependencies

The statement's `depends_on` is empty and the extraction carries no premise
statement fields. From the frozen bytes, the mentions are:

- **L44** (Conventions paragraph; proof line 39): the identity
  `M_p = 6^{D_p}`. Defined in the statement and checkable in one line
  (attack 1). Not consumed as a premise; terminology only.
- **L29** (proof line 47): "a positive orbit that repeats a value is
  eventually periodic". Re-derived in place: the map is deterministic, so a
  repeated value closes a cycle. Not consumed as a premise.
- **L31** (statement (iii); proof line 83): the liminf density edge, named as
  what (iii) refines and derives. A derivation target, not a premise. I could
  not read L31's statement to confirm that what (iii) derives is what L31
  states (Limitation 2); the mathematics of (iii) is self-contained either
  way.
- **L10** (Scope paragraph): named as an informative value-floor input that
  nothing here consumes. Not a premise.

No mention is load-bearing, so no (e) citation exists and no tier-0 premise
is consumed. Dependency standing read from `standing_rows.md` as of
2026-09-18: `L63 | quantified drift floor | wall | proved | 0` (the subject
itself). No premise rows exist to read; nothing is pending or stale.

## Findings

1. **Severity: low. Load-bearing: no.** The final sentence of clause (v),
   "The +1 system may dip below `1/n_0` by at most the logarithmic budget of
   (ii)", is true only under (ii)'s distinctness hypothesis, which the
   sentence carries solely through the words "of (ii)". Read as a
   free-standing sentence about all positive `3n + 1` orbits it is false:
   witness the orbit of `n_0 = 1` at `p = 6`, `k_6 = 2`, `M_6 = 9/16`,
   while `1/(n_0 C(2)) = 27/40 > 9/16`; along the cycle `M_{3m} = (3/4)^m`
   dips without bound. The proof's own wording ("on divergent orbits", line
   131) and the Scope paragraph ("(ii)-(iv) consume distinctness only") make
   the intended reading clear. Suggested repair: add "on windows with
   distinct odd values" (or "on divergent orbits") to the sentence. No
   mathematical content of (i)-(v) is affected.
2. **Severity: low. Load-bearing: no.** The evidence legs "(ii) headline
   shape `P_p^6 <= e^3 k_p` on data" and "(iii) density-edge certificate at
   every cut" run only on rides whose odd values are large (27, 703, 871,
   63728127), where `P_p` sits far below `C(k_p)`. A planted copy with the
   constant weakened from `1/2` to `1/4` passes all 41 checks (exit 0), so
   these legs do not test the headline constant. The constant is warranted
   by the proof (attack 3), and the index honestly says the classical step
   is not machine-checked; but a one-line exact check of
   `C(k)^6 <= LB(e^3) k` over `1 <= k <= 10^4` would make the harness
   discriminate (it fails at `k = 1` under the plant, since
   `(4/3)^6 = 5.62 > e^{3/2} = 4.48`). Reported under the "harness leg with
   no failing input" pattern; it does not affect the verdict.
3. **Severity: low. Load-bearing: no.** The Conventions sentence "every
   inequality a claim depends on carries a rational or integer certificate
   form, and the machine evidence consumes only those forms" is broader than
   the page delivers: the proof depends on `H_m <= 1 + log m`, for which no
   rational or integer certificate form is given (the page cites it), and the
   evidence index and `main.py` docstring call
   `3^{6k} n_0^6 k e^3 >= 2^{6e}` an "exact integer certificate" although it
   contains `e^3` and is decided with a rational lower bound. The second half
   of the sentence is true (the harness consumes only Fractions and
   integers). Wording only; the inequalities themselves are correct.
4. **Severity: trivial. Load-bearing: no.** Proof line 114 gives the (iv)
   slope constant as `c = 1/(6 log 6) + o(1)`; the display yields exactly
   `c = 1/(6 log 6)` with no `o(1)` term. Harmless (the stated value is an
   upper bound on what is needed), and in the proof text only.

No finding affects the truth of any clause of the statement or the validity of
any load-bearing step.

## Verdict

**refutation-failed.** Every clause of the frozen statement field of L63 as
of 2026-09-18, with its Conventions and Scope paragraphs, survived the
attacks above: the identity (i) by a structurally different additive
computation; the cap (ii) and its headline constant in their own units for
every `k` (analytic margin `1/6` in the S-chain, `0.21` numerically) and over
every start `n_0 <= 200000`; the (iii) and (iv) displays and their
consequence sentences including the `(100)^inf` realizer sentences; and the
(v) mirror statements with the full equality set of the boundary. The four
findings are wording and harness-coverage matters of low or trivial severity
and none is load-bearing.

## Limitations

1. The commissioned read set excluded every other card, so the assertions
   "(L31 terrain)", "(L44 terrain)", "(L29 terrain)" and "(L10 terrain)" were
   classified from the frozen bytes alone: I verified the mathematics they
   point at in place, but I could not confirm what those cards state.
2. In particular I could not confirm that the liminf statement (iii) derives
   (`liminf k_p/p >= alpha` on a positive orbit with no repeated value, under
   C) is the statement L31 makes; if L31 is stated for a different map or
   constant, the phrase "deriving it" would mischaracterize L31 without
   affecting the truth of (iii). The grader, who is not blind, can check
   this.
3. Assignment-text discrepancy to disclose: the assignment describes the
   tightness witness as "P = 128/81 for k_p = 4". The frozen proof (line 61)
   and evidence index say `C(3) = 128/81` at `k_p = 3`, which is correct
   (`(4/3)(10/9)(16/15) = 128/81`); at `k_p = 4` the orbit of 3 has repeated
   the value 1, the hypothesis fails, `P = 512/243 > C(4) = 2816/1701`, and
   nothing is claimed. The error is in the assignment text, not the subject.
4. The finite sweeps (`n_0 <= 200000`, `k <= 10^6`, mirror `n_0 <= 10000`)
   are base-case coverage; the universal statements rest on the re-derived
   proofs in (c), not on these ranges.
5. The `H_m <= 1 + log m` step is classical; I re-derived it by integral
   comparison and checked it numerically, but no machine-checked exact
   certificate for it exists on the page or in my code (float check only).
6. I did not read the card's Standing, Status, History or Roadmap text or any
   `evidence/verify/` folder, so I make no statement about earlier reviews or
   the card's own standing prose.
7. The reviewer's `independent.py` exits 1 as filed because one of its lines
   encodes the reviewer's mis-stated residue conjecture (attack 7); every
   check of the claim's own sentences in it passes, and `residue_fix.py`
   holds the corrected class `n_0 = 1 (mod 4^m)`. The file is left as run so
   the record is honest.

## Independence facts

- Reviewer: fresh-context session, Claude Fable 5.1; not the author and not a
  collaborator on L63 or its consumers.
- Read only the extraction folder, `wiki/verification.md`, the `Tiers`
  section of `wiki/anatomy.md`, and `tools/__init__.py`,
  `tools/core/harness.py`, `tools/core/maps.py` in the read-only worktree of
  the repository as it stood on 2026-09-18.
- No messages received or sent; no delegation; no tree search; no
  `evidence/verify/`, review, grade, research page or other card opened.
- The frozen subject stayed unchanged for the duration (the worktree
  held the repository as it stood on 2026-09-18, clean).
- Nothing under the read-only review worktree or the repository's main
  checkout was edited, created or deleted; all reviewer writes were under the
  reviewer's scratch folder outside the repository, whose `work/` files are
  filed flat in the folder named in the Subject block.
