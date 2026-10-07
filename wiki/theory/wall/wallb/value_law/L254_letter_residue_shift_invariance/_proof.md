---
name: theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_proof
title: Proof of L254 (letter-residue shift invariance)
desc: |
  Proof of L254: P1 in three moves (integral position change with
  q-valuation r-1, one factor q consumed per downstream step, even
  positive increments preserving integrality/oddness/positivity),
  the exact tightness trichotomy, D_r = 2 3^{r-1} at q = 3 by
  lifting the exponent, the D_{r+1} comparison modulus, cell-set
  periodicity by pigeonhole, and the in-window strip/tail and
  collapse statements with their fences.
tags: []
sources: []
created: 2026-07-23T23:45:00Z
updated: 2026-10-07T19:53:05Z
---

# Proof of L254 (letter-residue shift invariance)

***

Conventions as in the statement; chain, word, rho, and census
objects as fixed on
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]]
and
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]]. Fix
odd q >= 3, c = +-1, and an odd anchor a with q not dividing a.
The backward walk from a along the walk word (f_1, ..., f_r) is
v_0 = a, v_j = (2^{f_j} v_{j-1} - c)/q; the word REALIZES an
INTO-a chain iff every v_j is a positive integer (oddness is then
automatic: the numerator 2^{f} v - c is odd and q is odd). Note
two structural facts used throughout.

- **Backward leaves.** If q | v then 2^{f} v - c == -c (mod q) is
  never divisible by q: a q-divisible value has no backward
  parent. Hence on a realized depth-r word every INTERIOR value
  v_0, ..., v_{r-1} is coprime to q (v_0 = a by hypothesis; each
  v_j with j < r takes a further backward step).
- **Shift congruence at a position.** A backward step from v with
  letter f is integral iff 2^{f} v == c (mod q). Replacing f by
  f + t keeps this congruence iff 2^{t} == 1 (mod q).

## Theorem P1, three moves

Let (f_1, ..., f_r) realize an INTO-a chain, fix a position j, and
let D = D_r = ord_{q^r}(2), so q^r | 2^{D} - 1 by definition of
the multiplicative order.

1. **The position change is integral with q-valuation >= r - 1.**
   Replacing f_j by f_j + D changes v_j to v_j + Delta_j with
   Delta_j = 2^{f_j} (2^{D} - 1) v_{j-1} / q. The factor
   2^{D} - 1 carries q-valuation >= r, the denominator consumes
   one, and v_{j-1} is coprime to q (interior value or the anchor
   itself), so Delta_j is a positive integer with
   v_q(Delta_j) >= r - 1. It is even (factor 2^{f_j}, f_j >= 1).

2. **Each downstream step consumes exactly one factor q.** For
   i >= j the shifted walk satisfies v'_{i+1} - v_{i+1} =
   2^{f_{i+1}} (v'_i - v_i)/q, i.e. Delta_{i+1} =
   2^{f_{i+1}} Delta_i / q: the numerator of the shifted step is
   (2^{f_{i+1}} v_i - c) + 2^{f_{i+1}} Delta_i = q v_{i+1} +
   2^{f_{i+1}} Delta_i, so the step is integral iff
   q | Delta_i (2 is a unit mod q), and then the increment
   divides by exactly one q. Position j has r - j downstream
   steps; the budget r - 1 of move 1 covers the worst case j = 1
   exactly. So every downstream step of the shifted walk is
   integral.

3. **Oddness and positivity survive; upstream is untouched.**
   Every Delta_i is even (the factor 2^{f_i} persists through the
   division by odd q) and positive, so each shifted value
   v'_i = v_i + Delta_i is an odd integer > v_i > 0. Values at
   positions before j never see the change. Hence the up-shifted
   word realizes.

For the down-shift with f_j > D (so f_j - D >= 1): the same
algebra with Delta_j = -2^{f_j - D} (2^{D} - 1) v_{j-1}/q gives
integrality by the identical valuation count, evenness of every
increment gives oddness, and positivity holds because every
backward-step numerator 2^{f} v - c with f >= 1, v >= 1 odd is
>= 2 - c > 0 and the steps stay integral. (Equivalently: the
down-shifted word up-shifts back to the original, and the moves
above run in reverse.) QED

**Word-set and cell-set periodicity.** Closure under
single-position shifts in both directions makes the realized word
set a union of full per-letter residue classes mod D_r, with no
pre-period: every letter value f_j >= 1 connects to its residue
representative in [1, D_r] by down-shifts. ("2 is a unit mod q^r"
is what makes D_r exist and the residue classes well-defined.)
For the cell set: an up-shift moves (r, E) to (r, E + D_r), so
realization propagates upward in E along each residue class; and
if E > r D_r some letter exceeds D_r by pigeonhole, so
realization also propagates downward. Hence for E > r D_r the
realized cell indicator at depth r is D_r-periodic in E.

## Exact tightness, the trichotomy

- **Wrong shift (t with 2^t != 1 mod q, e.g. t = 1 at every
  q >= 3).** The shift congruence at position j fails: the
  shifted step is not integral AT j. Every word breaks
  immediately.
- **Wrong period (t = D_{r-1} at position 1).** Suppose
  v_q(2^{D_{r-1}} - 1) = r - 1 exactly. Then v_q(Delta_1) =
  (r - 1) - 1 = r - 2 exactly (v_0 = a coprime to q), each
  downstream step lowers the valuation by exactly one (move 2's
  identity is exact), and position 1 has r - 1 downstream steps:
  the valuation hits zero one step early and the LAST downstream
  step is not integral. Every depth-r word breaks, always at the
  same step. At q = 3 the hypothesis holds at every r (next
  paragraph), so the budget is tight with zero slack: no smaller
  order shifts even one word.
- **Right period (t = D_r).** Theorem P1: every word realizes.

**D_r at q = 3.** D_1 = ord_3(2) = 2, and 2^2 - 1 = 3 exactly, so
v_3(2^2 - 1) = 1. Lifting the exponent along 4 = 2^{D_1}:
v_3(4^m - 1) = v_3(4 - 1) + v_3(m) = 1 + v_3(m). So
v_3(2^{2m} - 1) >= r first happens at m = 3^{r-1}:
D_r = 2 3^{r-1}, and v_3(2^{D_r} - 1) = r EXACTLY -- both the
order table and the exact-tightness hypothesis at every r. (Odd
powers 2^{odd} == 2 (mod 3) never contribute.) The same lifting
gives v_q(2^{D_r} - 1) = r exactly at every q whose order jumps
at each rank; the machine leg checks q = 5, 7, 11 and the
composite q = 15, where D_2 = ord_{225}(2) = lcm-mixed = 60.

## The comparison modulus D_{r+1}

EQ_c(r, E) (minima preservation, L243) compares mu_c(r+1, E + s)
against q mu_c(r, E) + 2^E: a predicate whose data live at ranks
r AND r + 1. P1 gives shift invariance of the rank-(r+1) chain
set at modulus D_{r+1} and of the rank-r set at D_r, and
D_r | D_{r+1}: the only common letter-residue modulus for the
comparison is D_{r+1}. This is a statement about the CORRECT
question, not yet an answer: shift invariance moves realized
words, but census MINIMA compare values across whole cells, and
whether the minimizing word's residue pattern stabilizes past the
strip is exactly the open door. What is proved: any eventual
periodicity of EQ_c(r, .) must have period dividing D_{r+1} to be
compatible with P1's cell structure, and the past-strip in-window
agreement at lag D_{r+1} is total at r <= 2 (machine leg; pairs
straddling the strip/tail boundary disagree by design -- that is
the onset, not the modulus). L243's honest
negative -- pair agreement below 1 at lag D_r (from 12/13 down to
1/7 in its window) -- is thereby
LOCATED, not contradicted: D_r is one rank short.

## Strip/tail and collapse: in-window theorems, fenced

The strip/tail decomposition, the onsets 8, 7, 8 and 7, 9, 11,
the constant-FALSE tails with the D_{r+1}/2 coverage floors at
r <= 2, the width law 6, 7, 8, 9, 10 vs 6, 3, 2, 1, 1, the
first-fail table, and the u = 5 stabilization with unique beaters
are exhaustive finite computations inside their stated fences,
re-established from scratch by `evidence/main.py`; the door prose
records what a general-E or general-r upgrade would require. Two
mechanism identities inside the fence are proved facts, not data:

- **The discount identity.** At a first-fail image cell
  (r + 1, E* + s) the ladder bids q mu_c(r, E*) + 2^{E*} and a
  beater through the anchor preimage u with entry letter e_u bids
  q mu^u_c(r, E* + s - e_u) + 2^{E* + s - e_u}: the additive term
  is 2^{e_u - s} times cheaper -- the 2-adic budget arbitrage.
  At u = 5, c = +1 (e_u = 4, s = 2) the discount is exactly 4, so
  the beater wins whenever the INTO-5 census tracks the INTO-1
  census within factor 4 at the compared cells.
- **Both exhibits are append algebra.** The family word (ORBIT
  order (2t, 1, 8, 26)) walks to rho = 527 2^{2t} + 27 by the
  suffix expansion of rho along the word, and the (5, +1)
  two-cycle prepend composes the append law twice into
  rho'' = 25 rho + 7 2^E -- both are instances of the block
  algebra proved on L253, carried here as regressions because
  this page's collapse story quotes their constants.

The general-r collapse statement (does the u = 5 gate keep
killing?) is NOT proved here and is not claimed: it reduces to
the INTO-5 vs INTO-1 census comparison at discount 4, which is
the c = +1 instance of the spine-growth question
([[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]]).
