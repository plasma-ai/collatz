---
name: theory/wall/wallk/L262_slack_frontier_law
desc: |
  L262 (slack-frontier law): at q = 3, both signs, INTO-1 odd
  domain, the first ladder-equality failure at depth r is
  E_fail(r) = min_u[e_u + B_u(r)] over non-leaf anchor preimages u
  (entry 2^(e_u) = 3u + c), restricted to entries landing on
  ladder-defined cells; equality iff sigma < sigma_fail(r) is an
  exact IFF, r <= 7. Both staked monotone profiles refuted as
  window shadows; sign enters only via s = v_2(3 + c) and the
  beater B-spines; spine growth irregular. Proved; map: charter
  M_{3,c}, Syracuse form.
tags: []
sources: []
id: L262
statement: |
  Work in the charter family M_{q,c} at q = 3 (odd step
  x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
  the 3n-1 cousin), in Syracuse block form on odd v, INTO-1 odd
  domain, ORBIT-order words; the shared tools package fixes the
  definitions. Non-leaf anchor preimages are the odd u with
  2^(e_u) = 3u + c (entry letter e_u) that admit backward chains;
  B_u(r) is the cheapest total budget (letter sum) of a depth-r
  backward chain INTO u. The census records, per cell (depth R,
  budget E), the least channel value mu(R, E) = min rho over
  backward INTO-1 chains there; the LADDER value at (R, E) is
  3 mu(R - 1, E - s) + 2^(E - s), the anchor self-loop extension
  (rung price s = v_2(3 + c)) of the minimal depth-(R - 1) chain,
  DEFINED exactly when the prefix cell (R - 1, E - s) is nonempty.
  The depth PAIR r compares mu(r + 1, E) against the ladder value
  at (r + 1, E) on ladder-defined cells, in the slack coordinate
  sigma = E - s(r + 1); at r = 1 only even slacks are
  ladder-defined (the definedness-parity effect). Then, for every
  depth pair r = 1..7 and both signs: (1) FRONTIER LAW: the least
  E at which the pair-r equality fails is exactly E_fail(r) =
  min_u [e_u + B_u(r)], the minimum over non-leaf anchor preimages
  u restricted to entries landing on ladder-defined cells, and the
  beater entry STRICTLY undercuts at its frontier cell; slack form
  sigma_fail(r) = min_u[e_u + B_u(r)] - s(r + 1). Executed
  frontier: E_fail = 8, 10, 12, 14, 16, 18, 19 at c = -1 and
  10, 9, 10, 11, 13, 16, 18 at c = +1 -- the +1 side's negative
  step 10 -> 9 is the definedness-parity effect at r = 1 (the
  unrestricted entry min 5 = e_5 + B_5(1) lands on a
  parity-undefined cell; the defined frontier is 10 via u = 85).
  (2) THRESHOLD FORM, STRENGTHENED TO AN IFF: on ladder-defined
  cells, equality holds iff sigma < sigma_fail(r) -- no holes
  strictly below the frontier slack, no equality at or above it --
  every r <= 7, both signs. (3) DOUBLE REFUTATION: both monotone
  threshold profiles extrapolated from the r <= 5 window are FALSE
  -- window shadows. The first-inequality slacks run
  6, 7, 8, 9, 10, 11, 11 at c = -1 (r = 1..7): the staked linear
  widening w(r) = r + 5 STALLS at r = 7 (11, not 12); they run
  6, 3, 2, 1, 1, 2, 2 at c = +1: the staked monotone collapse to
  slack-0-only breaks -- the floor RISES from 1 back to 2 at
  r = 6, 7. (4) SIGN FACE: the law is sign-blind in form; sign
  enters at exactly two points -- the rung price s (1 vs 2) and
  the beater anchor sets with their B-spines. Widening-vs-collapse
  is the sign of (spine growth - s), and the spine growth is
  IRREGULAR: the unrestricted beater-entry min min_u[e_u + B_u(r)]
  runs 7, 10, 12, 14, 16, 18, 19 (per-rung growth
  3, 2, 2, 2, 2, 1) at c = -1 and 5, 9, 10, 11, 13, 16, 18
  (growth 4, 1, 1, 2, 3, 2) at c = +1 -- no monotone profile fits,
  which is exactly why both staked profiles died. Frontier
  achievers: c = -1: 43, 43, 11, 43, 11, 11, 11 -- the r = 4
  frontier is an entry TIE, e_11 + B_11(4) = 5 + 9 = 7 + 7 =
  e_43 + B_43(4) = 14, won by 43 on branch value (383 < 869), so
  the law is a statement about VALUES, never about achiever
  uniqueness; c = +1: 85, then 5 six times (takeover at r = 2).
  (5) CORROBORATING MATHEMATICS: the frontier law has been
  re-derived from independent census machinery at all 14 (sign, r)
  pairs with achievers and slacks matching exactly and the r = 4
  tie arithmetic reproduced (383 < 869), and the constructive
  MONOTONE FLOOR LEMMA B_u(r + 1) >= B_u(r) + 1 holds on
  doubly-defined cells. FENCES: q = 3; depth <= 8 (pairs
  r <= 7); window E <= 30; B_u tables are window-cut at high
  (u, r); the frontier min is never window-limited
  (E_fail <= 19 << 30 at every r). The asymptotic fate of
  sigma_fail is the NAMED OPEN residual: it reduces exactly to the
  growth of the cheapest INTO-u spines, both signs [map: charter
  family M_{3,c}, Syracuse block form; the shared tools package
  fixes the definitions].
status: proved
tier: 0
lean: Collatz.L262.claim
depends_on: [L212]
created: 2026-07-23T23:20:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/wall/wallk/L262_slack_frontier_law

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L262_slack_frontier_law/_proof|_proof]]: Proof of L262: margin identity and channel value by one-line
induction; anchor-adjacent split (self-loop rung s vs non-leaf
beater entries e_u, leaves sterile), giving mu(R+1, E) as a min
of branch values; ladder = self-loop branch, so equality fails
iff a beater undercuts; frontier = cheapest defined beater
entry, strictness by 2-power dominance; exhaustive in-window
certification of the law, the IFF, both refutations, the r = 4
tie, and the monotone floor.

[[theory/wall/wallk/L262_slack_frontier_law/evidence/_index|evidence/]]: Machine evidence for L262: entry-letter anchor-preimage sets both
signs, the margin identity across both INTO-1 censuses, ladder
consistency below the frontier, the frontier law E_fail(r) =
min_u [e_u + B_u(r)] at all 14 (sign, r) pairs, the executed spine
and slack profiles refuting both monotone stakes, the r = 4 entry
tie decided on branch value, the monotone floor B_u(r+1) >=
B_u(r) + 1, the threshold IFF on ladder-defined cells, and the
equal-slack loci {0, 2, 4} at r = 1.

***

**Significance.** The slack-frontier law is the census stratum's exact failure
mechanism: it replaces two competing monotone guesses about where ladder
equality breaks with a single structural formula. Equality at a cell does not
erode gradually or by a per-sign monotone schedule; it fails at exactly the
budget where the cheapest beater -- a backward chain into some anchor preimage
u, entered through u's letter e_u -- becomes affordable, and the failure is a
strict undercut at that cell. Both previously staked profiles (a linear widening
on the -1 side, a monotone collapse on the +1 side) were correct on the
calibration window and false as laws; each was a window shadow of the same
min-of-sums object read on too short a prefix. What survives is stronger than
either stake: on ladder-defined cells the threshold form is an exact IFF, both
signs, at every depth in the window. The law also localizes the sign of the
whole phenomenon: the form is sign-blind, and the two signs differ only through
the rung price s = v_2(3 + c) and through which anchor preimages exist with
which cheapest-spine tables. Whether the -1 frontier keeps widening and the +1
floor stays bounded is not decided by the law. Beyond r = 7 the spine entry
bounds the frontier from below at both signs, and is the frontier exactly
wherever the beater's strict undercut persists (certified only in-window); the
cheapest INTO-u spines' growth is the open residual behind
[[research/wall/wallk/slack_frontier_law_l262/doors/spine_growth_residual/_index|the
spine-growth door]].

**Conventions.** Backward INTO-1 census at q = 3, ORBIT-order words,
both signs; cells indexed by depth r and window budget E, slack
sigma = E - s(r + 1). Ladder-definedness and the census-vs-ladder
equality are the tower objects of the chain-structure stratum
([[theory/wall/chains/L212_chain_structure_theorem/_index|L212]]); the
depth-1 rung price s = v_2(3 + c) is the same price object exhibited
across the census stratum (e.g. exhibit E0 of
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]]). The
beater anchor sets in-window are, at c = -1, the u with entry
letters e_u = 5, 7, 11, 13, 17, 19, 23, 25, 29 (u = 11, 43, 683,
2731, 43691, 174763, 2796203, 11184811, 178956971), and at c = +1
the u with e_u = 4, 8, 10, 14, 16, 20, 22, 26, 28 (u = 5, 85, 341,
5461, 21845, 349525, 1398101, 22369621, 89478485) -- entry-letter
parity is itself a sign read (odd e_u iff c = -1).

**Scope and fences.** Everything numeric is in-window: q = 3,
depth <= 8, E <= 30. The B_u(r) tables are window-cut at high
(u, r) (a depth-r chain into a large u can exceed E <= 30, leaving
that table entry undefined in-window); the frontier min itself is
never window-limited, since E_fail <= 19 at every r with eleven
budget units of headroom. The law is exact where stated and claims
nothing beyond r = 7; in particular the shape of sigma_fail beyond
the window is open, and the irregular executed growth data above is
part of the claim precisely because it bars every monotone
extrapolation staked from r <= 5.

**Area frame.** [[theory/wall/_index|The wall chapter's caution against
window shadows — instance-supported patterns mistaken for laws —
is this claim's double refutation made exact: both staked monotone
profiles were correct on the calibration window and false as laws,
replaced by the min-of-sums frontier with an exact in-window IFF,
and the sign face is localized to the rung price and the beater
spines]].

**Standing.** Proved in-window. The frontier law and threshold IFF
are machine-verified at all 14 (sign, r) pairs with strict undercut
at every frontier cell, and the identical law has been derived
independently from separate census machinery with matching achievers
and slacks (including the r = 4 tie, decided on branch value
383 < 869) together with a constructive monotone floor
B_u(r + 1) >= B_u(r) + 1. The asymptotic fate of sigma_fail -- and
with it the widening-vs-collapse dichotomy between the signs -- is
open. Beyond r = 7 the spine entry min_u[e_u + B_u(r)] on defined
landings is a lower bound for E_fail at both signs, exact wherever
the strict undercut persists, which is certified only in-window
(proof, Section 4); the statement's "reduces exactly" is read in
that scope. The declaration named in the `lean:` field,
`Collatz.L262.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so
the card stays author-recorded (tier 0).

## Roadmap

- [x] Proved in-window (q = 3, pairs r <= 7, E <= 30, both signs):
  the frontier law E_fail(r) = min_u[e_u + B_u(r)] and the
  threshold IFF machine-verified at all 14 (sign, r) pairs, with
  strict undercut at every frontier cell.
- [x] Both staked monotone profiles refuted as window shadows --
  the -1 linear widening stalls at r = 7, the +1 collapse floor
  rises back to 2 at r = 6, 7.
- [x] Corroborated: the identical law re-derived from independent
  census machinery with matching achievers and slacks (including
  the r = 4 entry tie, decided on branch value 383 < 869), plus
  the constructive monotone floor B_u(r + 1) >= B_u(r) + 1.
- [x] Machine evidence green; the grade is the author's (tier 0).
- [ ] The asymptotic fate of sigma_fail -- the widening-vs-collapse dichotomy
  between the signs -- is open; the growth of the cheapest INTO-u spines bounds
  it below, and decides it wherever the strict undercut persists:
  [[research/wall/wallk/slack_frontier_law_l262/doors/spine_growth_residual/_index|spine_growth_residual]].

**Next:**

1. Push
   [[research/wall/wallk/slack_frontier_law_l262/doors/spine_growth_residual/_index|spine_growth_residual]]:
   a closed form or asymptotic rate for B_u(r) at the stabilized achievers
   (u = 11 and 43 at c = -1, u = 5 at c = +1) settles the dichotomy outright.
2. Try the one-sided decisions the door names: prove the c = -1
   spine minimum grows strictly faster than one per rung on
   average (widening persists), or the c = +1 minimum at exactly
   two per rung on average (collapse floor bounded) -- either
   alone decides its sign.
3. Attack the spines as the door frames them: the cheapest depth-r
   chain into a fixed u is a shortest-vector-type question in the
   realized residue-class structure of backward words, and the
   ladder side is rigid (equal-slack loci stable to E <= 30) --
   the volatility lives entirely in the spines.

## Research

Approaches and exploratory work concerning L262 are collected in
[[research/wall/wallk/slack_frontier_law_l262/_index|its research collection]].
