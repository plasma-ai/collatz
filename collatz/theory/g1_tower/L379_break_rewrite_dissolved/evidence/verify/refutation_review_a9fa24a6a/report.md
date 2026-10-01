---
name: theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/refutation_review_a9fa24a6a/report
title: L379 refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L379 at revision a9fa24a6a by a
  fresh-context session (Claude Fable 5.1): THEOREM U and the five dagger
  promotions re-derived, the thresholds and E1/E3 constants recomputed
  exactly, an uncapped raw-map census of the all-deep first returns, an
  exact continued-fraction certificate of the consumed fenced measure,
  five planted controls on the author harness; verdict refutation-failed,
  seven findings, none a counterexample or an unproved step.
tags: []
sources: []
created: 2026-09-18T06:10:00Z
updated: 2026-09-18T06:10:00Z
---

# L379 refutation-charge whole-claim review

***

Verdict: **refutation-failed** (verdict word spelled in full; the opposite
verdict, refuted-as-stated, was NOT reached). The dependency audit (e) FAILS at
the frozen revision because both consumed premises stand at tier 0; see (e).

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Not the author, not a
  collaborator, no prior context on this claim or its predecessors.
- Frozen subject revision: `a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`
  (`a9fa24a6a`), read from a read-only checkout of that revision.
  `git status --porcelain` on that checkout was empty before, during and
  after the review; nothing was created, edited or deleted there.
- Claim scope: `collatz/theory/g1_tower/L379_break_rewrite_dissolved/_index.md`,
  the `statement:` field in full, including its anchor convention, the
  hop-boundary convention, the chain quantities (D, X, A, n_1, L3), THEOREM U
  with window and equality characterization, LEMMA A-dagger, THEOREM S-dagger,
  THEOREM K-dagger, LEMMA L-dagger, LEMMA R-dagger, the fenced thresholds
  d*_gen(10^12) = 80, d*_gen(10^100) = 662, EIM SPLICE E1 and its companions
  E2, E3, and the closing scope sentence ("All statements are cycle or
  mantissa-return statements; nothing here claims anything about divergent
  orbits"). Map convention: T (shortcut map), plus lane 3x+1 with anchors
  x = 2^d m - 1; twin lane 3x-1 mentioned parenthetically.
- Proof: `collatz/theory/g1_tower/L379_break_rewrite_dissolved/_proof.md`
  (whole page, sections 0-9), with
  `collatz/theory/g1_tower/L379_break_rewrite_dissolved/break_ledger.md` read
  as proof material (whole page).
- Author evidence: `collatz/theory/g1_tower/L379_break_rewrite_dissolved/evidence/_index.md`
  and `.../evidence/main.py` (whole file, 497 lines). Imports
  `tools.Checker`, `tools.evidence_parser`, `tools.v2`,
  `tools.core.exactlog.log2_enclosure` from the frozen tree (import path
  confirmed as the frozen checkout's `tools/__init__.py`).
- Premises: `statement:` fields only of
  `collatz/theory/g1_tower/L376_no_u1_return_pw/_index.md` and
  `collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md`; the
  `standing.md` rows for L376, L328 and L379 at `a9fa24a6a`.
- Law pages: `wiki/verification.md` (whole page) and `wiki/anatomy.md`
  section "Tiers".
- Not read: any research page, roadmap page, door page, other review or grade,
  any file under any other claim's `evidence/verify/`, L376's or L328's proof
  or evidence, the `tools` package source, the ledger `collatz/lemmas.md`. No
  broad search of the tree was run. One exposure to disclose: the card
  `_index.md` was printed whole, so its Significance, Doors, Current standing
  and Roadmap prose entered context beyond the statement and conventions. That
  prose contains no mathematics beyond the statement (it recounts that earlier
  passes left no retained record and lists doors); it fed no attack and is not
  cited below.
- Independent reasoning and code: hand re-derivations are written out in (c)
  and (d). The reviewer's code is preserved beside this report: `indep.py`
  (raw-map Theorem U sweep, uncapped census, thresholds with an independent
  ln2 series, E1/E3 constants, cycle ledgers, certificates, L-dagger by direct
  CRT with brute-force class count), `indep_fh.py` (duty ratio;
  Decimal-precision continued fraction), `cf_exact.py` (exact-rational
  continued fraction of log2 3 from atanh series with proven tail bounds; the
  fenced-measure constant), `control1.py` .. `control5.py` (planted-defect
  copies of the author evidence), `indep_run1_output.txt` (captured output of
  `indep.py`). Rerun: `python -B -u indep.py` (about 10 minutes, pure Python;
  the Theorem U sweep to 2^20 with Fractions and the 5*10^5-start census
  dominate), `python -B cf_exact.py` (about 3 minutes), `python -B indep_fh.py`
  (under a second), each from the folder holding them with any Python 3.12; no
  imports beyond the standard library. These are scratch files: they satisfy
  the reviewer's attack record but not the durable recomputation requirement
  unless the integrator files them under the claim's `evidence/verify/`.

## Independence

- Separation from authorship: this session was commissioned solely for this
  review with the assignment text above; it did not build on L379 and holds
  no memory of its construction. No messages were exchanged with any other
  agent or person; no delegation was used.
- Allowed material actually read: exactly the paths listed under Subject.
  Exclusions were respected except the whole-card exposure disclosed above.
- Frozen subject unchanged: the commit `a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`
  resolves; the paths read are those of that commit; the checkout stayed clean.
- No excluded communication or search exposure occurred beyond the disclosed
  whole-card print.

## (a) Restatement

Work on the shortcut map T (T(x) = (3x+1)/2 for odd x, x/2 for even x) on the
positive integers. Write an odd x as x = 2^d m - 1 with d = v_2(x+1) >= 1 and
m odd. Along an orbit, an anchor is an odd value whose predecessor is even
(plus a segment's initial odd value); a hop runs from an anchor x to the next
anchor x': it consists of d odd T-steps reaching the even value 3^d m - 1, then
v = v_2(3^d m - 1) >= 1 halvings reaching x' = 2^{d'} m' - 1. The hop is tight
if v = 1 and a break if v >= 2. For a W-hop chain with depths d_0..d_{W-1},
terminal depth d_W and valuations v_i: D = sum d_i, X = sum (v_i - 1) >= 0,
A = sum (d_{i+1} + v_i) = D - d_0 + d_W + W + X, n_1 = number of depth-1 hops,
L3 = log2 3.

- THEOREM U: for every hop, m' 2^{d'+v} = 3^d m + (2^v - 1); the factor
  f = 1 + (2^v - 1)/(3^d m) lies in [1 + 1/(2x'+1), 1 + 1/x'), with the left
  endpoint attained exactly when v = 1. (Twin lane: carry sign negated.)
- LEMMA A-dagger: over any W-hop chain of a positive T-orbit,
  m_W 2^A = 3^D m_0 + C with C > 0; A = D - d_0 + d_W + W + X; and each carry
  ratio (2^{v_i} - 1)/(3^{d_i} m_i) < 1/x_{i+1}.
- THEOREM S-dagger: every positive T-cycle satisfies
  (W + X) - D(L3 - 1) = log2 P exactly, with 1 < P < prod_i (1 + 1/x_i) over
  the cycle's anchors; hence W + X > D(L3 - 1) and
  n_1 + 2X > (2 L3 - 3) D > (4/25) D; if n_1 = 0 then
  X > (L3 - 3/2) D > (2/25) D; if the smallest anchor satisfies
  x_min >= W/ln 2 then X = ceil(D(L3 - 1)) - W.
- THEOREM K-dagger: every plus mantissa return (m_W = m_0) with all hop depths
  >= 2 satisfies (d_W - d_0) + X > D(L3 - 3/2); such returns exist, and the
  complete list of all-deep first returns with x_0 < 2*10^6 is
  x_0 in {3, 23, 39, 5631}, each with negative spike d_W - d_0 covered by X.
- LEMMA L-dagger: every word ((d_i, v_i))_{i<W}; d_W) with all entries >= 1 is
  realized with exact valuations by exactly one odd residue class of m_W
  modulo 2 * 3^D.
- LEMMA R-dagger: along any plus chain,
  log2(m_i/m_0) = D_i L3 - A_i + log2 P_i with
  0 < log2 P_i < (1/ln 2)[sum_{tight k<i} 3^{-d_k}/m_k + sum_{break k<i} 1/x_{k+1}].
- Fenced thresholds (consuming the L376 fenced measure with kappa = 57): for
  Q <= 10^100, no positive T-cycle with D <= Q has all anchor depths
  >= d*_gen(Q), where d*_gen(Q) is the least d with (2^d - 1) d ln2 >= 57 Q^2;
  d*_gen(10^12) = 80 and d*_gen(10^100) = 662.
- E1 (consuming the L328 measure |L3 - p/q| > 1/(360 q^{14.3}) for all p and
  all q >= 1): for every D, no positive T-cycle has all anchor depths
  >= (143/10) log2 D + 9. E2: the fenced 80/662 kill from the depth floor
  alone. E3: no tight mantissa return has all hop depths
  >= (143/10) log_3 D + 6.
- Nothing is claimed about divergent orbits.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. Every quantifier is over all
  hops, all chains, all cycles or all mantissa returns, and each is proved
  for all such objects (Theorem U is an algebraic identity; the daggers are
  its exact compositions).
- Induction presupposing termination: not present; no induction on orbit
  length is used, and no statement concerns termination or divergence.
- Probabilistic or averaging heuristics as proofs: not present in the claim
  or proof. The break_ledger page's "generic supply ~2 per hop" remark is
  labelled as an unproved residual and is not consumed.
- Circular use of a statement equivalent to the claim: not present. The
  cycle constraint A > D L3 is derived from P > 1, which follows from
  Theorem U's carry positivity, not from any cycle assumption.
- Exceptional sets dropped from density arguments: inapplicable; no density
  argument.
- Finite verification cited as more than base-case coverage: not present as a
  defect. The exhaustive Theorem U sweep (x < 2^19) and the grids are
  illustrative of algebraically proved statements; the finite claims of the
  statement (the census list below 2*10^6, the threshold minima) are finite
  claims and are checked finitely, and were reproduced independently here.
- Convergence of a relaxed system standing in: inapplicable.
- Collatz-specific 2-adic conjugacy misuse: not present. All objects are
  integer orbits under T; the 2-adic congruence 2^v x' = -1 (mod 3^d) is a
  consequence of the integer identity, not a shift-space transport.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no axiom-system
  or certificate-class extension is classified).
- Uniformity over an infinite family from finitely many instances: not
  present. E1's constants (143/10, 9) are derived for every D by the algebra
  E1a/E1b, and the fenced thresholds state their fence Q explicitly. The
  census list is stated with its finite range.
- Extremal claims audited in the claim's own units: the threshold minima are
  "criterion-exact minima" and were recomputed in the criterion's own units
  ((2^d - 1) d ln2 against 57 Q^2, exact rational brackets on ln 2): 80 passes
  and 79 fails at 10^12; 662 passes and 661 fails at 10^100 (also
  120/199/331 at 10^18/10^30/10^50 and the tight 51/418). The window's
  "left equality iff tight" was recomputed exactly.
- Consequence sentences as claim surfaces: each "hence" was attacked
  separately: W + X > D(L3 - 1) (from log2 P > 0), n_1 + 2X > (2L3 - 3) D
  (from W <= (D + n_1)/2), > (4/25) D (from 3^50 > 2^79), X > (L3 - 3/2) D
  when n_1 = 0, > (2/25) D, X = ceil(D(L3-1)) - W under x_min >= W/ln2,
  (d_W - d_0) + X > D(L3 - 3/2) for all-deep returns. All hold; see (c).
- Carry hypotheses actually used: the deficit-pinning sentence carries its
  hypothesis x_min >= W/ln 2 on the statement surface; K-dagger carries
  "all hop depths >= 2" and leaves d_W free, as the proof uses. C-dagger's
  fence Q <= 10^100 and E1's "no fence" are both stated. No hypothesis is
  used silently.
- A composition inherits its unproved premises: PARTIAL FAILURE, filed as
  Findings 1 and 2. The proof consumes L376 for a fenced measure inequality
  that L376's statement field does not state (Finding 1), and both L376 and
  L328 stand at tier 0 (Finding 2). The statement surface does disclose both
  consumptions.
- Reproducibility notes are claims: the evidence index's "run `python
  main.py` (full, ~2 s) or `python main.py --quick` (~0.2 s); exit 0 is
  green" and the card's "(exit 0)" were rerun verbatim from the frozen bytes:
  full run exit 0, 17/17 checks, 1.86 s wall; `--quick` exit 0, 17/17;
  `--help` exit 0. The docstring's twelve check groups match the seventeen
  printed checks.
- Verifier quotations are claims: the card asserts tier 0 and records that no
  independent report or grade is retained; no verifier ruling is quoted as
  standing. Nothing to refute.
- Verdict words spelled in full: this report writes refutation-failed and
  refuted-as-stated in full.
- Certified-bracket functions fail loudly: the evidence's brackets
  (`log2_enclosure(3, 800)`, the ln 2 series with explicit tail) are fixed
  enclosures with no iteration cap; both were checked here: lo3 < L3 < hi3
  against the exact power bracket 2^p < 3^200000 < 2^{p+1}, and the ln 2 tail
  bound 1/(121 * 2^120) is a valid strict upper bound on the series tail.
  The `realize` lifting loops in check 9 have no cap but terminate by the
  argument in their docstring and are followed by a forward raw-map check.
- A harness leg with no failing input is decoration: each load-bearing leg
  has a named failing input and was made to fail: removing 5631 from the
  expected census set (control1) fails check 5; claiming 79 at 10^12
  (control2) fails check 6; a fake carry 2^v + 1 (control3) fails check 1; a
  fake E1b constant (control4) fails check 7; a census hop cap of 1
  (control5) fails check 5. Exit code 1 in every case. Two legs are
  decoration: the E1a leg evaluates 512t - 1 >= 511t at three points, and
  the "duty ratio > 1/186 via 3^2226 > 2^3528" leg checks only a power
  inequality (Finding 3). Neither is load-bearing for the statement.
- A gate that reads caches instead of re-running is defective: not present;
  `main.py` recomputes everything on each run and reads no cached output.

Neighboring disciplines: no statistical inference is made (correlated-sample
discipline inapplicable); coverage of each check versus its claim is
addressed under (b) above and Findings 3-4.

## (c) Weakest steps, re-derived

1. **Theorem U's window and its equality case** (the identity every dagger
   composes). From x' = (3^d m - 1)/2^v, multiplying x' + 1 = 2^{d'} m' by 2^v
   gives 2^{d'+v} m' = 3^d m - 1 + 2^v, the identity. Put
   t = f - 1 = (2^v - 1)/(3^d m) with 3^d m = 2^v x' + 1. Lower bound:
   t >= 1/(2x'+1) iff (2^v - 1)(2x' + 1) >= 2^v x' + 1 iff
   (2^v - 2)(x' + 1) >= 0, true for v >= 1 with equality iff v = 1. Upper
   bound: t < 1/x' iff (2^v - 1) x' < 2^v x' + 1 iff -x' < 1, always. So the
   window and "left equality iff tight" are exact. Twin lane: with
   3^d m = 2^v x' - 1, the mirror inequalities read (2^v - 2)(x' - 1) >= 0
   and x' > 1, so strictness needs x' > 1 (Finding 5). Verified exhaustively
   by raw-map simulation (odd steps counted until an even value, halvings
   counted until odd) for all odd x < 2^20 on both lanes: zero violations.

2. **The Diophantine/Archimedean pinch in C-dagger and E1.** On a cycle or
   mantissa return, A-dagger (iii) gives 2^A = 3^D P with P > 1, so
   0 < A - D L3 = log2 P. Archimedean side: ln f_i < f_i - 1 < 1/x_{i+1}, so
   log2 P < sum_{i<W} 1/(x_{i+1} ln 2) <= W/(x_min ln 2); with all depths >= d,
   x_{i+1} >= 2^d - 1 and W <= D/d, so log2 P <= D/(d (2^d - 1) ln 2).
   Diophantine side: A/D = p/q in lowest terms with q <= D, so
   A - D L3 = D |L3 - p/q|. Fenced (L376, q <= D <= Q <= 10^100 < Q_57):
   > D/(57 q^2) >= 1/(57 D); combining, x_min < 57 D W/ln 2, and with the
   depth floor, (2^d - 1) d ln 2 < 57 D^2 <= 57 Q^2, contradicting the
   criterion. Unfenced (L328, all q): > D/(360 q^{14.3}) >= 1/(360 D^{13.3});
   with delta >= (143/10) log2 D + 9 we get 2^delta >= 512 D^{14.3}, so
   2^delta - 1 >= 511 D^{14.3} (since D^{14.3} >= 1), and
   delta (2^delta - 1) ln 2 >= 9 * 511 * ln 2 * D^{14.3} = 3187.8 D^{14.3}
   > 360 D^{14.3}; then log2 P < 1/(360 D^{13.3}) < log2 P, contradiction.
   E3 mirrors this with f_i - 1 = 1/(3^{d_i} m_i) <= 3^{-d_min} on tight hops
   and 6 * 729 * ln 2 = 3031.8 > 360. All constants recomputed exactly.
   The trivial cycle (d = 1, D = 1) satisfies none of the depth hypotheses,
   so no known cycle is a counterexample.

3. **L-dagger's class count and positivity.** Backward,
   m_i = (2^{d_{i+1}+v_i} m_{i+1} - (2^{v_i} - 1))/3^{d_i}. Integrality of
   m_{W-1} is one congruence on m_W modulo 3^{d_{W-1}} (2 is invertible mod
   3^k); given it, m_{W-1} = const + 2^e t as m_W = r + 3^{d_{W-1}} t, so the
   next condition is one class of t mod 3^{d_{W-2}}, i.e. one class of m_W
   mod 3^{d_{W-1}+d_{W-2}}; by induction one class mod 3^D. Each m_i is
   automatically odd (even minus odd, over an odd divisor), so the only parity
   condition is on m_W: exactly one odd class mod 2 * 3^D. For positive
   members, m_{i+1} >= 1 gives numerator >= 2^{v_i}(2^{d_{i+1}} - 1) + 1 > 0,
   so all m_i are positive odd integers and the realization lies in the
   positive integers. Exact valuations: 3^{d_i} m_i - 1 = 2^{v_i}(2^{d_{i+1}}
   m_{i+1} - 1) with odd second factor. Confirmed on 40 random words by
   direct CRT and by brute force over all odd m_W in [1, 2 * 3^D]: exactly
   one class each time, both tested members realize the word on the raw map.

Also re-derived: S-dagger's ledger. W = n_1 + n_{>=2} and
D >= n_1 + 2 n_{>=2} = 2W - n_1, so n_1 >= 2W - D and
n_1 + 2X >= 2(W + X) - D > 2D(L3 - 1) - D = (2L3 - 3) D; 3^50 > 2^79 gives
L3 > 79/50 so 2L3 - 3 > 4/25. K-dagger keeps the endpoint term
A = D - d_0 + d_W + W + X, giving (d_W - d_0) + W + X > D(L3 - 1), and
W <= D/2 when all depths >= 2. Deficit pinning: log2 P < W/(x_min ln 2) <= 1
puts the integer W + X in the open unit interval above the irrational
D(L3 - 1), forcing W + X = ceil(D(L3 - 1)).

## (d) Strongest attack

The strongest attack was a counterexample search against the two finite
sentences of the statement that the proof does not derive by algebra but
delegates to computation, using a structurally different route from the
author's:

- **K-dagger census.** The author's leg computes hops from the closed forms
  (v_2(x+1), 3^d m - 1) and caps each chain at 200 hops, so a longer all-deep
  chain would be silently classified as not all-deep and the leg would still
  pass. The reviewer's leg simulated the raw map T step by step (counting odd
  steps until an even value and halvings until an odd value), detected anchors
  by parity of the predecessor, used no hop cap, and terminated only on
  mantissa return or on a depth-1 anchor, for every x_0 = 3 mod 4 below
  2*10^6. Result: exactly {3, 23, 39, 5631}, with (W, D, X, spike) =
  (1, 2, 2, -1), (1, 3, 3, -2), (2, 5, 2, -1), (8, 29, 14, -5); 5631's word is
  depths (9, 3, 3, 2, 3, 4, 2, 3), valuations (6, 2, 1, 2, 6, 3, 1, 1). Every
  witness pays the ledger against the upper L3 bracket and satisfies
  2^v x' = -1 (mod 3^d) at every break. The longest all-deep run from any
  start in range is 17 hops, so the 200 cap cannot have hidden a return. The
  attack failed: the list is complete as stated.
- **Threshold minima.** Recomputed with an independent ln 2 enclosure
  (2 atanh(1/3) series with proven tail) in exact integers: 80/120/199/331/662
  pass and 79/119/198/330/661 fail; 51/418 likewise. The attack failed.
- **The consumed fenced measure.** Rather than trusting the citation, the
  reviewer computed the continued fraction of log2 3 from an exact rational
  enclosure (atanh series for ln 2 and ln(3/2) with proven tail bounds; width
  about 10^-346) and certified 260 common partial quotients. For
  q_k <= q < q_{k+1}, |L3 - p/q| >= |q_k L3 - p_k|/q, and the required
  constant is c_k = 1/(q_k |q_k L3 - p_k|). Maximizing over k <= 216 with the
  enclosure: max c_k <= 56.3944 at k = 13 (q_13 = 190537, a_14 = 55), so
  kappa = 57 holds for all 1 <= q <= q_217 - 1, and c_13 > 56 so 56 fails
  there; q_217 has 107 digits and exceeds 10^100; the largest partial
  quotient among a_1..a_217 is 55 (at indices 14 and 46). This matches the
  L376 statement's "56 fails at q_13 = 190537" and the proof's margin 1.0107.
  The attack on the fenced thresholds' arithmetic input failed.

No defect in the statement survived. The defects found (Findings 1-5) are in
citation fidelity, dependency standing, one evidence label, one evidence
design hazard, and one twin-lane edge; none is a counterexample and none
breaks a load-bearing step.

## (e) Dependencies

Dependency reading used: `collatz/standing.md` at `a9fa24a6a` (the frozen
revision is also the live tip of `main` at review time, so current and frozen
readings coincide). No `stale` mark appears on any of the three rows.

| id | status | tier | consumed for |
| --- | --- | --- | --- |
| L376 | proved | 0 | the fenced measure kappa = 57, Q <= 10^100: C-dagger, C1-dagger (80/662), E2 |
| L328 | proved | 0 | the unfenced measure eim(14.3, 360, 1): E1, E3 |
| L379 | proved | 0 | (the subject) |

- THEOREM U, A-dagger, S-dagger, K-dagger (including its census), L-dagger
  and R-dagger consume nothing beyond elementary arithmetic; (e) is
  satisfied vacuously for them.
- The fenced thresholds (80/662) and E2 rest on L376 at tier 0: a tier-0
  load-bearing citation, (e) FAILS for these sentences. Additionally the
  consumed inequality is not what L376's statement field asserts (Finding 1);
  the reviewer verified the inequality itself exactly (see (d)), so the
  mathematics does not depend on L376's page, but the corpus link as cited is
  a tier-0 premise.
- E1 and E3 rest on L328 at tier 0: a tier-0 load-bearing citation, (e) FAILS
  for these sentences. The reviewer did not and could not independently
  verify Rhin's 1987 measure within the read set; E1/E3 are exactly as strong
  as L328.
- The statement surface discloses both consumptions ("consuming the kappa =
  57 fenced measure of L376", "consumes the L328 depth law eim(14.3, 360,
  1)"). Under the contract's explicit-hypothesis reading, the implications
  "L376 measure => 80/662 kill" and "L328 measure => E1, E3" are what this
  review warrants; under the literal reading the kill sentences are
  unconditional theorems resting on tier-0 premises and cannot be carried to
  tier 1 until L376 and L328 are. The grader decides which reading the card
  exposes; the statement's wording ("consuming", "consumes") reads as a
  dependency declaration rather than as a conditional hypothesis.

## Attacks run

1. **Hop identity, algebraic re-derivation** (Theorem U, window, equality
   case, twin mirror): survived; see (c)1.
2. **Hop identity, exhaustive raw-map counterexample search** both lanes,
   x < 2^20, anchors and hop lengths taken from the raw map rather than the
   closed forms: zero violations; survived.
3. **Telescope composition** (A-dagger (i)-(iv)): re-derived by the weighted
   sum m_i 2^{A_i} 3^{D-D_i}; index identity expanded; survived.
4. **S-dagger ledger and consequences**, each "hence" separately: survived;
   constants 4/25, 2/25, 12/7, 2/7 recertified from 3^50 > 2^79, 3^12 > 2^19
   and exact L3 brackets.
5. **Deficit pinning**: hypothesis and integrality re-derived; twin
   witnesses checked; the trivial plus cycle fails the hypothesis (1 < 1/ln 2)
   so no plus-lane counterexample exists among known cycles; survived.
6. **K-dagger inequality**: re-derived with the endpoint term kept;
   survived.
7. **K-dagger witness list, uncapped raw-map census** below 2*10^6: exactly
   {3, 23, 39, 5631}; longest all-deep run 17 hops; survived.
8. **Fenced thresholds, exact recomputation** with an independent ln 2
   enclosure: 80/79, 120/119, 199/198, 331/330, 662/661 and 51/50, 418/417;
   survived.
9. **E1/E3 constants and grid**: 9 * 511 * ln 2 = 3187.8 > 360,
   6 * 729 * ln 2 = 3031.8 > 360, E1a algebra, exact 10th-power grid at the
   minimal hypothesis depth including off-grid D = 7^20; survived.
10. **L-dagger class count**, direct CRT plus brute force over all odd
    residues for 40 random words and forward raw-map realization: survived.
11. **R-dagger**: derived from A-dagger (iii) at each cut with the window's
    two budget forms; survived.
12. **Consumed L376 fenced measure, exact continued fraction**: kappa = 57
    valid to q_217 - 1, 56 fails at q_13; premise true; but see Finding 1 on
    what L376's statement actually asserts.
13. **Consumed L328 measure**: read against the proof's use; the proof uses
    exactly the two-sided all-p all-q form L328 states, with q <= D; no
    overuse; premise itself not verifiable in the read set.
14. **Evidence program audit**: full/quick/help runs (exit 0/0/0); leg-by-leg
    failing-input analysis; enclosure soundness check of
    `log2_enclosure(3, 800)` against 2^p < 3^200000 < 2^{p+1}; ln 2 tail
    bound checked; certification directions (LN2LO for passes, LN2HI for
    fails, L3HI for the K-dagger ledger) checked; five planted defects each
    flip exactly the targeted check and the exit code to 1.
15. **Edge cases**: trivial cycle against every kill hypothesis; twin pole
    x' = 1 (Finding 5); W = 0 chain (Finding 6); D = 1 in E1; mantissa
    returns versus cycles in C-dagger's "min over 1 <= i <= W" (the minimum
    odd element of a cycle is always an anchor, since an odd predecessor
    would be smaller); survived apart from the two nits.

## Findings

1. **Citation fidelity of the L376 consumption.** Severity: medium.
   Load-bearing: yes, for the fenced thresholds (80/662), C-dagger and E2
   only. The proof's Section 0 consumes from L376 "|L3 - p/q| > 1/(57 q^2)
   for all integers p and all 1 <= q <= Q_57 = q_217 - 1". L376's statement
   field does not state that inequality; it states THEOREM NO-U1-RETURN-PW
   (a u = 1 return bound whose fenced clause carries a log2 57 term) and
   "kappa = 57 is integer-optimal below the fence: 56 fails at
   q_13 = 190537". The measure's exact form (exponent 2 on q, the range of p)
   is inferred, not asserted by the cited statement. The reviewer verified
   the inequality exactly and independently (attack 12), so the statement is
   not endangered, but the proof as written uses more than its cited premise
   states. Repair: cite the page that states the fenced measure as a
   statement, or state and prove the elementary continued-fraction lemma in
   `_proof.md`.
2. **Tier-0 load-bearing premises.** Severity: medium (blocks tier 1 under
   (e)); load-bearing: yes, for the fenced thresholds/E2 (L376) and E1/E3
   (L328). Both premises stand at tier 0 in `standing.md` at `a9fa24a6a`.
   The unconditional sub-statements (U, A/S/K/L/R-dagger with the census)
   have no such dependency.
3. **Evidence check 4 label overstates; proof remark on hand certificates is
   wrong.** Severity: low; load-bearing: no (S-dagger (d) is not in the
   statement field). The label says the duty ratio
   (12 L3 - 19)/(6 L3 - 6) > 1/186 is certified "via 3^2226 > 2^3528", but
   the code only evaluates that power inequality, which is the 42nd power of
   3^53 > 2^84 (3528/2226 = 84/53) and adds nothing; the ratio is never
   computed. The bound does follow: g(L) = (12L - 19)/(6L - 6) is increasing
   and g(84/53) = 1/186 exactly, so 3^53 > 2^84 alone yields n_1 > W/186.
   Consequently the proof's Section 3 (d) remark that the hand certificates
   "alone reach the slightly weaker W/187" is incorrect (they reach W/186
   exactly; 1/g(L3) = 179.5 as the proof also says).
4. **Census hop cap is an unverified soundness assumption in the evidence.**
   Severity: low; load-bearing: no defect (the assumption is true). Check 5
   caps each chain at 200 hops and classifies a longer chain as not all-deep,
   so the leg would pass even if a >200-hop all-deep first return existed
   below 2*10^6. The reviewer's uncapped census shows the longest all-deep
   run is 17 hops, so the list {3, 23, 39, 5631} is complete; the program
   itself does not check that its cap was never hit. Repair: assert that no
   chain reached the cap.
5. **Twin-lane pole not excluded on the statement surface.** Severity: nit;
   load-bearing: no (every kill is plus-lane). The statement's "twin lane
   3x-1 has anchors x = 2^d m + 1" and "(negated on the twin lane)" do not
   exclude twin hops landing on x' = 1 (for example 3 -> 4 -> 1, also 11, 29,
   43, 171, 683, ...), where no (d', m') exists and the strict window
   inequality 1 - 1/x' < f degenerates to equality. The proof's Section 0
   excludes the pole explicitly and the evidence skips it.
6. **W >= 1 implicit.** Severity: nit; load-bearing: no. "C > 0 over any
   W-hop chain" needs W >= 1 (an empty chain has C = 0).
7. **Decoration leg.** Severity: informational. The E1a leg evaluates
   512t - 1 >= 511t at t = 1, 2, 10^6; the fact is algebraic and the leg
   cannot fail on any input the claim depends on. Harmless.

## Verdict

**refutation-failed.** No counterexample and no unproved load-bearing step was
found in the frozen statement or its proof; every displayed identity,
inequality, constant and finite list was re-derived or recomputed
independently and held. The dependency audit (e) fails at `a9fa24a6a` because
the two consumed premises L376 and L328 stand at tier 0, and the L376
consumption is cited for a clause its statement field does not assert
(Finding 1). The verdict on the mathematics therefore carries no tier-1
warrant for the fenced thresholds, E2, E1 or E3 until those premises stand at
tier >= 1 (or the card restates those sentences as explicit conditionals);
the unconditional sub-statements (THEOREM U, A-dagger, S-dagger, K-dagger with
its census, L-dagger, R-dagger) have no dependency obstacle.

## Limitations

- The reviewer's checks live in scratch and were not filed under the claim's
  `evidence/verify/` (the checkout was read-only by assignment); they satisfy
  the attack record, not the durable recomputation requirement, until an
  integrator files them.
- L328 (Rhin's effective measure) was consumed as stated and not verified;
  E1 and E3 inherit exactly its standing.
- The exhaustive Theorem U search reaches x < 2^20 only; its warrant is the
  algebraic proof, which was re-derived, not the search.
- The census completeness claim is finite and was verified only below
  2*10^6, as stated; the 200-hop cap's harmlessness (max run 17) is a
  computed fact for that range only.
- `tools` sources (`Checker`, `v2`, `evidence_parser`, `log2_enclosure`) were
  not read; their behaviour was checked from outside (exit codes under
  planted defects, enclosure against an exact power bracket, `v2` on spot
  values).
- The twin-lane displays were checked only where the statement makes them
  (identity, window, the two twin witnesses); no twin-lane kill is claimed.
- Whole-card exposure: the Significance, Doors, Current standing and Roadmap
  prose of `_index.md` entered context (non-mathematical; disclosed above).

## Independence facts

Fresh context; role and model only (fresh-context session, Claude Fable 5.1);
read only the allowed set plus the disclosed whole-card print; no messages
sent or received from any agent or person during the review; no delegation;
the frozen commit `a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc` resolves and its
paths are what was read; the review checkout stayed clean throughout; the
reviewer did not grade this report and asserts no tier.
