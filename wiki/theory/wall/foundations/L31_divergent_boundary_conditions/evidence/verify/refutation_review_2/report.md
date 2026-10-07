---
name: theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_2/report
title: 'L31 (divergent boundary conditions) — refutation-charge whole-claim review 2'
desc: |
  Refutation-charge whole-claim review of the repaired L31 statement as of
  2026-10-07 by a fresh-context reviewer (Claude Opus 5.5): attacks on every
  clause and consequence sentence, equality-set enumeration, cycle discovery
  for C, 3n-1 and 5n+1, rational log brackets and an independent leg with
  failing-input controls; four findings, none a counterexample or a defect in
  a load-bearing step; a file-name exposure is disclosed; verdict
  refutation-failed.
tags: []
sources: []
created: 2026-10-07T19:58:55Z
updated: 2026-10-07T19:58:55Z
---

# L31 (divergent boundary conditions) — refutation-charge whole-claim review 2

***

## Subject

- **Reviewer:** a fresh-context session, Claude Opus 5.5. Role: independent
  reviewer charged to refute, under `docs/verification.md`. Not the author,
  not a collaborator, no prior contact with L31 or with any earlier review of
  it. This is a fresh blind cycle on a repaired statement; no earlier cycle's
  attacks were supplied or read.
- **Frozen subject, as of 2026-10-07:** the `statement:` field of
  `wiki/theory/wall/foundations/L31_divergent_boundary_conditions/_index.md`
  and the proof
  `wiki/theory/wall/foundations/L31_divergent_boundary_conditions/_proof.md`;
  the evidence program
  `wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/main.py`
  (the evidence index and `evidence/verify/` excluded); the statement fields
  and standing rows of L29
  (`wiki/theory/wall/foundations/L29_divergence_dichotomy/_index.md`) and L30
  (`wiki/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md`); no
  library sources. I read these through the commissioner's frozen extraction
  (a scratch file, not filed) and read `evidence/main.py` and `_proof.md`
  from the tree.
- **Claim scope and convention:** C is the charter map (n/2 on evens, 3n + 1
  on odds) and T the shortcut map ((3n + 1)/2 on odds), as the shared tools
  package defines them (`tools/core/maps.py`, `collatz_c`, `collatz_t`). The
  claim is about one fixed positive integer n_0, its C-orbit and its parity
  itinerary s = pi(n_0) in the golden-mean shift; "divergent" means
  n_k -> infinity. The 2^71 cycle floor in (iii)(d) is an explicit
  hypothesis of a conditional clause.
- **Reviewer code:** `independent_leg.py` in this folder, with its captured
  output `independent_leg.out`. Rerun from the repository root:
  `uv run --no-sync python wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_2/independent_leg.py`
  (exact integer and Fraction arithmetic, seeded, about 2 s, exit 0 iff all
  11 checks pass). The author program was rerun as
  `uv run --no-sync python wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/main.py`
  and with `--quick`.

## Independence

- **Separation from authorship:** I did not write or help write L31, its
  proof, its evidence, or its premises, and I had no context on L31 before
  this assignment.
- **Material read:** the frozen extraction; `docs/verification.md` whole;
  the section "Tiers" of `docs/anatomy.md`; the author evidence program; the
  proof file (to confirm it matches the extraction); the C and T definitions
  in `tools/core/maps.py`; the L29, L30 and L31 rows of `wiki/standing.md`.
  For report format only, I read the frontmatter, heading list and subject
  block of an unrelated claim's filed review, the folder
  `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/`;
  it carries no L31 content.
- **Not read:** the L31 card file itself (only its statement field, through
  the extraction), the L31 evidence index, and everything under the L31
  `evidence/verify/` other than this folder. I made no broad filesystem
  search.
- **Subject unchanged:** the body of `_proof.md` in the tree is byte-identical
  to the extraction's proof section (checked by script; the file's
  `updated:` stamp is 2026-07-24). The evidence program I ran is the tree
  file the extraction names. I did not edit any subject file.
- **Exposure (disclosed for a materiality ruling):** my first directory
  listing of the L31 claim folder, made to locate the evidence program,
  recursed into `evidence/verify/` and showed the file names (not the
  contents) of an earlier record folder, `refutation_review/`: `_index.md`,
  `author_full.log`, `author_quick.log`, `grade.md`,
  `independent_leg.out`, `independent_leg.py`, `report.md`, and a
  `mutants/` folder holding `m_ceil_k.py`, `m_cert_digit.py`,
  `m_cycle6.py`, `m_env_k2.py`, `m_floor5.py`, `m_floor6.py`,
  `m_floor7.py`, `m_floor7_pastone.py`, `m_gap1.py`, `m_tail1.py` and
  `m_zr.py`, with `.out` files. I opened none of them and saw no verdict or
  content. Three of my failing-input controls in leg G (floor constant 7,
  envelope exponent k + 2, ceiling 2a <= k) touch the same inequalities
  that three of those names suggest; they are the natural one-symbol
  mutations of the three integer chains the statement itself names, and
  none of my attacks, findings or the verdict depends on them. No message
  with mathematical content reached me beyond the assignment.

## (a) Restatement

Fix a positive integer n_0, its orbit n_k = C^k(n_0), its parity itinerary
s, the odd-step count a(k) before time k, e(k) = k - a(k) and
alpha_k = a(k)/k.

- (i) For every k, 2^{e(k)} n_k = 3^{a(k)} n_0 + rho_k, where rho_k obeys
  the stated recursion and equals the stated closed-form sum. So rho_k >= 0,
  rho_k > 0 once an odd step has occurred, and
  n_k >= 3^{a(k)} n_0 / 2^{e(k)}.
- (ii) For every k, log n_k - log n_0 = a(k) log 3 - e(k) log 2 + E_k, where
  E_k sums log(1 + 1/(3 n_j)) over odd steps j < k. Always
  0 <= E_k <= a(k) log(4/3) and E_k <= sum 1/(3 n_j). If the orbit
  diverges, E_k / k -> 0.
- (iii)(a) For every k >= 1, a(k) <= ceil(k/2); so limsup alpha_k <= 1/2.
- (iii)(b) For every positive orbit, liminf alpha_k >= 1/3. If the orbit
  reaches 1, alpha_k -> 1/3. On the cycle (1, 4, 2) every inequality of
  that chain is tight.
- (iii)(c) If the orbit diverges: liminf alpha_k >= log 2/log 6, and more
  precisely liminf alpha_k >= (log 2 + c)/log 6 with
  c = liminf (log n_k)/k >= 0. For every positive orbit and every k,
  n_k <= n_0 2^{(k+3)/2}. If the orbit diverges,
  limsup (log n_k)/k <= (1/2) log(3/2).
- (iii)(d) Calibration only, no cycle exclusion. If n_0 lies on a cycle of
  period p with a odd steps, then 1/3 <= a/p < log 2/log 6, with
  a/p = 1/3 exactly for the trivial cycle. For a nontrivial cycle,
  a/p >= log 2/log(20/3). If, in addition, every element of a nontrivial
  cycle exceeds 2^71 (assumed, not proved), then
  0 < log 2/log 6 - a/p < 2^{-72}. An eventually periodic orbit has
  alpha_k -> a/p of its terminal cycle.
- (iii)(e) With b(m) the number of odd T-steps among the first m and
  beta_m = b(m)/m: a divergent orbit has liminf beta_m >= log 2/log 3, and
  the C- and T-side windows correspond under alpha = beta/(1 + beta).
- (iv) For a divergent orbit, the set V(s) of weak-* limit points of the
  empirical measures (1/k) sum_{j<k} delta_{sigma^j s} is nonempty, compact
  and connected; each member is shift-invariant, supported on
  X_s = pi(K) (K the 2-adic closure of the orbit, L29), and gives the
  cylinder [1] mass in [log 2/log 6, 1/2]. Every shift-invariant probability
  on the golden-mean shift gives [1] mass at most 1/2; L30's Markov measure
  gives it 1/3 < log 2/log 6. Hence each member of V(s) gives [1] mass more
  than 1/3 + 1/20, certified by 2^60 > 6^23.
- (v) Caveats: (a) the prefix floor gives no floor on sliding windows; 0-runs
  have length v_2(n_k) at their start; (b) 0^infinity lies in X_s iff 0
  lies in Lambda, so the forced statistics attach to V(s), not to every
  invariant measure on X_s.
- (vi) For the map n -> 5n + 1 on odds the same accounting gives the
  divergence floor log 2/log 10 < 1/3. For n -> 3n - 1 on odds the error
  terms are negative and a positive cycle has a/p > log 2/log 6; the cycles
  through 5 (p = 5, a = 2) and 17 (p = 18, a = 7) satisfy it.

## Attacks run

Each attack names the clause, the route and the result. "Survives" means I
found no defect after the attack.

1. **(i) closed form at every step, by a different primitive.** The author
   checks the recursion every step and the closed form only at the orbit's
   end. Leg A recomputes rho_k from the closed-form sum (every step for
   orbits up to 300 steps, every 8th step otherwise) on 465 starters,
   including seeded 64-, 256- and 1024-bit ones, for 400 steps. By hand: at
   an odd step j the deposit 2^{e(j)} is tripled once for each later odd
   step, a(k) - a(j) - 1 times. Survives.
2. **(ii) as an exact product.** Exponentiated, (ii) says
   n_k / n_0 = 3^a 2^{-e} prod (3 n_j + 1)/(3 n_j). Leg A checks this as a
   Fraction identity at every step, with 1 <= prod <= (4/3)^a. The o(k) step
   was re-derived by hand: only finitely many indices have n_j < B, so the
   tail terms are below any eps. Survives.
3. **(iii)(a) ceiling.** After an odd value, 3n + 1 is even, so the
   itinerary has no factor 11; a ones in k positions with no two adjacent
   need k >= 2a - 1. Leg C checks no factor 11 on every itinerary; leg G
   shows the mutant 2a <= k fails (at n_0 = 1, k = 1). Survives.
4. **(iii)(b) floor and its tightness, in the claim's own units.** Leg B1
   enumerates every (n_0, k) with n_0 <= 4096, k <= 120 and checks
   n_0 8^{a(k)} >= 2^k at every one. The equality set is exactly
   {(2^m, m + 3j)}: equality needs n_k = 1 and every odd step taken at the
   value 1. This is wider than the proof's phrase "tight exactly at
   n_0 = 2^m, k = m" (Finding F2), but the statement's sentence about the
   trivial cycle survives: leg B3 shows the error product is exactly
   (4/3)^a on (1, 4, 2) and |3a(k) - k| <= 2 there.
5. **(iii)(c) window and graded form.** The identity
   alpha_k log 6 = log 2 + (log n_k - log n_0 - E_k)/k was re-derived
   (a log 3 - (k - a) log 2 = a log 6 - k log 2). The floor needs only
   n_k >= 1 and E_k = o(k). The graded form is liminf of a sum bounded
   below by the sum of liminfs; c is finite because of the envelope.
   Survives.
6. **(iii)(c) envelope and its equality case.** Re-derived:
   n_k <= n_0 4^a 2^{-(k-a)} = n_0 8^a 2^{-k} <= n_0 2^{(k+3)/2} using
   a <= (k+1)/2. Leg B2 enumerates the equality set of
   n_k^2 = n_0^2 2^{k+3} over n_0 <= 4096, k <= 120: it is exactly
   {(1, 1)}, matching the proof. The asymptotic form
   (k/2)(log 6 - 2 log 2) = (k/2) log(3/2) was re-derived. Survives.
7. **(iii)(d) cycle window, trivial-cycle equality, nontrivial floor,
   conditional bound.** Re-derived each step: the period identity with
   E_p > 0 gives a log 6 < p log 2; E_p <= a log(4/3) gives p <= 3a; equality
   forces every odd value to be 1; odd values >= 3 give the constant
   log(3 * 2 * 10/9) = log(20/3); and log 2/log 6 - a/p = E_p/(p log 6)
   < (1/2)(1/3) 2^{-71}/log 6 < 2^{-72}. Leg E checks
   log 2/log(20/3) in (1/3, log 2/log 6), log 6 > 1 and the 2^{-72}
   arithmetic with rational brackets from the atanh series. Leg D1 finds
   only (1, 4, 2) among C-cycles with minimum <= 20000, consistent with
   p = 3a there. The conditional is labelled as a conditional in the
   statement. Survives.
8. **(iii)(e) recoding by substitution.** Leg C builds the C-itinerary
   prefix as psi(Q(n_0)) with psi(0) = 0 and psi(1) = 10 and compares it
   with the directly computed C-itinerary; it checks
   alpha_{k(m)} = beta_m/(1 + beta_m) as Fractions. The mutant
   psi(1) = 01 fails (leg G). The liminf transfer was re-derived: a full
   sequence and a subsequence whose terms are within 2/k of every term have
   the same liminf, and x/(1 + x) is continuous and increasing. Survives.
9. **(iv) weak-* package.** Attacked the three soft points: (1) "in any
   weak-* metric the steps vanish" — the steps vanish in total variation
   (at most 2/(k + 1)), hence in the bounded-Lipschitz metric; any two
   metrics for the topology of a compact space are uniformly equivalent, so
   the steps vanish in every compatible metric; (2) the vanishing-step
   lemma — re-proved below in (c); (3) support in X_s — the complement of
   X_s is open and has mass 0 under every empirical measure, so the
   portmanteau inequality gives mass 0 in the limit. mu[1] is a limit of
   alpha_{k_i} because [1] is clopen. Survives.
10. **(iv) upper edge and rigidity room.** mu[1] = mu[01] + mu[11] = mu[01]
    <= mu[0] for every invariant mu. 2^60 and 6^23 recomputed by repeated
    multiplication as decimal strings; 23/60 - 1/3 = 1/20; and
    log 2/log 6 > 23/60 confirmed a second way by rational log brackets
    (leg E); the mutant 24/60 fails (leg G). Survives.
11. **(v)(a) 0-runs.** Leg F splits each itinerary into maximal 0-runs and
    compares each run length with v_2 at its start. The non-implication
    (prefix floor gives no window floor) holds: inserting a 0-run of length
    j at position 2^j into (10)^infinity keeps the prefix density -> 1/2.
    Survives.
12. **(v)(b) 0^infinity and Lambda.** pi(0) = 0^infinity since C(0) = 0;
    pi is a homeomorphism, so 0^infinity in X_s iff 0 in K; 0 is not a
    positive n_k, and K = {n_k} union Lambda (L29 (iii)), so this holds iff
    0 in Lambda. Survives.
13. **(vi) cousins by cycle discovery.** Leg D2 finds every 3n-1 cycle with
    minimum <= 20000 by search, not from the given starts: exactly the
    cycles through 1 (p = 2, a = 1), 5 (p = 5, a = 2) and 17 (p = 18,
    a = 7), all with 6^a > 2^p, and the stated odd-value sets. Leg D3 finds
    the 5n+1 cycles through 1, 13 and 17 and checks 10^a < 2^p for each, the
    5n+1 analog of (iii)(d). The 5n+1 floor was re-derived with log 5 in
    place of log 3. Survives; the wording "can never obstruct" is Finding F3.
14. **Author evidence, rerun and probed for decoration.** Full mode: 7/7
    checks pass, about 3.3 s wall; `--quick`: 7/7, about 0.55 s; both match
    the docstring's runtime notes. Every leg has a failing input except one
    line of the tightness leg (Finding F1).

## (b) Checklist verdicts

Canonical failure modes:

- **"Almost all" upgraded to "all":** not present. Every clause is
  pointwise for one fixed orbit; no density-one statement occurs. Pass.
- **Induction that presupposes termination:** not present. (i) is induction
  on the finite step count k; "reaches 1" in (iii)(b) is a hypothesis. Pass.
- **Probabilistic or averaging heuristics presented as proofs:** not
  present. mu_M enters only as the number mu_M[1] = 1/3 for comparison; the
  5n+1 "typical statistics" are labelled heuristic and no conclusion rests
  on them. Pass (wording note F3).
- **Circular use of an equivalent statement:** not present. Divergence is a
  hypothesis; nothing assumes a statement equivalent to a clause it proves.
  Pass.
- **Exceptional sets dropped from density arguments:** not present. The
  finitely many indices with small n_j are kept in the term E_{K_0}. Pass.
- **Finite verification cited as more than base-case coverage:** not
  present. The 2^71 floor appears only as the stated hypothesis of a
  conditional; the evidence sweeps are not cited by the proof. Pass.
- **Relaxed or averaged system standing in for the actual objects:** not
  present. V(s) is built from the actual itinerary; (v)(b) forbids
  transferring its statistics to all invariant measures on X_s. Pass.
- **2-adic conjugacy misuse (Collatz-specific):** not present. The
  conjugacy is used for the identity pi(K) = cl{sigma^k s} and the block
  recoding, both exact; L30's shift-side measure gives no integer claim.
  Pass.

Named patterns:

- **Model-class transport instead of entailment:** not applicable; no axiom
  system or certificate class is classified.
- **Uniformity asserted from finitely many instances:** pass. Every
  constant (1/3, log 2/log 6, 2^{3/2}, log 2/log(20/3), 2^{-72}) is derived
  for all n_0; the envelope scales with n_0 explicitly; the 5n+1 and 3n-1
  displays concern one map each.
- **Extremal claims audited in the claim's own units:** checked by exact
  enumeration of the equality sets (legs B1, B2) and exact Fractions on the
  trivial cycle (B3). The statement's extremal sentences survive; the
  proof's phrase about where the floor chain is tight understates its
  equality set (F2, not load-bearing).
- **Consequence sentences are claim surfaces:** each attacked separately:
  (i) "hence rho_k >= 0 ..." (attack 1); (iii)(a) "so limsup <= 1/2"
  (3); (iii)(c) "so its prefix densities are asymptotically confined" and
  "no positive orbit outruns sqrt(3/2)" (5, 6; a bounded orbit has limsup
  0); (iv) the rigidity-room sentence (10) and "the derivation is
  pointwise; no measure-theoretic input is used" — read as scoped to the
  rigidity room, whose bound comes from the prefix floor through a clopen
  indicator, it holds; nonemptiness of V(s) does use weak-* compactness,
  which the proof states openly; (v)(a) "so low-density windows ... recur
  freely as far as (iii)(c) knows" is a non-implication and holds
  (attack 11); (vi) "so the forced window CONTAINS ..." holds as the exact
  comparison 8 < 10, and "can never obstruct" is forcing wording (F3).
  The preamble "all logarithm comparisons are exact inequalities between
  integer powers" is attacked in F4.
- **Carry hypotheses actually used:** pass. Divergence is stated on every
  clause that uses E_k = o(k) or K; positivity on every clause using
  n_k >= 1; the 2^71 floor on its conditional.
- **A composition inherits its unproved premises:** pass. The consumed L29
  and L30 clauses (dichotomy, K and Lambda with K = {n_k} union Lambda, the
  degenerate-point criterion; pi = psi o Q a homeomorphism with
  pi o C = sigma o pi, mu_M[1] = 1/3) all appear in those premises'
  statement fields.
- **Reproducibility notes are claims:** both rerun lines and both runtime
  notes reproduce. One printed [ok] line describes more than its code
  checks (F1).
- **Verifier quotations are claims:** not applicable to the reviewer; the
  card's standing text is outside the subject.
- **Verdict words spelled in full:** complied with in this report.
- **Certified-bracket functions fail loudly:** not applicable to the author
  program (integer power comparisons, no capped iteration). My log brackets
  carry an explicit geometric tail bound, not a cap.
- **A harness leg with no failing input is decoration:** one decorative
  line found (F1). For the other legs the failing inputs are: a wrong
  constant in the floor chain or envelope (my mutants 7 and 2^{k+2} fail),
  a wrong substitution, a wrong v_2, a wrong digit string, a wrong cycle
  direction.
- **A gate that reads caches instead of re-running:** pass. The program
  recomputes everything and reads no stored output.

Neighboring disciplines: no statistical inference is made, so correlated
samples do not arise; the evidence sweeps are finite checks matched to
finite coverage and are not cited as proof of the infinite statements.

## (c) Weakest steps, re-derived

**1. E_k = o(k) and the divergence window.** Divergence means n_k ->
infinity, so for eps > 0 there is K_0 with 1/(3 n_j) < eps for j >= K_0.
Then E_k <= E_{K_0} + eps (k - K_0), so limsup E_k/k <= eps for every eps.
From (ii), a log 3 - (k - a) log 2 = a log 6 - k log 2, so
alpha_k = log 2/log 6 + (log n_k - log n_0 - E_k)/(k log 6). With
log n_k >= 0 and the two subtracted terms o(k), liminf alpha_k >=
log 2/log 6. Keeping (log n_k)/k and taking liminf of the sum gives the
graded form. No step uses more than n_k >= 1 and n_k -> infinity.

**2. Connectedness of V(s).** delta^{(k+1)} - delta^{(k)} =
(delta_{sigma^k s} - delta^{(k)})/(k + 1) has total variation at most
2/(k + 1), so the steps vanish in the bounded-Lipschitz metric, and hence in
every metric for the weak-* topology on this compact space. Suppose
V(s) = A union B with A, B disjoint, closed and nonempty; then
dist(A, B) = 3 eps > 0. The sequence enters the eps-neighbourhoods of A and
of B infinitely often, and from some index on every step is below eps. Take
an index i in the A-neighbourhood and the first later index j in the
B-neighbourhood; let i' be the last index before j in the A-neighbourhood.
The term i' + 1 is not in the A-neighbourhood; it is not j (one step below
eps cannot cross a gap of 3 eps between two eps-neighbourhoods), so it is
not in the B-neighbourhood either. This gives infinitely many terms at
distance >= eps from A and from B; a limit point of them lies in V(s) but in
neither set. Contradiction.

**3. Cycle window and the 2^{-72} conditional.** On a period, (ii) gives
0 = a log 6 - p log 2 + E_p. With a >= 1, E_p > 0, so a/p < log 2/log 6.
With E_p <= a log(4/3), p log 2 <= a log 8, so a/p >= 1/3; equality needs
every odd value equal to 1, the trivial cycle. On a nontrivial cycle odd
values are >= 3, each error term <= log(10/9), and p log 2 <=
a log(20/3). If all elements exceed 2^71, each term is < 1/(3 * 2^71), so
log 2/log 6 - a/p = E_p/(p log 6) < (a/p) / (3 * 2^71 * log 6). With
a/p < 1/2 and log 6 > 1, this is < 2^{-72}/3 < 2^{-72}.

## (d) Strongest attack

The strongest attack was an attempt to break the extremal and tightness
sentences of (iii)(b) and (iii)(c) in their own units. These are the
statement's only places where a specific sharp case is named, and a
too-strong tightness or equality sentence is a common defect. Legs B1 and B2
enumerated the full equality sets of the two de-logarithmed chains,
n_0 8^{a(k)} = 2^k and n_k^2 = n_0^2 2^{k+3}, over 4096 starts and 121
times each, with exact integers; leg B3 checked the error product on the
trivial cycle exactly. Analytically, equality in the floor chain needs
n_k = 1 and every odd step taken at value 1, which forces n_0 = 2^m and
k = m + 3j; equality in the envelope needs, in addition, a(k) = (k + 1)/2,
which is possible only at n_0 = 1, k = 1. The enumeration matches both
analyses. The statement says only that the chain is tight on the trivial
cycle and that the envelope has the constant shown; both survive. The
attack did find that the proof's phrase "tight exactly at n_0 = 2^m,
k = m" names only part of the equality set (F2); that phrase is not
load-bearing and the statement does not repeat it.

A second serious attack targeted (iv): whether "every weak-* metric" makes
the steps vanish, whether V(s) is connected, and whether support passes to
the limit. Each point holds (attacks 9 and (c) 2).

## Findings

None of the findings is a counterexample to the statement or a defect in a
load-bearing step of the proof.

- **F1 (evidence, decoration).** In `evidence/main.py`, `check_tightness`
  prints "floor chain equality at n0 = 2^m (k = m <= 60)" but checks
  `(2**m) * 8**0 == 2**m`, which holds for every m whatever the map; it
  computes no orbit. The envelope part checks `4 * 4 == 1 * 2**(1 + 3)`, a
  constant, plus `collatz_c(1) == 4`. No input makes the floor-chain line
  fail. The printed fact is true (n_0 = 2^m halves to 1 in m steps with
  a(m) = 0, and leg B1 confirms it), so no claim falls; the line should
  iterate the orbit and test n_0 8^{a(k)} == 2^k at k = m.
- **F2 (proof prose, extremal sentence).** `_proof.md` (iii)(b) says the
  integer chain n_0 8^{a(k)} >= 2^k is "tight exactly at n_0 = 2^m,
  k = m". Its equality set is {(2^m, m + 3j) : m, j >= 0}; witness
  n_0 = 1, k = 3: a(3) = 1 and 1 * 8 = 2^3. If "exactly" means "only
  there", the phrase is false; if it means "with equality", it is
  incomplete. It is not used later and the statement does not carry it.
- **F3 (statement wording, consequence sentence).** (vi) says "this
  accounting can never obstruct 5n+1 divergence". The proved content is
  the exact comparison log 2/log 10 < 1/3 (8 < 10): the forced 5n+1 window
  contains the heuristic odd frequency 1/3. "Can never obstruct" is forcing
  wording on an informal notion: the same floor does exclude orbits whose
  density stays below log 2/log 10, for example orbits ending in the 5n+1
  cycles through 1 (a/p = 2/7) or 13 and 17 (a/p = 3/10), though these are
  bounded anyway. Read as "the floor rules out no orbit with typical
  statistics", it holds. Budget wording would state exactly what is proved.
- **F4 (statement preamble).** The preamble says all logarithm comparisons
  are exact inequalities between integer powers. The proof of the 2^{-72}
  conditional uses log 6 > 1, that is 6 > e, which is not a comparison
  between integer powers (it needs only log 6 >= 1/3, still a comparison
  with e). The inequality is elementary and certified exactly by leg E's
  rational brackets, so nothing rests on floating point and the bound
  stands; the preamble is slightly broader than literal.

## (e) Dependencies and dependency standing

Consumed premises, derived again from the frozen bytes: the statement names
L29 (the equivalence of divergence with unboundedness, the working object
K, and the degenerate-point criterion through Lambda) and L30 (pi, Q,
Sigma_GM, the golden-mean conjugacy and mu_M). The proof cites exactly L29
and L30 and consumes: L29 (i) dichotomy and distinctness, (ii) K, (iii)
K = {n_k} union Lambda, (iv) the criterion; L30 (iii) pi = psi o Q a
homeomorphism with pi o C = sigma o pi, the no-11 structure, and (v)
mu_M[1] = 1/3. The tools package fixes the map definitions and is not a
ledger row. The 2^71 cycle floor is an explicit hypothesis of a conditional,
assumed and not certified, and the statement labels it so. The
commissioner's list (L29, L30) omits no consumed row.

Standing read from `wiki/standing.md` at filing, 2026-10-07:

| Claim | Title                 | Area | Status | Tier | Mark |
| ----- | --------------------- | ---- | ------ | ---- | ---- |
| L29   | divergence dichotomy  | wall | proved | 1    | none |
| L30   | golden mean conjugacy | wall | proved | 1    | none |

Both stand at tier 1 with no `standing: stale` mark. (e) is satisfied.

## Verdict

**refutation-failed.** Every clause of the repaired L31 statement, its
consequence sentences and the cited premise clauses survived the attacks
above. The four findings are an evidence decoration line (F1), an
incomplete equality-set phrase in the proof (F2), and two wording points in
the statement (F3, F4); none is a counterexample or a gap in a load-bearing
step. The file-name exposure disclosed under Independence awaits the grader's
materiality ruling.

## Limitations

- The computational legs are finite checks: starts up to 20000 for cycle
  discovery, 465 starters for 400 steps, equality sets up to n_0 = 4096 and
  k = 120. They test the identities; the infinite statements rest on the
  re-derived proofs above.
- No divergent orbit is known, so the divergent-case clauses can be checked
  only by their proofs, not by examples.
- The 2^71 cycle floor was not examined; it is the hypothesis of a
  conditional clause and is not certified here.
