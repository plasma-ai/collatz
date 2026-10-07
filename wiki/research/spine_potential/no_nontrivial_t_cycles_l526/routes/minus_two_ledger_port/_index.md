---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/minus_two_ledger_port
desc: |
  Open reformulation route: the Jacobi symbol of -2 against the
  conductor reads the Archimedean sign for A >= 3, so L526 there is
  equivalent to the producer gap H: plus-cell cycle existence would
  yield u^2 + 2v^2 == 0 (mod Delta) with gcd(v, Delta) = 1. One bit,
  uniform in m. The closure-blindness lemma shapes the bridge: no
  residue-level functional mod Delta can be the producer. Foreign
  tools: x^2 + 2y^2 representations, ring class fields of
  Z[sqrt(-2)], theta series. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-30T13:25:00Z
updated: 2026-10-07T21:18:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/minus_two_ledger_port

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

***

**Status: open.**

A reformulation route per the corpus law's reformulation-entry contract:
implication direction and bridge obligation stated below; the route's
standing rests on the bridge, not the reformulation. Tier-0 throughout.
Corrected 2026-10-07: target H was stated as "closure never produces
u, v", which the ledger identity makes vacuously true and which does
not imply L526; it now reads "closure produces u, v", and the adelic
restatement names the odd finite places.
The corner-parity ancestor of this statement lives on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quadratic_genus_sign_ledger/_index|the
quadratic genus sign ledger]]; this entry is the all-parity, one-bit
form of its ledger half together with the proved wall that reshapes what
any consumption argument must be.

## The ledger identity (the reformulation's engine)

For every cell K >= 1, A >= 3, both K-parities:

    (-2 | |2^A - 3^K|) = sgn(3^K - 2^A)     (Jacobi symbol)

-- the Jacobi symbol of -2 against the conductor READS the Archimedean
sign of the cell. The proof is one line: (-2|n) is the mod-8 character
with kernel {1, 3}; for A >= 3, Delta == -3^K (mod 8), and powers of 3
lie in {1, 3} <= (Z/8)^* while their negatives lie in {5, 7}. Verified
exhaustively at every cell K < 40, A >= 3, both signs (zero violations)
and at the corner cell by exact modexp (Delta == 7 mod 8, K == 0 mod 4,
A == 5 mod 8). Consequence: -2 is a non-square modulo Delta at EVERY
plus cell, uniformly in m -- the g3 shape. Adelic restatement (the
completion pair verbatim): by the Hilbert product formula,
(Delta, -2)_infinity = +1 and (Delta, -2)_2 = -1 (Delta == 5, 7 mod 8)
force the product of the odd finite-place symbols to -1 -- the
Archimedean sign bit of Delta transported by the (., -2) symbol through
the 2-adic place onto the odd finite places. This is the
corner_window door's "shared one-bit port" written as a finite-side
symbol.

## The equivalence, and its implication direction

**Target H (the producer gap).** Plus-cell cycle existence at (K, A),
A >= 3, produces integers u, v with u^2 + 2v^2 == 0 (mod Delta),
gcd(v, Delta) = 1 -- equivalently, closure hands over a square root of
-2 mod Delta, equivalently a primitive ideal above Delta in
Z[sqrt(-2)] (h(-8) = 1).

Implication direction: [H] => L526 restricted to A >= 3 (the A = 2 cell
holds the trivial cycle and is excluded correctly). And since the
ledger identity already proves -2 is a non-square mod Delta at plus
cells, H is provable only if plus-cell closure is impossible: H is an
exact REFORMULATION of L526-at-A>=3 in strength, not a stepping stone
short of the kill -- a map whose one gap is the whole theorem is a
restatement, which is why this files as a reformulation route and
never as a map. Its value is (a) one bit, uniform in m -- a single
argument kills every plus cell at once, every convergent corner of
every parity (K-odd plus cells fall via Delta == 5 mod 8 with the same
character); (b) the foreign-tool surface it exposes: representation
theory of x^2 + 2y^2 (representability = local solvability at
h(-8) = 1), ring class fields of Z[sqrt(-2)], theta-series /
half-integral-weight analytics for represented multiples.

## The bridge obligation, stated honestly

**The closure-blindness lemma (the wall that shapes the bridge).** Let
Q(x) be any integer functional of a window integer x whose residue mod
Delta is determined by x's definitional algebra (any polynomial /
2-power-quotient combination of x, its orbit prefix, S-partials, the
window form). Then the Jacobi/Legendre symbols of Q mod Delta (or mod
any divisor) are IDENTICAL for closing and non-closing x: closure adds
no residue-level information mod Delta, because closure -- S/Delta
integral -- is invisible mod Delta; it lives at mod-Delta^2 /
Archimedean level. Deflation exhibit: with t = v2(x+1) and m(x) the odd
part of the window form, corner-parity closure appears to force
(m | Delta) = -1 -- but 2^t m == -3^K (mod Delta) holds for EVERY odd x
by construction, so (m|Delta) = -1 identically at corner parity. Every
"forced symbol" candidate collapses to a definitional congruence this
way (symbols of x, x(x+1), b = S + Delta, partial sums, reversed-word
sums -- each checked).

Consequences for the bridge: the producer u, v CANNOT be residue-level
functionals of x. A producer must consume integrality/Archimedean
input; the one identified coupling is the strip smallness of
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (tier 0): window elements are
their own residues mod Delta, so any forced multiplicative structure
mod Delta on window elements upgrades to exact integer equations. No
producer mechanism is in hand. Twin-cell mining confirms the lemma's
prediction: at the twin's one nontrivial conductor (139, where
50^2 + 2 == 0 mod 139), none of the natural first-order cycle
functionals (x, x+1, 2x+-1, element sums and products, power sums,
alternating sums, S-partials) hits +-sqrt(-2) mod 139. Until the bridge
is proved and filed as its own claim, a "stronger statement" is two
open problems -- this entry's standing reflects exactly that.

## Supporting facts folded in

- **The rotation-multiplier law** (verified on 300 random words;
  provable from the rotation identity of the L2 frame): for
  p | Delta, S(rot w) == 3 * 2^{-a_1} S(w) (mod p) -- rotation acts
  multiplicatively mod the conductor. Hence when chi_p(3) = -1 and
  chi_p(2) = +1 (p == 7 or 17 mod 24), character sums over full rotation
  orbits cancel, and at cells without odd-period words
  sum_w chi_p(S(w)) = 0 IDENTICALLY. Observed exact zeros at
  p = 7, 31, 79, 641, 4759 are structure, not signal: the character sum
  measures rotation-orbit parity, never closure.
- **The covariance/saturation audit passes nontrivially.** A 3x+c cycle
  with gcd(c, Delta) = 1 is exactly c times a 3x+1 cycle at the same
  cell, so H killing coprime-conductor c-cycles is correct, not a
  covariance violation. The known c-cycle exhibits all evade by sharing
  a factor with the conductor -- including the creature's 27-cycle at
  (17,27) with Delta = 5077565 = c, the saturation fixture itself: at
  c* = Delta the demand evaporates, and H's deciding congruence is
  demanded only where Delta | S is forced.
- **Fiber-image evidence consistent with the lemma.** An exhaustive
  ballot+budget fiber-image computation at eight toy conductors found
  NO coset or subgroup trapping: all eight primes saturate fully --
  the last holdout (2^19 - 1) covers all but six residues at depth 32
  with the deficit shrinking 18,181 -> 1,156 -> 6 and then reaches
  ALL 524,287 residues at depth 33 (deficit trajectory
  18,181 -> 1,156 -> 6 -> 0, exact) -- and the constrained walk covers
  MORE residues than its unrestricted control: the residue level shows
  no closure-correlated structure at any tested conductor, exactly as
  the lemma predicts.
- **L619 reconciliation**: the budget predicate of
  [[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619]]
  (tier 0) is an Archimedean integer inequality on the prefix pair --
  no odd modulus at all; disjoint modulus families, no overlap, no
  fold, and by the closure-blindness lemma no genus strengthening of
  L619's predicate exists at residue level: the two instruments only
  ever compose.

## Lens

Sign-site: (Delta, -2)_infinity = +1 iff Delta > 0 -- the cell
selection verbatim; a producer derivation must consume
b - S = Delta > 0 / term positivity, and where it breaks on the twin is
that positivity ledger's sign. Twin answer VERIFIED: at c = -1 the
twin's cells have Delta < 0, the product formula flips the finite-side
requirement to +1, every twin conductor passes ({1,3} mod 8), and the
genuine twin cycles are consistent (139: chi(-2) = +1; 49:
(-2|49) = +1; unit conductors elsewhere). Fences: L5 -- H consumes
integrality by definition, allowed ground, no counting closer;
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] -- H is not a
local predicate (and the mod-2^h fixed-point demand constructed en
route is identically satisfied, L118(A) in action);
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] -- no
monotone certificate; L575(iii) -- no word family proposed; the
corner_window door's bar -- H scores ZERO on both amendment
halves (no class killed at any depth, no remainder cost bounded), the same
zero-score class as L573/L574, said plainly: its value is structural
(F4c's surviving shape: arithmetic that is not a residue certificate
at all, a symbol-of-the-quotient obstruction); walled doors -- no
genus/sqrt(2)/quadratic-ring entry among the walled kills (grepped);
dead rows -- not abc-flavored, not S-unit finiteness (the Pell /
unit-orbit descent was considered and dropped for exactly that
adjacency).

## The posed sub-problem and first cheap probe

Mint the ledger identity as a claim (one-line proof + exhaustive
small-cell evidence leg + twin-consistency exhibits, every check
exit-determining; id from the parent's block), then attack the producer
gap on the foreign-tool surface. First cheap probe for a successor
pass (inheriting the closure-blindness lemma as its first fence):
at small twin cells and at plus cells with artificial closures at
c* = Delta (where every word closes), compute the distribution of
quotient-level symbols for auxiliary moduli built from the CELL, not
from Delta (e.g. denominator continuants), hunting a symbol that
distinguishes integral from non-integral fixed points -- quotient
arithmetic, not genus.

## What would upgrade this

The identity minted and audited (mechanical); any producer fragment --
a single forced non-definitional symbol at any plus cell -- would be
the first nonzero kill content on this route and would immediately
call for reassessment; a foreign-tool bridge (theta-series or
class-field statement
about represented multiples of Delta) that couples to L371's strip
would move the route to door-grade material for the owning program.
