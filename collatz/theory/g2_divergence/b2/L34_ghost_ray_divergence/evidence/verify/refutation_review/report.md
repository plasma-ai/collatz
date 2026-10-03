---
name: theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/report
title: 'Review report: L34 (ghost-ray divergence), refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L34 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): the part-(a) budgets by the
  certificate route and at every jump point to 10^40, Ax3 brute-forced from
  the integer orbits without Lemma M, part (d)'s count and non-uniformity
  chain re-derived with breaches at the proof's own N on fresh words, the
  3,689 recount by a fixed horizon, eleven attacks, eight planted controls;
  verdict refutation-failed, five findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T21:15:24Z
updated: 2026-09-18T21:15:24Z
---

# Review report: L34 (ghost-ray divergence), refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Role: independent
  reviewer under the corpus verification contract; not the author, not a
  collaborator on the subject, no prior context on L34.
- **Frozen subject:** the paths named below as of 2026-09-18. The read-only
  review worktree held the repository as it stood on that date, and its
  `tools/` subtree is clean against it.
- **Extraction folder read:** a frozen extraction folder in scratch (not
  filed; the subject is the paths below as they stood on 2026-09-18),
  containing exactly `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L32_statement.md`, `premises/L33_statement.md`,
  `premises/L35_statement.md`, `standing_rows.md`.
- **Repository-relative paths the extraction was taken from** (as the files
  name themselves): the `statement` field of
  `theory/g2_divergence/b2/L34_ghost_ray_divergence/_index.md` (`statement.md`
  is headed "L34 statement field (frozen on 2026-09-18)" with
  `depends_on: ['L32', 'L33']`);
  `theory/g2_divergence/b2/L34_ghost_ray_divergence/_proof.md` (front-matter
  `name`); `theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/_index.md`
  and `.../evidence/main.py` (front-matter `name` and the index's link);
  the statement fields of `theory/g2_divergence/b2/L32_class_a_statistics/_index.md`,
  `theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index.md` and
  `theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index.md` (paths as
  printed in `standing_rows.md`); the rows of `collatz/standing.md` as of
  2026-09-18 for L32, L33 and (undeclared, proof-cited) L35.
- **Exact claim scope and convention:** the whole L34 statement field, parts
  (a)-(d), with its closing map bracket ("the N-part is the genuine shortcut
  map T(n) = n/2 (n even), (3n+1)/2 (n odd); the ghost part is abstract, not
  arithmetic"). The card carries no separate Conventions or Scope paragraph.
  Full restatement in part (a) below.
- **Law pages read:** `wiki/verification.md` (whole page) and the `Tiers`
  section of `wiki/anatomy.md` in the read-only worktree.
- **Shared package read:** `tools/__init__.py`, `tools/core/harness.py`
  (`Checker`, `evidence_parser`), the only `tools` symbols `main.py` imports.
- **Not read:** the L34 card file itself (Standing, Status, History, Roadmap,
  front-matter tier), any other card, any research page, any
  `evidence/verify/` folder, any review or grade, `collatz/lemmas.md`, the
  live ledger, and nothing in the tree by search.
- **Independent reasoning and code:** this report (mathematics re-derived in
  parts (c) and (d) and under "Attacks run") and this folder,
  `collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/`
  (at review time the reviewer's scratch `work/` folder):
  `independent_checks.py` (reviewer's leg; output saved as
  `independent_checks.out`), `planted/` (eight mutated copies of the author's
  `main.py` with their outputs) and `planted_controls.md` (the diffs and exit
  codes). Rerun, from the repository root:
  `python3 collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/independent_checks.py`
  (standard library only; about 6 s; exit 0 iff every check passes). The
  author's line, rerun verbatim in the extraction's `evidence/` folder:
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py --quick`
  (`<worktree>` the read-only review worktree of the repository as it stood on
  2026-09-18; the same program is committed at
  `collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/main.py`)
  gave exit 0, `ALL CHECKS PASS (18 checks)`; without `--quick`, exit 0,
  `ALL CHECKS PASS (19 checks)`.

## Independence

- Fresh context: this session was started for this assignment only and had
  no prior exposure to L34, its research pages, or its review history.
- Allowed material, and all that was actually read: the extraction folder
  above, `wiki/verification.md`, `wiki/anatomy.md` (Tiers), and
  `tools/__init__.py` plus `tools/core/harness.py`. No file under the main
  checkout was opened. No tree search was run.
- The frozen subject stayed unchanged: the worktree still held the
  repository as it stood on 2026-09-18, `git diff --quiet HEAD -- tools` is
  clean, and the extraction files are what was read and rerun.
- No messages were received from any agent during the review other than the
  commissioning task text; no delegation; no sub-agents; no interactive
  commands. Nothing was written outside the extraction folder (which was not
  modified) and the reviewer's scratch folders outside the repository.
- The commissioning text listed attack surfaces (1)-(10). It did not contain
  author advocacy, sibling verdicts, or review history. It did disclose two
  preparer-recorded facts about the evidence (exit 0, 18 checks, about
  0.05 s; the 3,689 recount target), which are reproducibility notes of the
  frozen subject itself and were re-derived here, not taken on trust.

## Attacks run

Each attack is named with its outcome. "Held" means the claim or proof step
survived; nothing below produced a defect in the frozen statement.

1. **Ax1 for S\*, certificate route.** Re-derived: d_i >= 4 (5/4)^i, so
   d_i <= N forces i <= log(N/4)/log(5/4); with (E1) 1/ln(5/4) <= 4.5 the
   count is <= 4.5 ln N + 1, and with (E2) ln N <= 2 sqrt N - 2 this is
   <= 9 sqrt N - 8 <= 9 sqrt N for every N >= 1. (E1) is equivalent to
   (5/4)^9 >= e^2, checked exactly with Fractions against e <= 2.7182818285
   (a different rational than the author's): (5/4)^9 = 1953125/262144 ~
   7.4506 > 7.3891. (E2): f(N) = 2 sqrt N - ln N - 2 has f(1) = 0 and
   f'(N) = (sqrt N - 1)/N >= 0 on [1, oo); also checked numerically for
   N in [1, 10^6]. Small N: the ghost count is 0 for N = 1, 2, 3 and 1 for
   N in [4, 5]; the bound 9 sqrt N covers these. Independent sharp check: the
   ghost count is a step function jumping at N = d_i; the ratio
   (count)^2 / N over all jumps out to 10^40 has supremum 25/21 (at N = 21,
   five ghosts), i.e. count <= 1.0911 sqrt N always. Budget 10 has a factor
   ~9 of slack. **Held.**
2. **Ax3 for S\*.** Split checked: the ghost part of count(w, N) is exactly
   the ghost count when w = 1^k and 0 otherwise; the integer part is the
   count for the genuine map. Lemma M (L33(a), j = 1) gives
   |count_Z(w, N) - N 2^(-k)| <= 3 for ALL k, so the required range
   N >= 4, 1 <= k <= (1/2) log2 N is covered with room. Sum
   3 + 9 sqrt N <= 12 sqrt N holds for N >= 1. Independent of Lemma M: the
   Terras bijection (V_k is a bijection from residues mod 2^k onto {0,1}^k)
   was verified for k <= 12, so the integer deviation is < 1; and Ax3 was
   brute-forced from the integer orbits for every N in [4, 16384], every
   admissible k (<= 7) and every word w, with ghosts added at w = 1^k: worst
   deviation 1.200 sqrt N against the budget 12. **Held.**
3. **Ax2 for S\*.** Integer even step: error 0; integer odd step:
   (3n+1)/2 - 3n/2 = 1/2; ghost step: ceil(3d/2) - 3d/2 in {0, 1/2}. Exact
   check 2 d_(i+1) - 3 d_i in {0, 1} along the ray to 10^40. C1 = 1. **Held.**
4. **Side conditions of the class definition.** X = Z_{>=1} disjoint-union G
   is countably infinite; T is total (T(1) = 2, T(2) = 1 keep Z_{>=1}
   invariant; T(g_i) = g_{i+1}); s maps into Z_{>=1} (d_i >= 4; on the
   u-rays e_t >= 1 because ceil(e/2) >= 1 for e >= 1); pi maps into {0,1};
   all constants >= 1. **Held.**
5. **Part (b).** d_{i+1} = ceil(3 d_i / 2) >= 3 d_i / 2 > d_i for d_i > 0, so
   strict growth needs only d_i >= 1 (the proof's d_i >= 4 is more than
   enough); d_m >= 4 (5/4)^m by induction (in fact d_m >= 4 (3/2)^m, checked
   exactly to 10^40); s(T^m g_i) = d_{i+m}; pi = 1 on G gives V_k(g_i) = 1^k.
   **Held.**
6. **Part (c), logical form.** If Q holds in every member of A it holds in
   S\*; "the divergent set is empty" fails in S\* (G is an infinite set of
   divergent points); hence no consequence of Ax1-Ax3 entails it. The genuine
   map is itself a member (L33's map bracket and Lemma M), so "for the genuine
   map" is meaningful. The contrapositive "any no-divergence proof must
   consume input genuine T has and S\* lacks" is exactly: a proof whose every
   input held in S\* would prove S\* divergence-free. L32(i)-(ii) are stated
   for every member "from Ax1-Ax3 alone", so they hold in S\*; G sits in both
   exceptional sets (sigma(g_i) = infinity since d_{i+k} > d_i; g_i in E since
   d_{i+k} >= d_i >= d_i^0.97), and G has density 0 (O(log N) points of size
   <= N). **Held.**
7. **Part (d), general word.** Divergence: each step multiplies by at least
   m_t, so b_{t+1} >= r b_t with r = 3^a 2^(-p) > 1, b_t >= 4 r^t; within a
   block the value never drops below b_t / 2^(p-a). Upper count: points of
   size <= N lie in blocks with b_t <= 2^(p-a) N; when at least one such block
   exists there are at most log(2^(p-a) N / 4)/log r + 1 of them, p points
   each; the displayed bound p log(2^(p-a) N)/log r + p is nonnegative and
   valid for all N >= 1 (see Finding 2 for the negative intermediate at tiny
   N). Cap: e_{j+1} = m_j e_j + delta_j with delta_j in {0, 1/2}, and the
   remaining multipliers after step j are at most (3/2)^a, so
   b_{t+1} <= r b_t + p (3/2)^a and b_t <= (4 + D_u) r^t; the block starts
   are distinct ray points, giving >= log(N/(4 + D_u))/log r points for
   N >= 4 + D_u: Theta_u(log N). Non-uniformity: for u = 0^(p-a) 1^a the
   up-run bound v_j <= (3/2)^j (m_t + 1) - 1 (induction from
   v_{j+1} <= (3 v_j + 1)/2) and the down-run bound
   w_j <= w_0 / 2^j + 1 - 2^(-j) give m_{t+1} <= r (m_t + 1) + 1, hence
   m_t <= (4 + K_u) r^t with K_u = (r + 1)/(r - 1) and m_0 <= 4; at
   N = ceil(e (4 + K_u)) there are >= floor(1/log r) + 1 > 1/log r >= 1/(r-1)
   block minima of size <= N, each a distinct ray point; for r - 1 <= 1/4,
   N <= e(4 + 2.25/(r-1)) + 1 <= 9.1/(r-1) <= 10/(r-1); count > C0 sqrt N
   follows from 1/(r-1) > C0 sqrt(10/(r-1)), i.e. r - 1 < 1/(10 C0^2); the
   irrationality of log2 3 gives expanding words with r - 1 arbitrarily
   small (convergents: (a, p) = (12, 19), (53, 84), (665, 1054) have
   r - 1 ~ 1.4e-2, 2.1e-3, 4.4e-5). "For every fixed C0 some word breaches
   Ax1 with C0" is exactly the negation of "some (C0, C1, C2) works for every
   expanding u", which is what "no constants uniform in u are possible"
   asserts; breaching Ax1 alone suffices. All exact recurrences were checked
   on 0^7 1^12, 0^31 1^53, 0^2 1^5, 0^3 1^8, 0^12 1^24 (200 blocks each), and
   the floor/cap/dip inequalities on 110, 011, 111, 10111, 001111 and
   0^7 1^12 (300 blocks each). Explicit breaches at the proof's own N: for
   0^31 1^53 (N = 2615) the ghost count in the first 4000 blocks is 5378 >
   60 sqrt N ~ 3068 (also > 10 sqrt N); for 0^389 1^665 (N = 124549,
   r - 1 < 1/1000, the proof's threshold for C0 = 10) the first 1200 blocks
   already hold 26,764 ghost points of size <= N against 10 sqrt N ~ 3529.
   Edge words (attack 10): u = 1^p is the main ray, and ones-first words are
   covered by the general floor/cap argument, which does not use the
   zeros-first shape; only the non-uniformity witness needs zeros-first words,
   and their existence is all that is claimed. **Held.**
8. **The (1,1,0) instance.** e1 >= 3e/2 > e, e2 >= 9e/4 > e,
   e3 = ceil(e2/2) >= 9e/8 > e, so a block with start > N has no point <= N
   and later starts are larger; blocks with start <= N number at most
   log(N/4)/log(9/8) + 1 <= 8.5 ln N + 1, certified by (9/8)^17 >= e^2
   (~7.4066 > 7.3891, exact Fractions); 3 points per block; 25.5 ln N + 3 <=
   51 sqrt N - 48 <= 51 sqrt N + 3; Ax1: <= 60 sqrt N since 3 <= 9 sqrt N;
   Ax3: 51 sqrt N + 6 <= 60 sqrt N for N >= 4/9. Independent sharp check at
   every jump point of the ghost count to 10^30: sup of count^2/N is 32.67,
   i.e. count <= 5.72 sqrt N (budget 60); all three budgets hold at every
   jump. The itinerary is the purely periodic word (110)^infinity; the
   statement makes no constancy claim for this instance (part (b)'s
   "constant itinerary" is about S\* only) and the proof says "eventually
   periodic", which is correct. Size coincidences across blocks (1708 points
   to 10^30, 1691 distinct sizes) do not matter: points are distinct by
   index and count(N) counts points. **Held.**
9. **The u = 0^7 1^12 counterexample, phase and recount.** Recounted by a
   structurally different route: a fixed number of steps p (B + 1) with B
   the number of t having 4 r^t <= 2^7 N (from the proven lower bound
   e_n >= 4 r^floor(n/p) / 2^(p-a)), plus a direct assertion that the tail
   block is entirely > N, and ceilings computed as -((-3e)//2) rather than
   (3e+1)//2. Result: exactly 3,689 points of size <= 10^4, agreeing with a
   re-implementation of the dynamic horizon and with the author's leg; no
   point equals 10^4, so the index's "below 10^4" and the proof's "<= 10^4"
   coincide. Phase: statement (d) defines the ray by e_0 = 4 "following u
   cyclically", the proof computes "the ray from e_0 = 4" with u = 0^7 1^12,
   and the evidence applies word[0] first from e_0; all three use the phase
   in which the first letter of u acts on e_0. The count is phase-dependent
   (3,664 to 3,696 across cyclic shifts), every phase breaching 1,000 by a
   wide margin, and the counterexample is not part of the statement field.
   The first N at which this word breaches the (10, 1, 12) Ax1 budget is
   N = 8. **Held.**
10. **Evidence program.** Rerun verbatim: exit 0, 18 checks quick, 19 full.
    What it checks: the two rational-power certificates and 3^12 > 2^19; the
    main ray's prefix, strict growth, (5/4)^m rate and Ax2 error; the
    part-(a) budgets on a sweep of N in squared integer form; the (1,1,0)
    block geometry and budgets on a sweep; the 3,689 recount and its breach;
    the counterexample ray's block mechanics; the dip recurrence and drift
    bound on 0^7 1^12. It does not check Lemma M (a premise) and does not
    prove the budgets for all N (the proof does, analytically). Eight
    planted controls on copies (weaker e bound; ceil -> floor; d_0 = 5;
    3,688; budget 9 -> 1; a non-expanding counterexample word; (1,1,0)
    budget 60 -> 5; instance word (1,0,0)): seven fail as they should, with
    the corrupted-step guard raising rather than looping; one (P5, the
    part-(a) ghost budget lowered from 9 sqrt N to 1 sqrt N) still passes,
    because the sweep points {1, 2, 3, 4, 10, 100, 10^4, ...} miss the
    supremum at N = 21 (Finding 3). Runtime: I measured 0.24-0.25 s wall for
    both modes (interpreter start and `tools` import dominate) against the
    index's "~0.05 s (--quick) / ~0.3 s"; the "about" wording absorbs this.
    **Held; one non-load-bearing looseness recorded.**
11. **Premise fit.** The proof consumes from L32 only the class definition,
    the axioms as restated (checked line by line against
    `premises/L32_statement.md`: Ax1 for all N >= 1; Ax2; Ax3 for N >= 4 and
    1 <= k <= (1/2) log2 N; constants >= 1; X countably infinite, s into
    Z_{>=1}, pi into {0,1}) and the theorems (i)-(ii) "for any member, from
    Ax1-Ax3 alone". From L33 it consumes only (a) Lemma M with j = 1,
    b = +1, whose membership of the genuine map L33's map bracket states, and
    the "for ALL k" strong form that L33(a) states verbatim; 2^1 + 1 = 3.
    L33(b),(c) appear only in the B-translation section, which is outside the
    statement. L35 appears only in the Honesty notes. Nothing in (a)-(d) uses
    more than the premises state. **Held.**

## (a) Restatement

Let A be the class of (2,3) parity systems in L32's sense: tuples
S = (X, T, s, pi) with X countably infinite, T : X -> X, s : X -> Z_{>=1},
pi : X -> {0,1}, and constants C0, C1, C2 >= 1 such that (Ax1)
|count(N) - N| <= C0 sqrt N for every N >= 1, where count(N) is the number
of points of size <= N; (Ax2) one step multiplies the size by 1/2 (pi = 0)
or 3/2 (pi = 1) up to an additive error <= C1; (Ax3) for every N >= 4, every
depth 1 <= k <= (1/2) log2 N and every k-letter word w, the number of points
of size <= N whose first k parities read w is within C2 sqrt N of N 2^(-k).

Define d_0 = 4, d_{i+1} = ceil(3 d_i / 2). S\* is the disjoint union of the
genuine shortcut Collatz system on Z_{>=1} (T(n) = n/2 or (3n+1)/2, s = id,
pi = parity) with one abstract ray G = {g_0, g_1, ...}, T(g_i) = g_{i+1},
s(g_i) = d_i, pi(g_i) = 1. The claim asserts:

(a) S\* satisfies Ax1-Ax3 with (C0, C1, C2) = (10, 1, 12).

(b) Every ghost orbit is strictly increasing in size and diverges:
s(T^m g_0) = d_m, d_{m+1} > d_m, d_m >= 4 (5/4)^m -> infinity; every ghost
has the constant parity itinerary V_k(g_i) = 1^k for all i and k.

(c) Consequently the axioms, and every statement true in all members of A,
including L32's theorems (i) density-1 finite stopping time and (ii) the
density-0 set of points that never dip below s^0.97, both of which hold in
S\*, are consistent with a nonempty divergent set; no argument valid across
all of A proves that the genuine map has no divergent orbits; any proof of
that must use some input true of the genuine map and false of S\*.

(d) (Constants depend on u.) For every finite binary word u of length p with
a ones and 3^a > 2^p, the ray e_0 = 4, e_{t+1} = ceil(m_t e_t) with
m_t = 3/2 on the letters 1 and 1/2 on the letters 0 of u read cyclically
(the ghost parities being those letters) diverges; it has at most
O_u(log N) points of size <= N, the bound's constant being of order
p / log(3^a 2^(-p)), which is unbounded as 3^a 2^(-p) -> 1+; no single triple
of constants works for all such u; adjoining the ray to the genuine map gives
a member of A with u-dependent constants; and for u = (1, 1, 0) the adjoined
system is a member with (C0, C1, C2) = (60, 1, 60).

Convention (map bracket): on the integers the map is the genuine shortcut
map; the ghost part is abstract, not arithmetic. Nothing is asserted about
divergence of genuine integer orbits.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": **not present.** Part (c) keeps the
  density statements as density statements and places G explicitly in the
  exceptional sets.
- Induction that presupposes termination: **not present.** The inductions
  (d_i >= 4, growth rates, the v_j and w_j bounds) are on the step index.
- Probabilistic or averaging heuristics presented as proofs: **not present.**
- Circular use of a statement equivalent to the claim: **not present.** L35
  (which depends on L34) is cited only in the Honesty notes and carries no
  step of (a)-(d).
- Exceptional sets dropped from density arguments: **not present.** The
  density-0 set G is named and located inside both exceptional sets.
- Finite verification cited as more than base-case coverage: **not present.**
  The budgets are proved analytically for all N; the evidence sweeps are
  sanity checks and are not cited as proof.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: **not present.** The objects are the explicit systems S\* and the
  u-adjoined systems, whose axioms are verified directly.

Named patterns:

- Model-class transport instead of entailment: **pass.** Part (c) is the
  correct direction of a model-class argument: a member satisfying Ax1-Ax3
  with divergence shows non-entailment. Nothing is transported back to the
  integers; the Honesty notes disclaim that explicitly.
- Uniformity over an infinite family asserted from finitely many instances:
  **pass.** Part (d) states its constants are u-dependent and proves the
  non-uniformity analytically for every C0; the refuted uniform form is kept
  only as a labelled negative control.
- Extremal claims audited in the claim's own units: **not applicable.** No
  sharpness, inf/sup or attained/not-attained sentence appears. The phrase
  "constant of order p / log(3^a 2^(-p))" is an order-of-magnitude
  description of an upper bound, not an extremal claim.
- Consequence sentences are claim surfaces: **pass, with Finding 1.** Each
  "consequently"/"so" was attacked separately: (c)'s consequences are
  entailed by (a) and (b) together with the tier-1 premises; (d)'s "so no
  constants uniform in u are possible" is true and proved, though the
  statement's connective attaches it to an upper-bound observation that does
  not by itself imply it.
- Carry hypotheses actually used by a quantified argument: **pass.** The
  expansion hypothesis 3^a > 2^p is stated; the zeros-first shape is used only
  for the existence witness and is not smuggled into the general clauses.
- A composition inherits its unproved premises: **pass.** The consumed
  clauses (L32 definitions and (i)-(ii); L33(a) Lemma M) are stated by their
  sources in the form used.
- Reproducibility notes are claims: **pass.** The rerun line, "exit 0 iff
  every check passes", 18/19 checks and the 3,689 count were reproduced.
  The "~0.05 s" quick runtime measured 0.24 s here (interpreter start
  dominates); the "about" wording covers it.
- Verifier quotations are claims: **not applicable to the reviewer** (the
  card's standing text is outside the subject; the grader or integrator
  checks it).
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **pass.** `ray_count_le` raises on
  a non-increasing block start (confirmed by planted controls P2, P6, P8),
  and the leg-6 loop breaks on failure rather than spinning.
- A harness leg with no failing input is decoration: **pass with Finding 3.**
  Every leg has a failing input (seven of eight planted controls fail), but
  leg 3's sweep is loose against the constant 10: lowering the budget to
  1 sqrt N still passes.
- A gate that reads caches instead of re-running is defective: **pass.** The
  program recomputes everything; no cached output is read.

Collatz-specific item:

- 2-adic conjugacy misuse (true-for-the-shift is not true-for-the-integers):
  **not present.** No shift-space or 2-adic argument is used, and no property
  of the abstract ray is transferred to integer orbits.

Neighboring disciplines: no statistical inference is made (correlated-sample
accounting does not arise); the coverage of each check is stated in the
evidence docstring and matches what the program does.

## (c) Weakest steps

1. **The Ax3 integer part (the only non-definitional external premise).**
   The proof needs |count_Z(w, N) - N 2^(-k)| <= 3 for the genuine map at
   every k in Ax3's range. Re-derivation without Lemma M: for the shortcut
   map, the k-step parity vector of n depends only on n mod 2^k and the map
   from residues to vectors is a bijection (checked to k = 12), so
   count_Z(w, N) is the number of n <= N in one residue class, which is
   within 1 of N 2^(-k). Lemma M's 3 is therefore an over-estimate; the step
   is sound either way and the premise is used exactly as stated.
2. **The non-uniformity argument in (d).** The chain is: block-minimum
   recurrence m_{t+1} <= r (m_t + 1) + 1, drift m_t <= (4 + K_u) r^t, the
   choice N = ceil(e (4 + K_u)) yielding > 1/log r >= 1/(r-1) block minima of
   size <= N, and N <= 10/(r-1) for r - 1 <= 1/4. I re-derived each
   inequality (the up-run and down-run additive bounds, the geometric sum,
   the numeric 11.87 + 6.12/(r-1) <= 9.1/(r-1) for r - 1 <= 1/4) and checked
   the recurrence and drift exactly on five zeros-first words, and the
   breach itself at the proof's N on two words the author did not use.
3. **The logical form of (c).** "Q true in every member implies Q true in
   S\*" is immediate once (a) is established; the genuine map's membership
   (needed for "for the genuine map") comes from L33's map bracket and Lemma
   M; the "input genuine T has and S\* lacks" sentence is the contrapositive
   of "a proof all of whose inputs hold in S\* proves S\* divergence-free".
   The parenthetical "both of which hold in S\*" rests on L32(i)-(ii) being
   theorems for every member, which L32's statement asserts ("from Ax1-Ax3
   alone").

## (d) Strongest attack

The strongest refutation attempt targeted the sentence "no constants uniform
in u are possible", because the statement attaches it (by "so") to the
unboundedness of an upper-bound constant, which does not imply it: an upper
bound can blow up while the true count stays small. If the actual ghost
counts of zeros-first words with r near 1 had stayed within a fixed multiple
of sqrt N, the sentence would have been false and part (d) refuted as stated.
I therefore (i) re-derived the proof's lower-bound mechanism independently
(the ceilings add at most 1/2 per step; the block minimum obeys
m_{t+1} <= r (m_t + 1) + 1; m_0 <= 4; the minima are distinct ray points),
(ii) checked the recurrence and drift exactly on five words, and
(iii) computed actual ghost counts at the proof's own N for words with
r - 1 = 2.1e-3 and 4.4e-5, which the author never ran. At N = 2615 the word
0^31 1^53 has more than 5,378 ghost points of size <= N against a budget of
60 sqrt N ~ 3,068; at N = 124,549 the word 0^389 1^665 has more than 26,764
against 10 sqrt N ~ 3,529, while the proof's lower bound promises 22,907.
The attack failed: the counts blow up as the proof says, and the failure of
uniformity is real for every C0. The residue is Finding 1, a presentational
point about the statement's connective, not a defect in the mathematics.

A second serious attack tried to break Ax3 for S\* at the depth boundary
k = floor((1/2) log2 N) by brute force over all N <= 16,384, all admissible
k and every word w, computing parity vectors from the integer orbits rather
than trusting Lemma M; the worst deviation was 1.200 sqrt N against the
budget 12. A third checked the (10, 1, 12) and (60, 1, 60) budgets at every
jump point of the ghost counts (out to 10^40 and 10^30 respectively), where
the ratio count/sqrt N is maximal; the suprema are 1.09 and 5.72. All held.

## (e) Dependencies

Dependency reading used: `standing_rows.md` in the extraction, which
reproduces the `collatz/standing.md` rows as of 2026-09-18. The live ledger
at verdict filing is outside the commissioned read set (see Limitations).

| Claim | Role in the proof | Status | Tier | Stale mark |
|---|---|---|---|---|
| L32 | Definitional (class A, Ax1-Ax3, count, V_k, count(w, N), sigma, dbar); load-bearing in (c) for "(i)-(ii) hold in S\*" | proved | 1 | none shown |
| L33 | (a) Lemma M, j = 1, b = +1: integer-part Ax3 error <= 3 for all k, used in (a) and (d) | proved | 1 | none shown |
| L35 | Cited only in the Honesty notes (ghost shape impossible in Level-M systems); not in `depends_on`; no step of (a)-(d) uses it; its own `depends_on` lists L34 | proved | 0 | none shown |

Both load-bearing premises stand at tier 1 with no stale mark in the frozen
rows. L35 is not an (e) citation: it is context, and the claim's validity
does not rest on it; were it load-bearing the citation would be both tier 0
and circular, so I confirmed specifically that parts (a)-(d) and the
statement field never invoke it. L32's definitional material is well-defined
on its own (it is a definition, not an unproved assertion). L33(b),(c) are
not consumed by the statement's clauses. The `depends_on` list
`['L32', 'L33']` matches the rows the frozen bytes consume.

## Findings

1. **Minor; not load-bearing.** Statement (d) reads "... with constant of
   order p / log(3^a 2^(-p)) -- unbounded as 3^a 2^(-p) -> 1+, so no constants
   uniform in u are possible". The connective "so" presents the
   non-uniformity as following from the unboundedness of an upper-bound
   constant, which does not imply it. The conclusion is true and the proof
   establishes it by a separate lower-bound and breach argument (Theta_u(log
   N), and for every C0 an explicit breaching word and N), which I re-derived
   and confirmed numerically. Suggested repair (outside my remit): "and the
   count is Theta_u(log N), so ...", or "and, by the dips of zeros-first
   words, no constants uniform in u are possible".
2. **Minor; not load-bearing.** Proof, part (d), Counting paragraph: the
   intermediate sentence "there are at most log(2^(p-a) N / 4) / log(3^a
   2^(-p)) + 1 such blocks" is negative when 2^(p-a) N < 4 (e.g. u = 1^p and
   N <= 3), where the true number is 0 and "0 <= negative" is false. The
   displayed final bound p log(2^(p-a) N)/log r + p is nonnegative and
   correct for every N >= 1 (when a qualifying block exists, 2^(p-a) N >= 4
   and the intermediate is valid). Cosmetic.
3. **Minor; evidence looseness; not load-bearing.** Leg 3 of `main.py`
   checks the part-(a) ghost budget only at N in {1, 2, 3, 4, 10, 100, 10^4}
   (plus 10^6, 10^9, 10^12 in full mode). The supremum of ghosts/sqrt N is
   attained at N = 21 (five ghosts; 25/21), which the sweep skips, so a
   planted control lowering the budget from 9 sqrt N to 1 sqrt N still
   passes: the leg does not test the constant 10 with any tightness. The
   budget is carried by the proof's analytic argument, which I verified, and
   by my jump-point check to 10^40; the leg is a sanity check, not decoration
   (other mutations do fail it). A tighter leg would check at every ghost
   size d_i (the jump points).
4. **Informational.** Statement (d) does not state the ghost parity
   assignment (pi(g_t) = the current letter of u) or the phase (the first
   letter of u acts on e_0). Both are the natural reading of "m_t = 3/2 on
   ones, 1/2 on zeros, following u cyclically" and are spelled out in the
   proof; the evidence uses the same phase; the 3,689 recount matches that
   phase exactly, and every other phase also breaches the uniform budget
   (3,664-3,696 at N = 10^4). No clause of the statement depends on the
   phase.
5. **Informational.** The evidence index's "~0.05 s (--quick)" measured
   0.24 s wall here (interpreter start and `tools` import dominate); the
   "~" and the assignment's "about" absorb it.

No finding is load-bearing; none affects the truth of any clause of the
frozen statement or the validity of the supplied proof.

## Verdict

**refutation-failed.** Every clause of the L34 statement field as of
2026-09-18, namely (a) membership at (10, 1, 12), (b) monotone divergence
and constant itinerary of the ghost ray, (c) the model-theoretic no-go and
its consequence sentences, and (d) the u-dependent robustness clause
including the Theta_u(log N) count, the non-uniformity of constants and the
(60, 1, 60) instance, survived independent re-derivation and the attacks
above. The supplied proof is complete for the statement; the cited premises
L32 and L33 are used exactly as their statement fields assert and stand at
tier 1 in the frozen rows; the evidence reruns cleanly and its
reproducibility notes are accurate. The three minor findings are
presentational or evidence-hygiene points and do not touch the mathematics.

## Limitations

- Dependency standing was read from the frozen `standing_rows.md` as of
  2026-09-18. The live `collatz/lemmas.md` / `collatz/standing.md` at
  verdict filing are outside my commissioned read set; the grader or
  integrator should confirm that L32 and L33 still stand at tier 1 without a
  stale mark when this verdict is applied.
- I did not read L32's or L33's proofs or evidence (outside the read set);
  their statement fields were taken at their recorded tier 1 standing. My
  Terras-bijection check independently confirms the one Lemma M consequence
  the proof uses, but it is not a review of L33.
- Brute-force checks are finite (Ax3 for S\* to N = 16,384 and k <= 7; budget
  jump points to 10^40 and 10^30; recurrences over 200-300 blocks per word;
  the 0^389 1^665 breach over the first 1,200 blocks as a lower bound). They
  are confirmations of analytic arguments that I re-derived for all N; none
  is cited here as the proof of a universal statement.
- Runtime measurements are machine-dependent (Python 3.13.12, this host).
- My independent code lives in the scratch `work/` folder as commissioned;
  filing it under the claim's durable verification home (`evidence/verify/`)
  is the integrator's step and has not been done by me.
- The cited research door and the L35 argument mentioned in the proof's
  Honesty notes were not read; they are context, not steps of (a)-(d).
