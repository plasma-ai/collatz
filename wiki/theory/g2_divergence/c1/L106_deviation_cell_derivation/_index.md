---
name: theory/g2_divergence/c1/L106_deviation_cell_derivation
desc: |
  L106 (deviation cell derivation): backward-window derivation of
  the deviation cells of the (m, b) Terras rigs -- states are
  backward chain constants passing a congruence-plus-window test;
  the boundary law is re-proved inline; every column j opens
  at l = ord_{2^j}(m) via a unique all-odd state whose sign is a
  trichotomy in u* mod 2^j; for m = 3 every column opens with
  Delta = +1; the 12-cell m = 3 table is derived and re-verified by
  direct counts. Proved; map: Terras T_{m,b} in-statement.
tags: []
sources: []
id: L106
statement: |
  Fix an odd m >= 3 and b in {+1, -1} and let T_{m,b} be the TERRAS
  (shortcut) map T_{m,b}(n) = n/2 for even n, (mn + b)/2 for odd n.
  For l >= 1, each class s in [0, 2^l) has a length-l parity word
  (the step-i parity depends only on s mod 2^{i+1}) with a = a_l(s)
  odd steps, and the STATE (m^a, T_{m,b}^l(s)). Write S^+_l, S^-_l
  for the state sets reached at b = +1, -1, pi_j for componentwise
  reduction mod 2^j, and the DEVIATION CELLS Delta(l, j) =
  |pi_j(S^-_l)| - |pi_j(S^+_l)|. Let C_m(l, a) =
  { sum_{r=1}^{a} m^{a-r} 2^{i_r} : 0 <= i_1 < ... < i_a <= l-1 }
  (word constants = the constants of length-a backward odd-chains
  with total exponent l). Then:
  (a) CODING SOLUTION FORMULA: for every length-l word w with a odd
  steps and constant c_w in C_m(l, a), the unique class s in
  [0, 2^l) whose genuine parity word under T_{m,+1} is w is the
  unique solution of m^a s + c_w == 0 (mod 2^l), and its state is
  (m^a, u) with u = (m^a s + c_w) / 2^l.
  (b) BACKWARD-WINDOW DICTIONARY: for a >= 1 and u >= 0, (m^a, u)
  is in S^+_l if and only if some c in C_m(l, a) satisfies c ==
  2^l u (mod m^a) and 2^l (u - m^a) < c <= 2^l u.
  (A) BOUNDARY LAW (re-proved inline, self-contained; mechanism
  priority to the negation-involution proof in the deviation-table
  formalism): for every odd m >= 3, l >= 1, j >= 1, with S :=
  S^+_l minus {(1,0)}: Delta(l, j) = [ (1,1) not in pi_j(S) ] -
  [ (1,0) not in pi_j(S) ].
  (c) COLUMN-OPENING LAW: fix j >= 1 and set d_j = ord_{2^j}(m).
  For l < d_j, Delta(l, j) = 0. At l = d_j the set S contains
  exactly one state with multiplier == 1 (mod 2^j): the all-odd
  state (m^l, u*) with c* = (m^l - 2^l)/(m - 2), s* = (-c*) m^{-l}
  mod 2^l, u* = (m^l s* + c*)/2^l; and Delta(d_j, j) = +1 if
  u* == 0 (mod 2^j), -1 if u* == 1 (mod 2^j), and 0 otherwise (all
  three cases real: for m = 3, s* = 2^l - 1 and u* = 3^l - 1 == 0
  (mod 2^j), so EVERY column of the (3, +-1) table opens at
  l = ord_{2^j}(3) with Delta = +1, the opening cells for j <= 6
  being (1,1), (2,2), (2,3), (4,4), (8,5), (16,6); for m = 5,
  u*(l=1) = 3 == 1 (mod 2) gives Delta(1,1) = -1; and the same
  u* = 3 == 3 (mod 4) gives the silent zero Delta(1, 2) = 0 at
  ord_4(5) = 1).
  (d) CELL REPRODUCTION: via (b) and (A), the m = 3 deviation table
  on l <= 20, j <= 7 has nonzero cells EXACTLY at the 12 cells
  (1,1), (2,2), (2,3), (3,2), (3,3), (4,4), (5,4), (6,4), (8,5),
  (9,5), (16,6), (17,6), all Delta = +1 -- decided by the exact
  window test with exhaustive enumeration, and re-verified against
  direct count differences |pi_j(S^-_l)| - |pi_j(S^+_l)| on a full
  claimed range.
  Named open item (not claimed here): a proved general
  column-closing law -- the exact l at which column j closes.
  [map: Terras T_{m,b}, named in-statement; the backward odd-tree
  is convention-independent, so the chain-constant identification
  applies verbatim to the charter map's odd tree]
status: proved
tier: 0
depends_on: [L14, L56]
created: 2026-07-23T20:25:00Z
updated: 2026-10-07T20:39:11Z
---

# theory/g2_divergence/c1/L106_deviation_cell_derivation

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L106_deviation_cell_derivation/_proof|_proof]]: Proof of L106 (deviation cell derivation): (a) by induction on the
word length through the affine composite; Lemma A by the negation
involution in affine vocabulary (four steps: sign-flip constants,
word transport, state transport, bookkeeping); (b) by solving the
window inequalities for the unique class; (c) by the geometric-sum
closed form of the all-odd constant and Lemma A's indicators; (d)
by exact finite enumeration through (b).

[[theory/g2_divergence/c1/L106_deviation_cell_derivation/evidence/_index|evidence/]]: Machine evidence for L106: the coding solutions' genuine words and
the class bijection, the window dictionary against independent
two-rig step simulation, the opening closed forms with the full
sign trichotomy (m = 5 flip and silent zero), the m = 3 and m = 5
deviation tables via Lemma A's indicators, and the boundary law
against direct count differences. Exact integers, exhaustive
enumeration, no sampling.

***

**Significance.** The deviation cells Delta(l, j) measure the exact
count difference between the state sets of the two signed Terras rigs
(mn + 1 versus mn - 1) at modulus 2^j. This page derives them from the
backward window/congruence structure of chain constants -- the
mechanism native to the exact-count machinery of the anchored-ray
family [[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]], whose
backward odd-chains v = (2^e u - 1)/3, composed, carry constants of exactly
the shape C_m(l, a) at m = 3 (L56 states the chains, not these sums; the
composition is _proof.md's chain-algebra reading). The value is
threefold. First, the dictionary (b) is a standing bridge: it
transports window counting into the state-count world of the deviation
formalism (states reachable at multiplier m^a = chain constants in a
window). Second, the opening closed form (c) with its sign trichotomy
turns an empirically observed sign flip (m = 5) into a two-line
evaluation of u* mod 2^j, with the silent-zero case exhibited at
(m, j) = (5, 2). Third, the same finite 12-cell table is known to
follow from two other mechanisms (a negation involution on the
deviation-table side; a forward carry-defect mirror algebra): deriving
it a third way from disjoint machinery is calibration-grade agreement
on one exact finite object.

**Conventions.** The Terras map T_{m,b} is named in-statement; it is the working
rig of this page so that the deviation objects match the deviation-table
formalism exactly. The backward odd-tree is convention-independent -- the odd
predecessor of odd u is (2^e u - 1)/3 for admissible e under both the Terras map
and the charter map -- which is why the chain-constant algebra of
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]] applies verbatim: the
constants C_m(l, a) of the coding formula are exactly the backward odd-chain
constants, and the odd-children rotation
([[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]], the v_{t+1} = 4
v_t + 1 law this page consumes at framing grade) acts on them by shifting
every exponent after the rotated step by 2. That reading also names the closing
mechanism: rotation sweeps move the constant through residue classes mod m^a,
and columns close when the window admits a sweep long enough to hit the
boundary residues -- see the
[[research/g2_divergence/c1/deviation_cell_derivation_l106/doors/column_closing_law/_index|column_closing_law]]
door for the named open item.

**Honesty.** The page is SELF-CONTAINED: no proof step consumes an
external theorem. The boundary law (A) was first proved in the
deviation-table formalism via the negation involution; mechanism
priority stays there, and Lemma A of _proof.md re-proves it in this
page's affine vocabulary precisely so that nothing here leans on that
record -- the original deviation-table page's claim was later found
defective as stated (a prose-level defect, separately repaired), and
this page is insulated from it by design: its table is derived from
(a)-(b)-(A) and re-verified by direct brute-force count differences,
never quoted. The dependencies [L14, L56] are framing-grade (the
chain-algebra reading); the proofs stand without them. The general
column-closing law is deliberately NOT claimed: in the verified range
closings are decided by the exact finite window test, and the law
remains the named open item.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L106 as the exact-count lane's deviation-cell bridge: the backward
window dictionary that re-derives the signed-rig 12-cell table from
the chain-constant machinery of the anchored-ray family]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). Recorded by its author (tier 0). This card
describes a fresh-context refutation review -- the filed statement
diffed against the registry row of record (every row element carried,
including the audit-sourced silent-zero case at m = 5, j = 2 and the
named open item), every load-bearing step re-derived by hand (both
branch constant recursions of the (a) induction, Lemma A in four steps
with the negation transport identities and the involution set
arithmetic, the (b) window equivalence with its uniqueness remark, the
closed forms including all six m = 3 opening cells and the m = 5 flip,
and the trichotomy logic), the insulation from the defective-as-stated
deviation-table record confirmed genuine, both evidence modes green
with the mutation probes convicting fast (the one probe that stays
green -- the window's strict lower edge -- was investigated and graded
semantically inert: no word constant sits on the window edge for any m
<= 13, l <= 14), and an original attack (raw two-rig direct simulation
at l = 15..20 beyond the filed direct leg, and a fresh-m sweep at m in
{7, 9, 11, 13} where the shipped evidence exercises only m = 3, 5) --
that failed to refute the claim. One precision finding was folded
here: statement (d)'s full-claimed-range direct re-verification is
discharged jointly by the primary
[[theory/g2_divergence/c1/L106_deviation_cell_derivation/evidence/_index|evidence]]
(direct leg at l <= 14, honestly documented there) and the
second-route harness preserved from the review (the full-range direct
leg at l = 15..20 plus the fresh-m sweep), retained under
[[theory/g2_divergence/c1/L106_deviation_cell_derivation/evidence/verify/_index|evidence/verify/]]
with a one-line quick gate. That harness is a reviewer leg without a
report or grade, so it confers no tier. On 2026-10-07 the
chain-algebra reading's rotation action (framing only; no proof step
consumes it, and the statement is unchanged) was corrected from the
single shift i_r -> i_r + 2 to the suffix shift i_s -> i_s + 2 for
every s > r with l -> l + 2, since v -> 4v + 1 inserts two even steps
after the rotated odd step (T^3(4v + 1) = T(v) at m = 3), in _proof.md
"The chain-algebra reading" and the Conventions paragraph above.

## Roadmap

- [ ] The general column-closing law -- the claim's named open item, the
  [[research/g2_divergence/c1/deviation_cell_derivation_l106/doors/column_closing_law/_index|column_closing_law]]
  door.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none; the reviewer harness retained there is
  a leg, not a report.

**Next:**

1. Prove window-covering exactness for the unipotent rotation sweep
   (a quantitative equidistribution statement inside dyadic windows),
   calibrated against the finite table: column 6 must close after
   l = 17 and the 12-cell column supports must reproduce exactly.

## Research

Approaches and exploratory work concerning L106 are collected in
[[research/g2_divergence/c1/deviation_cell_derivation_l106/_index|its research collection]].
