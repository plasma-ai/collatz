---
name: theory/wall/wallk/L262_slack_frontier_law/_proof
title: Proof of L262 (the slack-frontier law)
desc: |
  Proof of L262: margin identity and channel value by one-line
  induction; anchor-adjacent split (self-loop rung s vs non-leaf
  beater entries e_u, leaves sterile), giving mu(R+1, E) as a min
  of branch values; ladder = self-loop branch, so equality fails
  iff a beater undercuts; frontier = cheapest defined beater
  entry, strictness by 2-power dominance; exhaustive in-window
  certification of the law, the IFF, both refutations, the r = 4
  tie, and the monotone floor.
tags: []
sources: []
created: 2026-07-23T23:09:18Z
updated: 2026-10-07T22:45:16Z
---

# Proof of L262 (the slack-frontier law)

***

The claim is a finite, exactly-fenced assertion (q = 3, depth
pairs r <= 7, E <= 30, both signs); its proof is a structural
decomposition that reduces everything to a finite exact
computation, plus that computation. The decomposition explains WHY
the frontier is a min of entry-plus-spine sums and why the failure
is a strict undercut; the enumeration certifies the executed
values and the two directions of the IFF.

## 1. Chains, the channel value, and the margin identity

A backward INTO-1 chain of depth R is a walk from the anchor:
v_R -> v_{R-1} -> ... -> v_1 -> v_0 = 1, where each step satisfies
3 v_j + c = 2^(g_j) v_{j-1} with every v_j an odd positive integer
and g_j >= 1; the budget is E = g_1 + ... + g_R. Its channel value
rho is defined by the MARGIN IDENTITY 3^R v_R + c rho = 2^E. The
identity determines rho and it propagates under deep-end
extension: if 3^R v_R + c rho = 2^E and the chain is extended one
step at the deep end via 3 u + c = 2^e v_R, then multiplying by
2^e and substituting gives 3^(R+1) u + c (2^e rho + 3^R) =
2^(E+e), i.e. rho extends by rho -> 2^e rho + 3^R -- a one-line
induction from the base rho = 0 for the empty chain. The census at
a cell (R, E) records the count of chains and the minimum channel
value mu(R, E).

## 2. The anchor-adjacent split

Classify a depth-(R+1) chain by its anchor-adjacent step, the
arrival v_1 -> 1 with 3 v_1 + c = 2^(g_1):

- v_1 = 1: the arrival letter is the anchor SELF-LOOP rung
  3 + c = 2^s, s = v_2(3 + c) (s = 1 at c = -1, s = 2 at c = +1),
  and the rest of the chain is a depth-R INTO-1 chain of budget
  E - s.
- v_1 = u, a NON-LEAF anchor preimage (3 u + c = 2^(e_u), u odd,
  not divisible by 3): the rest is a depth-R INTO-u chain of
  budget E - e_u. The entry letters e_u run over the odd letters
  >= 5 at c = -1 and the even letters >= 4 at c = +1 with
  2^(e_u) = -1 mod 3 resp. 1 mod 3 filtered to non-leaf u --
  entry-letter parity is itself a one-bit sign read.
- v_1 divisible by 3: a LEAF -- it has no odd preimages (a
  preimage would need 2^e u' - c = 0 mod 3 with 3 | u', which
  fails), so no chain of depth >= 2 arrives through it.

If the suffix INTO-u chain has channel value rho_u at (R, E'),
the composite chain at (R + 1, E' + e_u) has channel value
3 rho_u + 2^(E') -- direct from the margin identity, using
2^(e_u) - 3u = c. The same formula with u = 1, e_u = s gives the
self-loop branch. Consequently, at every cell:
mu(R + 1, E) = min( 3 mu(R, E - s) + 2^(E - s),
min over non-leaf u of [ 3 mu_u(R, E - e_u) + 2^(E - e_u) ] ),
each branch present when its suffix cell is nonempty.

## 3. The ladder and what equality means

The LADDER value at (R + 1, E) is the first branch:
3 mu(R, E - s) + 2^(E - s), defined exactly when the prefix cell
(R, E - s) is nonempty. It is the channel value of an actual chain
(extend the minimal depth-R chain through the self-loop), so
always mu(R + 1, E) <= ladder where defined. The pair-r EQUALITY
mu(r + 1, E) = ladder(r + 1, E) therefore holds at a
ladder-defined cell iff NO beater branch strictly undercuts the
ladder there. Ladder-definedness inherits the letter-parity
grammar of depth-1 cells: the depth-1 INTO-1 letters are exactly
the odd letters (c = -1) resp. even letters (c = +1), so at pair
r = 1 the defined cells sit on even slacks only -- the
definedness-parity effect.

## 4. The frontier law

By Section 2, a beater branch exists at (r + 1, E) iff some
non-leaf u has an INTO-u census cell (r, E - e_u); the least such
E for a given u is e_u + B_u(r) (or, when that lands on a
ladder-undefined cell, the least defined landing above it -- the
walk-up). Hence the least ladder-defined E at which equality CAN
fail is min_u [e_u + B_u(r)] restricted to defined landings; the
law asserts this bound is EXACT: at that E the cheapest beater
strictly undercuts (failure occurs), and below it no defined cell
fails (no holes). Strictness at the frontier is the dominance of
the 2-power terms: the ladder branch carries 2^(E - s) while a
beater carries 2^(E - e_u) with e_u > s. At both signs the
dominance holds in-window (verified cell-by-cell; the beater's
minimal rho_u never absorbs the 2-power gap). No one-line bound
replaces the check at c = +1: an INTO-u chain satisfies
3^R v + c rho_u = 2^(E') u, so only rho_u < 2^(E') u follows, and
rho_u < 2^(E') can fail (u = 341, chain 151 -> 227 -> 341, word
(1, 1), has rho_u = 5 > 4 = 2^(E')). The
enumeration (exact integer arithmetic, all INTO-1 and INTO-u
censuses to depth 8, E <= 30) certifies, at all 14 (sign, r)
pairs: E_fail(r) = min_u [e_u + B_u(r)] on defined landings, with
strict undercut at every frontier cell -- executed values
8, 10, 12, 14, 16, 18, 19 (c = -1, law entries u = 43, 43, 11,
11*, 11, 11, 11 as budget minimizers) and 10, 9, 10, 11, 13, 16,
18 (c = +1, law entry u = 85 at r = 1, then u = 5). At r = 4,
c = -1 the frontier is an entry TIE, e_11 + B_11(4) = 5 + 9 =
7 + 7 = e_43 + B_43(4) = 14, and the CELL-VALUE winner is 43
(branch value 3 mu_43(4, 7) + 2^7 = 383 < 869 = the u = 11
branch): the law is a statement about values; achiever uniqueness
fails and is not claimed.

## 5. The threshold IFF

Both directions are certified exhaustively on ladder-defined
cells, every pair r <= 7, both signs: strictly below the frontier
slack sigma_fail(r) = E_fail(r) - s(r + 1) there are NO holes
(equality at every defined cell), and at or above it there is NO
equality anywhere in-window. Together: equality iff
sigma < sigma_fail(r) -- an exact IFF, not a one-sided threshold.

## 6. The double refutation

Two monotone profiles for the first-inequality slack were staked
from the calibration window r <= 5, where the executed slacks run
6, 7, 8, 9, 10 (c = -1: linear widening r + 5) and 6, 3, 2, 1, 1
(c = +1: monotone collapse toward slack 0). Both are FALSE as
laws. Extension to r = 6, 7 executes 11, 11 at c = -1 -- the
widening STALLS at r = 7 (11, not the linear 12) -- and 2, 2 at
c = +1 -- the floor RISES from 1 back to 2. Each staked profile
was a window shadow of the true min-of-sums object: sigma_fail
inherits the irregular growth of the beater-entry minimum
(per-rung increments 3, 2, 2, 2, 2, 1 at c = -1 over values
7, 10, 12, 14, 16, 18, 19; 4, 1, 1, 2, 3, 2 at c = +1 over
5, 9, 10, 11, 13, 16, 18), minus the rung price s per rung; no
monotone profile fits the executed increments. This is a theorem
against extrapolation: the frontier is governed by cheapest-spine
growth, which is irregular in-window. Beyond the window the spine
entry is a lower bound for E_fail at both signs (Section 4's no-holes
direction needs only the absence of a beater), and the frontier
equals it wherever the strict undercut persists, which Section 4
certifies only in-window; the asymptotic fate is the open
spine-growth question recorded on the door, in that scope.

## 7. Sign face and corroboration

The decomposition in Section 2 is sign-blind in form; the sign of
c enters at exactly two points -- the rung price s = v_2(3 + c)
(1 vs 2) and the beater data (which u exist, with which entry
letters and which B_u tables). Widening-vs-collapse of the slack
frontier is the sign of (spine growth - s). Corroborating
mathematics: the identical law, achievers, and slacks have been
derived independently from separate census machinery at all 14
(sign, r) pairs with strict undercuts, including the r = 4 tie
arithmetic (383 < 869); and the MONOTONE FLOOR LEMMA
B_u(r + 1) >= B_u(r) + 1 holds constructively (removing the
deep-end step of a depth-(r + 1) cheapest chain leaves a depth-r
chain of budget at least one smaller), bounding the spine growth
below by one per rung.
