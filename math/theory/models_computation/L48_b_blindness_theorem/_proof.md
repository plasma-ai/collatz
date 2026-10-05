---
name: theory/models_computation/L48_b_blindness_theorem/_proof
desc: |
  Proof of L48 (b-blindness theorem): syntactic inspection of the
  L47 construction, the negation conjugation identity with its
  descent to residue classes, the m = 3 mod-4 disjointness, and the
  never-dipping T_{3,-1} cycle with the threshold-layer vacuity
  argument.
tags: []
sources: []
created: 2026-07-23T17:00:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L48_b_blindness_theorem/_proof

[[theory/models_computation/L48_b_blindness_theorem/_index|..]]

***

**(i) Construction-level blindness.** Inspection of
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]: the
survival predicate for a word is "a_i >= nu_m(i) for all i", whose
data is (m, word) only; nu_m is defined by exact integer tests
m^a vs 2^j; the recursion and its base are stated and proved from
nu_m and the word alone; the matrices are two fixed integer arrays.
The additive constant enters the L47 statement only through the
encoding bridge (its step 4), which holds for each odd b separately
and delivers the same word counts. Nothing else is there to inspect
-- the clause is syntactic once the construction is fixed, which is
why it is scoped to THIS construction rather than to "any transfer
formulation".

**(ii) Class-level involution.** The conjugation identity: for every
integer n, T_{m,-b}(-n) = -T_{m,b}(n). Checked on both branches: -n
even gives (-n)/2 = -(n/2); -n odd gives
(m(-n) + (-b))/2 = -(mn + b)/2; and parity(-n) = parity(n). By
induction, the length-k parity word of -n under T_{m,-b} equals that
of n under T_{m,b}, and the survival test -- a function of the word
and m alone -- returns the same verdict. Parity words are class
functions and class -> word is a bijection for each rig separately
(L47 step 4, valid over all of Z), and negation n -> -n descends to
the involution s -> (2^k - s) mod 2^k on classes. Hence s is
never-dipped for (m, b) iff (2^k - s) mod 2^k is never-dipped for
(m, -b), which is (ii)'s set identity; equality of counts follows.

Disjointness for m = 3, k >= 2: nu_3(2) = 2, so a surviving word
begins 1, 1. Under any rig with m = 3 and b odd (word indexed
v_1 ... v_k as in L47): v_1 = 1 forces the class s odd; v_2 = 1,
i.e. (3s + b)/2 odd, forces 3s + b == 2 (mod 4). For b = +1 this
gives s == 3 (mod 4); for b = -1, s == 1 (mod 4). So S_{3,+1}(k)
and S_{3,-1}(k) lie in different classes mod 4 and are disjoint.
The scope boundaries are sharp: at k = 1 both sets equal {1} (the
odd class survives level 1 for every rig), and for m = 5 no
disjointness is claimed -- nu_5(2) = 1 does not force the 1, 1
prefix, and the two m = 5 survivor sets genuinely intersect (the
evidence realizes a common class).

**(iii) Honest consequence, exact form.** The cycle
5 -> 7 -> 10 -> 5 under T_{3,-1} is a direct computation:
(3*5 - 1)/2 = 7, (3*7 - 1)/2 = 10, 10/2 = 5. Its parity prefix
never dips at any level: the orbit values {5, 7, 10} never drop
below 5, so no iterate descends below the seed. For b = -1 a first
coefficient dip at level j would force descent at j: the prefix
remainder rho_p (recursion rho_{i+1} = m^{v_i} rho_i + v_i b 2^i,
rho_0 = 0) satisfies rho_p <= 0 for b = -1 -- every added term is
v_i b 2^i <= 0 and the multiplier m^{v_i} is positive, so by
induction rho stays <= 0 -- and at a dip level j (where
d = 2^j - m^{a_j} > 0) the exact prefix identity
T^j(n) = (m^{a_j} n + rho_j) / 2^j gives T^j(n) < n iff
n d > rho_j, which holds for every n >= 1 since rho_j <= 0 < n d.
(The threshold formulation of this dip test is L20's, held in a
sibling cluster; the one-line vacuity argument above is
self-contained.) Descent below 5 contradicts the cycle's periodic
floor, so the cycle's word satisfies 3^{a_j} > 2^j at every level
j -- a never-dipping positive orbit for (3, -1). Given (i), any
survival-derived statement true for (3, +1) is true verbatim for
(3, -1), where convergence to 1 fails on this cycle; so no such
statement can decide convergence for 3n+1. Where b does enter this
area's objects is exactly the rho/threshold layer used above: for
b = -1 every threshold is vacuous (dip implies descent), for
b = +1 it is not -- the sign lives there, not in the survival
structure. QED.
