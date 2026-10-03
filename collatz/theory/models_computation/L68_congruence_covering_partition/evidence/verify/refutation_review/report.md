---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/report
title: L68 refutation-charge whole-claim review (frozen on 2026-09-18)
desc: |
  Refutation-charge whole-claim review of L68 as of 2026-09-18 by a
  fresh-context session: twelve attacks with runnable exact-arithmetic
  legs; verdict refuted-as-stated on the (3, -1) piece-inventory clause
  with the exact witness level 3, class 5 mod 8, U = 4, every other clause
  surviving; seven findings.
tags: []
sources: []
created: 2026-09-18T21:10:00Z
updated: 2026-09-18T22:10:39Z
---

# L68 refutation-charge whole-claim review (frozen on 2026-09-18)

***

Verdict: **refuted-as-stated** (one clause of the frozen statement, the
(3, -1) piece inventory, is false under the statement's own description of
what it counts; every other clause survived the attacks below). Details in
"Verdict".

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts: I
  am not the author and had no part in constructing L68; this session was
  given only the assignment text, the frozen extraction, the shared
  `tools/` package and the two law pages; no messages were received and no
  work was delegated.
- Frozen subject: the paths named below as of 2026-09-18 (read in a
  read-only worktree of the repository as it stood on that date).
- Extraction folder read (all of it, nothing else under the corpus): a
  frozen extraction folder in scratch, not filed, holding these files:
  - `statement.md` -- the `statement:` field of the L68 card with the card's
    Conventions paragraph (no Scope paragraph exists), frozen on 2026-09-18;
    repository path as the extraction names it: the card
    `theory/models_computation/L68_congruence_covering_partition/_index.md`
    under the `collatz/` corpus root (card file itself not opened).
  - `_proof.md` -- page name
    `theory/models_computation/L68_congruence_covering_partition/_proof`.
  - `evidence/_index.md`, `evidence/main.py`, `evidence/util/dfa.py`,
    `evidence/util/ndk.py` -- page name
    `theory/models_computation/L68_congruence_covering_partition/evidence`
    (the index with one paragraph about `verify/` removed; `verify/` itself
    excluded from the subject).
  - `premises/L20_statement.md`, `premises/L21_statement.md` -- statement
    fields of `theory/models_computation/L20_dk_exactly_regular/_index.md`
    and `theory/models_computation/L21_fixed_level_obstruction/_index.md`,
    with their tiers.
  - `standing_rows.md` -- the L20 and L21 rows of `collatz/standing.md` as
    of 2026-09-18.
- Also read, in the read-only worktree: `wiki/verification.md` (whole page),
  `wiki/anatomy.md` section "Tiers" (lines 280-322), `tools/__init__.py`,
  `tools/core/__init__.py`, `tools/core/harness.py`, `tools/core/maps.py`
  (the modules the evidence imports: `Checker`, `evidence_parser`, `t_step`).
- Not read: the L68 card file, any other card, research pages, any
  `evidence/verify/` folder, any review or grade, the ledger; no tree
  search was run.
- Exact claim scope and convention: see (a) below. Map T_{m,b}: x/2 on even
  x, (mx + b)/2 on odd x; rigs (3, +1), (3, -1), (5, +1); classes c mod 2^k
  encoded as exactly-k-letter LSB-first residue words with all 2^k words in
  the domain; automaton sizes count states of the minimal complete DFA, dead
  sink included; every per-k statement is finite data at the stated horizon.
- Reviewer code and rerun instructions: all filed flat in this record
  folder, `evidence/verify/refutation_review/`, in place of the
  reviewer's scratch work folder (Python 3.13, numpy 2.5.1 for `brute.py`
  only; exact integer arithmetic throughout; outputs saved beside each
  script as `*_out.txt`):
  - `brute.py --minus22` -- per-residue direct-orbit classification of all
    2^22 residues (m = 3, both signs) and 2^12 (m = 5); N(k), g(j), P2, P3,
    ND_k sets, minimal-DFA sizes by Nerode residual sets, DC1/DC2, the
    1 mod 4 probe. ~1.3 s.
  - `dp40.py` -- parity-word DP to k = 40 written from the definition
    (floor alpha_j = least a with m^a >= 2^j). <0.1 s.
  - `layer2.py` -- first-dip lo sweep by direct orbit (m = 3 to 18, m = 5
    to 12), attainers vs fixed points, ray semantics on members, all-class
    rho sign, the 80 mod 128 example, (3, -1) pieces (1,755 / 401 / first
    witness), piece semantics, negative members. ~0.4 s.
  - `pieces_probe.py`, `pieces_members.py`,
    `pieces_bruteforce_members.py` -- what the piece inventory counts
    (1,767 / 1,755 / 48 / 0), member-side brute force over n < 2^16. <1 s.
  - `affine_check.py` -- affine identity and rho recurrence on Z against
    direct orbits, 20,000 seeded trials over five (m, b) pairs.
  - `mut/run_mutations.py <extraction>/evidence` -- nine mutation probes on
    copies of the frozen evidence (filed under `mut/` as unified diffs
    against the frozen `evidence/util/ndk.py`, with the runner).
- Author evidence rerun (verbatim line):
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py --quick`
  -> exit 0, `ALL CHECKS PASS (38 checks)`, 0.16 s. Without `--quick`:
  exit 0, `ALL CHECKS PASS (39 checks)`, 0.42 s (transcript saved as
  `full_run.txt`). No cache is read; every leg recomputes. The extra
  full-mode check is the DP N3(40) leg.

## Independence

Fresh context: this session had no prior exposure to L68 or its authors'
working material. Allowed material: the extraction folder, the shared
`tools/` package, `wiki/verification.md`, `wiki/anatomy.md` "Tiers". All of
it was read, nothing else in the corpus was opened, and no search over the
tree was made. The frozen subject stayed unchanged: the worktree held the
repository as it stood on 2026-09-18 and the extraction files are what was
read. No excluded communication reached this session; the only input was
the assignment text. No delegation.

## (a) Restatement

Fix T = T_{m,b} (x/2 on even x, (mx + b)/2 on odd x) with (m, b) among
(3, +1), (3, -1), (5, +1). A class c mod 2^j has a well-defined odd-step
count a_j because the first j parities are class invariants (affine identity
T^j(c + t 2^j) = T^j(c) + t m^{a_j}). It drift-dips at level j iff
2^j > m^{a_j}; first-dips at its least dip level; is never-dipped through k
iff no level j <= k dips. Classes mod 2^k are encoded as exactly k LSB-first
bits (leading zeros kept; all 2^k words in the domain). Horizons: k <= 22
for (3, +1), k <= 12 for the other two rigs. Per rig and per k in range the
following are machine-certified:

- P1: the residues mod 2^k are partitioned by the first-dip classes at
  levels j <= k together with ND_k, and these families are presented as
  fixed-length automata.
- P2: sum_{j <= k} g(j) 2^{k-j} + N(k) = 2^k exactly.
- P3: {j <= k : g(j) > 0} equals the staircase
  {j : some a >= 0 has 2^{j-1} <= m^a < 2^j} (finite data).
- P4: N(k), g(j) agree with a lattice DP over (level, odd-step count); for
  m = 3 the DP runs to k = 40 and reproduces the recorded table, in
  particular N3(19..22) = 14,990 / 27,328 / 46,611 / 93,222 and
  N3(40) = 6,402,835,000; the minimal complete-DFA sizes of ND_k for m = 3,
  k = 1..22, are exactly 3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40, 74, 111,
  112, 220, 322, 323, 582, 583, 1117, 1581, 1582.

Layer 2: with T^j(n) = (m^{a_j} n + rho_j)/2^j on the class, for b = +1
every rho_j >= 0, so the dip set of a drift-dipped class at its level is a
ray {n in class : n >= threshold}; for each FIRST-DIP class at its first-dip
level the folded threshold lo(c) satisfies lo(c) <= 1 with max exactly 1
(m = 3 to k <= 18, m = 5 to k <= 12), the maximum attained exactly by the
classes whose representative is a T^j fixed point. For (3, -1), ray
covering fails on finite pieces (levels with 2^j < m^{a_j} and rho_j < 0,
where exactly the members 1 <= n <= U dip): exactly 1,755 level-(j <= 12)
piece entries, the first at level 3, class 2 mod 8, U = 9. Layer 1 has
identical NUMERICS for (3, +1) and (3, -1) at k <= 12 (g, N, staircase
occupancy, minimal automaton sizes) but different SETS from k = 2 on (the
witness 1 mod 4; ND_2 = {'11'} vs {'10'}; per-residue classification differs
on exactly 2 / 4 / 2048 residues at k = 2 / 3 / 12). The numeric invariance
is attributed to the class/parity-word bijection (L21). Nothing is
quantified over unbounded k.

## Attacks run (each named, with outcome)

1. **Evidence rerun, quick and full.** Both exit 0 (38 / 39 checks). The
   statement's horizons (22 / 12 / 12; lo to 18; 1,755 pieces; 2048 diff at
   k = 12; N3(40)) are exercised only by the full run, which I ran. Outcome:
   reproducibility notes hold.
2. **Structurally disjoint layer-1 reproduction (`brute.py`).** Every
   residue c < 2^22 (m = 3, both signs) and c < 2^12 (m = 5) is simulated
   directly for K steps in numpy int64 (exact; max value ~3^22), recording
   its least dip level. No trie, no affine bookkeeping, no hash-consing.
   Outcome: N3(1..22) = 1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367,
   734, 1295, 2114, 4228, 7495, 14990, 27328, 46611, 93222; g3(j) = 1, 1, 0,
   1, 2, 0, 3, 7, 0, 12, 0, 30, 85, 0, 173, 476, 0, 961, 0, 2652, 8045, 0;
   P2 holds at every k; occupied levels = staircase {1, 2, 4, 5, 7, 8, 10,
   12, 13, 15, 16, 18, 20, 21}; N5(1..12) = 1, 2, 3, 6, 10, 20, 35, 70, 140,
   266, 532, 1008 with staircase {1, 3, 5, 7, 10, 12}. All agree with the
   statement and the evidence constants.
3. **Minimal automaton sizes by Nerode residuals (`brute.py`).** For each
   k, ND_k as a residue set; a depth-j prefix is c mod 2^j and its residual
   is the set of suffixes s with c + s 2^j in ND_k; distinct (depth,
   residual) pairs plus one dead sink. Hand check: k = 1 gives {L, {eps},
   dead} = 3; k = 2 (ND_2 = {'11'}) gives 4. Outcome: exactly the stated 22
   values for (3, +1); identical values for (3, -1) at every k <= 22 (the
   statement asserts k <= 12); (5, +1) sizes 3, 4, 6, 7, 11, 12, 22, 23, 24,
   54, 55, 112 (not asserted by the statement; recorded for the file).
4. **Independent DP to k = 40 (`dp40.py`).** Parity words with
   a_j >= alpha_j for all prefixes. Outcome: N3(40) = 6,402,835,000,
   fraction 0.005823344...; k = 40 identity 2^40 - sum g(j) 2^{40-j} =
   N3(40); N3(k) for k <= 22 equals the brute force; g(j) > 0 exactly on the
   staircase to j = 40.
5. **Section 1 (affine identity, rho recurrence) on Z
   (`affine_check.py`).** 20,000 seeded trials over (3, +1), (3, -1),
   (5, +1), (7, -1), (9, 3), j <= 20, c in [-2^24, 2^24], t in [-50, 50].
   Outcome: 0 parity mismatches, 0 affine mismatches, 0 recurrence
   mismatches. The garbled sentence is reconstructed in (c) below and the
   argument is sound.
6. **P3 necessity by hand.** Both cases a_{j-1} in {a_j - 1, a_j} and the
   j = 1 equality case (a, j) = (0, 1) checked; see (c).
7. **Layer-2 lo sweep by direct orbit (`layer2.py`).** For every first-dip
   class at its first-dip level (1,752 classes for m = 3 to k = 18, equal to
   sum g(j); 79 for m = 5 to k = 12), rho_j from T^j(c) directly.
   Outcome: rho_j >= 0 everywhere (also over ALL classes to j <= 14 for
   m = 3, 12 for m = 5); max lo = 1; attainers exactly {(1, 0), (2, 1)} for
   m = 3 and {(1, 0), (5, 1), (7, 13), (7, 17)} for m = 5; the set of
   first-dip classes whose representative is a T^j fixed point is exactly
   the same set (so "attained exactly by the fixed points" holds in both
   directions). Ray semantics checked on members c + t 2^j, t = 0..3: member
   dips at level j iff t >= lo(c), 0 mismatches. The proof's non-first-dip
   example (m = 5, class 80 mod 128 at level 7) reproduces: a = 3,
   rho_7 = 624, d = 3, ray starts at 209, lo = 2, T^7(208) = 208.
   Representative c = 0: T(0) = 0 is a T^1 fixed point and the class 0 mod 2
   first-dips at level 1 with lo = 1 (member 2 dips, member 0 does not); the
   proof treats "any integer n", so 0 is in the domain.
8. **Piece inventory (`layer2.py`, `pieces_probe.py`, `pieces_members.py`,
   `pieces_bruteforce_members.py`).** Per (level j <= 12, class c mod 2^j)
   with d < 0 and rho_j < 0: 1,767 pairs; with U = ceil(rho/d) - 1 >= 1:
   1,755 (401 at j <= 10); first in (level, class) order: (3, 2 mod 8, U = 9)
   with a_3 = 2, rho_3 = -10, d = -1, T^3(2) = 1 < 2, T^3(10) = 10. Piece
   semantics (positive members dip iff n <= U) checked on 1,222 members of
   the first 400 entries, 0 mismatches. **But** only 48 of the 1,755 entries
   have any member of their class in [1, U] (the least positive member is c
   itself, and c > U for the other 1,707); a member-side brute force over
   all n < 2^16 independently finds exactly 48 (level, class) pairs with a
   member that dips at a non-drift-dipped level; 0 of them lie in a class
   never-dipped through j; every such member is ray-covered at some
   drift-dip level <= 12. This is Finding 1.
9. **Set-system diff and ND_2 (`brute.py`).** Per-residue classification
   diff counts (3, +1) vs (3, -1): k = 2: 2, k = 3: 4, k = 12: 2048, as
   stated -- and 2^{k-1} at every k = 2..22. ND_2 = {3} -> '11' vs {1} ->
   '10'. Conjugacy check: class of c under (3, -1) equals class of -c mod
   2^22 under (3, +1) for all c (True).
10. **The 1 mod 4 witness (`brute.py`).** Under (3, -1) at k = 12, 798 of
    the 1,024 residues congruent to 1 mod 4 have a first dip at some level
    <= 12 (smallest: 9 at level 5; 13 at level 4; 21 at level 5). Residue 1
    itself is never-dipped through 12 (fixed point of T_{3,-1}). Under
    (3, +1) all 1,024 residues congruent to 1 mod 4 first-dip at level 2.
    Finding 3.
11. **Evidence teeth (`mut/run_mutations.py`).** Nine mutations of copies of
    the frozen evidence, full mode: M1 flip sign in the rho recurrence
    (`rn = m*rc - b*size`) -> exit 1, 3 failures; M2 drop the dead sink
    (`sizes.append(total)`) -> exit 1, 5 failures; M3 flip sign in
    `ndk.step` -> exit 1, 9 failures (spot check vs `tools.t_step` and the
    oracle catch it); M4 off-by-one in the ray start (`nthr = rho // d`) ->
    exit 1, 2 failures; M6 hash-consing default `-1` -> `0` -> exit 1, 5
    failures; M7 affine offset `2*ma` -> exit 1 (23 failures then the
    mutation leg crashes on an empty alive set); M8 piece bound
    `U = ceil(rho/d)` -> exit 1 (pieces = 1,767, first = (1, 1, 1)). Two
    mutations pass: M5 `>` to `>=` in the DP drift test is mathematically
    inert (2^j = m^a is impossible for j >= 1); M9 relabels every first-dip
    level j < k to j + 1 inside `classify_residue` and still passes, because
    the DC2 leg compares levels only by inequality and the k = 2 witness
    check reads level k. Finding 5 (observation).
12. **Premise fit (L21 scope).** L21's frozen statement is scoped to
    (3, +1) with the remark that the survivor DP depends only on the
    multiplier. L68 applies the class/parity-word bijection to (3, -1) and
    runs the DP for m = 5. L68's own section 1 supplies the identity for
    every odd (m, b); injectivity of class -> parity word (the bijection)
    follows in two lines (see (e)). Finding 4 (minor).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present; every quantitative clause is
  per fixed k at a stated horizon.
- induction presupposing termination: not applicable (no termination
  argument; the only inductions are on j for the affine identity and the
  sign of rho, both finite and checked).
- probabilistic or averaging heuristics as proofs: not present.
- circular use of a statement equivalent to the claim: not present. P1/P2
  are acknowledged as tautological bookkeeping whose content is the
  correctness of the computed families; that content is independently
  recomputed here.
- exceptional sets dropped from density arguments: no density argument.
- finite verification cited as more than base-case coverage: not present;
  the statement labels every cross-k observation finite-data and the proof
  states "Nothing on this page is quantified over unbounded k".
- convergence of a relaxed system standing in for the actual objects: not
  applicable.
- Collatz-specific: 2-adic conjugacy misuse: not applicable (no shift-space
  argument is made). Note that a genuine integer conjugacy
  T_{3,-1}(n) = -T_{3,+1}(-n) explains two of the machine facts (Finding 6);
  it is used here only as a remark, not by the claim.

Named patterns:

- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: not
  asserted; the lo <= 1 bound and the piece inventory are explicitly finite
  data at horizons.
- Extremal claims audited in the claim's own units: done. "lo(c) <= 1 with
  max exactly 1" recomputed as exact integers from the definition
  (max = 1, attainers listed); "exactly 1,755" recounted in three
  conventions (1,767 / 1,755 / 48) -- see Finding 1; "exactly 2 / 4 / 2048"
  recounted (equal).
- Consequence sentences are claim surfaces: the sentence "The numeric
  invariance is a parity-word phenomenon ... not a residue-level one" is
  checked: g, N, staircase occupancy and sizes agree between the signs while
  the sets differ; holds (and holds to k = 22).
- Carry hypotheses actually used: the pieces sentence tacitly restricts to
  positive members (Finding 7, minor).
- A composition inherits its unproved premises: L21 is used within its
  statement's scope for m = 3; the m = 5 and b = -1 uses rest on L68's own
  section 1 plus machine data (Finding 4, minor). No owed clause.
- Reproducibility notes are claims: rerun line executed verbatim, quick and
  full; exit codes and check counts as stated; runtimes ~0.16 s / ~0.42 s
  against the stated ~0.1 s / ~0.4 s.
- Verifier quotations: outside the reviewer's subject (card standing text
  not read).
- Verdict words spelled in full: complied with throughout this report.
- Certified-bracket functions fail loudly: no bracketing routine; all
  arithmetic exact.
- A harness leg with no failing input is decoration: the P2 leg cannot fail
  on a wrong drift condition (the expansion classifies every child exactly
  once by construction; the mutated-drift run of the author's own leg (a)
  shows P2 still holds and the survivor table is what catches it). It can
  fail only on a bookkeeping bug. The proof says exactly this, so it is not
  misdescribed; noted as an observation in Finding 5.
- A gate that reads caches is defective: not applicable; `main.py`
  recomputes everything on each run and compares to literal constants.

## (c) Weakest steps re-derived

1. **Affine identity and the garbled sentence (proof section 1).** Claim:
   if n' = n + t 2^j then the first j parities of n' and n agree and
   T^j(n') = T^j(n) + t m^{a_j}, for all integers n, t. Induction on j. For
   j = 0 trivial. Assume it for j. Take n' = n + t 2^{j+1} = n + (2t) 2^j;
   by the j-case, T^j(n') = T^j(n) + 2t m^{a_j}, an even offset, so the
   (j+1)-th parities agree. If that step is even,
   T^{j+1}(n') = T^j(n')/2 = T^{j+1}(n) + t m^{a_j} with a_{j+1} = a_j. If
   odd, T^{j+1}(n') = (m T^j(n') + b)/2 = T^{j+1}(n) + t m^{a_j + 1} with
   a_{j+1} = a_j + 1. Done. The proof's sentence "Since 2 | (n' - n)/2^j *
   m^{a_j} ... taking t even shows the parity of step j+1 agrees across
   n = c mod 2^{j+1}" is this argument with a dropped clause; the intended
   content is correct. The rho recurrence: from
   T^j(n) = (m^{a_j} n + rho_j)/2^j, an even step gives
   (m^{a_j} n + rho_j)/2^{j+1} (rho unchanged), an odd step gives
   (m^{a_j+1} n + m rho_j + b 2^j)/2^{j+1}. Also
   rho_j = 2^j T^j(c) - m^{a_j} c by rearrangement. Checked numerically on
   Z in 20,000 trials (Attack 5). Sound.
2. **P3 necessity (proof section 3).** First-dip at j >= 2 means
   2^j > m^{a_j} and 2^{j-1} <= m^{a_{j-1}} with a_{j-1} in
   {a_j - 1, a_j}. If a_{j-1} = a_j: 2^{j-1} <= m^{a_j} < 2^j directly. If
   a_{j-1} = a_j - 1: 2^{j-1} <= m^{a_j - 1} < m^{a_j} < 2^j. For j = 1:
   first-dip at 1 means 2 > m^{a_1}, so a_1 = 0 and 2^0 <= m^0 < 2^1 -- the
   equality case (a, j) = (0, 1). So g(j) > 0 forces j into the staircase.
   (The converse is finite data; it also follows for every staircase level
   from the word 1^a 0^{j-a} and the bijection, but the statement does not
   claim it.) Sound.
3. **Layer-2 identities (proof section 4).** With d = 2^j - m^{a_j}: a
   member n dips at level j iff m^{a_j} n + rho_j < 2^j n iff n d > rho_j.
   For d > 0 this is n > rho_j/d, i.e. n >= floor(rho_j/d) + 1: a ray. For
   b = +1, rho_0 = 0 and rho_{j+1} in {rho_j, m rho_j + 2^j} keeps
   rho >= 0. The identity c d - rho_j = c 2^j - c m^{a_j} - 2^j T^j(c) +
   m^{a_j} c = 2^j (c - T^j(c)) holds, so lo(c) >= 1 iff
   floor(rho/d) >= c iff rho >= c d iff T^j(c) >= c; and lo(c) <= 1 iff
   floor(rho/d) + 1 <= c + 2^j iff rho < (c + 2^j) d iff the member c + 2^j
   dips. A fixed-point representative gives rho = c d, hence lo = 1
   exactly. Sound. For d < 0 and rho_j < 0: n d > rho_j iff n < rho_j/d
   (positive quotient) iff n <= ceil(rho_j/d) - 1 = U, for n >= 1. Sound as
   an inequality; **its gloss "a finite piece of the class dips" and
   "Nonempty pieces (U >= 1)" is where the claim fails** -- the interval
   [1, U] being nonempty does not put a member of the class c mod 2^j in it
   (Finding 1).

## (d) Strongest attack

The strongest attack was on the (3, -1) piece inventory, the one headline
number whose definition the statement gives only in words. I recounted it
under every reading the words admit. Literal parenthetical ("levels j with
2^j < m^{a_j} and rho_j < 0"): 1,767 (level, class) pairs at j <= 12.
Adding the proof's qualifier U >= 1: 1,755 -- the stated number. Requiring
what the words describe, a nonempty finite piece of the class ("exactly the
members 1 <= n <= U dip", "a FINITE PIECE of the class dips"): 48, because
for the other 1,707 entries the least positive member c exceeds U, so no
member of the class lies in [1, U] and no member dips at that level.
Exact witness: (3, -1), level 3, class 5 mod 8: parity word 1, 1, 0,
a_3 = 2, d = 8 - 9 = -1, rho_3 = 8 * 5 - 9 * 5 = -5, U = 4 >= 1, so it is
one of the 1,755; its members are 5, 13, 21, 29, ... with T^3 = 5, 14, 23,
32, ...: none dips. The proof's sentence "Nonempty pieces (U >= 1) are
exactly the ray-covering failures" is therefore false, and the statement's
"the inventory is exactly 1,755 ... piece entries" counts 1,707 entries on
which nothing dips and ray covering does not fail. A member-side brute force
over all n < 2^16 (no U formula) confirms exactly 48 pairs with an off-ray
dipping member (per level: 3:1, 4:1, 5:1, 6:3, 7:3, 8:3, 9:5, 10:5, 11:18,
12:8), all with least member <= 92, none in a class never-dipped through
its level, and every such member also dips inside a drift-dip ray at some
level <= 12 (for the first witness, member 2 of 2 mod 8 is already in the
level-1 ray of 0 mod 2, threshold 1). The attack succeeded against this
clause and against nothing else: every other stated number and every
proof step survived (Attacks 2-7, 9, 11).

## Findings

1. **Severity: major. Load-bearing: yes, for the (3, -1) layer-2 clause
   ("For (3, -1) ray covering FAILS on finite pieces (...): the inventory
   is exactly 1,755 level-(j <= 12) piece entries") and for the proof
   sentence "Nonempty pieces (U >= 1) are exactly the ray-covering
   failures"; not load-bearing for layer 1 or the b = +1 layer 2.** The
   count 1,755 is the number of (level, class) pairs with d < 0, rho_j < 0
   and U = ceil(rho_j/d) - 1 >= 1. Only 48 of them contain a member of the
   class in [1, U]; for 1,707 the piece of the class that dips is empty (U
   is smaller than the least positive member c). Witness above: level 3,
   class 5 mod 8, U = 4, no member dips. Under the statement's literal
   parenthetical (no U qualifier) the count is 1,767; under the semantics
   the statement describes (members that dip) it is 48; 1,755 matches only
   the unstated convention "the interval [1, U] is nonempty". Additional
   facts the repaired clause should carry: 0 of the 48 lie in a class
   never-dipped through j, and all their dipping members (n < 2^16
   checked; any nonempty piece has least member c < 2^12) are ray-covered
   at some drift-dip level <= 12, so through k = 12 the (3, -1) rays cover
   every dipping member and the "failure" is only per level. The evidence
   leg checks the U >= 1 count and cannot see this (its `layer2_sweep`
   never asks whether [1, U] meets the class).
2. **Severity: minor. Load-bearing: no.** Proof section 4 says of the first
   witness that "the members {2} dip while the class survives layer 1". The
   class 2 mod 8 is even, so it lies in the level-1 first-dip family
   0 mod 2 (a_1 = 0, 2 > 1) and does not survive layer 1; its member 2 is
   already ray-covered at level 1 (T(2) = 1, threshold 1). What is true is
   that at level 3 the class is not drift-dipped (d = -1) while T^3(2) < 2.
3. **Severity: minor. Load-bearing: no.** The statement's witness
   parenthetical "residue 1 mod 4 first-dips at level 2 under (3, +1) and
   never dips through k = 12 under (3, -1)" is ill-typed for a level-2
   class (a_j is defined for j <= 2 only) and false under the set reading:
   798 of the 1,024 residues congruent to 1 mod 4 (mod 4096) first-dip at a
   level <= 12 under (3, -1) (9 at level 5, 13 at level 4, 21 at level 5,
   ...). It is true for the residue 1 itself (a fixed point of T_{3,-1}, so
   1 mod 2^k is alive at every k), which is what the proof says ("is T's
   fixed point under (3, -1)"). The evidence pins the witness only at k = 2
   (`classify_residue(1, 2, 3, -1) == 0`). Reword to the residue 1.
4. **Severity: minor. Load-bearing: no.** The proof attributes the
   class/parity-word bijection for (3, -1) to L21, whose frozen statement is
   scoped to (3, +1) and only remarks that the DP depends on the multiplier
   alone. L68's section 1 gives the identity for every odd (m, b); the
   bijection then follows from an injectivity step the proof does not
   write: if c != c' mod 2^j share the first j parities, take the least i
   with c != c' mod 2^i, so c' = c + t 2^{i-1} with t odd, and
   T^{i-1}(c') = T^{i-1}(c) + t m^{a_{i-1}} has the opposite parity. All
   affected numerics are in any case recomputed here.
5. **Severity: observation. Load-bearing: no.** Evidence teeth. (i) The P2
   leg is tautological for the expansion algorithm (it passes under the
   author's own corrupted-drift mutation) and guards bookkeeping only, as
   the proof states. (ii) The DC2 diff-count leg compares levels by
   inequality only: relabelling every first-dip level j < k to j + 1 in
   `classify_residue` (mutation M9) leaves all 39 checks green. (iii) The
   exhaustive oracle runs at the single level k = 10 (the docstring says
   "k <= 10"); lower levels are covered indirectly since a wrong alive set
   at level k' < 10 propagates to level 10. Seven of nine reviewer
   mutations were caught (Attack 11).
6. **Severity: observation (strengthening). Load-bearing: no.** Two
   machine facts are theorems for all k via T_{3,-1}(n) = -T_{3,+1}(-n):
   the class of c under (3, -1) is the class of -c mod 2^k under (3, +1)
   (checked for all c mod 2^22), so ND_k^{(3,-1)} = -ND_k^{(3,+1)}; on odd
   residues negation mod 2^k fixes bit 0 and complements bits 1..k-1, a
   position-uniform letter relabelling that preserves Nerode residuals,
   hence |ND_k|min agrees for every k (data: equal through k = 22, beyond
   the stated k <= 12). And for odd c the two maps' values after one step
   differ by 1, so exactly one sign first-dips at level 2 and the
   per-residue classifications differ on every odd residue and agree on
   every even one: the diff count is 2^{k-1} (2 / 4 / 2048 at k = 2 / 3 /
   12; verified at every k <= 22). The proof's remark that the size
   identity is "not derived from" the bijection is an understatement, not
   an error.
7. **Severity: minor. Load-bearing: no.** The statement fixes no domain for
   T; the proof's section 1 works on "any integer n". The ray sentence
   holds on Z (rho >= 0 and d > 0 force n > 0 for a dip). The piece
   sentence "exactly the members 1 <= n <= U dip" holds for positive
   members only: every negative member of a piece class has n d > 0 > rho
   and dips (50 of 50 sampled). State the positive domain in the clause.

## (e) Dependencies

Standing rows read from `standing_rows.md` as of 2026-09-18:

- L20 (dk exactly regular), models_computation, proved, **tier 1**, no
  stale mark. Declared in `depends_on`; not cited in the proof; context
  only (its M_c in {0, 1} datum is about canonical encodings of D_k, a
  different object). Not load-bearing.
- L21 (fixed level obstruction), models_computation, proved, **tier 1**,
  no stale mark. Load-bearing for one proof sentence (the per-level
  class/parity-word bijection behind the numeric invariance) and as the
  source of the recorded survivor values the evidence pins (its statement
  gives N3(20) = 27,328 and N3(40) = 6,402,835,000); definitional for
  "never-dipped" and the Beatty levels. The proof uses the bijection for
  (3, -1), slightly beyond L21's (3, +1) scope; L21's own scope sentence
  ("the survivor DP depends only on the multiplier, never on the additive
  constant") covers the count claim for m = 3, and L68's section 1 carries
  the bijection for every odd (m, b) (Finding 4). Nothing in L68 relies on
  more than L21's statement states except that unwritten injectivity step,
  which is elementary and is supplied above.

No undeclared row is cited by the frozen statement or proof (L67 is
mentioned only by contrast in the Conventions paragraph and is not
consumed). Dependency reading used: the frozen standing rows as of
2026-09-18; the live ledger was outside my read set (limitation below).
Both cited premises stand at tier 1 in that reading, so (e) is satisfied
under it.

## Verdict

**refuted-as-stated.** The frozen statement's clause "For (3, -1) ray
covering FAILS on finite pieces (levels j with 2^j < m^{a_j} and rho_j < 0,
where exactly the members 1 <= n <= U dip): the inventory is exactly 1,755
level-(j <= 12) piece entries" is false as a description of what it counts:
1,707 of the 1,755 entries have no member of their class in [1, U], so no
member dips there and ray covering does not fail (exact witness: level 3,
class 5 mod 8, U = 4). The count that matches the statement's words is 48
(entries with a dipping member), and the count under the literal
parenthetical without any U qualifier is 1,767; 1,755 is the count of the
unstated predicate U >= 1, which the proof mislabels as nonemptiness. This
is a defect of the statement and of the proof sentence "Nonempty pieces
(U >= 1) are exactly the ray-covering failures", not merely of the proof:
the number and its gloss are in the statement.

Everything else survived: the affine identity and rho recurrence (on Z),
P1-P4 at every stated horizon, all 22 survivor counts and 22 automaton sizes,
N3(40), the staircases, the b = +1 layer 2 (rho >= 0, rays, lo <= 1 with
max 1 attained exactly by the fixed-point classes for m = 3 to k = 18 and
m = 5 to k = 12), the first witness (3, 2 mod 8, U = 9), the 401 / 1,755
counts under the U >= 1 predicate, the DC1 numeric identity (in fact to
k = 22 and provably for all k), the ND_2 languages and the 2 / 4 / 2048 diff
counts (in fact 2^{k-1} for every k). A repaired statement that (i) defines
a piece entry as a pair with d < 0, rho_j < 0 and a member of the class in
[1, U], reporting 48 (and, if wanted, 1,755 for U >= 1 and 1,767 for the
bare sign conditions), (ii) records that none of the 48 lies in a class
never-dipped through its level and that every dipping member is ray-covered
at some level <= 12, and (iii) fixes the wording of Findings 2, 3 and 7,
would in my assessment survive this review; that is a new frozen subject,
not this one.

## Limitations

- I did not read the live claim ledger or `collatz/standing.md` at HEAD; the
  dependency reading is the frozen rows as of 2026-09-18. If L20 or L21
  changed standing after that revision, the grader should apply the live
  reading.
- The full recorded survivor table (k <= 18) and the (5, +1) table are
  evidence constants; only N3(20) and N3(40) appear in L21's statement
  field in my read set. I recomputed every value independently, so nothing
  rests on their provenance, but I could not check them against the L21
  record itself.
- The member-side covering probes ran over positive n < 2^14 and n < 2^16.
  Any nonempty piece has its least member c < 2^12, so the 48 count and the
  "none in an alive class" fact are complete; the "every dipping member is
  ray-covered at some level <= 12" fact is verified for n < 2^16 only.
- The reviewer sizes for (5, +1) automata and the beyond-horizon facts
  (sizes and diff counts at k = 13..22 for (3, -1)) are extra data, not
  part of the frozen statement, recorded for the file.
- I did not run the repository gate or the Lean gate; the assignment
  excluded them and the claim carries no Lean declaration in my read set.
- Runtimes measured on this machine: quick 0.16 s, full 0.42 s, against
  the stated ~0.1 s / ~0.4 s.

## Independence facts

Fresh context; role and model only: fresh-context session, Claude Fable
5.1. Read only the extraction folder, the shared `tools/` package
(`tools/__init__.py`, `tools/core/__init__.py`, `tools/core/harness.py`,
`tools/core/maps.py`) and the two law pages (`wiki/verification.md`,
`wiki/anatomy.md` "Tiers") in the read-only worktree of the repository as
it stood on 2026-09-18. Did not open the card file, other cards, research
pages, `evidence/verify/`, any review or grade, and did not search the
tree. No messages were sent or received; no delegation. Nothing under the
worktree or the main checkout was created, edited or deleted; all reviewer
files lived in a scratch folder at review time and are filed in this
record folder.
