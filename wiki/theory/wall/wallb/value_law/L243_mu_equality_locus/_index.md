---
name: theory/wall/wallb/value_law/L243_mu_equality_locus
desc: |
  L243 (mu-equality locus of the trailing-one ladder): LS -- the
  census minimum mu_c(r+1, E') is the min of the trailing-ladder
  branch (bijective with the (r, E'-s) chains) and the loop-free
  branch; LS-REC -- the loop-free branch recurses over INTO-u
  censuses at the non-leaf preimages of 1; EQ-CHAR -- minima
  preservation iff the ladder weakly undercuts every u-anchored
  branch. Counts rise 3,5,6,7,8 (c = -1), fall 3,3,2,1,1 (c = +1);
  (5,+1) 2-cycle law rho'' = 25 rho + 7 2^E. Proved; map: M_{q,c}.
tags: []
sources: []
id: L243
statement: |
  CONVENTIONS. M_{q,c}, INTO-1 chains, ORBIT-ordered words, letters
  e_i, E = sum e_i, rho from the margin identity q^r v_0 = 2^E -
  c rho, and the census minima mu_c(r, E) (rho-minima at fixed q)
  as fixed on L253; INTO-u chains (v_0 -> ... -> v_R = u) and their
  censuses mu^u_c are the same objects anchored at u. At
  loop-admitting (q, c) (q + c a 2-power, the fixed-point set of
  L253), s = v_2(q + c) is the anchor self-loop letter. THEOREM LS
  (last-step dichotomy). At loop-admitting (q, c) the anchor
  self-loop letter is UNIQUE: 2^e - c = q iff e = s -- the anchor 1
  is its own backward parent via exactly the letter s, and its
  other backward parents are the higher preimages u = (2^e - c)/q,
  e != s. Partitioning the realized (r+1, E') INTO-1 chains
  (r+1 >= 2) by the anchor-adjacent value u:
  mu_c(r+1, E') = min( q mu_c(r, E'-s) + 2^{E'-s} , LF_c(r+1, E') )
  where the first (u = 1, trailing-ladder) branch is BIJECTIVE with
  the realized (r, E'-s) chain set, LF_c is the minimum over chains
  whose anchor-adjacent value differs from 1, and an empty branch
  reads +infinity. THEOREM LS-REC (anchored-census recursion,
  R >= 2). LF_c(R, E') = min over the NON-LEAF higher anchor
  preimages u = (2^{e_u} - c)/q (e_u != s, q not dividing u) of
  [ q mu^u_c(R-1, E'-e_u) + 2^{E'-e_u} ], with empty minima
  +infinity; preimages divisible by q are backward leaves and feed
  nothing at R >= 2. The display is FALSE at R = 1 (leaf chains
  have empty prefix): witness (1, 6) at c = +1, realized via
  21 -> 1 while the right side is empty. COROLLARY EQ-CHAR. Write
  EQ(r, E) for minima preservation mu_c(r+1, E+s) = q mu_c(r, E) +
  2^E. Then EQ(r, E) holds iff the INTO-1 ladder branch weakly
  undercuts every u-anchored branch at (r+1, E+s) -- a finite
  comparison of anchored census tables per cell -- and every beater
  trades a LARGER anchor-entry letter for a SMALLER prefix
  2-budget: the additive term 2^{E'-e_u} shrinks as e_u grows.
  DATA AT THE FENCE (q = 3, tables r <= 6, E <= 30; EQ pairs
  source r <= 5, E + s <= 30). Equality counts: c = -1 RISES
  3, 5, 6, 7, 8 over pair totals 15, 26, 25, 24, 23 (r = 1..5);
  c = +1 FALLS 3, 3, 2, 1, 1 over 14, 25, 23, 21, 19. The counts
  are monotone; the rates are not (c = -1 dips at r = 1 -> 2,
  c = +1 upticks at r = 4 -> 5). Beater censuses (anchor-entry
  values and WINNING entry letters -- first walk letters of
  loop-free-branch argmins at failing EQ pairs): c = -1: u in
  {11, 43, 683, 2731, 43691, 174763, 11184811}, letters
  {5, 7, 11, 13, 17, 19, 25} (e == 3 mod 6 absent -- the q | u
  leaves); c = +1: u in {5, 85, 341, 5461, 21845, 349525, 1398101,
  22369621, 89478485}, letters {4, 8, 10, 14, 16, 20, 22, 26, 28}
  (e == 0 mod 6 absent, the same fact). Underbidding without
  winning occurs and is excluded by the winning-entry reading: at
  c = -1 the letter-23 chains through u = (2^23 + 1)/3 = 2796203
  underbid the ladder branch at census cell (3, 29) yet attain no
  census entry. The r = 1 equality loci are exact: EQ(1, E) iff
  E in {1, 3, 5} at c = -1 (beater u = 43, e_u = 7) and iff E in
  {2, 4, 6} at c = +1 (beater u = 85, e_u = 8) -- EQ(1, .) is
  eventually constant FALSE, proved for every E (rank-1 censuses
  all have rho = 1, so EQ(1, E) is beater realizability, and the
  prefix congruence pins the killers at every even E >= 8 on
  c = +1 / odd E >= 7 on c = -1; _proof.md carries the paragraph, the
  loci realized exactly to E <= 60). PERIODICITY (honest negative): EQ is
  NOT bare-E-periodic at the period 2 3^{r-1} in the visible
  window (pair agreement 12/13, 16/19, 3/5 at c = +1, r = 1/2/3;
  13/14, 16/20, 1/7 at c = -1; the r = 3 window is
  fence-dominated -- data, not verdict); the equality comparison
  at source rank r lives at rank-(r+1) objects, so the correct
  comparison modulus is D_{r+1} = ord_{q^{r+1}}(2), one rank above
  the naive table period (L254's theorem, cited not re-claimed).
  GENERAL q. The trailing ladder EXISTS
  iff (q, c) is loop-admitting; injection and loop existence hold
  at (3, +1), (3, -1), (5, -1), (9, -1), (7, +1) (fence r <= 3,
  E <= 14; small-fence equality 6/15, 8/17, 6/7, 3/3, 7/7
  respectively), and no PERIOD-1 self-loop exists at (5, +1),
  (9, +1), (7, -1) (q + c not a 2-power). The dichotomy this
  claim's period-1 scope restates is "1 on a T-cycle vs not": the
  (5, +1) anchor carries the PERIOD-2 cycle {1, 3} (walk letters
  4 and 1 through the anchor), whose cycle-prepend obeys the block
  law rho'' = 25 rho + 7 2^E with E-shift 5 and holds on every
  in-fence realized (5, +1) chain. The LS partition identity is
  machine-checked at q = 3 only; the non-q=3 equality data are
  fence-bounded observations, never limit claims [map: M_{q,c},
  q in {3, 5, 7, 9}; INTO-1 anchoring (INTO-u where named);
  ORBIT-order words, walk order named where used]
status: proved
tier: 0
depends_on: [L253]
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T22:43:59Z
---

# theory/wall/wallb/value_law/L243_mu_equality_locus

[[theory/wall/wallb/value_law/_index|..]]

[[theory/wall/wallb/value_law/L243_mu_equality_locus/_proof|_proof]]: Proof of L243: LS in three observations (unique loop letter,
partition by anchor-adjacent value, ladder bijection), LS-REC in
one line from the suffix decomposition rho(W) = q rho(P) +
2^{E'-e_u} with the R = 1 boundary witness, EQ-CHAR as a finite
table comparison, and the (5, +1) period-2 block law.

[[theory/wall/wallb/value_law/L243_mu_equality_locus/evidence/_index|evidence/]]: Machine evidence for L243: the LS partition identity with the
per-cell bijection count, the LS-REC recursion against fresh
INTO-u censuses with the R = 1 witness, every pinned equality
count and beater census at the E <= 30 fence, the r = 1 loci,
the periodicity honest negative, the underbid-without-winning
exhibit, the drift guard, the (5, +1) cycle face, and the
general-q dichotomy. Quick ~0.1 s, full ~0.2 s.

***

**Significance.** The trailing-one ladder of
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]] injects each
census cell into its image cell with rho' = q rho + 2^E; whether the INJECTION
preserves MINIMA is the equality question this page answers structurally.
Theorem LS turns the question into a two-branch dichotomy -- the ladder branch,
carried bijectively from one rank down, against the loop-free branch -- and
Theorem LS-REC resolves the loop-free branch into anchored censuses at the
finitely many backward parents of the anchor. EQ-CHAR then makes minima
preservation a finite table comparison per cell, with a clean exchange
mechanism: every beater buys a smaller prefix 2-budget by paying a larger
anchor-entry letter. The equality locus is where the wall's census tables are
rigid under rank shifts; its opposite count trends at the two signs are the
visible shadow of the slack-width law recorded on the
[[research/wall/wallb/value_law/mu_equality_locus_l243/doors/slack_threshold_law/_index|slack_threshold_law]]
door. The exact criterion in-window is proved on
[[theory/wall/wallk/L262_slack_frontier_law/_index|L262]] (equality iff
sigma < sigma_fail(r) on ladder-defined cells, r <= 7, both signs); the
door's open residual is the fate of sigma_fail(r) past r = 7.

**Conventions.** All census objects are rho-minima, never value
minima -- the cell (6, 8) at c = -1 has mu = 1931 while its value
minimum is v_0 = 3, and the machine evidence guards the distinction.
INTO-u censuses are enumerated from the anchor u by the identical
backward walk. The dichotomy and the recursion are sign-blind in
FORM (identical statements at both signs); the sign content sits in
WHICH anchored censuses exist -- the loop-admitting set -- and in
the numeric rates. Form transports, values differ.

**Scope.** Everything quantified is exact and machine-checked at
q = 3 within the stated fence; the general-q legs verify the
existence dichotomy and the injection, not the partition identity.
The asymptotic fate of the two opposite count trends, any exact
per-cell criterion, and everything at r >= 7 are open here (the
in-window criterion is L262's IFF at r <= 7, recorded on the slack
door; rank r >= 7 is checked nowhere on this page). The wr2-lane census tables this
page's cells calibrate against are the terrain of
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]] and
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]; the
calibration values are reproduced inside this page's own
enumerations and never consumed as premises. The periodicity
modulus D_{r+1} = ord_{q^{r+1}}(2) and its shift-invariance theory
are the subject of
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]].

**The period-2 face.** The loop-admitting scope is a PERIOD-1 statement, and (5,
+1) is its standing counter-model against any attempt to read it as "no anchor
cycles off the admitting set": 1 is on the 2-cycle {1, 3} of M_{5,+1}, the cycle
prepend is realized on every in-fence chain, and its block law rho'' = 25
rho + 7 2^E (E-shift 5) is the two-step composition of the append algebra. The
general object is the anchor's T-cycle structure, with the 2-power law of L253
exactly the period-1 case; extending EQ-CHAR to period-k anchors is the
[[research/wall/wallb/value_law/mu_equality_locus_l243/doors/anchor_cycle_generalization/_index|anchor_cycle_generalization]]
door.

**How to verify.** Run `evidence/main.py` (quick < 1 s: identity
laws at a reduced fence plus the exact r = 1 loci, the (5, +1)
cycle face, and the general-q legs; full < 1 s: the complete
E <= 30 fence with every pinned count). See [_proof.md](_proof.md)
for the proofs -- LS is three lines from uniqueness of the loop
letter, LS-REC is one line from the walk-word suffix decomposition
rho(W) = q rho(P) + 2^{E'-e}.

**Area frame.** [[theory/wall/_index|The wall chapter's rigidity census:
whether the ladder injection preserves minima becomes a finite table
comparison per cell with the exchange mechanism explicit — every beater
buys prefix 2-budget by paying anchor-entry letters — and the sign
content sits in which anchored censuses exist, form transporting while
values differ]].

**Standing.** Proved (see [_proof.md](_proof.md)). Machine evidence
green in quick and full modes: the partition identity from disjoint
tallies with the bijection machine-counted per cell, the recursion
against freshly enumerated INTO-u censuses, the R = 1 boundary
witness, every pinned equality count, beater census, and
winning-letter set, the underbid-without-winning exhibit, the
periodicity agreements, the (5, +1) cycle face with its block law,
and the general-q dichotomy -- all in exact integer arithmetic.
Author-recorded (tier 0): this card describes an independent adversarial
adjudication charged to refute the claim that returned NOT REFUTED,
delivered the owed legs B/C and dispositioned three menu concerns whose
fixes were folded into the page; the reviewer's legs A/B/C are retained
runnable under
[[theory/wall/wallb/value_law/L243_mu_equality_locus/evidence/verify/_index|evidence/verify/]]
as reviewer legs. No report of that adjudication (subject revision,
paths, scope, verdict, independence section) and no grade by a separate
grader is retained, so the description confers no tier. The consumed
premise L253 reads tier 0 in the live ledger (as of 2026-09-17 it read
tier 1).

## Roadmap

- [x] Proved: LS, LS-REC (with the R = 1 boundary witness), EQ-CHAR,
  and the (5, +1) period-2 block law, all on [_proof.md](_proof.md).
- [x] Adversarial adjudication described in Standing returned
  NOT REFUTED, with second-route legs A/B/C retained runnable
  under `evidence/verify/` and the three menu concerns
  dispositioned; no report or grade is retained.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject revision, paths and verdict, graded by a separate
  grader, with the dependency L253 reading tier at least 1 at
  filing (it reads tier 0 in the live ledger). The adjudication
  described in Standing left only its legs there.
- [x] Evidence green quick and full: the partition identity with the
  per-cell bijection, LS-REC against fresh INTO-u censuses, every
  pinned count and beater census at the E <= 30 fence, the r = 1
  loci exact to E <= 60, and the general-q legs.
- [ ]
  [[research/wall/wallb/value_law/mu_equality_locus_l243/doors/slack_threshold_law/_index|slack_threshold_law]]
  (open): the per-cell criterion is proved in-window by L262 (EQ iff
  sigma < sigma_fail(r), r <= 7, both signs); open is the fate of
  sigma_fail(r) past r = 7.
- [ ]
  [[research/wall/wallb/value_law/mu_equality_locus_l243/doors/anchor_cycle_generalization/_index|anchor_cycle_generalization]]
  (dormant): the period-k dichotomy, cycle-census recursion, and period-k
  EQ-CHAR.
- [ ] Fenced scope: the LS partition identity is machine-checked at
  q = 3 only; the count trends have no asymptotic verdict; rank
  r >= 7 is checked nowhere on this page.

**Next:** 1. Push the slack door's residual via EQ-CHAR's reduction
to anchored-census comparisons read at the modulus D_{r+1} --
eventual V-table periodicity makes the criterion a finite check per
rank; L262 reduces the fate of sigma_fail(r) to the growth of the
cheapest INTO-u spines. 2. Extend the fence past r = 7 to read
sigma_fail(r) there; both staked width laws (r + 5 widening, collapse
to 1) are already refuted at r = 6, 7 by L262. 3. Wake the
anchor-cycle door on the worked (5, +1) instance: the missing piece
is whether the cycle branch is bijective with a rank-shifted chain
set without the loop-letter uniqueness the k = 1 proof uses.
4. Machine-check the LS partition identity at the loop-admitting
pairs beyond q = 3 -- (5, -1), (9, -1), (7, +1).

## Research

Approaches and exploratory work concerning L243 are collected in
[[research/wall/wallb/value_law/mu_equality_locus_l243/_index|its research collection]].
