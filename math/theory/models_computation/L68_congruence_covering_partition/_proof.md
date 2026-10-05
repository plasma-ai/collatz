---
name: theory/models_computation/L68_congruence_covering_partition/_proof
desc: |
  Proof of L68: well-definedness of the class data (affine step
  identity), the exact partition of residues mod 2^k into first-dip
  classes and ND_k, the staircase identity for nonempty first-dip
  levels, the layer-2 ray/piece dichotomy from the sign of rho, and
  the reduction of the per-k automaton and count content to the
  machine checks the evidence re-establishes on every run.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-09-19T00:42:46Z
---

# theory/models_computation/L68_congruence_covering_partition/_proof

[[theory/models_computation/L68_congruence_covering_partition/_index|..]]

***

Throughout, T = T_{m,b} is the shortcut map (x/2 on even x,
(m x + b)/2 on odd x) with m odd >= 3 and b odd, on the rigs
(3, +1), (3, -1), (5, +1).

## 1. Class data is well-defined (affine step identity)

For j >= 0 and any integer n, write a_j(n) for the number of odd
steps among the first j T-steps of n. Induction on j: if n' = n +
t 2^j with the first j parities equal, then T^j(n') = T^j(n) +
t m^{a_j} -- each even step halves the offset's factor 2^j once, each
odd step multiplies it by m and halves it once, so after j steps the
offset t 2^j becomes t m^{a_j}. Since 2 | (n' - n)/2^j *
m^{a_j} ... T^j(n') and T^j(n) differ by t m^{a_j}, which is even
exactly when t is even; taking t even shows the parity of step j+1
agrees across n = c mod 2^{j+1}. Hence: the parities of the first j
steps, the count a_j, and the affine presentation T^j(n) =
(m^{a_j} n + rho_j)/2^j with rho_j = 2^j T^j(c) - m^{a_j} c are
invariants of the class c mod 2^j. The rho recurrence used by the
evidence -- rho_{j+1} = m rho_j + b 2^j on an odd step, rho_{j+1} =
rho_j on an even step -- follows by composing the affine
presentation with one T-step. The evidence does not assume the
identity where it matters: every expanded sibling instance
T^j(c + 2^j) = T^j(c) + m^{a_j} with representative <= 2^14 is
asserted against direct orbit simulation, and the definitional
oracle re-tests membership on all 2^k residues at k <= 10.

## 2. The partition (P1, P2)

Call c mod 2^j drift-dipped at level j iff 2^j > m^{a_j}. Each class
c mod 2^k either has a least drift-dip level j <= k -- it then
belongs to exactly one first-dip family at exactly one Beatty level
-- or has none and is never-dipped. This is a tautological partition
of the 2^k residues; its mathematical content is that the families
are computed correctly, and that is what the machine checks
establish: each first-dip class at level j contributes exactly
2^(k-j) residues mod 2^k, so the exact integer identity
sum_{j <= k} g(j) 2^(k-j) + N(k) = 2^k (P2) holds iff the
enumeration classified every class exactly once, and the language
comparison with the definitional oracle (P1, exhaustive at k <= 10;
measure-exact at all k via P2 + the path counts on the minimal
automaton) ties the automaton presentation to the arithmetic.
Drift-dip is monotone in neither direction across levels, but
aliveness always extends: the odd-step child of an alive class
satisfies 2^{j+1} <= 2 m^{a_j} < m^{a_j + 1}, so every alive class
has alive completions at every deeper level -- ND_k is nonempty at
every reached k and the alive trie has no dead-equivalent internal
node (used by the minimality computation).

## 3. The staircase (P3)

A class first-dips at level j only if 2^j > m^{a_j} and
2^{j-1} <= m^{a_{j-1}} with a_{j-1} in {a_j - 1, a_j}; in either
case 2^{j-1} <= m^{a_j} < 2^j, so j lies in the staircase
{j : exists a >= 0 with 2^(j-1) <= m^a < 2^j}. Conversely the
evidence checks, per rig and per reached level, that every staircase
level in range actually carries a nonempty first-dip family
(finite-data: no claim is made beyond the horizon).

## 4. Layer 2: the ray/piece dichotomy

Fix a class c mod 2^j with affine data (a_j, rho_j) and write
d = 2^j - m^{a_j}. A member n of the class dips at level j iff
T^j(n) < n iff m^{a_j} n + rho_j < 2^j n iff n d > rho_j.

- If d > 0 (drift dip), the dip set within the class is the full ray
  n >= floor(rho_j / d) + 1. For b = +1, rho_j >= 0 by induction on
  the recurrence (rho_0 = 0, and m rho + 2^j >= 0). The folded
  effective threshold of a FIRST-DIP class at its first-dip level j
  -- lo(c) = max(0, ceil((floor(rho_j / d) + 1 - c) / 2^j)), how
  many periods 2^j above the representative c the ray starts -- is
  the machine-checked datum: lo(c) <= 1 with maximum exactly 1 at
  every k <= 18 (m = 3) and k <= 12 (m = 5). The identity
  c d - rho_j = 2^j (c - T^j(c)) shows lo(c) >= 1 iff the
  representative itself fails to dip strictly (T^j(c) >= c); the
  attainers of the maximum are exactly the classes whose
  representative is a T^j fixed point (0 and 1 for m = 3; for
  m = 5 additionally 13 mod 128 and 17 mod 128, the two 5x+1
  cycles). The bound is NOT a fact about every drift-dipped class
  at its own level -- a refinement of an already-dipped class,
  viewed at its own deeper drift-dip level, can start its ray
  higher (m = 5, class 80 mod 128 inside the level-1 first-dip
  class 0 mod 2, drift-dipped again at level 7:
  the ray starts two periods up, its member 208 being the exact
  T^7 fixed point on the 13-33-83-208-104-52-26 cycle with
  3 * 208 = rho_7 = 624) -- and it is finite machine data at the
  stated horizons, not a proved theorem in k.
- If d < 0 and rho_j < 0 (possible only for b = -1: b = +1 forces
  rho_j >= 0), the inequality n d > rho_j holds for a positive n
  exactly when 1 <= n <= U with U = ceil(rho_j / d) - 1, and for
  every negative n (n d > 0 > rho_j): among the positive members a
  FINITE PIECE of the class dips even though the class does not
  drift-dip. A nonempty interval (U >= 1) does not by itself put a
  member of c mod 2^j in [1, U]: the least positive member is c
  itself (c >= 1 at every such pair, since the class of 0 has
  a_j = 0 and d > 0), and it exceeds U at most of these pairs -- at
  level 3, class 5 mod 8 (parity word 1, 1, 0, a_3 = 2, d = -1,
  rho_3 = -5, U = 4) the members 5, 13, 21, 29, ... have
  T^3 = 5, 14, 23, 32, ..., none below itself, so no member dips
  and ray covering does not fail there. A PIECE ENTRY is a
  (level, class) pair with d < 0, rho_j < 0 and a member of the
  class in [1, U], that is, with c <= U; the piece entries are
  exactly the ray-covering failures at their level. For (3, -1)
  the inventory at levels j <= 12 is exactly 48 piece entries (per
  level 3:1, 4:1, 5:1, 6:3, 7:3, 8:3, 9:5, 10:5, 11:18, 12:8),
  against 1,755 pairs with d < 0, rho_j < 0 and U >= 1 and 1,767
  with the bare sign conditions d < 0, rho_j < 0; first witness at
  level 3, class 2 mod 8 (a_3 = 2, rho_3 = -10, d = -1, U = 9).
  The class 2 mod 8 is even, so it first-dips at level 1 inside
  the family 0 mod 2 and does not survive layer 1; at level 3 it
  is not drift-dipped (d = -1) while its member 2 dips, T^3(2) = 1.
  Worked instance: T(2) = 1, T(1) = 1 under (3, -1), so 2 falls
  below itself in 3 steps while 10, 18, 26, ... do not. Two
  computed facts, pinned by the evidence on every run: none of the
  48 piece entries lies in a class never-dipped through its level,
  and every dipping member of a piece entry is ray-covered -- it
  dips at some drift-dip level i <= 12 of its class chain, inside
  that level's ray -- verified for members n < 2^16 by direct orbit
  simulation, which also re-derives the 48 pairs with no affine
  data (the count is complete, a piece entry's least member c being
  < 2^12). Through k = 12 the (3, -1) rays thus cover every dipping
  member; the failure is per level only.
- If d < 0 and rho_j >= 0, no member dips at level j.

The dichotomy shows where the sign of b enters quantitatively: the
member thresholds read rho_j, whose sign b controls. The drift
condition itself reads only a_j -- but a_j depends on b through the
orbit parities, so this does NOT make layer 1 b-blind at the residue
level: the partitions differ as set systems from k = 2 on (the
residue 1 first-dips at level 2 under (3, +1) and is T's fixed point
under (3, -1)). What is b-blind is the count data: in parity-word
coordinates the drift condition is sign-free, and parity words
biject with residue classes per level (the L21 bijection), so g(j),
N(k), and the staircase occupancy agree between the signs while the
underlying sets do not; that the minimal automaton sizes also agree
is machine-checked data at the horizons, consistent with the
bijection but not derived from it (the bijection is not
letter-wise on residue words). This is
the proof-level content behind the DC1/DC2 framing on the claim
page: partition COUNTS cannot separate (3, +1) from (3, -1);
partition SETS already do at k = 2.

## 5. What remains machine data

Per-k assertions -- minimal automaton sizes, survivor counts, the
staircase occupancy in range, the threshold maxima, the piece
inventory -- are finite computations whose warrant is re-execution:
`evidence/main.py` rebuilds all of them from the definitions above
with exact integer arithmetic, checks them against the recorded
values (the survivor tables being the data of L21), and includes
mutation legs demonstrating the checks would catch a corrupted drift
condition or a corrupted automaton. Nothing on this page is
quantified over unbounded k.
