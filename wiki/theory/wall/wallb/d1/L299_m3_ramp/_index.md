---
name: theory/wall/wallb/d1/L299_m3_ramp
desc: |
  L299 (the M = 3 re-certification ramp): the M = 2-shaped ledger
  3O <= 2N - c has NO constant at M = 3 (witness N = 26, O = 18);
  the sharp form lives on the 4O-vs-3N ledger -- 4O <= 3N - 6 for
  every N except the single exceptional cell N = 3 (there O <= 1),
  O_max(N) = floor((3N - 6)/4), deficits 6/7/8/9 by N mod 4, the
  exact head-ledger identity 4O = 3m - 3U - S, two equality
  mechanisms, and ONE extremal word optimal at every truncation.
  Proved; map: T, q = 3 only.
tags: []
sources: []
id: L299
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions); v, D3, pd, coast, and SEGMENT
  as in L298's conventions (a segment runs coast to coast: N
  steps, O odd interior steps, interior offsets 1..m with
  m = N - 1); M_seg = the segment's maximal 1-run length. THE
  M = 3 RAMP CONSTRAINT SET -- from FR0 at the starting coast
  plus RL1's run-entry gates ONLY (L295, L265; fundedness used
  NOWHERE in this claim): the offset-1 point is even; maximal
  1-runs have length L <= 3; a run of length L entering at
  offset k has 3L <= 2k. At M = 3 the entry gates read: L = 1
  needs k >= 2, L = 2 needs k >= 3, L = 3 needs k >= 5.
  FIRST FINDING (the ledger changes with M): the M = 2-shaped
  ledger 3O <= 2N - c admits NO constant c >= 0 at M = 3 -- the
  constraint-legal extremal word at N = 26 carries O = 18 with
  3*18 = 54 > 52 = 2*26, and such witnesses recur at every
  N == 2 mod 4 past 18 (density-3/4 words cross the 2/3 line).
  The sharp M = 3 form lives on the 4O-vs-3N ledger.
  THEOREM RM3 (sharp form): on any segment with N >= 2 steps
  whose maximal 1-runs all have length <= 3, 4O <= 3N - 6 for
  every N EXCEPT the single exceptional cell N = 3, where
  O <= 1. Sharp per-N over the full constraint set:
  O_max(N) = floor((3N - 6)/4) for N >= 4 and N = 2, and
  O_max(3) = 1. The uniform bound is TIGHT (deficit exactly 6)
  precisely at N == 2 mod 4; the per-residue sharp deficits
  d(N) = 3N - 4 O_max(N) are 6/7/8/9 at N == 2/1/0/3 mod 4
  (d = 6 + ((3N - 6) mod 4)), with the single exception
  d(3) = 5.
  HEAD-LEDGER CONSERVATION IDENTITY: with BLOCKS = each maximal
  run plus its immediately preceding even offset, U = the count
  of interior offsets outside all blocks, and S = the total run
  shortfall Sum_i (3 - L_i), every constraint-legal word
  satisfies the exact identity 4O = 3m - 3U - S.
  EQUALITY (two mechanisms, both realized): 3U + S = 3 holds
  either DEGENERATELY (no runs, m = 1: the all-even N = 2
  segment, U = 1, S = 0, O = 0) or via the RAMP HEAD (U = 0,
  S = 3: first runs exactly L = 1 at k = 2 and L = 2 at k = 4,
  every later run of length 3); either way m == 1 mod 4, i.e.
  N == 2 mod 4.
  THE EXTREMAL WORD: the single infinite interior word
  W = 0 1 0 1 1 0 (1110)^omega, truncated to m = N - 1 offsets,
  is constraint-legal and attains O_max(N) at EVERY N >= 4 --
  one word is extremal at every truncation simultaneously. The
  exceptional cell's word is 0 1 (legal, O = 1, violating the
  general form: 4 > 3 = 3*3 - 6 -- the exception is real).
  SCOPE: at ANY realized segment with M_seg <= 3 and N >= 2 the
  bound is UNCONDITIONAL (FR0 + RL1 only); on a pure-(III)
  divergent tail with depth cap M = 3 the run hypothesis holds
  EVENTUALLY (L295's FR2(a)), so the bound holds at every
  eventual segment, inheriting FR2's exception horizon.
  NOT CLAIMED (load-bearing): extremal words are WORD-LEVEL
  engineered exhibits, never orbit census -- no realization
  claim; M >= 4 ramps are NOT priced here; caps loud -- the
  theorem is proved for ALL N, the machine legs are exhaustive
  to DP N <= 240, brute force N <= 19, and head enumeration
  m <= 17 (58,611 words) [map: T, q = 3]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T01:33:10Z
updated: 2026-10-07T19:52:54Z
---

# theory/wall/wallb/d1/L299_m3_ramp

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L299_m3_ramp/_proof|_proof]]: Proof of L299 (the M = 3 ramp): the head-ledger identity by
block bookkeeping; the bound 4O <= 3N - 6 by the two-case
payment argument (3U + S >= 3 except at the N = 3 cell); the
two equality mechanisms; the no-constant finding by witness;
and the extremal word's optimality at every truncation by
exact pattern arithmetic.

[[theory/wall/wallb/d1/L299_m3_ramp/evidence/_index|evidence/]]: Machine evidence for L299:
DP vs brute vs closed form for the M = 3 ramp maximum
O_max(N) = floor((3N - 6)/4) with the exceptional cell at
N = 3, the full-mode head ledger (58,611 words at m <= 17), the extremal
word at every truncation, falsifier controls, and a fresh
in-vivo battery (10 segments, 4 at the exceptional N = 3).
Exact integers in every verdict path. Quick 0.13 s, full 0.9 s,
exit 0 = green.

***

**Significance.** The depth-cap narrowing program's first step past
M = 2: the re-certification ramp priced at depth cap 3. The M = 2
ramp (L296's RC1, prose cite) reads 3O <= 2N - 3; the natural guess
that M = 3 costs a larger constant on the same ledger is FALSE -- no
constant works, proved by witness -- and the sharp form migrates to
the ledger 4O vs 3N, where the deficit is six integer units with a
genuine exceptional cell at N = 3. The head-ledger identity
4O = 3m - 3U - S turns the bound into bookkeeping: the deficit is
exactly what the segment's head must pay in uncovered offsets and
short runs, and the two equality mechanisms are the only ways to pay
the minimum. One engineered word is extremal at every truncation --
the ramp head 0 1 0 1 1 0 followed by the cruise (1110)^omega -- so
sharpness is witnessed uniformly, not cell by cell. Downstream, the
corridor corollary L300 ([[theory/wall/wallb/d1/L300_m3_corridor/_index|the
M = 3 corridor]]) intersects this ramp with the funding ledger;
L472, the mean-lag floor at M = 3, consumes this row's constants
directly (consumer note below).

**Conventions.** T-steps throughout; v, D3, pd, coast, segment as in
[[theory/wall/wallb/d1/L298_floor_word/_index|L298]]'s conventions; FR0,
FR1(b), FR2(a) are L295's lemma labels, RL1 is L265's, and RC1/RC2
are L296's -- all consumed as definitions and cited in prose (bare
ids), never re-derived here. This claim and L300 are the M = 3
instance pair of the ramp/corridor program that produced RC1/RC2 at
M = 2. A word is INTERIOR PARITY on offsets 1..m; "legal" means the
M = 3 ramp constraint set holds. Every committed sign decision is an
exact integer comparison.

**Scope.** q = 3, the door-1 committed domain. The theorem is
unconditional word combinatorics over the constraint set --
fundedness appears nowhere (that intersection is L300's). The
unconditional-at-realized / eventual-on-divergent-tails split is
exactly RC1's: any realized segment with M_seg <= 3 pays the bound
outright; divergent-tail clauses inherit FR2's exception horizon.
The in-vivo leg of the evidence is convergent-battery CALIBRATION
(the exceptional cell is realized in vivo -- segments with interior
word 0 1 -- and every realized M_seg <= 3 segment obeys the bound),
never divergence evidence.

**Consumer note.** L472 (the mean-lag floor at M = 3, in the wall
area's value-floors terrain) consumes this claim as a bare id and
writes the segment length as l where this page writes N (l = N). Its
soundness argument requires the exceptional cell N = 3 to be its OWN
clause -- folding the exception into the ramp formula is unsound by
exactly the amount L472's own accounting names -- so the sharp
constants, the exceptional cell, and the two-mechanism equality
analysis above are this row's committed surface in exactly that
shape.

**Area frame.** [[theory/wall/_index|The wall chapter's instance discipline
past the first depth cap: the natural extrapolation of the M = 2 ramp is
proved false by witness, the sharp ledger migrates to a different form
with a genuine exceptional cell kept as its own clause — the exact
committed shape downstream consumers are bound to]].

**Standing.** Proved (see [_proof.md](_proof.md)); every load-bearing
numeric is exercised by this claim's evidence in exact integer
arithmetic (closed form vs DP exhaustive to its cap, an independent
brute-force encoding, the identity on every legal word to the
enumeration cap, the extremal word at every truncation, and the
deficit table). One precision point is instructive and part of the
committed analysis: the equality characterization names TWO
mechanisms because the degenerate one -- the all-even m = 1 word,
paying 3U + S = 3 with U = 1, S = 0 and equality 0 = 0 -- genuinely
satisfies 4O = 3m - 3 while carrying no ramp head at all; a
characterization claiming the ramp head alone is false at N = 2.
One piece of adjacent context, cited by alias only (a study never
filed as a claim, whose verification this card does not record):
the general-M ramp study (alias d1l8_3) reports the same sharp form
for all N at M = 3 a SECOND, independent way -- a max-plus
periodicity certificate for the ramp DP -- and locates the
mechanism shift at M >= 4 where this row's two-case proof shape
stops extending; it is not a dependency of anything claimed here.
Its companion corridor study is filed:
[[theory/wall/wallb/d1/L532_corridor_saturation/_index|L532]] proves the
funded corridor floor ETERNAL at every M >= 4, with this row's
constraint set (run cap raised) as its input.

## Roadmap

- [x] Proved: no constant exists on the 3O-vs-2N ledger at M = 3
  (witness N = 26, O = 18); the sharp form 4O <= 3N - 6 with its real
  exception O_max(3) = 1, the exact head-ledger identity
  4O = 3m - 3U - S, both equality mechanisms, and one extremal word
  optimal at every truncation; tier 0, author-recorded.
- [x] Evidence green: closed form vs DP (N <= 240) vs brute force
  (N <= 19), the 58,611-word head-ledger enumeration, falsifier
  controls, and the in-vivo calibration battery.
- [x] Consumers wired: L300 intersects this ramp with the funding
  ledger; L472 consumes the sharp constants with the exceptional cell
  as its own clause; the M >= 4 terrain is filed on
  [[theory/wall/wallb/d1/L532_corridor_saturation/_index|L532]].

Closed -- nothing open; the M = 3 ramp is sharp over its full
constraint set, the exception is real, and the depths beyond are
filed rows.
