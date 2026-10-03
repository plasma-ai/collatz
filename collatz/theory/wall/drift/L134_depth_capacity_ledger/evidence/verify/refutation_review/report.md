---
name: theory/wall/drift/L134_depth_capacity_ledger/evidence/verify/refutation_review/report
title: 'L134 refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L134 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): all five clauses re-derived --
  the span identity in integer-cleared form, the ledger on random germs of
  either sign, the packing majorization with its equality case and the
  natural-log chain, the (iv) certificates recomputed from the rates, the
  5x+1 mirror -- and the author evidence rerun with five planted controls;
  verdict refutation-failed, seven findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# L134 refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Refutation-charge
  whole-claim review of L134 (span depth-capacity ledger).
- **Frozen subject:** the paths named below as of 2026-09-18 (read in the
  read-only review worktree, which held the repository as it stood on that
  date, working tree clean).
- **Extraction folder:** a frozen extraction folder in scratch outside the
  repository (not filed; the subject is the paths below as they stood on
  2026-09-18), containing exactly: `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `premises/L63_statement.md`,
  `premises/L29_statement.md`, `standing_rows.md`.
- **Repository-relative paths the extraction was taken from** (as the files
  name themselves): the card `theory/wall/drift/L134_depth_capacity_ledger/_index`
  (its `statement:` field, Conventions paragraph and Scope paragraph, in
  `statement.md`); `theory/wall/drift/L134_depth_capacity_ledger/_proof`
  (`_proof.md`); `theory/wall/drift/L134_depth_capacity_ledger/evidence`
  (`evidence/_index.md`) and
  `theory/wall/drift/L134_depth_capacity_ledger/evidence/main.py`; premise L63
  at `theory/wall/drift/L63_quantified_drift_floor/_index` (statement field, via
  `premises/L63_statement.md` and `standing_rows.md`); premise L29 statement
  field (`premises/L29_statement.md`; its card path is not named in the
  extraction).
- **Exact claim scope and convention:** the five clauses (i)-(v) of the
  statement field with the Conventions paragraph and the Scope paragraph, as
  restated in (a) below. Charter map C; spans are index intervals [t1, t2) of a
  C-orbit; a_S, e_S, P_S are span-local; depth is v_2(q n - r) directly; log in
  (iii) is the natural logarithm by the certificate chain the Conventions name.
- **Read set:** the seven extraction files above; in the read-only worktree,
  `wiki/verification.md` (whole page), `wiki/anatomy.md` lines 280-322 (the
  Tiers section), `tools/__init__.py`, `tools/core/__init__.py`,
  `tools/core/harness.py` (Checker, evidence_parser), `tools/core/maps.py`
  lines 1-140 (the charter map definition the statement points to).
- **Not read:** the L134 card file itself, any other card, any research page,
  any `evidence/verify/` folder, any review or grade, `collatz/lemmas.md`,
  `collatz/standing.md`, and nothing else under the tree; no search of the tree
  was run (the only greps were inside `tools/` to locate the two imported names
  and the map definition).
- **Independent reasoning and code:** this report and the files filed flat
  beside it in the folder
  `collatz/theory/wall/drift/L134_depth_capacity_ledger/evidence/verify/refutation_review/`
  (`indep.py`, its transcript `indep_output.txt`, `tight.py`, and the five
  planted-control copies `plant1_post_step_P.py` ... `plant5_extra_bit.py`;
  at review time they sat in a `work/` folder in the reviewer's scratch
  outside the repository). Rerun: `python3 indep.py` from that folder
  (standard library only, seeded, about 1.7 s; exit 0 iff all 22 legs pass).
  Plants, with `<worktree>` the read-only worktree of the repository as it
  stood on 2026-09-18:
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 plantN_*.py --quick`
  (each must exit 1).
- **Author evidence rerun** (verbatim commissioned line, with `<extraction>`
  the frozen extraction folder and `<worktree>` the read-only worktree of the
  repository as it stood on 2026-09-18):
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py --quick`
  -> exit 0, `ALL CHECKS PASS (12 checks)`, 0.20 s wall. Without `--quick` ->
  exit 0, `ALL CHECKS PASS (13 checks)`, 0.35 s wall. Interpreter: CPython
  3.13.12. The `import tools` line resolves through `tools/__init__.py`, which
  re-exports `tools.cli`; that import needs the third-party package `typer`
  (0.27.0 present here). `Checker` resolves to `tools.core.harness.Checker`.

## Independence

Fresh context: this session was given only the assignment text, the extraction
folder, and permission to read the two law pages and `tools/`. I did not author
or help construct L134, L63 or L29 and had built nothing on them. I read only
the material listed under Read set. No messages were received from any other
agent or person during the review; nothing was delegated; no subagent was
spawned. No search exposure: the only pattern searches were confined to
`tools/` for the imported names. The frozen subject stayed unchanged: the
commit resolves in the read-only worktree, whose HEAD is that commit and whose
tree is clean, and the extraction's files are what I read and ran. No excluded
communication reached this context. The assignment text itself summarized the
claim and named attack surfaces; that summary is the commissioning packet, not
author advocacy, and every fact I relied on was re-read from the frozen files.

## (a) Restatement

Setting. C is the charter map (n/2 on even n, 3n + 1 on odd n). Fix a positive
integer n_0 with orbit n_j = C^j(n_0). A span is a pair of indices
0 <= t1 < t2; over j in [t1, t2) let a_S be the number of odd n_j, e_S the
number of even n_j (so a_S + e_S = t2 - t1), and
P_S = prod over odd-step j of (1 + 1/(3 n_j)), an exact rational with empty
product 1, so P_S = 1 exactly when a_S = 0. A germ is (q, r) with q an odd
positive integer and r any integer; when q n != r, the arrival depth of n at
(q, r) is d = v_2(q n - r).

(i) For every positive orbit and every span, 2^{e_S} n_{t2} = 3^{a_S} P_S n_{t1}
exactly; no further hypothesis.

(ii) For every span and every germ with q n_{t2} != r, with
d2 = v_2(q n_{t2} - r): 2^{d2 + e_S} <= q 3^{a_S} P_S n_{t1} + 2^{e_S} |r|
exactly. The "budget reading" sentence is a paraphrase and asserts nothing
beyond the display.

(iii) If the odd values of the span are pairwise distinct, with k_S = a_S >= 1
and V_S the smallest odd value of the span, then P_S <= C(k_S) :=
prod_{i=1}^{k_S} (1 + 1/(3(2i - 1))), P_S <= (1 + 1/(3 V_S))^{k_S}, both exact
rational inequalities, and log P_S <= 1/2 + (1/6) log k_S (natural log).
Distinctness holds for every span of a positive orbit that is not eventually
periodic, and for every span lying in the pre-periodic part of any orbit
(indices before the first repeated value, per the proof).

(iv) At the composition e_S = 2 a_S, four exact facts with integer or rational
certificates: (a) 3^{a_S}/2^{e_S} = (3/4)^{a_S}, which is a loss of
a_S (2 - log2 3) bits, more than 1/8 bit per step of the 3 a_S steps
(certificate 3^8 = 6561 < 8192 = 2^13). (b) On the span [0, 3) of the orbit of
1 (values 1, 4, 2, 1) a_S = 1, e_S = 2, P_S = 4/3 and 3 (4/3)/4 = 1 exactly, so
any deficit reading of (a) needs a floor on the odd values. (c) If every odd
value of the span is >= 3 then P_S <= (10/9)^{a_S}, hence
3^{a_S} P_S / 2^{2 a_S} <= (5/6)^{a_S} (3 (10/9)/4 = 5/6 exactly; 5/6 < 1
because 10 < 12), a depletion of at least log2(6/5) bits per odd step, more
than 1/12 bit per step (certificate 6^4 = 1296 > 1250 = 2 * 5^4). (d) For the
5x+1 map, (i) holds with 3 replaced by 5 and P5_S built from (1 + 1/(5 m_j));
at e_S = 2 a_S the P5-free factor (5/4)^{a_S} gains more than 1/16 bit per step
(certificate 5^16 = 152587890625 > 34359738368 = 2^35); P5_S >= 1 can only
increase the gain.

(v) Scope: the claim is accounting only; it forces no repayment, predicts no
depth increment, excludes no arrival schedule, and says nothing about which
spans occur; the bound in (ii) is germ-relative.

Conventions: C throughout; span-local quantities; depth defined directly (L110
mentioned as informative only); every inequality carries an integer or
rational certificate except the log shape in (iii), which rides the chain
termwise log(1 + x) <= x, odd-harmonic reduction, classical harmonic bound
(L63's chain). Scope paragraph: (v) is part of the statement; the ledger alone
cannot exclude an arrival schedule (odd-rich spans evade it); whether such
spans occur is named as L65/L94 territory and not claimed; cycles and window
discrepancy untouched; distinctness in (iii) is a real hypothesis and a
cycle-containing span with repeated odd values can violate the cap (negative
control in the evidence).

## Attacks run

1. **(i) re-derivation and integer-cleared reproduction.** Re-derived: odd step
   n_{j+1} = 3 n_j + 1 = 3 n_j (1 + 1/(3 n_j)); even step n_{j+1} = n_j/2;
   the product over [t1, t2) telescopes to
   n_{t2} = n_{t1} 3^{a_S} 2^{-e_S} P_S. Independent leg: checked
   2^{e} n_{t2} prod(3 m) = 3^{a} n_{t1} prod(3 m + 1) with integers only (no
   Fraction) on 8000 random spans of 400 random orbits (n_0 <= 10^6, up to 300
   steps). Outcome: holds; no counterexample.
2. **(ii) hypothesis and sign audit.** Re-derived: for a nonzero integer x,
   2^{v_2(x)} divides x, so 2^{v_2(x)} <= |x|; |q n - r| <= q n + |r| for every
   integer r (triangle inequality, no sign condition); multiply by 2^{e_S} and
   substitute (i). The only hypothesis is q n_{t2} != r (needed for d2 to be
   finite). Oddness of q is never used, so it is a harmless extra hypothesis.
   Independent leg: 2556 random span x germ instances with r = 0, r = +-1,
   |r| up to 10^9, r = -(q n_{t2}), r = q n_{t2} - 2^s, q up to 10001; 444
   excluded q n = r draws skipped. Dense small grid for the two elementary
   facts. Outcome: holds. Tightness: 990 of the author's 11223 grid instances
   are equalities (all with n_{t2} = 1 and r < 0 such that
   q - r = 2^{d2}, e.g. (q, r) = (1, -1), (5, -3)), so the leg has failing
   inputs at the boundary (plant 5 confirms).
3. **(iii) majorization and both caps.** Re-derived: among i distinct odd
   positive integers the largest is at least the i-th odd number 2i - 1, so the
   sorted values satisfy m_i >= 2i - 1; m -> 1 + 1/(3m) is decreasing on
   m > 0; hence P_S <= C(k_S). Each factor is <= 1 + 1/(3 V_S) since every odd
   value is >= V_S; this second bound uses no distinctness. Independent legs:
   2000 random distinct odd sets; 15477 pre-periodic spans of 599 orbits with
   the first repeat index computed directly (distinctness confirmed and both
   caps checked); a search over about 18000 random spans, including spans past
   the first repeat index, for a span with distinct odd values violating
   P_S <= C(k_S). Outcome: no violation. Equality case reproduced: ride of 3,
   span [0, 8), odd values 3, 5, 1, P_S = C(3) = 128/81 exactly; the statement's
   non-strict bound admits it. Negative controls reproduced: two passes of
   1 -> 4 -> 2 -> 1 give P_S = 16/9 > C(2) = 40/27; the author's control span
   [100, 250) of the 27-orbit has the odd value 1 forty-seven times and
   violates the cap.
4. **(iii) harmonic chain and log base.** Re-derived: log(1 + x) <= x gives
   log C(k) <= (1/3) S_k with S_a = sum_{i<=a} 1/(2i - 1); for i >= 2,
   1/(2i - 1) <= 1/(2(i - 1)), so S_a <= 1 + (1/2) H_{a-1}; H_m <= 1 + log m
   (H_1 = 1 <= 1 + log 1 = 1 at m = 1; the integral comparison for m >= 2);
   composing, S_a <= 3/2 + (1/2) log(a - 1) for a >= 2 and
   log C(a) <= 1/2 + (1/6) log(a - 1) <= 1/2 + (1/6) log a; a = 1 is
   log(4/3) <= 1/3 <= 1/2. Independent legs: S_a <= 1 + H_{a-1}/2 checked as
   exact Fractions for a = 2..399; H_m <= 1 + ln m for m <= 399; the final
   display ln C(k) <= 1/2 + (1/6) ln k for k <= 200000 (minimum slack 0.2123
   at small k). Log base: the constant 1/2 is proved for the natural
   logarithm; had the statement meant log2 the chain would not apply (the
   termwise inequality is log2(1 + x) <= x/ln 2). Numerically the log2 reading
   also holds to k <= 200000 (minimum slack 0.085), so no counterexample
   exists in either base at that range, but only the natural-log reading is
   proved; the Conventions paragraph fixes it by naming the chain. Outcome:
   holds.
5. **(iii) pre-periodic part and the first repeat index.** Pinned the
   definition from the proof: indices before the first repeated value. For the
   27-orbit the first repeated value is n_112 = 4 = n_109; indices 0..111 are
   pairwise distinct, so every span [t1, t2) with t2 <= 112 (including the
   spans ending exactly at the first repeat index) has distinct odd values;
   checked for all t1 < 112. Also checked the direction of the sufficiency
   sentence: a repeated value n_{j1} = n_{j2}, j1 < j2, forces periodicity from
   j1 with period j2 - j1 by determinism of C, so a non-eventually-periodic
   orbit repeats no value. Outcome: holds. Side result: the span [109, 113)
   closes a loop (4, 2, 1, 4) yet has odd values [1] only and satisfies the cap;
   the operative hypothesis of (iii) is distinctness, not pre-periodicity
   (used in finding 1).
6. **(iv) rate arithmetic and certificates recomputed from the rates.**
   (a) (2 - log2 3)/3 > 1/8 <=> log2 3 < 13/8 <=> 3^8 < 2^13, and 6561 < 8192.
   (c) 1 + 1/(3 * 3) = 10/9; 3 (10/9)/4 = 30/36 = 5/6; log2(6/5)/3 > 1/12 <=>
   (6/5)^4 > 2 <=> 6^4 > 2 * 5^4, and 1296 > 1250. Depletion per odd step at
   e_S = 2 a_S is -log2(5/6) = log2(6/5) >= 0.263 bits; per step divide by 3.
   Also checked that P_S <= (10/9)^{a_S} needs no distinctness: 3000 random odd
   multisets with values >= 3 and repeats allowed. (d) (log2 5 - 2)/3 > 1/16
   <=> log2 5 > 35/16 <=> 5^16 > 2^35; 5^16 = 152587890625,
   2^35 = 34359738368. (b) Recomputed from the orbit of 1: values 1, 4, 2, 1;
   span [0, 3): a_S = 1, e_S = 2, P_S = 4/3, factor 1. Outcome: every
   certificate and every "per step" denominator (3 a_S steps) is right.
7. **(iv)(d) mirror.** Odd m -> 5m + 1 = 5m (1 + 1/(5m)); even m -> m/2; the
   telescoping is identical, giving 2^{e_S} m_{t2} = 5^{a_S} P5_S m_{t1}.
   Independent leg: integer-cleared identity on 2000 random spans of 200
   random 5x+1 orbits; P5_S > 1 iff a_S >= 1. Sign: the full factor
   5^{a_S} P5_S / 2^{2 a_S} >= 5^{a_S}/2^{2 a_S} since P5_S >= 1, so "only
   strengthening" is the right direction. Outcome: holds.
8. **Evidence program audit.** Read `main.py` line by line: `ride` builds P
   from the pre-step odd value (correct order); `span_data` divides cumulative
   products (P[t2]/P[t1]) and counts a_S, e_S as differences; the germ grid
   contains negative r ((1, -1), (5, -3)) but no r = 0 (covered in my leg);
   leg 4 restricts to t2 <= 111 (indices <= 110) and verifies distinctness
   explicitly; the negative control is [100, 250) of the 27-orbit; certificates
   are hardcoded both as integers and as the statement's printed values; no
   floats, no cached output, no file reads; exit code from `Checker.finish`.
   Could it pass while the claim is false? Legs 1-4 and 6 test finite grids of
   universally quantified identities and inequalities; they cannot certify the
   universal statements (the proof does) but each can fail: plants below.
9. **Planted controls** (one-line edits to copies of `main.py`, all run with
   `--quick`): P built from the post-step value -> 5 of 12 checks fail; leg 4
   fed cycle-containing spans (t2 <= 250) -> leg 4 fails; germ term
   2^{e_S}|r| dropped from the ledger -> leg 3 fails; ledger demanded one extra
   bit (2^{d2 + e_S + 1}) -> leg 3 fails; cap built from 2i + 1 instead of
   2i - 1 -> only the equality-case leg fails (see finding 4). Outcome: every
   plant was caught; the harness is not decoration.
10. **Reproducibility notes.** The commissioned rerun line, run verbatim: exit
    0, 12 checks quick, 13 full, 0.20 s and 0.35 s against the index's "about
    0.2 s / 0.5 s" and "11k+ instances" (11223 quick, 45180 full). Outcome:
    matches.
11. **Statement wording attacks.** Read every consequence sentence ("so",
    "hence", "gives") as a separate claim surface: (ii)'s display; (iii)'s
    "P_S <= C(k_S)", the floor bound and the log shape; (iv)(c)'s
    "so 3^{a_S} P_S / 2^{2 a_S} <= (5/6)^{a_S}"; (iv)(d)'s "only
    strengthening". All hold. The Scope paragraph's sentence "a
    cycle-containing span has repeated odd values" is the one sentence found
    not literally true (finding 1).

## Findings

1. **Minor; not load-bearing.** Scope paragraph: "a cycle-containing span has
   repeated odd values and the cap can fail there". Not literally true for
   every span that contains a closed loop. Witness: on the 27-orbit the span
   [109, 113) has values 4, 2, 1, 4 (n_109 = n_112 = 4), so it contains a full
   traversal of the trivial cycle, yet its only odd value is 1, once; its odd
   values are distinct and the cap holds with equality (P_S = 4/3 = C(1)). The
   sentence is true once the span covers an odd cycle value twice (e.g.
   [111, 115) or the evidence's [100, 250)). The statement's (iii) carries the
   correct hypothesis (pairwise distinct odd values), and the Scope paragraph's
   purpose (distinctness is a real hypothesis) is correct; only the
   generalization "a cycle-containing span has repeated odd values" overreaches.
   Suggested repair: "a span that covers an odd cycle value twice has repeated
   odd values".
2. **Minor; not load-bearing.** Proof (iv)(c) opens "V_S >= 3 in (iii)'s
   second bound gives P_S <= (10/9)^{a_S}", but (iii)'s second bound is stated
   under the distinctness hypothesis while (iv)(c) carries no distinctness
   hypothesis. The argument for the second bound in the proof of (iii) ("each
   factor is <= 1 + 1/(3 V_S)") uses no distinctness, so the inference is
   sound; confirmed on 3000 random odd multisets with repeats. Presentation
   only: the proof cites a conditionally stated clause where it means the
   unconditional one-line argument behind it. (Relatedly, the statement
   attaches the floor bound to the distinctness hypothesis although it holds
   without it; a weaker-than-provable statement is not a defect.)
3. **Minor; not load-bearing.** "Pre-periodic part" is not defined in the
   statement; the proof defines it as the indices before the first repeated
   value. The clause is true under that definition and under the narrower
   dynamical one (indices before cycle entry). The evidence docstring's
   "t <= 111 on the 27-orbit, before cycle entry" is imprecise: cycle entry is
   index 109 (value 4) and the first repeated value is at index 112; the leg's
   spans (indices <= 110) include the even cycle values at 109, 110 and omit
   index 111 (odd value 1), which is pre-periodic under the proof's definition.
   The tested set is a proper subset of the pre-periodic spans, so the leg is
   conservative and its distinctness check is what matters. Informational.
4. **Observation; not a defect.** Harness sensitivity: the plant replacing
   2i - 1 by 2i + 1 in `cap_C` (a strictly smaller cap) passed the 378-span leg
   4 and was caught only by the equality-case leg (ride of 3). The pre-periodic
   spans of the 27-orbit leave enough slack that a misprinted cap would not
   show there; the equality-case leg is the leg that pins the cap's exact form
   and should be kept.
5. **Assignment/extraction disclosure; not a claim defect.** `standing_rows.md`
   carries only L63's row. L134's own row and L29's row are absent (L29's
   standing appears only as "status proved, tier 1" in the premise file's
   header). L29 is not in `depends_on` but is cited in (iii) and the proof for
   the direction "repeated value implies eventually periodic", which the proof
   states and proves itself in one line; it is not consumed, so this is not an
   (e) failure. L65, L94, L110 are named only as the location of questions
   outside the claim; nothing consumes them.
6. **Environment disclosure; not a claim defect.** `from tools import Checker,
   evidence_parser` imports `tools/__init__.py`, which re-exports `tools.cli`
   and so needs the third-party `typer` (0.27.0 here). The evidence's own
   docstring says it imports "only the standard library and the repository
   package tools"; on an interpreter without `typer` the import fails before
   any check runs. The rerun here succeeded.
7. **Note on the log base; not a defect.** The statement writes "log" in (iii)
   without a base; the Conventions paragraph fixes it as the natural logarithm
   by naming the termwise inequality log(1 + x) <= x. Under that reading the
   proof is complete. A reader taking log2 would find the display numerically
   true (checked to k <= 200000, minimum slack 0.085) but not proved by the
   chain. Suggest writing "natural log" once in (iii).

No finding is load-bearing. No counterexample to any clause was found. No
unproved load-bearing step was found.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **pass**. Every quantifier is exact; (iii)'s
  sufficiency sentences are conditional and proved.
- Induction presupposing termination: **not applicable**; the only iteration is
  a finite telescoping product over a span.
- Probabilistic or averaging heuristics presented as proofs: **pass**. (iv) is
  labelled with the heuristic composition e_S = 2 a_S but asserts only exact
  certificates at that composition; (v) and the Scope paragraph disclaim any
  orbit-level conclusion.
- Circular use of a statement equivalent to the claim: **pass**; nothing
  equivalent to any clause is assumed.
- Exceptional sets dropped from density arguments: **not applicable**; no
  density argument is made.
- Finite verification cited as more than base-case coverage: **pass**. The
  evidence grids are presented as machine evidence for the displays; the
  warrant is the algebraic proof, and the index does not claim otherwise.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: **not applicable**.

Named patterns:

- Model-class transport instead of entailment: **not applicable**.
- Uniformity over an infinite family asserted from finitely many instances:
  **pass**. The constants 1/2 and 1/6 in (iii) are proved uniformly in k by the
  chain, not read off instances; the (iv) rates are constants.
- Extremal claims audited in the claim's own units: **pass**. The equality
  case P_S = C(3) = 128/81 was recomputed as an exact rational; the 990 ledger
  equalities were found by exact comparison.
- Consequence sentences are claim surfaces: **pass**; each "so"/"hence" was
  attacked separately (attack 11). The claim uses budget phrasing throughout.
- Carry hypotheses actually used: **pass**. Distinctness carried in (iii),
  V_S >= 3 in (iv)(c), e_S = 2 a_S in (iv), q n_{t2} != r in (ii). The one
  inverse case (a hypothesis stated but not needed, finding 2) weakens nothing.
- A composition inherits its unproved premises: **pass**. The proof restates
  L63(ii)'s chain in full; the only external ingredient is the classical
  H_m <= 1 + log m.
- Reproducibility notes are claims: **pass** (attack 10).
- Verifier quotations are claims: **not applicable to the reviewer**; the
  card's standing text is outside my subject and is the grader's check.
- Verdict words spelled in full: **pass**; see Verdict.
- Certified-bracket functions fail loudly: **not applicable**; the evidence uses
  exact integer and Fraction arithmetic with no iteration caps.
- A harness leg with no failing input is decoration: **pass**. Each leg has a
  named failing input, exhibited by the plants (attack 9); the certificate legs
  compare hardcoded integers to the statement's printed values and would fail
  on a misprint.
- A gate that reads caches instead of re-running: **pass**; `main.py`
  recomputes everything, reads no files, and derives its exit code from the
  checks it ran.
- Collatz-specific, 2-adic conjugacy misuse: **not applicable**; v_2 is used
  only as the integer valuation of a nonzero integer, and no shift or 2-adic
  dynamics appears.

Neighbouring disciplines: correlated samples, not applicable (no statistical
inference); coverage matching, checked: the evidence index states exactly which
finite grids each leg covers and defers the log shape to L63's page; the proof
carries the universal statements.

## (c) Weakest steps, re-derived

1. **The constant 1/2 in the log shape.** S_a = 1 + sum_{i=2}^{a} 1/(2i - 1)
   <= 1 + sum_{i=2}^{a} 1/(2(i - 1)) = 1 + (1/2) H_{a-1}. With
   H_m <= 1 + log m (natural log; equality at m = 1, integral comparison
   1/k <= int_{k-1}^{k} dx/x for k >= 2), S_a <= 3/2 + (1/2) log(a - 1). Then
   log C(a) = sum log(1 + 1/(3(2i - 1))) <= (1/3) S_a <= 1/2 + (1/6) log(a - 1)
   <= 1/2 + (1/6) log a for a >= 2; and log C(1) = log(4/3) <= 1/3 < 1/2. So the
   constant is 1/2 in the natural-log base; under log2 the chain gives
   (1/(2 ln 2)) + (1/6) log2 k instead, which is why the base matters and why
   the Conventions paragraph's naming of the chain is what fixes it.
2. **Distinctness sufficiency and the pre-periodic part.** If n_{j1} = n_{j2}
   with j1 < j2, then n_{j1 + m} = n_{j2 + m} for all m >= 0 by determinism, so
   the orbit is periodic from j1 on; contrapositive: a non-eventually-periodic
   orbit has pairwise distinct values, hence distinct odd values on every span.
   For any orbit let j2 be the least index whose value occurred earlier (if
   any); the values n_0, ..., n_{j2 - 1} are pairwise distinct by minimality,
   so every span [t1, t2) with t2 <= j2 has distinct odd values, including the
   spans ending exactly at j2. Checked on the 27-orbit (j2 = 112).
3. **The ledger's inequality chain.** q n_{t2} - r is a nonzero integer by
   hypothesis; 2^{d2} divides it, so 2^{d2} <= |q n_{t2} - r| <= q n_{t2} + |r|
   (triangle inequality, valid for r of either sign and for r = 0, where the
   bound is 2^{v_2(n_{t2})} <= q n_{t2}); multiplying by 2^{e_S} and using (i)
   turns q 2^{e_S} n_{t2} into q 3^{a_S} P_S n_{t1}. Nothing else is used;
   oddness of q is never needed.

## (d) Strongest attack

The only clause with mathematical content beyond arithmetic identities is
(iii)'s cap P_S <= C(k_S) under distinctness, so the strongest attack was a
counterexample search for a span with pairwise distinct odd values whose
funding mass exceeds the packing cap, with particular attention to spans that
cross the first repeat index (where pre-periodicity fails but distinctness may
survive) and to spans containing the smallest odd numbers (where the cap is
tight: the ride of 3 attains equality with odd values 1, 3, 5). About 18000
random spans over 599 orbits (all n_0 < 400 plus 200 random starts up to 10^6),
plus 2000 random distinct odd sets, produced no violation, and the equality
case shows there is no slack to exploit at k = 3. The attack fails for a
structural reason: the cap is exactly the rearrangement bound for a decreasing
function evaluated on k distinct odd positives, and the sorted values dominate
1, 3, ..., 2k - 1 termwise, so the only way to exceed C(k_S) is to repeat a
small odd value, which the hypothesis forbids and which the two negative
controls (16/9 > 40/27; the [100, 250) span) show is exactly where the cap
breaks. The secondary attack, on the Scope paragraph's wording, produced
finding 1, which does not touch any clause of (i)-(v).

## (e) Dependencies and dependency standing

- **L63** (`theory/wall/drift/L63_quantified_drift_floor/_index`), the one
  declared premise. Standing row read from `standing_rows.md` as of 2026-09-18:
  `| L63 | quantified drift floor | wall | proved | 1 |  |`, i.e. status proved,
  tier 1, no stale mark. What the proof consumes: L63(i) only as an
  "equivalently" alternative derivation of (i) (not load-bearing, the direct
  telescoping is complete); L63(ii)'s certificate chain for the log shape of
  (iii), which the proof restates in full, so the consumption is exactly the
  stated inequality log C(k) <= 1/2 + (1/6) log k for k >= 1 that L63(ii)
  asserts under the same distinctness setting (there for prefix quantities;
  here applied to the pure function C(k), which is what the chain bounds). The
  proof uses nothing beyond L63's statement. L63(iii), (iv), (v) are not
  consumed. Definitional material (k_p, e_p, P_p, M_p) is well-defined on its
  own. Standing at tier 1 satisfies (e) on the frozen reading.
- **L29**: cited as terrain in (iii); the proof supplies and proves the one
  direction it uses (repeated value implies eventually periodic). Not
  consumed; no (e) citation. Its premise file header says proved, tier 1; no
  standing row was supplied.
- **L65, L94, L110**: named only as where out-of-scope questions live. Not
  consumed.
- Live-ledger check at verdict filing: not possible within the commissioned
  read set (I was directed not to open `collatz/standing.md` or
  `collatz/lemmas.md`); the reading above is the frozen 2026-09-18 reading,
  and the grader should confirm L63's live standing at filing.

## Verdict

**refutation-failed.** No clause of the frozen statement (i)-(v), with its
Conventions and Scope paragraphs, was refuted; no load-bearing step of the
proof was found unproved or wrong; the author evidence reruns green from the
commissioned line and every planted defect was caught. The findings are wording
and presentation items (findings 1-3, 7) and disclosures (4-6), none affecting
the truth or the proof of any clause.

## Limitations

- I did not check dependency standing in the live ledger at filing; only the
  frozen `standing_rows.md` (L63 row) was available to me. L134's own row and
  L29's row were not in the extraction.
- L29's card path is not named in the extraction; its statement field was
  supplied as a marked undeclared proof-cited row.
- The classical bound H_m <= 1 + log m and the termwise log(1 + x) <= x were
  re-derived analytically and checked numerically (exact Fractions for the
  odd-harmonic reduction to a = 399; floats with large slack for the log
  steps); no exact-arithmetic certificate of the log shape exists in the
  evidence by design (the Conventions paragraph says it rides L63's page, which
  I did not read).
- My counterexample search for (iii) is finite (about 18000 random spans, 599
  orbits, 2000 random odd sets); the mathematical argument, not the search,
  carries the universal statement.
- The `import tools` dependency on `typer` was observed on this interpreter
  (3.13.12, typer 0.27.0); I did not test an interpreter without it.

## Independence facts

- Fresh context: a session given only the commissioning assignment and the
  frozen extraction; no prior contact with L134, L63 or L29.
- Read only the extraction folder, `tools/` (three files and the map module
  header) and the two law pages in the read-only worktree of the repository as
  it stood on 2026-09-18; no card, research page, `evidence/verify/`, review,
  grade or ledger was opened; no tree search.
- No messages received or sent; no delegation; no subagent.
- Nothing under the read-only review worktree or the repository was edited;
  all writing was to the reviewer's scratch folder outside the repository,
  whose report and `work/` files are filed flat in the folder named in the
  Subject block.
- Reviewer identified by role and model only: fresh-context session, Claude
  Fable 5.1.
