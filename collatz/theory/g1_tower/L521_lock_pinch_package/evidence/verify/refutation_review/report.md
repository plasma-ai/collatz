---
name: theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review/report
title: 'L521 (the lock pinch) — refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L521 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): every clause restated and
  attacked -- the necessity witness re-simulated, the LP5 triple reproduced
  by a forward exact pd computation, (a) and (e) on random windows, the
  L63(ii) transfer made explicit, three planted controls -- with the exact
  witness that clause [d1] as frozen is false (orbit of 3, s* = 0, k = 5);
  verdict refuted-as-stated on [d1] alone, eleven findings.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L521 (the lock pinch) — refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; not the author; no prior contact with the claim; read only
  the frozen extraction, the two law pages and the shared `tools/` package
  (details under Independence).
- **Frozen subject:** the paths named below as of 2026-09-18 (the
  read-only review worktree held the repository as it stood on that
  date).
- **Extraction folder:** a frozen extraction folder in scratch outside the
  repository (not filed; the subject is the text of the paths below as it
  stood on 2026-09-18), holding exactly `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `premises/L29_statement.md`,
  `premises/L63_statement.md`, `standing_rows.md`.
- **Repository-relative paths, as the files name themselves:**
  - statement field of the L521 card — `statement.md` names only "L521
    statement field (frozen on 2026-09-18)"; the proof page's front matter
    names its home `theory/g1_tower/L521_lock_pinch_package/_proof`, so the
    card is `collatz/theory/g1_tower/L521_lock_pinch_package/_index.md`
    (inferred from the sibling's name, not opened);
  - proof — `collatz/theory/g1_tower/L521_lock_pinch_package/_proof.md`;
  - evidence — `collatz/theory/g1_tower/L521_lock_pinch_package/evidence/_index.md`
    and `.../evidence/main.py`;
  - premises — `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`
    (statement field) and `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`
    (statement field), paths as printed in `standing_rows.md`;
  - standing rows — `collatz/standing.md` rows for L29 and L63 as of 2026-09-18.
- **Exact claim scope and convention:** the whole L521 statement field:
  setting sentence (T-map, windows `[s, s+N]`, `O`, `eta~_N`, `L3`), the two
  primitives LOCK and IDENTITY, clauses (a) anchored density floor, (b) dip
  finiteness on divergent orbits with Route 1, Route 2, the anchored-window
  quantifier sentence and the necessity witness, (c) corollary, (d) funded
  window value floor with the drop bound, [d1], [d2], (e) depth-rate
  ceiling with the density-exactly-delta form and the forcing sentence, the
  NOT-claimed paragraph, and the closing map bracket
  (`T(x) = (3x+1)/2` odd / `x/2` even; `v(x) = v_2(x+1)`;
  `D3(x) = max_k (3 v(T^k x) - 2k)` attained; pd iff `D3 = 3v`;
  `Phi_pd(x) = x^24 2^(15 v(x))`). The card has no separate Conventions or
  Scope paragraph; the statement carries its own "Setting:" sentence and
  map bracket.
- **Read set:** the seven extraction files above; `wiki/verification.md`
  (whole) and `wiki/anatomy.md` section "Tiers" in the worktree;
  `tools/__init__.py` and `tools/core/harness.py` (the `Checker` and
  `evidence_parser` the evidence imports).
- **Not read:** the L521 card itself (Standing, Status, History, Roadmap,
  front-matter tier), any other card, any research page, any
  `evidence/verify/` folder, any review or grade, the rest of `wiki/`, the
  rest of `anatomy.md`; no tree search was run.
- **Independent reasoning and code:** every load-bearing step is re-derived
  below in the reviewer's own words. The reviewer's code is filed beside
  this report in this folder:
  `attacks.py` (independent checks A1–A10, forward exact pd computation),
  `route2_shift.py` (anchor-shift illustration), and three planted-control
  mutants of the author program `mut_lp5_14.py`, `mut_lp6_nofactor2.py`,
  `mut_lp5_firstpd.py`. Rerun: `python3 attacks.py` (about 6 s, standard
  library only); mutants run with the author's rerun line
  (`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 <mutant> --quick`,
  `<worktree>` the read-only worktree of the repository as it stood on
  2026-09-18).
- **Author evidence rerun:** from the extraction's `evidence/` folder,
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py --quick`
  (`<worktree>` as above) exits 0, "ALL CHECKS PASS (9 checks)"; full mode
  (no `--quick`) exits 0, 9 checks, and prints the frozen counts 20,325
  (LP3), 17,362 funded of 45,514 pd pairs and 6,458 anchored (LP5), 30,000
  (LP6), 420 (LP7).
  Dependencies: `sys` and the repository `tools` package; nothing
  undeclared.

## (a) Restatement

Convention: `T(x) = (3x+1)/2` for odd `x`, `x/2` for even; all orbits are of
positive integers; `v(x) = v_2(x+1)`; `L3 = log2 3`. A window `[s, s+N]`
is the block `x_s, ..., x_{s+N}` of one T-orbit; `O` counts the indices
`j in {s, ..., s+N-1}` with `x_j` odd; `eta~_N = sum_{odd j} log2(1 + 1/(3x_j))`;
`C_s = log2 x_s + 1 - v(x_s)`; `R_M(x) = log2 x + (5/8) v(x)`;
`Phi_pd(x) = x^24 2^{15 v(x)}`; `D3(x) = max_k (3 v(T^k x) - 2k)`, claimed to
be attained for every `x`; `x` is pd iff `D3(x) = 3 v(x)`.

- LOCK: for every positive integer `x`, `2^{v(x)} | x+1`, so `2^{v(x)} <= x+1`,
  with equality iff `x = 2^{v(x)} - 1`.
- IDENTITY: for every window, `x_{s+N} 2^N prod_{odd j} 3x_j = x_s 3^O prod_{odd j}(3x_j+1)`
  in integers.
- (a) For every positive orbit, every window and every `B > 0`: if every odd
  point among `x_s, ..., x_{s+N-1}` is `>= B`, then `B^O 2^N <= x_s (3B+1)^O`,
  equivalently `O/N >= delta*_B (1 - log2(x_s)/N)` with
  `delta*_B = 1/log2((3B+1)/B)`; `delta*_B < 1/L3` for every `B`;
  `eps_B = 1/L3 - delta*_B > 0` and `eps_B -> 0` as `B -> infinity`.
- (b) On a T-orbit that is unbounded (called divergent; unbounded implies
  tends to infinity by L29(i)), for every rational `eps > 0` and every fixed
  anchor `s`, the set `{N >= 1 : O/N <= 1/L3 - eps}` is finite, and every
  such `N` satisfies `N <= (log2 x_s + eta~_N)/(eps L3)`, which is a finite
  bound because `eta~_N = O(log N)` on divergent orbits (by L63(ii)).
  Route 2: for `eps > eps_B`, for windows anchored past the last odd orbit
  point `< B` (finitely many such points by divergence), every dip has
  `N <= log2(x_s)/(1 - (1/L3 - eps) log2((3B+1)/B))`, `x_s` the re-taken
  anchor. All windows share one fixed start; moving-start windows are
  outside the statement. Necessity: on an orbit reaching the cycle `1 -> 2`
  the anchored density tends to `1/2 < 1/L3`, so for every
  `eps < 1/L3 - 1/2` all but finitely many `N` are eps-dips; witness
  `x_s = 2^20 - 1`, whose 250-step prefix is an `eps = 1/10` dip with
  minimum odd point 1.
- (c) By (b), from any fixed anchor on a divergent orbit, every inventory of
  eps-deficit windows is finite for every `eps > 0`; hence the anchored
  density has `liminf >= 1/L3` (the "surviving face"). The terms
  "linear-rate tower" and "density-deficient anchored subsequences" are
  undefined in the subject; the restatement records only the auditable
  content.
- (d) For a window whose endpoint is a pd time and which is Phi-funded,
  `Phi_pd(x_{s+N}) >= Phi_pd(x_s)`: `x_{s+N}^24 (x_{s+N}+1)^15 >= x_s^24 2^{15 v(x_s)}`,
  hence `log2(x_{s+N}+1) >= (8/13) R_M(x_s)`; and for ANY Phi-funded window,
  `log2 x_{s+N} - log2 x_s >= -(5/13) C_s`, uniformly in `N`.
  [d1] "At a fixed anchor `s*`, every pd time `k > s*` satisfies the floor" —
  as written, for an anchor `s*` with no stated hypothesis.
  [d2] A Phi-funded window from any start `s` with `O/N <= 1/L3 - eps` has
  `N <= ((5/13) C_s + eta~_N)/(eps L3)`; a checkpoint at depth `v` has value
  `>= 2^v - 1`.
- (e) For every window: `2^{v(x_{s+N}) + N} prod 3x_j <= 2 x_s 3^O prod(3x_j+1)`;
  in logs `v(x_{s+N}) - v(x_s) <= C_s + (L3 - 1) N + eta~_N`; at density
  exactly `delta`, `<= C_s + (delta L3 - 1) N + eta~_N`; the per-step
  checkpoint depth rate is `<= L3 - 1 + o(1)` with `L3 - 1 < 2/3` by
  `3^3 < 2^5`; the sentence "linear depth growth at rate `rho` forces
  sustained density `>= (1+rho)/L3`"; and the comparison "additive to the
  unconditional `3 Delta v <= 2N`".
- NOT claimed: deep-top not killed; moving-window tower fenced by [d2], not
  killed; nothing on bounded-depth faces; no cycles claim; `q = 3`
  throughout; LOCK/IDENTITY/floor/ceiling legs map-generic, the Phi leg
  3x+1-specific.

## (b) Checklist verdicts

Canonical failure modes:

1. "almost all" quietly upgraded to "all" — **not present.** (b) is stated
   as finiteness of an exceptional set, and (c)'s liminf reading keeps it
   as liminf. See finding 7 for the one forcing sentence in (e) whose
   per-window reading overreaches; the proof states the `o(1)`.
2. Induction that presupposes termination — **inapplicable**; no induction.
3. Probabilistic or averaging heuristics presented as proofs —
   **not present.** All legs are exact inequalities. The "price" reading
   in [d2] is labelled a reading of an inequality that is proved.
4. Circular use of a statement equivalent to the claim — **not present.**
   Neither premise is equivalent to any clause; the IDENTITY is re-derived
   from the map.
5. Exceptional sets dropped from density arguments — **not present** in
   (a), (b) Route 1, (d), (e). **Present as a presentation defect in (b)
   Route 2's transfer sentence** (finding 3): the windows from the original
   anchor that extend past the re-anchoring point are infinitely many, not
   "finitely many crossing the shift"; the conclusion is nonetheless proved
   by Route 1 and is recoverable for Route 2 by an eps shift.
6. Finite verification cited as more than base-case coverage —
   **not present.** LP3/LP5/LP6 replay proved displays; LP4 is labelled
   data; the necessity witness is a genuine finite witness for an
   existence claim.
7. Convergence of a relaxed or averaged system standing in for the actual
   objects — **not present.** Integer orbits throughout.

Named patterns:

- Model-class transport instead of entailment — **inapplicable** (no
  axiom-system classification).
- Uniformity over an infinite family from finitely many instances —
  **not present.** The uniform-in-N drop bound (d) and the ceiling (e) are
  proved for every window algebraically; constants `C_s` depend on the
  start and are so labelled.
- Extremal claims audited in the claim's own units — **checked.** The
  strict inequality `delta*_B < 1/L3` is `(3B+1)/B > 3`, exact; the
  equality case of the LOCK is exact; `L3 - 1 < 2/3` is `27 < 32`. The
  eps-dip certificates in the evidence are exact-integer in the ratio's
  own coordinates (`3^{Np+Oq} <= 2^{Nq}`) and I reproduced the witness that
  way (A1).
- Consequence sentences are claim surfaces — **checked separately;
  finding 1 fails.** [d1] is a consequence sentence ("every pd time `k > s*`
  satisfies the floor") that is refuted on its own with a witness. (c)'s
  liminf consequence holds. (e)'s forcing sentence holds only in its
  asymptotic reading (finding 7). The comparison sentence "additive to the
  unconditional `3 Delta v <= 2N`" is inaccurate as a statement about every
  window (finding 4).
- Carry hypotheses actually used by a quantified argument — **fails on
  [d1]** (finding 1): the proof uses "`s*` chosen with `Phi_pd` minimal
  among the pd times", the statement carries no such hypothesis and never
  defines `s*`.
- A composition inherits its unproved premises — **passes.** The two
  consumed clauses L29(i) and L63(ii) are stated in the premises' frozen
  statement fields and stand at tier 1; the C-to-T transfer of each is
  re-derived in (c) below and uses nothing beyond the premise text.
- Reproducibility notes are claims — **passes.** The stated rerun line
  exits 0 in both modes with 9 checks; the frozen counts 20,325 /
  17,362 / 45,514 / 6,458 / 30,000 / 420 are reproduced by the author code
  and the LP5 triple is reproduced by my structurally different forward
  pd computation (A5). The evidence index sentence "~5 s in both modes"
  matches.
- Verifier quotations are claims — **outside the reviewer's subject**
  (card standing text not read).
- Verdict words spelled in full — **complied with** in this report.
- Certified-bracket functions fail loudly — **passes.** The author's
  `pd_times` extends the orbit until the two-seed backward profile agrees
  through the needed index and never returns an uncertified prefix; I
  verified that its upper seed `3 * bit_length(x_L + 1)` is a true upper
  bound for `D3(x_L)` (finding 5 gives the derivation), so the certified
  set is exact. My forward computation raises on a too-short orbit.
- A harness leg with no failing input is decoration — **passes for
  LP2/LP3/LP5/LP6/LP7/LP9:** planted controls `15 -> 14` in the LP5 floor
  (exit 1), dropping the factor 2 in LP6 (exit 1), and replacing the
  Phi-minimal anchor by the first pd time in LP5's anchored leg (exit 1)
  each fail the run. **LP4 is data plus one witness** and the harness says
  so ("fence loud"); its failing input (`eps = 1/2` on the witness) is
  named in the docstring.
- A gate that reads caches instead of re-running — **passes.** `main.py`
  regenerates every battery and every product on each run; no cached
  summary is read.

Collatz-specific:

- 2-adic conjugacy misuse — **not present.** The claim is about integer
  T-orbits; L29(i) is consumed for positive-integer starts and its integer
  content (unbounded implies tends to infinity, pairwise distinct values)
  is what the transfer uses; no shift-space fact is imported.

The two neighbouring disciplines: no statistical inference is made
(correlated samples inapplicable); coverage matching is reported per leg
under Attack 8 and finding 6.

## (c) Weakest steps re-derived

1. **C-to-T transfer of L29(i) and L63(ii) (used in (b)).** The C-orbit of
   a positive integer `x` visits `x`, then either `x/2` (even) or `3x+1`
   followed by `(3x+1)/2` (odd). So the T-orbit values of `x_s` are a
   subsequence of the C-orbit values of `x_s`, and the extra C-values
   `3x_j + 1` are even. If the T-orbit is unbounded, so is the C-orbit,
   hence by L29(i) the C-values tend to infinity and are pairwise
   distinct; a subsequence inherits both. Therefore only finitely many
   T-orbit points lie below any `B` (Route 2), and the odd T-values in any
   window are pairwise distinct odd positive integers (Route 1). The odd
   values of the C-orbit of `x_s` are exactly the odd T-values, so the
   window's odd points are the "odd-step values among the first `p` steps"
   of L63(ii) for the C-prefix covering the window, giving
   `prod_{odd j}(1 + 1/(3x_j)) <= C(O)` and `ln(...) <= 1/2 + (1/6) ln O`.
   Dividing by `ln 2`: `eta~_N <= 1/(2 ln 2) + (1/6) log2 O <= 0.7214 + (1/6) log2 N`.
   (The bound also holds if L63's `log` is read as `log2`; checked
   numerically to `k = 10^5`, A6.) Route 1 then reads
   `eps L3 N - (1/6) log2 N <= log2 x_s + 0.7214`, whose solution set in `N`
   is finite. The step "`N = O(log N)`, hence finite" is sound with these
   explicit constants.
2. **The (d) drop bound.** Funded: `24 Delta + 15 Delta v >= 0` with
   `Delta = log2 x_k - log2 x_s`, `Delta v = v_k - v_s`. LOCK at the
   endpoint: `v_k <= log2(x_k + 1) <= log2 x_k + 1`, so
   `Delta v <= Delta + (log2 x_s + 1 - v_s) = Delta + C_s`. Then
   `24 Delta >= -15 Delta v >= -15 Delta - 15 C_s`, so `39 Delta >= -15 C_s`,
   `Delta >= -(5/13) C_s`. The floor: `39 log2(x_k+1) >= 24 log2 x_k + 15 log2(x_k+1) >= 24 log2 x_k + 15 v_k >= 24 log2 x_s + 15 v_s = 24 R_M(x_s)`,
   so `log2(x_k+1) >= (8/13) R_M(x_s)` since `24/39 = 8/13` and
   `15/24 = 5/8`. No pd hypothesis is used anywhere; the "pd-endpoint"
   qualifier only narrows the stated scope. Verified on 30,871 funded
   windows with arbitrary endpoints (A9).
3. **The (e) ceiling.** From the LOCK, `2^{v(x_{s+N})} <= x_{s+N} + 1 <= 2 x_{s+N}`
   (the last step needs `x_{s+N} >= 1`). Multiply by `2^N prod 3x_j` and
   substitute the IDENTITY: `2^{v_end + N} prod 3x_j <= 2 x_s 3^O prod(3x_j+1)`.
   Logs: `v_end <= 1 + log2 x_s - N + O L3 + eta~_N`; subtract `v_s` and use
   `O <= N`: `Delta v <= C_s + (L3 - 1)N + eta~_N`. Exact on 3,000 random
   windows (A7). The `o(1)` in "rate `<= L3 - 1 + o(1)`" is
   `(C_s + eta~_N)/N`, which is `o(1)` on divergent orbits by L63(ii) and
   is not needed on bounded orbits (depth bounded); the proof does not
   state this case split (finding 7, minor).

## (d) Strongest attack

**Attack on [d1] as frozen.** The statement says: "[d1] At a fixed anchor
`s*`, every pd time `k > s*` satisfies the floor — post-anchor checkpoint
values are floored at the anchor's `R_M`, uniformly." It defines `s*`
nowhere and states no hypothesis on it. The proof of [d1] reads: "At a
fixed anchor `s*` chosen with `Phi_pd` minimal among the pd times of the
inventory, every later pd time `k` has `Phi_pd(x_k) >= Phi_pd(x_{s*})` by
minimality, so `[s*, k]` is funded and the floor applies." The minimality
hypothesis is what makes every later window funded; without it the floor
has no reason to hold, and it does not:

- Witness: the T-orbit of 3 is `3, 5, 8, 4, 2, 1, 2, 1, ...`. `v(3) = 2`,
  `D3(3) = max(6, 3·1-2, 0-4, 0-6, 0-8, 3-10, ...) = 6 = 3 v(3)`, so index
  0 is a pd time. `v(1) = 1`, `D3(1) = 3 = 3 v(1)`, so index 5 is a pd time.
  The floor at `s* = 0`, `k = 5` reads `1^24 · 2^15 >= 3^24 · 2^30`, i.e.
  `32768 >= 303256405652583481344`: false. (`attacks.py` A3.)
- Extent: on the author's own battery, 331,049 pairs (pd anchor, later pd
  time) violate the floor (A5). The author's evidence never sees them
  because its anchored leg sets `s_star = min(pds, key=Phi_pd)`; replacing
  that by `s_star = pds[0]` makes LP5 fail (exit 1; `mut_lp5_firstpd.py`).

So [d1] as frozen is false; [d1] with the proof's hypothesis ("`s*` a pd
time of minimal `Phi_pd` among the orbit's pd times", which exists since
`Phi_pd` takes positive-integer values) is an immediate corollary of (d)
and true. This is a disproof of the frozen text of one clause, not a
defect confined to the proof.

Strongest attacks that failed: (i) making the Route 1 constants explicit
from L63(ii) and looking for a gap in the C-to-T transfer (none; the odd
T-values are the C-orbit's odd-step values and are pairwise distinct on a
divergent orbit); (ii) searching for a window violating (a), (d) or (e)
on 3,000 random windows with starts up to `2^70` and lengths up to 119, on
the 505-window battery and on all its 30,000 prefixes (none); (iii) trying
to break the necessity witness (it holds: `O = 128` of 250, exact
certificate `3^{250 + 1280} <= 2^{2500}`, first 20 steps odd, orbit reaches
1 at step 117, minimum odd point 1).

## (e) Dependencies

The proof cites exactly two claims, both declared in `depends_on`:

| claim | consumed clause | use | standing on 2026-09-18 (standing_rows.md) |
|---|---|---|---|
| L29 | (i) DICHOTOMY (the statement writes "L29(1)") | load-bearing in (b): unbounded implies tends to infinity and pairwise distinct values, transferred from C to T as in (c)1 | proved, tier 1, no stale mark |
| L63 | (ii) UNCONDITIONAL PACKING CAP | load-bearing in (b) Route 1: `eta~_N = O(log N)` on divergent orbits, transferred as in (c)1 | proved, tier 1, no stale mark |

L63(i) is the C-map form of the IDENTITY; the proof re-derives the T-form
from the map, so (i) is context only. L29(ii)–(iv) and L63(iii)–(v) are
not consumed. The proof uses no more than the premises' statement fields
state: L29(i) is used for positive-integer starts only; L63(ii) is used
with the hypothesis (pairwise distinct odd values) that L29(i) supplies.
Both premises are stated for the charter map `C` while the claim is about
`T`; the transfer is re-derived above and is elementary. No undeclared
claim is cited. Dependency reading used: the frozen `standing_rows.md` as
of 2026-09-18; I could not consult the live ledger (outside the read
set), so the grader should confirm both rows are unchanged at filing.

## Attacks run

1. **Evidence rerun (verbatim line), quick and full** — exit 0, 9 checks
   each; frozen counts reproduced.
2. **Independent recount of LP5 by a structurally different pd
   computation** (`attacks.py` A2/A5): pd times by a forward exact scan
   bounded by the reviewer's own tail bound `3v(x_{j+k}) - 2k <= 3 log2(x_j+1) + k(3L3 - 5)`
   with `3L3 - 5 < -1/5` (certificate `3^15 < 2^24`), instead of the
   author's backward two-seed recursion — 45,514 pairs / 17,362 funded /
   6,458 anchored reproduced; floor holds on every funded pair. The two
   routes differ in enumeration direction and in the primitive (forward
   maximum with an analytic cutoff versus backward recursion with
   bracketing seeds), so a wrong recursion seed or a wrong cutoff cannot
   affect both the same way.
3. **Planted controls on the author program** — `15 -> 14` in the LP5
   floor: LP5 FAIL, exit 1; drop the factor 2 in LP6: LP6 FAIL, exit 1;
   anchored leg with first pd time instead of Phi-minimal: LP5 FAIL,
   exit 1.
4. **Necessity witness re-simulated** (A1) — `2^20 - 1`, 250 steps:
   `O = 128`, first 20 steps odd, reaches 1 at step 117, minimum odd point
   1, exact `eps = 1/10` dip certificate true (`128/250 = 0.512 <= 0.5309`).
5. **[d1] literal reading, counterexample search** (A3/A5) — succeeded;
   witness orbit of 3, `s* = 0`, `k = 5`; 331,049 battery violations.
6. **"Unconditional `3 Delta v <= 2N`" on arbitrary windows** (A4/A5) —
   fails on `14 -> 7` (`v(14) = 0`, `v(7) = 3`, `9 > 2`) and on 506 windows
   in the first 20 battery orbits; holds on every window from a pd anchor
   (0 violations), as the definition of pd forces.
7. **D3 attainment** (A2/A10) — proved by the reviewer: at an odd step
   `x+1 -> (3/2)(x+1)`, at an even step `x+1 -> (x+2)/2 <= x+1`, so
   `x_k + 1 <= (3/2)^{O_k}(x_0+1)`, `3v(x_k) - 2k <= 3 log2(x_0+1) - 0.245 k -> -infinity`;
   the maximum is attained on every positive orbit. Numerically confirmed
   on the three climbers. This also certifies the author's upper seed.
8. **(a), (e), IDENTITY on random windows** (A7) — 3,000 windows, starts up
   to `2^70`, lengths 1–119: identity exact, floor and ceiling hold; Route 1
   explicit bound holds on all 2,117 `eps = 1/10` dips found.
9. **L63(ii) transfer constant** (A6) — `ln C(k) <= 1/2 + (1/6) ln k` and the
   base-2 reading both hold for `k <= 10^5`; explicit Route 1 finiteness
   written out in (c)1.
10. **Route 2 anchor shift** (`route2_shift.py`) — from `x_s = 2^10 · 27`
    with `s' = 10` (prefix all even), 72 of 110 windows are `eps = 1/10`
    dips from `s` but not from `s'`; the transfer needs an eps shift or a
    prefix constant, not "finitely many windows crossing the shift".
11. **Setting-sentence edge** (A8) — a window with no odd step
    (`2^10`, `N = 5`) has `eta~_N = 0`, contradicting the setting's
    `eta~_N > 0`.
12. **Quantifier hygiene** — rational versus real `eps`: the proof holds for
    real `eps`, so the rational restriction only weakens the statement;
    `eps >= 1/L3` gives an empty or `O = 0` dip set consistent with the
    bound; "every fixed anchor `s`" is honoured by Route 1 directly.
13. **(c) content** — beyond restating (b), the auditable consequence is
    `liminf_N O/N >= 1/L3` from any anchor on a divergent orbit; this
    follows from (b) and is consistent with L63(iii)'s edge
    `alpha = log 2/log 6` after converting T-steps to C-steps
    (`O/(N+O) >= 1/(L3+1) = alpha`).
14. **LP0 label check** — `372^24 < 2^39 · 123^24` is equivalent to
    `24 log2(124/41) < 39`, i.e. `delta*_41 > 8/13`, not to
    `delta*_41 < 1/L3` (which is just `124 > 123`); the certificate is true
    but mislabelled in the evidence.

## Findings

1. **[d1] is false as frozen (missing hypothesis).** Severity: **major for
   the clause; load-bearing for the frozen text of [d1] only.** The
   statement asserts, for an undefined "fixed anchor `s*`" with no
   hypothesis, that every later pd time satisfies the floor. Witness:
   orbit of 3, `s* = 0` (`x = 3`, pd), `k = 5` (`x = 1`, pd), floor
   `2^15 >= 3^24 · 2^30` false. The proof proves a different sentence with
   the hypothesis "`s*` of minimal `Phi_pd` among the pd times", under
   which [d1] is a trivial corollary of (d); the evidence's LP5 anchored
   leg encodes that hypothesis (`s_star = argmin Phi_pd`), which is why the
   evidence passes while the frozen sentence fails, and the planted
   control with a non-minimal anchor fails the run. Repair: carry the
   hypothesis in the statement. No other clause depends on [d1].
2. **`D3` attainment is asserted in the map bracket without proof.**
   Severity: minor; not load-bearing after the reviewer's own proof
   (Attack 7): `3v(x_k) - 2k <= 3 log2(x_0+1) + (3L3 - 5)k` with
   `3L3 - 5 < 0`, so the maximum is attained on every positive orbit. "pd"
   is therefore well defined.
3. **(b) Route 2's transfer back to the original anchor is misdescribed.**
   Severity: minor; not load-bearing (Route 1 proves (b) from the original
   anchor with no re-anchoring, and the statement's Route 2 bound is
   stated for windows anchored past the last small odd point, where it is
   correct). The proof's "adding the finitely many windows crossing the
   shift" is wrong as written: every window from `s` longer than the shift
   crosses it. Honest transfer: a dip from `s` of length `m + N'` is a dip
   from `s'` at any `eps' < eps` once `N'` is large, so choose `B` with
   `eps_B < eps'`; or absorb the prefix product `P_0` into the constant.
   Illustration in `route2_shift.py`.
4. **"ADDITIVE to the unconditional `3 Delta v <= 2N`" is inaccurate as a
   statement about every window.** Severity: minor; not load-bearing (it
   is a comparison remark, not a lettered clause). The cap holds from a pd
   anchor by the definition of pd (tautologically) and fails otherwise:
   `14 -> 7` gives `Delta v = 3`, `N = 1`. The word "unconditional" should
   read "pd-anchored" or "combinatorial".
5. **The author's `d3_profile` upper seed is a valid bound, but the
   evidence does not say why.** Severity: cosmetic. Derivation in
   Attack 7. Recorded so the certified-bracket check has a written basis.
6. **LP4 is data, not verification, for (b).** Severity: informational;
   correctly labelled ("fence loud", "DATA"). No divergent orbit exists
   to sample; (b) rests on the proof and the two premises, not on the
   evidence. The necessity witness leg is a genuine check of an
   existence clause.
7. **(e)'s consequence sentences carry an unstated `o(1)` / case split.**
   Severity: minor; not load-bearing. "Rate `<= L3 - 1 + o(1)`" needs
   `eta~_N = o(N)`, true on divergent orbits by L63(ii) and moot on bounded
   orbits (depth bounded); "linear depth growth at rate `rho` forces
   sustained density `>= (1+rho)/L3`" is true as a liminf statement and
   false per window (`14 -> 7`: `rho = 3`, density 0). The proof writes the
   `o(1)`; the statement's "sustained" is the asymptotic reading.
8. **Setting sentence: `eta~_N > 0` should be `>= 0`.** Severity: cosmetic;
   not load-bearing. A window with no odd step has `eta~_N = 0`
   (`2^10`, `N = 5`). Nothing in the proof uses strict positivity.
9. **Clause label "L29(1)".** Severity: cosmetic. L29's clauses are
   (i)–(iv); the consumed clause is (i).
10. **(c) uses undefined terms.** Severity: minor; not load-bearing.
    "Linear-rate tower" and "density-deficient anchored subsequences" are
    not defined in the subject; the auditable content is (b) plus
    `liminf O/N >= 1/L3`, which holds.
11. **LP0 certificate label.** Severity: cosmetic (evidence only).
    `372^24 < 2^39 · 123^24` certifies `delta*_41 > 8/13`, not
    `delta*_41 < 1/L3`.

## Dependency standing read

- L29 — `| L29 | divergence dichotomy | wall | proved | 1 | |` as of 2026-09-18: tier 1, no stale mark. Consumed: (i).
- L63 — `| L63 | quantified drift floor | wall | proved | 1 | |` as of 2026-09-18: tier 1, no stale mark. Consumed: (ii).

Both load-bearing citations stand at tier 1 in the frozen rows. The live
ledger was outside the read set (limitation below).

## Verdict

**refuted-as-stated**, on clause [d1] exactly: the frozen sentence "At a
fixed anchor `s*`, every pd time `k > s*` satisfies the floor" is false
without the hypothesis that `s*` is a pd time of minimal `Phi_pd`; witness
the orbit of 3 with `s* = 0`, `k = 5` (`2^15 < 3^24 · 2^30`), rerunnable by
`attacks.py` (A3) and by the planted control `mut_lp5_firstpd.py` (exit 1).

Every other clause survived the attacks: the LOCK and IDENTITY, (a), (b)
with Route 1 (explicit constants from L63(ii)) and the necessity witness,
(c) in its auditable reading, (d)'s floor and uniform drop bound, [d2], and
(e)'s exact display and log form. For the grader's prospective reading: if
[d1] is repaired to carry the proof's hypothesis, no defect found here
touches the remaining statement, and the verdict on that repaired text
would be refutation-failed under these attacks. The Route 2 transfer
sentence (finding 3) is a proof-presentation defect that does not affect
(b)'s truth.

## Limitations

- The card's repository-relative path is inferred from the proof page's
  own front-matter name; the card was not opened (by assignment).
- The live claim ledger was not consulted; dependency standing is read
  from the frozen `standing_rows.md` as of 2026-09-18 only.
- No divergent orbit exists to sample; (b)'s finiteness is checked by
  proof and by the explicit constants, not by data. The evidence's LP4 is
  data on convergent and engineered prefixes.
- L63(ii)'s bound was taken from its frozen statement (tier 1) and only
  sanity-checked numerically to `k = 10^5`; L63 itself was not reviewed.
- The terms "inventory", "tower", "checkpoint", "deep-top" and "carrier"
  are research vocabulary not defined in the subject; the review treats
  (c) and the price readings as auditable only where they reduce to the
  proved displays.
- The report identifies the reviewer by role and model only.

## Independence

- Fresh context: this session had no prior contact with L521, its author,
  its history or any review of it; it was given only this assignment.
- Material allowed and actually read: the seven files of the frozen
  extraction folder; `wiki/verification.md` (whole) and `wiki/anatomy.md`
  section "Tiers" in the read-only worktree of the repository as it stood
  on 2026-09-18; `tools/__init__.py` and `tools/core/harness.py` for the
  imported `Checker` and `evidence_parser`. Nothing else in the tree was
  opened and no search was run over it.
- The frozen subject stayed unchanged: the worktree held the
  repository as it stood on 2026-09-18, and the extraction files
  identify themselves as frozen on that date.
- No messages were received or sent during the review; no delegation;
  no excluded communication or search exposure occurred. The only
  external text that reached the reviewer was the commissioning
  assignment, which named attack surfaces but supplied no verdicts or
  author advocacy.
- Nothing under the worktree or the main checkout was created, edited or
  deleted; all writing was to the reviewer's scratch folder outside the
  repository (this report and the code filed beside it).
