---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review/report
title: L115 (bounded-excess fragments) — refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L115 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): fourteen attacks on the fragment
  ledger, the block family, the sixteen certificate cells, the anti-coverage
  chain, the witnesses and the b-blind recounts, with a runnable independent
  leg and five planted controls; verdict refuted-as-stated on clause (ii)'s
  upper implication at num/den = 3, E = 2, k = 1, every other clause and
  every certified cell surviving.
tags: []
sources: []
created: 2026-09-18T02:00:00Z
updated: 2026-09-18T02:00:00Z
---

# L115 (bounded-excess fragments) — refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Not the author, not a
  collaborator; given only the assignment text and the read set below.
- **Frozen subject:** the paths named below as of 2026-09-18, read from a
  read-only worktree of the repository as it stood on that date. `git status`
  was clean before and after the review; the live checkout's HEAD at verdict
  filing was the same state, so the frozen and live
  ledgers coincide.
- **Claim scope reviewed:** the whole `statement:` field of
  `collatz/theory/models_computation/L115_bounded_excess_fragments/_index.md`
  (parts (i)–(v)), its convention block (excess ceiling E on abstract LSB-first
  parity words, distinct from the carry bound C; ledger-base convention
  `g_1 = [1]`, `Shed_E(1) = 0`, level-1 death carried as the separate 1/2
  term), the proof `_proof.md` beside it, and the author evidence under
  `evidence/` (`main.py`, `util/fragments.py`, `_index.md`). Map: shortcut
  T(n) = n/2 (even), (mn + b)/2 (odd); m in {3, 5}; b-blind.
- **Paths read (repository-relative, frozen revision):**
  - `wiki/verification.md` (whole page), `wiki/anatomy.md` lines 280–323
    ("Tiers");
  - `collatz/theory/models_computation/L115_bounded_excess_fragments/_index.md`
    (whole file — see the disclosure under Independence), `_proof.md`,
    `evidence/_index.md`, `evidence/main.py`, `evidence/util/fragments.py`;
  - `statement:`, `id:`, `status:`, `tier:` fields only of
    `collatz/theory/models_computation/L497_m3_survival_growth_floor/_index.md`,
    `.../L498_m3_survival_upper_bound/_index.md`,
    `.../L47_survival_sturmian_cocycle/_index.md` (L47 is the definitional
    source the statement and proof name for the cocycle objects and the Terras
    bijection);
  - `collatz/standing.md`: header and the rows for L47, L115, L497, L498 (and
    a grep for the word `stale`, ids only: hits on L302 and L303 only).
- **Not read:** any research page, roadmap or door page, any other review or
  grade, any file under any claim's `evidence/verify/`, `collatz/lemmas.md`,
  L114/L128 (named only as "not this" in the conventions), and no broad tree
  search was made. Nothing under the subject tree or the live checkout was
  edited, created or deleted.
- **Independent reasoning and code:** the mathematical re-derivations are in
  sections (c)–(d) and the attack list below. The runnable independent leg is
  `collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review/independent_leg.py` (session scratch, beside
  this report; exact integer/Fraction arithmetic; no author code except one
  import of `interval_blocks` used solely to compare block *sets*). Rerun:
  `.venv/bin/python3 independent_leg.py` from that folder with the frozen
  checkout's interpreter; it prints one line per check and exits 0 iff all
  pass (13 s). Because the subject is read-only, no durable record was filed
  under `evidence/verify/`; the grader or integrator would need to copy the
  leg there.

## Independence

- Fresh context: this session started from the assignment text only. No
  messages were exchanged with any agent or person during the review; nothing
  was delegated.
- Allowed set actually read: as listed above. The frozen subject stayed
  unchanged (the worktree held the repository as it stood on 2026-09-18; the
  paths read were the text of that date).
- **Disclosure 1 (in-card prose):** printing `_index.md` displayed the card's
  Significance, How-to-verify, Standing and Roadmap prose in my context. I did
  not use the Standing or Roadmap text in any attack, finding or verdict; the
  only card text relied on beyond the statement is the convention block and
  the "How to verify" rerun line (a reproducibility note, checked below). No
  research, roadmap or review pages were opened.
- **Disclosure 2 (assignment defect):** the assignment says "depends_on is
  empty"; the frozen card carries `depends_on: [L497, L498]`. The assignment
  did name L497 and L498 as the cited premises, so the consumed rows were
  read; the grader should note the discrepancy.
- No excluded communication or search exposure occurred.

## (a) Restatement

Fix m in {3, 5}. Let nu(j) be the least a with m^a > 2^j (so nu(j) =
floor(j log_m 2) + 1), s_j = nu(j) - nu(j-1) in {0, 1} the driving word
("jump" iff s_j = 1), and for a parity word w_1..w_k with a_j = #{i <= j :
w_i = 1} the excess e_j = a_j - nu(j). N_m(k) counts length-k words with all
e_i >= 0. For E >= 0 the E-fragment is the (E+1)-state truncation of the
cocycle from g_1 = [1] (the word "1" at excess 0): at a non-jump level
g'(e) = g(e) + g(e-1) with the odd step from e = E dropped (Esc_E), at a jump
g'(e) = g(e) + g(e+1) with the even step from e = 0 dropped (Shed_E); S_E(k)
is the total mass.

(i) S_E(k) = #{words w_1..w_k with 0 <= e_i <= E for all i <= k} = #{residue
classes mod 2^k with that excess history}; S_E(j) = 2 S_E(j-1) - Shed_E(j) -
Esc_E(j), the off-type term vanishing; S_E(k) nondecreasing in k and in E;
S_E(k) <= N_m(k) with equality whenever E >= k - nu(k).

(ii) With B the L+1 interval blocks of L497(i) (a superset of every length-L
window of s), W_E(w) the truncated product along a block, and mincol_E,
maxcol_E the extreme column sums over all blocks and all E+1 columns: for
EVERY k >= 1 and EVERY rational num/den > 1, [mincol_E den^L > num^L implies
S_E(k) >= (num/den)^(k-L)] and [maxcol_E den^L < num^L implies S_E(k) <=
(2den/num)^L (num/den)^k]. Sixteen certified cells (m = 3, L = 512: E in
{2,4,5,6,7,8,12,16,24,32,48}; m = 5, L = 256: E in {2,4,8,16,32}) with the
listed lower/upper rationals, described as the largest passing lower and
smallest passing upper.

(iii) (m = 3 only.) With c = (10/19)^512, u = 19/20, vhat = 483/500, and the
inputs N_3(k) >= (19/10)^(k-512) (L497) and N_3(k)/2^k <= vhat^k (from L498's
N_3(k)^65 <= R^k, R < 1.932^65): the integer predicate P(J) is monotone and
holds exactly for J >= 18409; for every J >= 18409 some jump j in (J, 2J] has
g_(j-1)(0)/2^j >= (c/2) u^J / J (g = the untruncated cocycle); for E in
{2,4,5,6} (upper certificate num/den < 19/10) the first-dip share
Shed_E(j)/g_(j-1)(0) at that j is <= (2den/num)^512 (19/10)^512 J
(10num/(19den))^J -> 0. At E0 = 12 the lower certificate already reaches
19/10, so no upper window certificate at any L can place S_12 strictly below
19/10; the uniform-in-E form is OPEN; nothing for E in 7..11; nothing for
m = 5.

(iv) The balanced ray w_1 = 1, w_j = s_j has excess exactly 0 forever, lies in
every fragment, and is realized by exactly one class mod 2^k in each rig
(m, b) in {3,5} x {+1,-1}. The all-ones word has excess j - nu(j) -> infinity
(from 3^12 > 2^19, 5^7 > 2^16), exits every fragment and never dips.

(v) b enters no defining object; every statement holds verbatim for b = -1,
"semantically re-verified from raw orbits at k <= 16 for (3,+1), (3,-1),
(5,+1) and k <= 12 for (5,-1)".

## Attacks run

Author evidence, frozen bytes, frozen interpreter (`.venv/bin/python3`,
Python 3.12.13; `tools` resolved to the frozen tree):

- `python3 evidence/main.py --quick`: **exit 0**, 20/20 checks, 0.16 s wall.
- `python3 evidence/main.py` (full): **exit 0**, 37/37 checks, 4.1 s wall
  (2.87 s user). Full mode adds raw-orbit recounts (k <= 14 for m = 3, k <= 12
  for m = 5), window certificate recomputation with ladder extremality,
  k <= 40 tables and the k = 40 death ledger.

Independent leg (`independent_leg.py`, exit 0, every line `[ok]` except the
deliberate boundary probe, which is `[ok]` because it confirms the failure):

1. **Excess-move table and truncation exactness** — re-derived by hand
   (e_j = e_(j-1) + w_j - s_j; s_j in {0,1} because m^(a+1) > 2^(j+1) whenever
   m^a > 2^j) and by a fresh dict-based word-count recursion compared entry by
   entry with brute-force word enumeration at k <= 12, E <= 8, both m
   (S, Esc at all j; Shed at j >= 2, with the level-1 word "0" as the declared
   convention). Outcome: exact agreement.
2. **Ledger, nesting, gate** — to k = 400 for every E < 60, both m: the
   per-level identity with the off-type term zero, S nondecreasing in k and in
   E, S_E <= N_m, and the gate as an *iff* (equality exactly when
   E >= k - nu(k); the all-ones word witnesses strictness below). Outcome:
   holds everywhere.
3. **Block family by a structurally different route** — factor scan of a
   60000-letter prefix of the actual driving word (the evidence sorts circle
   points {d theta'}). Found exactly 513 (m = 3, L = 512) and 257 (m = 5,
   L = 256) distinct windows, equal as sets to the evidence's
   `interval_blocks`. Outcome: block family confirmed; L497(i)'s superset
   property is consistent with what the word actually produces.
4. **Column sums by forward propagation** of each unit vector (the evidence
   uses one backward row pass) for the load-bearing heights (m = 3: E in
   {2,4,5,6,7,12}; m = 5: all five), cross-checked block by block against my
   own backward pass, which alone covered m = 3 E in {8,16,24,32,48}. All
   sixteen recorded certificate cells re-derived as the largest passing lower
   and smallest passing upper entry of the 17-entry ladder; certified set
   {2,4,5,6} and crossing E0 = 12 recomputed; `mincol_12 * 10^512 > 19^512`,
   `mincol_8 * 10^512 <= 19^512`, and E = 7 straddles 19/10 at L = 512
   (mincol_7^(1/512) ~ 1.8880, maxcol_7^(1/512) ~ 1.9062). Outcome: all
   recorded finite data confirmed.
5. **Theorem (ii) conclusions checked directly** against exact S_E(k) for
   every k <= 3000 and every recorded cell (the harness never checks the
   chained conclusion, only the integer hypotheses). Outcome: every lower and
   upper conclusion holds at every k for every recorded cell.
6. **Boundary probe of the (ii) quantifier "rational num/den > 1"** —
   num/den = 3/1 (any value > 2 works): hypothesis maxcol_2 * 1^512 < 3^512
   holds (maxcol_2^(1/512) ~ 1.7473 < 2); conclusion S_2(1) = 1 <=
   3 * (2/3)^512 is **false**; it fails at 380 of the first 600 k. With the
   quantifier restricted to 1 < num/den <= 2 the conclusion holds for every
   passing ladder entry (k <= 600 checked; and by the corrected proof step for
   all k). Outcome: **defect found** (Finding 1).
7. **Crossing predicate** — fresh Fraction binary search: P false at 18408,
   true at 18409; ratio step (19/20)(500/483)^2 > 1; vhat input
   1932/2000 <= 483/500; the quoted L498 constant inequality
   65^65 * 1000^65 < 1932^65 * 24^24 * 41^41. Outcome: J1 = 18409 confirmed.
8. **Telescoped death ledger** — the (J, 2J] telescoping at J = 30 exactly;
   the full ledger 1/2 + jump sheds + survivor mass = 1 to k = 60; first-dip
   words at each jump level k <= 14 counted by brute force equal g_(k-1)(0).
   Outcome: identities hold.
9. **Share-collapse algebra** — re-derived symbolically (section (c)) and
   evaluated exactly at E = 6, J = 18409, j = 18410 and j = 36818 (both
   window ends). Outcome: raw quotient <= stated bound at both ends.
10. **Witnesses** — balanced ray at excess 0 to j = 70000, all-ones never
    dips to j = 70000, escape levels tabulated (m = 3, E = 0..48 ladder:
    3, 6, 9, 14, 19, 25, 36, 47, 68, 90, 133), 3^12 > 2^19 and 5^7 > 2^16.
    Outcome: confirmed.
11. **Raw-orbit recounts at the statement's own horizons** — every residue
    mod 2^k walked under T_{m,b}; class counts confined to [0, E] for E in
    {0,1,2,3,4,6,8,12} equal the DP and agree across b, at k <= 16 for
    (3,+1), (3,-1), (5,+1) and k <= 12 for (5,-1); parity vectors are
    pairwise distinct (Terras bijection instance) at every k. Outcome: the
    mathematics of (v) holds at the statement's horizons — but the committed
    evidence does not run them (Finding 3).
12. **Terras bijection re-derivation** (used by the class-level clause of (i)
    and by (iv)): for odd m, odd b, n = p + 2t gives T(n) = t (p = 0) or
    (m+b)/2 + m t (p = 1), each a bijection of t mod 2^(k-1) since m is odd;
    so n mod 2^k -> (w_1, T(n) mod 2^(k-1)) is a bijection and by induction
    the length-k parity vector is a bijection Z/2^k -> {0,1}^k for every odd
    b. Outcome: sound and b-blind; L47 is needed only as a name.
13. **Planted controls** on scratch copies of `evidence/` (never the frozen
    tree), full mode, all **exit 1**: (1) E = 6 upper certificate planted as
    39/20 — 3 FAIL lines (certified set, certificate re-derivation,
    extremality); (2) J1 planted as 18408 — 1 FAIL; (3) truncation that keeps
    the escape mass — builder's mass-law assertion trips; (4) block letter
    tie rule reversed — certificate re-derivation FAILs; (5) driving-word
    off-by-one inside the truncated builder only — 10 FAIL lines. Outcome:
    every harness leg has a failing input.
14. **Harness blind spots** (could the program pass while a clause is
    false?): quick mode consumes the recorded certificates as constants
    (control 1 passes quick mode and fails only in full mode); no leg checks
    the (ii) conclusion or its quantifier range (the defect in Finding 1 is
    invisible to the harness by construction); no leg runs (v) at the
    statement's k <= 16 horizons; L497's floor and L498's theorem are consumed,
    not tested (disclosed in the docstring). Runtime notes "0.2 s / 3.2 s"
    reproduced within noise.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present** — every quantifier in (i),
  (iii), (iv) is proved for all k; the one over-broad quantifier is in (ii)
  and is filed as Finding 1 (a false universal, not an upgraded "almost all").
- Induction presupposing termination: **inapplicable** (no orbit termination
  is used; all inductions are over the level index of finite words).
- Probabilistic/averaging heuristics as proof: **not present**; the only
  "average" is the exact pigeonhole in (iii) (max >= sum / count).
- Circular use of an equivalent statement: **not present**.
- Exceptional sets dropped from density arguments: **not present** — the
  telescoped ledger is an exact identity; both rate inputs are cited
  theorems.
- Finite verification cited as more than base-case coverage: **not present**
  — "instance-verified" and the k <= 16 re-verification are labelled as
  instances; the general clauses carry general proofs. (But see Finding 3:
  the stated instance horizon is not what the committed evidence runs.)
- Convergence of a relaxed/averaged system for the actual objects: **not
  present**; the fragments are exact counts of words/classes.
- 2-adic conjugacy misuse (Collatz-specific): **not present** — the
  class-level reading is a residue-class count mod 2^k via the Terras
  bijection, re-derived; no shift-space fact is transported to integers.

Named patterns:

- Model-class transport instead of entailment: **inapplicable**.
- Uniformity over an infinite family from finitely many instances: **not
  present** — every certificate is per-E; the uniform-in-E anti-coverage is
  explicitly OPEN and its failure at E0 = 12 is a proved incompatibility.
- Extremal claims audited in the claim's own units: **checked** — "largest
  passing lower, smallest passing upper" verified as integer inequalities
  mincol den^L > num^L / maxcol den^L < num^L against the same 17-entry
  ladder; extremal *only relative to that unlisted ladder* (Finding 4).
- Consequence sentences as claim surfaces: **checked separately** — "every
  class in the fragment dips is false already at E = 0" (balanced ray, S_0(k)
  = 1), "fragment coverage of survivors fails absolutely" (all-ones exits
  every fragment, never dips), "no upper certificate at any L can place S_12
  strictly below 19/10" (two all-k bounds on one sequence at rates 19/10 and
  < 19/10 are incompatible). All hold.
- Carry hypotheses used by a quantified argument: **checked** — (iii) needs
  num/den < 19/10 (stated), num/den <= 2 (used silently, true for the
  certified set), j - 1 >= J (from j in (J, 2J]); (ii) upper needs num/den <=
  2 (NOT stated: Finding 1).
- A composition inherits its unproved premises: **applies** — (iii) consumes
  L498(b) at tier 0 (Finding 2). The statement exposes both inputs by name
  but presents the anti-coverage conclusion unconditionally.
- Reproducibility notes are claims: **one mismatch** — statement (v) says
  k <= 16 for three rigs; committed evidence runs k <= 14 (m = 3) and k <= 12
  (m = 5), and the card's How-to-verify line says so (Finding 3). The "Quick
  ~0.2 s / full ~3 s" and "Exit 0 iff every check passes" notes reproduce.
- Verifier quotations are claims: **inapplicable to the statement**; the
  card's Standing prose describes an unretained pass and itself says it
  warrants no tier — not assessed further (outside my read set).
- Verdict words in full: this report writes **refuted-as-stated** and
  **refutation-failed** in full.
- Certified-bracket functions fail loudly: **checked** — no floats, no caps;
  the only loop with an open bound (all-ones escape level) terminates because
  the excess is proved unbounded; the builders assert the mass law at every
  level and trip on a planted error (control 3).
- A harness leg with no failing input is decoration: **checked** — five
  planted controls each trip at least one leg; the three "mutation probe"
  checks are self-tests of the cross-check rather than checks of the claim
  (harmless, but they add no coverage of the statement).
- A gate that reads caches: **not present** — every leg recomputes from the
  builders; nothing is read from cached output.

Neighbouring disciplines: no statistical inference is made (correlated
samples inapplicable); coverage matching is reported under attack 14 and
Finding 3.

## (c) Weakest steps, re-derived

1. **The (ii) upper chain.** Write k - 1 = tL + r, 0 <= r < L. From level
   1 + r, t window products reach level k, each a block of B, so S_E(k) <=
   maxcol^t S_E(1+r) <= maxcol^t 2^r (doubling from S_E(1) = 1). If
   maxcol den^L < num^L then maxcol^t < (num/den)^(tL) = (num/den)^(k-1-r), so
   S_E(k) < (num/den)^k * (den/num)^(1+r) 2^r = (num/den)^k * (2den/num)^r *
   (den/num). To reach the stated (2den/num)^L one needs (2den/num)^r (den/num)
   <= (2den/num)^L, which holds iff 2den/num >= 1, i.e. num/den <= 2 (then
   (2den/num)^r <= (2den/num)^(L-1) <= (2den/num)^L and den/num < 1). For
   num/den > 2 the step reverses and the conclusion is false at small k (attack
   6). The proof's "using S_E(1+r) <= 2^r and r < L" omits this hypothesis.
2. **The share collapse.** At the witnessed jump j: Shed_E(j) = g^E_(j-1)(0)
   <= S_E(j-1) <= (2den/num)^512 (num/den)^(j-1) by (ii) (num/den < 19/10 <
   2, so the corrected (ii) applies); g_(j-1)(0) >= 2^j (c/2) u^J / J by (*).
   Quotient <= (2den/num)^512 * J * (num/den)^(j-1) * 2 / (2^j c u^J) =
   (2den/num)^512 * J * (num/(2den))^(j-1) * (19/10)^512 * (20/19)^J
   <= (2den/num)^512 (19/10)^512 J (10num/(19den))^J, using j - 1 >= J and
   num/(2den) < 1. Exactly the statement's bound; base < 1 iff num/den < 19/10.
3. **The gate.** For a never-dip word e_i = a_i - nu(i) <= i - nu(i), and
   (i+1) - nu(i+1) - (i - nu(i)) = 1 - s_(i+1) in {0, 1}, so e_i <= k - nu(k)
   for all i <= k; hence E >= k - nu(k) makes the ceiling inert and S_E(k) =
   N_m(k). Verified as an iff to k = 400.

## (d) Strongest attack

The strongest attack was to test theorem (ii) at the literal range of its own
quantifier instead of at the certified cells. The statement quantifies over
"every rational num/den > 1". Taking m = 3, L = 512, E = 2, num/den = 3/1: the
hypothesis maxcol_2 * 1^512 < 3^512 holds (every column sum of a 512-step
product is at most 2^512; here maxcol_2^(1/512) ~ 1.7473), and the conclusion
S_2(1) <= (2/3)^512 * 3^1 ~ 3e-90 is false because S_2(1) = 1 (the word
"1"). The conclusion also fails for k = 2, ..., 380 (S_2(k) >= 1 while the
bound stays below 1 until 3^k exceeds (3/2)^512). The attack **succeeded**
against the frozen statement. It does not reach any certified instance (all
sixteen upper rationals are <= 2; for them the conclusion holds at every
k <= 3000 by direct check and for all k by the corrected step 1), nor part
(iii), which uses only num/den < 19/10.

The strongest attack that failed: trying to break the certificate data by a
structurally different computation — a factor-scan block family and forward
column propagation reproduced all sixteen cells, the crossing at E0 = 12, and
the E = 7 straddle exactly; and trying to break the anti-coverage chain by
recomputing J1, the telescoping identity and the share algebra at both window
ends — all exact.

## (e) Dependencies

Reading used: `collatz/standing.md` as of 2026-09-18, identical to the live
checkout's HEAD at verdict filing (same commit). No `standing:` key exists in
any of the four cards' frontmatter; the two `stale` occurrences in the
standing table are on rows L302 and L303, not on L47/L115/L497/L498.

| cited | how L115 uses it | standing as of 2026-09-18 | (e) reading |
| --- | --- | --- | --- |
| L497 | (ii): the L+1 interval blocks are a superset of all length-L windows (L497(i), both m); (iii): N_3(k) >= (19/10)^(k-512) for all k >= 1 (L497(iii)) | proved, **tier 1** | satisfies (e); the proof uses no more than L497 states (windows for j >= 1; the floor as stated; L497 itself disclaims the upper bound) |
| L498 | (iii): N_3(k)^65 <= R^k with R < (1932/1000)^65, hence N_3(k)/2^k <= (483/500)^k (L498(b), isolating interval) | proved, **tier 0** | **fails (e)** for part (iii): a load-bearing tier-0 citation. The harness re-verifies only the constant inequality, not the theorem. Parts (i), (ii), (iv), (v) do not consume L498 |
| L47 | definitions (nu, s, excess, N_m — all restated inside the L115 statement) and the Terras bijection for the class-level clause of (i) and the realization in (iv) | proved, **tier 0** | admissible as definitional material: the definitions are self-contained in L115's statement and I re-derived the bijection (attack 12) without L47's unproved assertions. If the grader counts the bijection as a consumed theorem rather than definitional material, it is a second tier-0 citation |

No dependency is pending; no batch ordering applies. The card's `depends_on`
lists L497 and L498 (contrary to the assignment text).

## Findings

1. **(ii) upper clause is false as quantified — severity: real defect in the
   frozen statement; load-bearing for that clause, not for any certified
   instance or for (iii).** For num/den > 2 the hypothesis maxcol_E den^L <
   num^L is automatic and the conclusion S_E(k) <= (2den/num)^L (num/den)^k
   fails at small k. Exact witness: m = 3, L = 512, E = 2, num/den = 3,
   k = 1: hypothesis true, S_2(1) = 1 > 3 (2/3)^512. The proof's chaining step
   silently needs 2den/num >= 1. Repair: quantify the upper clause over
   1 < num/den <= 2 (every recorded upper rational satisfies this, including
   the vacuous m = 5, E = 32 cell at exactly 2), or state the bound as
   (num/den)^(k-1-r) 2^r. With that repair every attack in this report leaves
   the clause standing.
2. **L498 at tier 0 is load-bearing for (iii) — severity: dependency-standing
   failure under report part (e); load-bearing for (iii).** The anti-coverage
   chain cannot run without a certified upper decay of N_3(k)/2^k, and only
   L498 supplies it (L497 explicitly disclaims the upper bound). Tier 1 for the
   whole claim is not warrantable until L498 is verified or (iii) is restated
   as conditional on L498(b).
3. **Statement (v)'s re-verification horizon does not match the committed
   evidence — severity: minor (reproducibility-note mismatch); not
   load-bearing.** The statement says raw-orbit re-verification "at k <= 16
   for (3,+1), (3,-1), (5,+1) and k <= 12 for (5,-1)"; `main.py` runs k <= 14
   for both m = 3 rigs and k <= 12 for both m = 5 rigs, and the card's
   How-to-verify line says 14/12. My leg ran the recounts at the statement's
   horizons and they hold, so the mathematics is intact; the statement text
   overstates what the retained evidence executes.
4. **"Largest passing lower, smallest passing upper" is ladder-relative —
   severity: minor imprecision; not load-bearing.** Over all rationals no
   largest passing lower exists (the supremum is the irrational
   mincol_E^(1/L)); the phrase is true only relative to the evidence's
   unlisted 17-entry ladder. The recorded rationals do pass their integer
   inequalities, which is the mathematical content.
5. **Proof's m = 5 aside asserts an unproved fact — severity: minor; not
   load-bearing.** "The survival family keeps positive mass in the limit"
   (lim N_5(k)/2^k > 0) is not established by anything cited: L497 gives only
   N_5(k) >= (99/50)^(k-256), whose density tends to 0. The statement makes no
   m = 5 anti-coverage claim, so nothing in the statement rests on it, but the
   sentence should be marked as unproved or removed.
6. **Assignment defect (disclosure) — not a claim defect.** The assignment
   said `depends_on` is empty; the frozen card lists L497 and L498.

## Verdict

**refuted-as-stated** — on Finding 1 alone: the frozen statement's clause
(ii) quantifies its upper rate implication over every rational num/den > 1,
and the instance num/den = 3, E = 2, k = 1 (m = 3, L = 512) satisfies the
hypothesis and violates the conclusion. This is a boundary defect of the
statement's quantifier range (and of the corresponding proof step), with an
immediate repair that every certified cell already satisfies. Every other
clause survived: (i) in full; (ii) for 1 < num/den <= 2 including all sixteen
certified cells; (iii) as an argument given its two inputs, with the exact
crossing J1 = 18409 and the E0 = 12 incompatibility confirmed; (iv) and (v) in
full. Independently of Finding 1, part (iii) cannot be carried to tier 1
while L498 stands at tier 0 (Finding 2). Had the statement carried the
num/den <= 2 restriction, my verdict on the mathematics would have been
refutation-failed, with Finding 2 still blocking tier 1 for part (iii).

## Limitations

- Finite horizons of the independent checks: ledger/gate to k = 400, (ii)
  conclusions to k = 3000, witnesses to j = 70000, raw-orbit recounts to the
  statement's horizons. The all-k clauses rest on the re-derived proofs, not
  on these ranges.
- The block-family cross-check compares my factor-scan set with the
  evidence's construction; the superset property of L497(i) itself is
  consumed at tier 1, not re-proved.
- For m = 3 heights E in {8, 16, 24, 32, 48} column sums were recomputed only
  by my own backward pass (independent implementation, same algorithm); the
  forward route ran on the certified set, E = 7, E = 12 and all m = 5
  heights.
- L497(iii) and L498(b) were consumed as stated; I did not re-prove either.
- No durable `evidence/verify/` record was written (read-only subject); the
  independent leg lives in session scratch beside this report.
- The card's in-file prose beyond the statement was displayed to me
  (disclosed above) but not used.

## Independence facts

Fresh context; role and model only (fresh-context session, Claude Fable 5.1);
read only the allowed set listed in the Subject block plus the disclosed
in-card prose; no messages sent or received; no delegation; frozen subject of
2026-09-18 unchanged throughout; no excluded search or communication
exposure.
