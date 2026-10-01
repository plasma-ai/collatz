---
name: theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/report
title: L647 refutation-charge whole-claim review
desc: "Refutation-charge whole-claim review of L647 at revision bfff36c3 by a fresh-context session (Claude Fable 5.1): A1 proved unconditionally by a negative-seed route, the ladder stabilization, strict Phi monotonicity, both directions, the plus-lane scope, the six premises and the five-leg gate attacked, with two runnable legs and eleven planted controls; verdict refutation-failed."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# L647 refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; no authorship or collaboration on the subject; no messages
  sent or received during the review; no delegation; read set below.
- **Frozen subject revision:** `bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`,
  read-only checkout at that commit (clean tree, `git status`
  empty, HEAD equal to the commissioned revision before and after the review).
- **Claim scope and convention:** L647, the whole `statement:` field of
  `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index.md`
  (the in-statement CONVENTIONS, HYPOTHESES BANK, CLAIM with mechanisms (a) and
  (b), and SCOPE), with the proof `_proof.md` beside it and the author evidence
  under `evidence/`. Map: shortcut `T`, plus lane only, block words `(d_j, g_j)`
  with `d_j, g_j >= 1`, anchors `x_{r_j} = T^{N_j}(n)`, conductor `3^{D_j}`,
  `rep` = least positive representative, `V >= 0` fixed.
- **Repository-relative paths read (the read set):**
  - `wiki/verification.md` (whole page).
  - `wiki/anatomy.md`: section headings, `## Tiers` and `## Evidence`.
  - `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index.md`
    (whole file; see the disclosure under Independence).
  - `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_proof.md`.
  - `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/_index.md`
    and `evidence/main.py` (whole files; the folder holds only these two,
    listed with `ls -R`; there is no `evidence/verify/`).
  - `statement:` fields only (extracted mechanically) of
    `collatz/theory/g2_divergence/b1/L10_parity_words_above_floor/_index.md`,
    `collatz/theory/models_computation/L115_bounded_excess_fragments/_index.md`,
    `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`,
    `collatz/theory/g1_tower/L379_break_rewrite_dissolved/_index.md`,
    `collatz/theory/g1_tower/L577_anchor_clearance_reduction/_index.md`,
    `collatz/theory/spine_potential/L683_garcia_tal_floor/_index.md`.
  - `collatz/standing.md`: header and the rows for L10, L115, L325, L379,
    L577, L683, L647; a grep for `stale` (hits: L302, L303 only).
- **Not read:** any research or route page (including
  `moved_corner_residue_pincer`), roadmaps, other reviews or grades,
  `collatz/lemmas.md`, any Lean file, any file under another claim's
  `evidence/verify/`, and the bodies (beyond `statement:`) of the six premise
  cards. No broad tree search was run.
- **Independent reasoning and code:** the mathematical re-derivations are in
  sections (c) and (d) below. Two runnable reviewer legs and eleven planted
  controls live in scratch beside this report
  (`collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/legs/leg_negative_seed.py`,
  `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/legs/leg_boundary_word.py`,
  `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/the planted-control set (described below; one-edit copies of main.py, not filed as files) `); their
  full source is reproduced in the appendix so the report is self-contained.
  Rerun: `python3 leg_negative_seed.py` (about 130 s, exit 0) and
  `python3 leg_boundary_word.py` (under a second, exit 0), stdlib only. This
  reviewer could not write under the frozen worktree, so no `evidence/verify/`
  leg was filed; the integrator may copy the appendix code there unchanged.

## (a) Restatement

Fix `V >= 0`. For an infinite block word `w = (d_1,g_1),(d_2,g_2),...` with all
`d_j, g_j >= 1`, define `D_j, N_j`, the real `rho_j` with
`2^{rho_j} = 3^{D_j}/2^{N_j}`, the carry `c_j` by
`c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j}(3^{d_{j+1}} - 2^{d_{j+1}})`, `c_0 = 0`, the
`j`-prefix cylinder (the single residue class mod `2^{N_j}` of positive seeds
whose first `N_j` `T`-parities are the word's), its least positive member
`n_min(j)`, `Gamma_j = c_j/3^{D_j}`, and
`Phi_j = rep_{3^{D_j}}(c_j 2^{-N_j}) 2^{N_j}/3^{D_j}` with `rep` in
`{1, ..., 3^{D_j}}`. Call `w` a corner word when `rho_j -> infinity` (NT),
`sum_j 2^{-rho_j} < infinity` (convergent ledger), and
`3 d_{j+1} <= 2 g_j + 5V` for infinitely many `j` (`H2_V`-word). Let the kill
set be the set of positive `T`-orbits that are unbounded (Div) and whose block
word is NT, `H2_V`, and has a convergent ledger.

Claim: the kill set is empty **if and only if** no corner word has
`Phi_j <= B` for some `B` and infinitely many `j`. Part of the claim: (a) on
every block word, `Phi_j <= B` infinitely often forces a single positive
integer to follow the whole word, `Phi_j` is strictly increasing in `j` (so
"bounded infinitely often" and "bounded eventually" coincide and
`liminf = lim`), and under NT that integer's orbit is unbounded; (b) on every
unbounded positive orbit with odd seed `n` and finite even-step bank
`P_inf`, `Phi_j <= (n+1) P_inf` for all `j`. Hypotheses carried in the bank:
A1 (`rep 2^{N_j} = 3^{D_j} n_min(j) + c_j`), the forced package on divergent
orbits (finite bank, NT, convergent ledger, anchor factorization), and B1.
Scope: plus lane only; the `3x-1` cycle `5 -> 7 -> 10 -> 5` is named as the
twin break. Nothing about `Phi_j -> infinity` on corner words is asserted.

## Attacks run

| # | Attack | Outcome |
| --- | --- | --- |
| A1 | **Break A1 (the storage identity).** Reduce A1's failure to an arithmetic condition and search for it. Derived: A1 fails at prefix `j` iff `n_min(j) + Gamma_j > 2^{N_j}` iff some odd `t` with `0 < t < Gamma_j` has the `3x-1` parity word of the prefix (`-t` is the negative member of the class). MASTER at the seed `-t` gives `Gamma_j = t - t_N 2^{-rho_j} < t` with `t_N = -T^{N_j}(-t) >= 1`, so the condition is impossible. | Failed to refute: A1 is a theorem with margin exactly `t_N` (section (c), step 1). Confirmed by a structurally different computation (iterating `T` on the negative seed, no modular inversion) on 1,138,480 words (every prefix checked): exhaustive `1 <= d,g <= 4`, length `<= 5`, plus 20,000 random words, `1 <= d,g <= 9`, length `<= 40`. |
| A2 | **Push A1 to its boundary.** The nearest misses are the periodic words of `3x-1` cycles: `(2,1)^inf` from `5 -> 7 -> 10 -> 5` (a corner word for every `V >= 1`), the shifted word of 7, and the 17-cycle words. | On `(2,1)^j`: `n_min(j) = 2^{3j} - 5`, `Gamma_j = 5(1 - (8/9)^j) < 5`, `rep = 3^{2j} - 5`, `Phi_j = 2^{3j} - 5 (8/9)^j -> infinity`; the margin never closes. Margin law `Gamma_j = t - t_N 2^{-rho_j} < t` verified on all listed cycle members to 30 blocks. |
| A3 | **Break the ladder or strict monotonicity.** Look for `n_min(j+1) < n_min(j)` or `Phi_{j+1} <= Phi_j`. | Nesting makes `n_min` nondecreasing trivially (min of a superset); `Gamma` increments `2^{-rho_j}(1 - (2/3)^{d_{j+1}}) > 0` re-derived exactly; no violation on the 1.1 M words. |
| A4 | **Break step (1)'s limit.** Bounded along a subsequence versus bounded everywhere; eventually constant `m` in every cylinder. | Elementary and correct: a nondecreasing integer sequence bounded on an infinite index set is bounded everywhere and eventually constant; `m = n_min(j)` for large `j` lies in the `j`-cylinder, hence by nesting in every earlier cylinder. |
| A5 | **Break the forward direction's divergence.** Does a realizer of an NT word really have an unbounded orbit? | Anchor factorization `x_{r_j} + 1 = (m+1) 2^{rho_j} P_j` re-derived as a pure identity (odd step: `x+1 -> (3/2)(x+1)`; even step: `x+1 -> (1/2)(x+1)(1 + 1/(x+1))`), `P_j >= 1` on positive orbits, so `x_{r_j} -> infinity` under NT; unboundedness follows without L325. |
| A6 | **Break the converse (B1).** Check the threshold, the rep identification, and the bound. | Past `2^{N_J} > (n+1) P_inf`, `x_{r_j} + 1 < 3^{D_j}` and MASTER gives `x_{r_j} == c_j 2^{-N_j} mod 3^{D_j}` with `1 <= x_{r_j} <= 3^{D_j} - 1`, so `rep = x_{r_j}` and `Phi_j = (n+1) P_j - 2^{-rho_j} < (n+1) P_inf`; strict monotonicity extends the bound to all `j`. Correct. |
| A7 | **Break the forced package composition.** Re-derive finite bank, NT, and convergent ledger on every divergent orbit from the cited premises at their own standing. | Finite bank: per hop the even-step bank factor telescopes to `1 + (2^g - 1)/(3^d m)`, exactly L379's `f`, and `f < 1 + 1/x'`, so `log P_inf <= sum 1/x'` over anchors, finite by L683 (tier 2). NT and convergent ledger then follow from the factorization and L683 as in section (c). The composition uses no more than the cited statements say (one imprecise citation; finding 4). |
| A8 | **Convention drift in the equivalence.** `H2_V` on orbits versus `H2_V`-word; `Div` and even seeds; `rep` at residue 0; `cofinally`; `V = 0`. | `3` never divides `c_j` (`c_j == -2^{N_{j-1}+d_j} mod 3`), so residue 0 never occurs and `c_j` is odd (class 0 mod `2^{N_j}` never occurs). Even seeds and the `H2_V` reading are convention gaps that do not touch emptiness (findings 2, 3). Corner words exist for every `V >= 0`, so neither side is vacuous. |
| A9 | **Circularity / 2-adic transport.** Does either direction assume the conclusion, or pass from the shift to the integers illegitimately? | No: the forward direction manufactures an honest integer realizer from the ladder; the converse works on an actual integer orbit; A1's proof uses negative integers as integers, not 2-adic limits. |
| A10 | **Evidence program.** Run the documented line verbatim; check what each leg tests, whether it could pass with the claim false, and plant controls. | `python3 collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/main.py` from the repo root: exit 0, 0.23 s, five `[PASS]` lines, `PASS: all L647 checks green`; every pinned count matched (28,602; 4,096; 206; 147/140; 17/17; 38). Planted controls below. |

**Planted controls** (scratch copies of `main.py`, one edit each, run from the
repo root; the frozen file was not touched):

| Control | Edit | Result |
| --- | --- | --- |
| P1 | deposit letter `3^d - 2^d` -> `3^d - 2^{d+1}` by default | caught: `FAIL E1-positivity` |
| P4 | Gamma increment law with `2^{d-1}` | caught: `FAIL E1-gamma` |
| P6 | even-step bank factor `(x+2)/(x+1)` -> `(x+1)/x` | caught: `FAIL E4-factorization` |
| P7 | `rep` as the symmetric representative in `(-3^D/2, 3^D/2]` | caught: `FAIL E1-a1` (rep -1 vs n_min 5 on word (1,2)) |
| P8 | carry bump `+2` by default | caught: `FAIL E1-gamma` |
| P9 | `Phi = rep 3^D/2^N` (rho sign flipped) | caught: `FAIL E1-phi` |
| P2 | `rep` returns the least nonnegative representative | not caught; behaviour-preserving because residue 0 never occurs (`3` never divides `c_j`) |
| P3 | `cylinder_min` returns the least nonnegative member | not caught; behaviour-preserving because `c_j` is odd so class 0 never occurs |
| P5 | B1 threshold `<` -> `<=` | not caught; no sampled block has `(n+1) P_j = 2^{N_j}` exactly, counts unchanged |
| P10, P11 | weakened checks (`M > 2n`; drop `P >= 1`) | not caught, as expected for a weakened check; uninformative |

Every leg that carries a mathematical identity has a named failing input (P1,
P4, P6, P7, P8, P9 and the author's own E5 controls). The three uncaught
value-preserving edits are dead branches, not wrong checks. The gate reads no
caches; every quantity is recomputed at run time in exact arithmetic. What the
gate cannot do, and says it cannot do, is test the equivalence itself: the
claim's content lives at infinity (infinite words, unbounded orbits), so the
gate would pass whether or not the equivalence holds; it protects the finite
identities the proof rides.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** The one i.o./eventually
  passage is proved by strict monotonicity, re-derived.
- induction presupposing termination: **not present.**
- probabilistic or averaging heuristics as proof: **not present.**
- circular use of a statement equivalent to the claim: **not present** (A9).
- exceptional sets dropped from density arguments: **not applicable** (no
  density argument).
- finite verification cited as more than base-case coverage: **not present.**
  E2's "NT at this horizon" and the Thue-Morse ledger `< 8` are labelled as
  finite calibration in both the evidence page and the program; the statement
  makes no finite-to-infinite inference.
- convergence of a relaxed or averaged system standing in for the actual
  objects: **not present**; the objects are integer `T`-orbits and exact
  integer words.

Named patterns:

- Model-class transport instead of entailment: **not applicable.**
- Uniformity over an infinite family from finitely many instances: **pass.**
  "Uniform in `V`" is structural (`H2_V` is carried identically on both
  sides), not sampled.
- Extremal claims in the claim's own units: **pass.** The bound
  `Phi_j < (n+1) P_inf` is checked in exact rationals (E4) and re-derived.
- Consequence sentences as claim surfaces: **pass.** "so liminf = lim",
  "under NT that realizer diverges", "a fortiori a corner word" each attacked
  separately (A3, A5, A8).
- Carry hypotheses actually used: **pass**, with finding 1: A1 and B1 are
  used and are stated in the bank; their proofs are not in the frozen bytes
  (A1 points to an excluded page), and this report supplies them.
- A composition inherits its unproved premises: **pass after re-derivation**
  (A7); the forced package follows from L683, L379's `f`, and the identity.
- Reproducibility notes are claims: **pass.** The rerun line, "five `[PASS]`
  lines", "under a second", and every pinned count reproduced.
- Verifier quotations are claims: **cannot be checked from the read set.**
  The evidence folder has no `verify/`, so no frozen report or independent leg
  exists at `bfff36c3` against which a card sentence about a prior ruling
  could be checked (finding 6). Not a mathematical defect; for the grader.
- Verdict words spelled in full: **pass** (the card writes
  "refutation-failed" in full).
- Certified-bracket functions fail loudly: **not applicable** (exact
  integer/Fraction arithmetic, no iteration caps).
- A harness leg with no failing input is decoration: **pass** (planted
  controls above; author's E5).
- A gate that reads caches: **pass**; nothing is cached.
- Collatz-specific: 2-adic conjugacy misuse: **pass** (A9). The cylinder is
  identified with a residue class through L10(a'), an integer statement; the
  realizer is an integer; A1's negative seed is an integer.

Neighbouring disciplines: no statistical inference occurs; each finite check's
coverage is matched to what it claims (the evidence page states its scope).

## (c) Weakest steps, re-derived

**1. A1 (storage identity), the step every other step rides.** Fix a prefix
with `j >= 1`. The cylinder is one class mod `2^{N_j}` (L10(a'): a `T`-word of
`N_j` steps ending in an even step is a no-`11` `C`-word spanning
`t = N_j` `T`-steps). MASTER, `2^{N_j} T^{N_j}(n) = 3^{D_j} n + c_j`, holds for
every seed following the prefix (induction on steps: an odd step at time `k`
sends `2^k x = 3^a n + c` to `2^{k+1} x' = 3^{a+1} n + 3c + 2^k`, an even step
leaves the right side fixed), so the cylinder equals
`{n : 2^{N_j} | 3^{D_j} n + c_j}` (two classes mod `2^{N_j}`, one inside the
other). `c_j` is odd (`c_1 = 3^{d_1} - 2^{d_1}`; the recursion adds an even
number to `3^d c_j`), so `n_min(j) <= 2^{N_j} - 1` and
`-t := n_min(j) - 2^{N_j} <= -1` is the largest negative member of the class.
The parity of a seed's first `N_j` `T`-steps depends only on its class, so
`-t` follows the prefix as an integer. `T` maps `Z_{<0}` to `Z_{<0}` (odd
`x <= -1` gives `(3x+1)/2 <= -1`, even `x <= -2` gives `x/2 <= -1`), so
`T^{N_j}(-t) = -t_N` with `t_N >= 1`. MASTER at both seeds:
`X := (3^{D_j} n_min(j) + c_j)/2^{N_j} = -t_N + 3^{D_j}(n_min(j) + t)/2^{N_j} = 3^{D_j} - t_N`.
Hence `1 <= X <= 3^{D_j} - 1`, `X == c_j 2^{-N_j} (mod 3^{D_j})`, so
`X = rep_{3^{D_j}}(c_j 2^{-N_j})`, which is A1, with
`Phi_j = X 2^{N_j}/3^{D_j} = n_min(j) + Gamma_j` and `Gamma_j = c_j/3^{D_j} > 0`.
Equivalently `Gamma_j = t - t_N 2^{-rho_j} < t`: the margin of A1 is exactly
`t_N`, never zero. This is unconditional for every block-word prefix with
`j >= 1`; the "boundary case" the proof defers to an excluded page is the
`3x-1` cycle words, where `t_N` cycles through the cycle values and
`Gamma_j -> t` from below (attack A2).

**2. The forced package on every unbounded positive orbit.** (i) Anchor
factorization: for odd `x`, `T(x) + 1 = (3/2)(x+1)`; for even `x`,
`T(x) + 1 = (1/2)(x+1)(1 + 1/(x+1))`; composing over `N_j` steps with `D_j`
odd steps gives `x_{r_j} + 1 = (n+1) 2^{rho_j} P_j`,
`P_j = prod_{even steps i <= N_j} (1 + 1/(x_i + 1))`, exact, `P_j` strictly
increasing with each block (`g_j >= 1`). (ii) Finite bank: within one hop from
odd anchor `x = 2^d m - 1` the even steps start at `3^d m - 1` and the bank
factors telescope to `(3^d m - 1 + 2^g)/(3^d m) = 1 + (2^g - 1)/(3^d m)`,
which is L379's `f`, and L379's bracket gives `f < 1 + 1/x'` with `x'` the next
anchor; so `log P_inf <= sum_{anchors} 1/x' <= sum_{odd points} 1/x_p`, finite
on every divergent orbit by L683 (FLOOR). (iii) NT: `x_{r_j} -> infinity` on an
unbounded orbit (L325(a): unbounded iff the odd points tend to infinity; the
anchors are odd points), so `2^{rho_j} = (x_{r_j}+1)/((n+1) P_j) >= (x_{r_j}+1)/((n+1) P_inf) -> infinity`.
(iv) Convergent ledger: `2^{-rho_j} = (n+1) P_j/(x_{r_j}+1) <= (n+1) P_inf/(x_{r_j}+1)`,
summable over `j` by L683. The package therefore rests on L683 (tier 2),
L379's `f`-bracket (tier 1), L325(a) (tier 1), and the identity.

**3. Step (1): bounded infinitely often to one realizer.** By step 1,
`Phi_j <= B` gives `n_min(j) < B`. Nesting (`(j+1)`-cylinder inside the
`j`-cylinder) makes `n_min` nondecreasing. A nondecreasing integer sequence
bounded on an infinite index set is bounded everywhere (each index has a
later bounded index) and takes finitely many values, so it is eventually a
constant `m >= 1`. For large `j`, `m = n_min(j)` lies in the `j`-cylinder,
hence in every earlier cylinder by nesting; so `m`'s first `N_j` parities are
the word's for every `j`: `m` follows the whole word. Strict monotonicity
(`Gamma` strictly increasing, `n_min` nondecreasing) is what removes the
i.o./eventually slack; NT is not needed for that sentence.

## (d) Strongest attack

The strongest attack was on A1 (attacks A1 and A2). If A1 failed at a prefix,
then `rep 2^{N_j} = 3^{D_j}(n_min(j) - 2^{N_j}) + c_j` and
`Phi_j = n_min(j) + Gamma_j - 2^{N_j}`, a number in `(0, Gamma_j)` that bounds
nothing. On a corner word `Gamma_j` converges (`Gamma_{j+1} - Gamma_j < 2^{-rho_j}`,
summable), so a corner word with infinitely many A1 failures would keep
`Phi_j` bounded along a subsequence with `n_min(j)` free to run to infinity:
mechanism (a) and step (1) would collapse, the word law's right side would be
false with no realizer, and the equivalence would rest on the unknown status
of the kill set. The attack reduces (section (c), step 1) to finding an odd
`t` with `0 < t < Gamma_j` whose `3x-1` orbit has the prefix's parity word.
MASTER at `-t` forces `Gamma_j = t - t_N 2^{-rho_j} < t`, so no such `t`
exists; the attack is impossible, not merely unobserved. The near-misses are
exactly the `3x-1` cycle words, where `Gamma_j -> t` from below and the margin
is the cycle value `t_N`; on the plus lane these words have
`n_min(j) = 2^{N_j} - t -> infinity` and `Phi_j -> infinity`, consistent with
the claim. Computational confirmation: 1,138,480 words (every prefix) by the negative-seed
route (iterating `T`, no modular inversion), and the `(2,1)^60` display.

## Findings

1. **A1 is carried as a "tier-0 candidate" with its proof outside the frozen
   subject.** Severity: low. Load-bearing: yes (every step rides A1), but
   discharged. The statement labels A1 a tier-0 candidate and the proof
   defers its boundary case to "the route page's fences", an excluded page;
   the frozen bytes therefore do not prove a lemma every step uses. This
   report proves A1 unconditionally for every block-word prefix with `j >= 1`
   (section (c), step 1), so the conclusion is unconditional and the label
   understates A1. Recommended repair: move the negative-seed proof into
   `_proof.md` and drop the "candidate" label; no change to the statement's
   truth.
2. **Even seeds in the kill set have no block word from time 0.** Severity:
   low. Load-bearing: no. The conventions read the block word from an odd
   seed (`d_1 >= 1` first) and the anchor factorization from the seed `n`; an
   unbounded orbit with an even seed is in the kill set only through its first
   odd point, whose word has the same NT, ledger-convergence, `H2_V` (cofinal)
   and Div properties. Emptiness is unaffected; the statement could say the
   kill set is read at odd seeds.
3. **`H2_V` on orbits is defined only through the word form.** Severity: low.
   Load-bearing: no under the statement's own conventions. The kill set writes
   `H2_V` and the corner word writes `H2_V`-word; the statement defines only
   the latter, and the rendering note says neither direction consumes `H2`.
   Under that reading step (4)'s "a fortiori (L577(C)/the freeze's transfer)"
   is a triviality and the citation is unnecessary. If a reader took the kill
   set's `H2_V` to be the corpus's orbit-level `H2` (a clearance statement),
   the frozen bytes would contain no transfer lemma; the statement should say
   explicitly that `H2_V` on an orbit means its block word is `H2_V`.
4. **Imprecise citation for the finite bank.** Severity: low. Load-bearing:
   no. The bank's finiteness is credited to "L379's f-bracket and L325"; L325's
   product `P_p = prod (1 + 1/(3 x_j))` over odd points is a different object
   from the even-step bank. The finite bank follows from L379's `f`-bracket
   and L683's full-orbit reciprocal convergence (section (c), step 2); L325 is
   needed only for (a), unbounded iff odd points tend to infinity. Nothing
   beyond the cited statements is used.
5. **L683's tier is understated in the statement.** Severity: cosmetic.
   Load-bearing: no. The statement says "L683 FLOOR, tier 1"; `standing.md` at
   `bfff36c3` records tier 2.
6. **No independent verification record under `evidence/`.** Severity: for
   the grader, not mathematical. Load-bearing: no for the mathematics. The
   `evidence/` folder holds only `_index.md` and `main.py`; there is no
   `verify/` with a frozen report, independent legs or grader judgment at
   `bfff36c3`, while `standing.md` records L647 at tier 1. Whatever prior
   ruling the card describes cannot be checked from the read set; the present
   report is a complete whole-claim review at the frozen revision that the
   grader can file.
7. **Evidence gate: three dead guards.** Severity: none. Load-bearing: no.
   `rep3`'s `else threeD` branch and `cylinder_min`'s `if a else M` branch can
   never fire for `j >= 1` (`3` never divides `c_j`; `c_j` is odd), and the
   B1 threshold's strictness is never exercised on the sample. They are
   harmless and correct; they are not tautological legs.

No finding refutes the statement or breaks a load-bearing step.

## (e) Dependency standing

Ledger read: `collatz/standing.md` at the frozen revision `bfff36c3`, which is
also the checkout in front of the reviewer; no later live ledger was available
to this session, so the frozen and live readings coincide here. The only
`stale` marks in the table are on L302 and L303, neither cited.

| Premise | Clause consumed | Status / tier at `bfff36c3` | Used more than stated? |
| --- | --- | --- | --- |
| L10 | (a') one residue class mod `2^t` per finite `T`-prefix (cylinders) | proved / 1 | No |
| L115 | (i) one class mod `2^k` per word (redundant with L10(a')) | proved / 1 | No |
| L325 | (a) unbounded iff odd points tend to infinity | proved / 1 | No (finding 4: (c) is cited but not needed) |
| L379 | Theorem U's per-hop factor `f = 1 + (2^v - 1)/(3^d m) < 1 + 1/x'` | proved / 1 | No |
| L577 | (D) block stream is Theorem U's stream; (C) one-block recursion | proved / 1 | No (both are identifications; (C) is not needed under the word reading of `H2_V`) |
| L683 | FLOOR: full-orbit reciprocal sum converges on every divergent orbit | proved / 2 | No |

Every load-bearing premise stands at tier at least 1 with no stale mark. The
in-statement mechanisms A1 and B1 and the forced package are not ledger rows;
they were re-derived here from the premises above (section (c)). The
consumed-row list derived from the frozen statement and proof (L10, L115,
L325, L379, L577, L683) equals the card's `depends_on`; L528 and L34 appear
only as non-consumed mentions. No assignment defect of an omitted row.

## Verdict

**refutation-failed.** The frozen statement of L647 and its proof survive the
commissioned attacks. The one load-bearing lemma whose proof the frozen bytes
defer elsewhere (A1) is proved unconditionally in this report; the remaining
findings are convention clarity, citation precision, a tier label, and a
record gap, none of which defeats a step or the statement.

## Limitations

- The equivalence itself concerns infinite words and unbounded orbits, so no
  computation can test it; this review's confidence rests on the
  re-derivations in (c) and (d), with computation used only to attack the
  finite mechanisms (A1, ladder, monotonicity, the boundary word).
- The forced package was re-derived from the cited statements as read in
  their `statement:` fields only; the bodies and proofs of L10, L115, L325,
  L379, L577 and L683 were not read, per the assignment.
- The reviewer could not write under the frozen worktree; the independent
  legs live in scratch and are reproduced in the appendix rather than filed
  under `evidence/verify/`.
- The read set did not include a later live ledger; dependency standing is
  read at `bfff36c3` only, and the grader should re-check the six rows at
  filing.
- Finding 3 depends on the statement's in-statement convention for `H2_V`;
  the reviewer did not read L528 or the route page and cannot say how the
  corpus defines orbit-level `H2` elsewhere.

## Independence

- **Separation from authorship:** fresh-context session, Claude Fable 5.1;
  no part of the subject, its route, or its evidence was authored or
  discussed by this session before or during the review.
- **Allowed material actually read:** exactly the paths listed in the Subject
  block. Premise cards were read as `statement:` fields only, extracted
  mechanically; `standing.md` was read for the header, the seven rows and a
  `stale` grep.
- **Exposure disclosure:** the L647 card `_index.md` was read as a whole file,
  which included its standing prose, significance paragraph and roadmap
  beyond the "statement and conventions" the assignment allowed. That prose
  describes a prior verification's attack list and quotes its ruling. The
  attacks in this report were formed from the statement, the proof and the
  reviewer's own derivation (the negative-seed proof of A1, the margin law
  `Gamma_j = t - t_N 2^{-rho_j}`, the boundary-word display, the forced-package
  re-derivation and the planted controls appear nowhere in that prose), but
  the grader should weigh this exposure in deciding whether the report
  qualifies as blind.
- **Excluded material:** no research or route page, no other review or grade,
  no other claim's `evidence/verify/`, no Lean, no `lemmas.md`; no broad tree
  search was run (the only listing was `ls -R` of the subject's own
  `evidence/` folder).
- **Frozen subject unchanged:** `git rev-parse HEAD` returned
  `bfff36c3bffca05fbbd2ce2c3a55be927619ebd1` at the start and the end;
  `git status --short` was empty both times; nothing under the worktree or
  the main checkout was created, edited or deleted. All scratch work is under
  this report's `collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/` folder.
- **Communication:** no messages were sent or received during the review; no
  delegation to other agents; no questions were raised on any channel.

## Appendix: reviewer legs (source)

### `legs/leg_negative_seed.py`

```python
#!/usr/bin/env python3
"""Reviewer leg (structurally different from the author's E1): A1 via the
negative seed of the cylinder.

Route: the least positive member n_min(j) of the j-prefix cylinder and the
largest negative member -t = n_min(j) - 2^{N_j} share the class. Following
the word for N_j steps from -t under T (T maps Z_{<0} into Z_{<0}) gives
T^{N_j}(-t) = -t_N with t_N >= 1, and MASTER at both seeds gives
   X := (3^{D_j} n_min + c_j)/2^{N_j} = T^{N_j}(-t) + 3^{D_j} = 3^{D_j} - t_N,
so X lies in [1, 3^{D_j} - 1] and equals the least positive representative
of c_j 2^{-N_j} mod 3^{D_j}: A1 with margin exactly t_N. The leg computes
X by ITERATING T on the negative seed (not by modular inversion), and
compares with rep computed by modular inversion, on: every (d,g) word with
1 <= d,g <= 4 and length <= 5 (exhaustive), plus 20,000 random words with
1 <= d,g <= 9 and length up to 40. Exit 0 = every prefix agrees.
"""
import random
import sys
from fractions import Fraction
from itertools import product


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def prefix_rows(word):
    c = D = N = 0
    for d, g in word:
        c = 3**d * c + (1 << N) * (3**d - 2**d)
        D += d
        N += d + g
        yield 3**D, 1 << N, c, D, N


def rep_modinv(c, N, q):
    r = (c * pow(pow(2, N, q), -1, q)) % q
    return r if r else q


def follows(seed, word):
    """Does seed's T-parity vector match the word's letters?"""
    x = seed
    for d, g in word:
        for _ in range(d):
            if x % 2 == 0:
                return False
            x = T(x)
        for _ in range(g):
            if x % 2 != 0:
                return False
            x = T(x)
    return True


def check_word(word):
    rows = list(prefix_rows(word))
    phi_prev = None
    nmin_prev = None
    for j, (q, M, c, D, N) in enumerate(rows, 1):
        pre = word[:j]
        # n_min by modular arithmetic (author-style) ...
        nmin = (-c * pow(q, -1, M)) % M or M
        if nmin == M:
            return f"class 0 mod 2^N at {pre}"
        # ... and its negative partner, followed by ITERATING T.
        t = M - nmin
        if not follows(-t, pre) or not follows(nmin, pre):
            return f"cylinder identification fails at {pre}"
        y = -t
        for _ in range(N):
            y = T(y)
        if y >= 0:
            return f"negative seed left Z_<0 at {pre}"
        X_iter = y + q                     # = 3^D - t_N
        X_master = (q * nmin + c) // M
        if (q * nmin + c) % M or X_iter != X_master:
            return f"MASTER/negative-seed mismatch at {pre}"
        if not (1 <= X_iter <= q - 1):
            return f"A1 margin fails at {pre}: X={X_iter}, 3^D={q}"
        if X_iter != rep_modinv(c, N, q):
            return f"rep mismatch at {pre}"
        phi = Fraction(X_iter * M, q)
        if phi != nmin + Fraction(c, q):
            return f"Phi decomposition fails at {pre}"
        if nmin_prev is not None and nmin < nmin_prev:
            return f"ladder decreases at {pre}"
        if phi_prev is not None and phi <= phi_prev:
            return f"Phi not strictly increasing at {pre}"
        nmin_prev, phi_prev = nmin, phi
    return None


def main():
    n_words = 0
    for L in range(1, 6):
        for word in product(product(range(1, 5), range(1, 5)), repeat=L):
            err = check_word(word)
            if err:
                print("FAIL", err)
                sys.exit(1)
            n_words += 1
    rng = random.Random(647)
    for _ in range(20000):
        L = rng.randint(1, 40)
        word = tuple((rng.randint(1, 9), rng.randint(1, 9)) for _ in range(L))
        err = check_word(word)
        if err:
            print("FAIL", err)
            sys.exit(1)
        n_words += 1
    print(f"PASS negative-seed A1 leg: {n_words} words, every prefix in [1, 3^D - 1] with X = 3^D - t_N")


if __name__ == "__main__":
    main()
```

### `legs/leg_boundary_word.py`

```python
#!/usr/bin/env python3
"""Reviewer leg: the boundary word (2,1)^inf (the 3x-1 cycle 5->7->10->5
read on the plus lane) is a corner word for every V >= 1; on it the A1
margin is exactly t_N in {5,7} (never zero), n_min(j) = 2^{3j} - 5,
Gamma_j = 5(1 - (8/9)^j) < 5, Phi_j = 2^{3j} - 5 (8/9)^j -> infinity, and
NT + convergent ledger + H2_V hold. Also checks the words of the other
3x-1 cycle members (7 -> 10 -> 5 and the 17-cycle) for the same margin law
Gamma_j = t - t_N 2^{-rho_j} < t. Exit 0 = all displayed identities hold.
"""
import sys
from fractions import Fraction


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def block_word_of_negative(t, blocks):
    """Block word read off the T-orbit of -t (t odd), first `blocks` blocks."""
    x = -t
    word = []
    for _ in range(blocks):
        d = 0
        while x % 2:
            x = T(x); d += 1
        g = 0
        while x % 2 == 0:
            x = T(x); g += 1
        word.append((d, g))
    return word


def rows(word):
    c = D = N = 0
    for d, g in word:
        c = 3**d * c + (1 << N) * (3**d - 2**d)
        D += d
        N += d + g
        yield 3**D, 1 << N, c, D, N


def main():
    J = 60
    word = block_word_of_negative(5, J)
    if word != [(2, 1)] * J:
        print("FAIL word of -5 is not (2,1)^J"); sys.exit(1)
    ledger = Fraction(0)
    for j, (q, M, c, D, N) in enumerate(rows(word), 1):
        nmin = (-c * pow(q, -1, M)) % M
        gamma = Fraction(c, q)
        r = (c * pow(pow(2, N, q), -1, q)) % q or q
        phi = Fraction(r * M, q)
        rho_inv = Fraction(M, q)
        ledger += rho_inv
        if nmin != M - 5:
            print(f"FAIL n_min at j={j}: {nmin} != 2^N - 5"); sys.exit(1)
        if gamma != 5 * (1 - Fraction(8, 9) ** j):
            print(f"FAIL Gamma at j={j}"); sys.exit(1)
        if not gamma < 5:
            print(f"FAIL Gamma >= 5 at j={j}"); sys.exit(1)
        if phi != M - 5 * Fraction(8, 9) ** j:
            print(f"FAIL Phi at j={j}"); sys.exit(1)
        if r != q - 5:
            print(f"FAIL A1 margin at j={j}: rep {r} != 3^D - 5"); sys.exit(1)
        if not (3 * 2 <= 2 * 1 + 5 * 1):
            print("FAIL H2_1"); sys.exit(1)
    if not (ledger < 9 and Fraction(9, 8) ** J > 1000):
        print("FAIL corner-word calibration"); sys.exit(1)
    # margin law on the other 3x-1 cycle members.
    for t in (7, 17, 25, 37, 55, 41, 61, 91):
        word = block_word_of_negative(t, 30)
        x = -t
        for (q, M, c, D, N) in rows(word):
            y = -t
            for _ in range(N):
                y = T(y)
            tN = -y
            if Fraction(c, q) != t - tN * Fraction(M, q):
                print(f"FAIL margin law for t={t}"); sys.exit(1)
            if not Fraction(c, q) < t:
                print(f"FAIL Gamma >= t for t={t}"); sys.exit(1)
    print("PASS boundary-word leg: (2,1)^60 is a corner word with Phi_j = 2^{3j} - 5(8/9)^j, A1 margin 5; margin law Gamma_j = t - t_N 2^{-rho_j} < t on all 3x-1 cycle members")


if __name__ == "__main__":
    main()
```

### Planted controls

Each control is the frozen `main.py` with one `sed` edit, run from the repo
root; the edits are those listed in the planted-controls table above (P1
`deposit_shift=1` default; P2 `return r`; P3 `return a`; P4 `2**(d-1)` in the
Gamma law; P5 `<=` at the B1 threshold; P6 `Fraction(x + 1, x)` bank factor;
P7 symmetric `rep`; P8 `carry_bump=2` default; P9 `Fraction(r * q, M)` for
`phi` in `ladder_walk`; P10 `M > 2 * n`; P11 drop `P < 1`).
