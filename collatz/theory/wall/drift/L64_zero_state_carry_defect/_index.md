---
name: theory/wall/drift/L64_zero_state_carry_defect
desc: |
  L64 (zero-state carry defect): the (3,+1)/(3,-1) depth-l Terras
  automata are mirrors via psi(A,u) = (A, A-u) away from the zero
  state; mod-2^j refined counts differ exactly where reachability
  of the residue states (1,0) and (1,1) differs, always by +-1,
  with no deviation below l = ord_{2^j}(3). Sign-blindness dies
  exactly on the 2-adic marginal stratum 3^a === 1 (mod 2^j).
  Calibration claim: supports no proof chain. Proved; map: T,
  both signs in-statement.
tags: []
sources: []
id: L64
statement: |
  Map: T, the Terras shortcut, in both signs (the shared tools
  package fixes the +1 definition; the -1 mirror is defined
  in-statement). For eps in {+1, -1} let T_eps be x -> x/2 (x
  even), (3x + eps)/2 (x odd). For l >= 1 and an input residue
  s in [0, 2^l) the depth-l STATE of s is the exact pair
  state_l^eps(s) = (3^{a_l(s)}, T_eps^l(s)), where a_l(s) counts
  odd steps among the first l (well-defined on residues mod 2^l).
  S_eps(l) is the set of reachable states; S_eps(l) mod 2^j its
  componentwise mod-2^j refinement. The unreduced plus-rig counts
  begin 2, 4, 7, 12, 21, 38 (l = 1..6); this prefix anchors the
  state convention. (i) MIRROR ALGEBRA: for every l, S_-(l) =
  psi(S_+(l) \ {(1,0)}) U {(1,0)} with psi(A,u) = (A, A - u); the
  zero state (1,0) is the unique state of either rig with first
  component 1, arising from s = 0 only. psi is an involution on
  exact pairs and on residue pairs mod 2^j for every j; in
  particular |S_-(l)| = |S_+(l)| for every l. (ii) DIFFERENCE
  FORMULA (the zero-state carry defect): for every l >= 1,
  j >= 1, with S' = S_+(l) \ {(1,0)}, the refined count
  difference |S_-(l) mod 2^j| - |S_+(l) mod 2^j| equals
  [exists (A,u) in S': A === 1, u === 0 (mod 2^j)] -
  [exists (A,u) in S': A === 1, u === 1 (mod 2^j)], an integer in
  {-1, 0, +1} ([.] = indicator): the rigs' refined counts deviate
  exactly where the nonzero-input reachability of the residue
  states (1,0) and (1,1) differs. (iii) COLUMN SUPPORT LAW: a
  state of S' with A = 3^a === 1 (mod 2^j) forces
  ord_{2^j}(3) | a and 1 <= a <= l, so no deviation cell (l, j)
  has l < ord_{2^j}(3); the orders are 1, 2, 2, 4, 8, 16, 32, 64
  for j = 1..8 (ord_{2^j}(3) = 2^{j-2} for j >= 3). Hence
  deviations at j = 7 occur only at l >= 32, and at j = 8 only at
  l >= 64. (iv) VERIFIED TABLE AND SIGN: for l <= 18, j <= 6 the
  deviation set is exactly the 12 cells (1,1) (2,2) (2,3) (3,2)
  (3,3) (4,4) (5,4) (6,4) (8,5) (9,5) (16,6) (17,6), every
  difference +1 (minus-count minus plus-count): at every
  deviation cell the (3,-1) rig has one more refined state, the
  reachable defect being (1 mod 2^j, 0) without (1 mod 2^j, 1).
  Fiber saturation kills the defect: at every (l, j) in range
  where both (1,0) and (1,1) are nonzero-input reachable mod 2^j,
  the refined counts agree
status: proved
tier: 1
depends_on: []
created: 2026-07-23T20:35:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/drift/L64_zero_state_carry_defect

[[theory/wall/drift/_index|..]]

[[theory/wall/drift/L64_zero_state_carry_defect/_proof|_proof]]: Proof of L64 (zero-state carry defect): (i) by the 2-adic
conjugation T_-(x) = -T_+(-x) and the exact affine form of l
Terras steps on a residue class; (ii) by counting the two rigs'
refined sets through the involution psi; (iii) by the order
argument on 3^a === 1 (mod 2^j); (iv) by exhaustive exact
computation, carried by the machine evidence.

[[theory/wall/drift/L64_zero_state_carry_defect/evidence/_index|evidence/]]: Machine evidence for L64: the anchor count prefix, the exact
mirror set identity at every depth, the 12-cell deviation table
with uniform sign +1, the zero-state difference formula at every
(l, j) in range, the order table for j = 1..8, stratum witnesses
with exact power readback, fiber saturation, and (full mode) the
j = 7 first-opportunity cell at l = 32 by the order argument.

***

**Significance.** The two Terras rigs (3, +1) and (3, -1) are
sign-blind in bulk: their depth-l automata carry identical unreduced
state counts at every depth, and (i) exhibits the exact mirror that
forces this. The claim's content is where sign-blindness *fails*
under 2-adic refinement, and why: the whole refined-count deviation
collapses to a single carry defect at the zero state (ii), its
support is pinned by a divisibility law (iii), and the observed
table (iv) realizes that law tightly. The stratum reading is the
point of the exercise: deviation support lives exactly where the
multiplier is level-j-trivial, 3^a === 1 (mod 2^j) — the
multiplier's content is invisible at level j and the count
difference is carried purely by the additive +-1 channel (the
u-fiber over A === 1). Sign-blindness dies precisely on the 2-adic
marginal stratum. This is the non-archimedean analog of the
archimedean marginal band (window multiplier M = 6^D in [1/6, 6],
multiplier near 1 in absolute value; L44 terrain): in both regimes
the sign of the additive constant becomes visible exactly where the
multiplicative signal degenerates.

**Conventions.** Everything is T-side: states, depths, and counts
refer to the Terras automata defined in the statement, never to
charter-side quantities
([[library/terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf|the
stochastic-models shelf's held Terras card is the namesake frame
and the primary text pinning the map convention]] — attribution
only; the statement is self-contained). The state pair is
UNREDUCED (exact integer
components); refinement is componentwise reduction mod 2^j. The
count prefix 2, 4, 7, 12, 21, 38 anchors the convention: any
re-implementation must reproduce it before its deviation table is
comparable.

**Scope.** This is a calibration claim: it explains a census
deviation table exactly, and it supports no proof chain — nothing
here asserts anything about orbits, cycles, or divergence, and no
claim in this corpus consumes it as a dependency. The mirror
algebra (i) is exact and unconditional; (ii) and (iii) are exact at
every (l, j); the table (iv) is an exhaustive finite verification
for l <= 18, j <= 6. Beyond the verified range the law (iii) gives
bounds, not existence. At j = 7 existence at the first opportunity
is settled: at l = 32 = ord_{128}(3) the fiber A === 1 (mod 128) on
nonzero inputs is forced by the order argument to the all-odd class
alone (ord | a and a <= l force a = 32), which is reachable — the
input class s === -1 (mod 2^32) rides 32 odd steps — so the first
j = 7 cell sits at exactly l = 32 and the support law is tight
there; no state enumeration is needed at l = ord, the order
argument collapses the fiber to one class. The j = 8 twin is
settled the same way: the first cell sits at exactly
l = 64 = ord_{256}(3) with sign +1, the fiber collapsing to the
single all-odd class a = 64 -- and the j = 9 twin at l = 128 shows
the same shape. Both were confirmed live by the refutation
review's first-opportunity probe (see the
[[research/wall/drift/zero_state_carry_defect_l64/doors/j8_twin/_index|j8_twin]]
door for the executed approach and its dormant j >= 9 residue).

**Area frame.** [[theory/wall/_index|The wall chapter frames the carry
defect as the drift family's calibration brick: sign-blindness of
the Terras rigs dies exactly on the 2-adic marginal stratum, and no
proof chain consumes it]].

**Standing.** Proved (see [_proof.md](_proof.md)). Machine evidence
green in quick and full modes: the anchor prefix, the unreduced
count identity, the exact 12-cell table with signs, the difference
formula at every (l, j) in range, the stratum witnesses with exact
power readback, fiber saturation, the order table for j = 1..8,
and (full mode) the j = 7 first-opportunity cell at l = 32 by the
order argument. Holding at tier 1: an independent fresh-context
refutation review re-derived clauses (i)-(iii) by hand
(conjugacy, affine form, zero-state uniqueness, the psi involution,
the indicator formula, and the order argument), re-ran the evidence
green with both planted mutants caught (a tampered table cell and a
flipped psi), and pressed four attack legs without refutation: a
blind per-residue re-enumeration of the whole rig at every l <= 18
with the anchor and mirror identities intact and three convention
mutants rejected by the anchor; an original third construction of
the table by parity-vector inversion and closed-form rho (196680
agreement checks, affine form, bijection, and fiber collapse exact
on both rigs); the difference formula verified at every (l, j) with
l <= 18, j <= 8 -- two columns past the table's j <= 6 -- with the
sign uniformly +1, an empty hunt for a -1 cell, and the saturation
and sub-order emptiness laws holding throughout; and the
first-opportunity probe that settled the j = 8 and j = 9 twins (see
the j8_twin door). The review confirmed no corpus page consumes
this claim -- its scope discipline holds. No record of that
verification (revision, scope, verdict) is retained in this
repository; the tier rests on this card's assertion until a record is
filed under `evidence/verify/` or the tier is revised.

## Roadmap

- [x] Proved, tier 1: an independent fresh-context refutation review
  re-derived (i)-(iii) by hand, caught both planted mutants, and
  pressed four attack legs without refutation (196680 agreement checks
  on the third construction of the table).
- [x] Machine evidence green in quick and full modes; the difference
  formula holds two columns past the table (j <= 8), sign uniformly
  +1, with an empty hunt for a -1 cell.
- [x] First-opportunity cells settled at j = 7 (l = 32), j = 8
  (l = 64), and j = 9 (l = 128), each by the one-class fiber collapse.
- [ ] [[research/wall/drift/zero_state_carry_defect_l64/doors/j8_twin/_index|j8_twin]]
  (dormant): the columns past j = 9 — the same order-argument
  computation at l = 256 and beyond, calibration completeness only.

**Next:**

1. Open the j8_twin residue only if a consumer appears for the
   deviation table's deeper columns — the claim supports no proof
   chain, so nothing presses.

## Research

Approaches and exploratory work concerning L64 are collected in
[[research/wall/drift/zero_state_carry_defect_l64/_index|its research collection]].
