---
name: theory/g2_divergence/bx/L96_backward_package_bx/_proof
desc: |
  Proof of L96 (backward package BX): the package definition, the
  level-drop / enabledness / gauge / size-window lemmas, the
  difference-inequality system (D1)-(D3) with C1-windows, and the
  compliance verdicts -- T and T_minus at every level, Level-M BX1
  and odd-preimage uniqueness, the (b+3)/2 threshold, the 3|b
  no-labeling refutation, the j >= 2 mixing failure, and the S*
  BX1 failure at every ghost.
tags: []
sources: []
created: 2026-07-23T20:55:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/bx/L96_backward_package_bx/_proof

[[theory/g2_divergence/bx/L96_backward_package_bx/_index|..]]

***

## 0. Interface

Throughout, S = (X, T, s, pi) is a (2,3) parity system with constants
C0, C1, C2 -- class A exactly as defined in
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (the interface is
consumed frozen; everything below extends it). The axioms used here are
Ax1 (counting: #{x : s(x) <= N} <= N + C0 N^(1/2)) and Ax2 (two-branch
geometry: |s(Tx) - s(x)/2| <= C1 when pi(x) = 0 and
|s(Tx) - 3 s(x)/2| <= C1 when pi(x) = 1); Ax3 is never used in this
claim. Arithmetic members are the Level-M mixed-offset systems T_b of
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]: fix
j >= 1 and odd offsets b(r) per odd residue r mod 2^j; T_b(n) = n/2 for
even n, T_b(n) = (3n + b(n mod 2^j))/2 for odd n, subject to (WD)
well-definedness into Z_{>=1} and, for j >= 2, (Nd) nondegeneracy; the
structure maps are s = id and pi(n) = n mod 2. Genuine T is
(j, b) = (1, +1) and T_minus is (1, -1), both in shortcut form. By L33's
Lemma M every Level-M system is class A.

A preimage y of x is **even-type** if pi(y) = 0 and **odd-type** if
pi(y) = 1. In an arithmetic member the even-type preimages of x are the
even y with y/2 = x -- exactly y = 2x -- and the odd-type preimages are
the odd y >= 1 with (3y + b(y mod 2^j))/2 = x.

## 1. The package

**Definition (BX(eps, K)).** Fix an integer eps with 3 not dividing eps
and a level K in {1, 2, ...} union {infinity}. S satisfies BX(eps, K)
if there are maps lambda_k : X -> Z/3^k for each 1 <= k <= K (for
K = infinity equivalently a single lambda : X -> Z_3) such that:

- **BX0 (coherence).** lambda_k(x) mod 3^(k-1) = lambda_(k-1)(x) for
  all x and all 2 <= k <= K.
- **BX1 (even-preimage completeness).** Every x in X has EXACTLY ONE
  even-type preimage; write E(x) for it. (So T(E(x)) = x, and E is
  injective: E(x) = E(x') forces x = T(E(x)) = T(E(x')) = x'.)
- **BX2 (label transport).** For all x, all k <= K:
  lambda_k(E(x)) = 2 lambda_k(x) (even backward), and if pi(y) = 1
  then 2 lambda_k(T(y)) = 3 lambda_k(y) + eps in Z/3^k (odd forward).
- **BX3 (odd-preimage law).** x has an odd-type preimage if and only
  if lambda_1(x) = 2 eps (mod 3); when it exists it is UNIQUE; write
  O(x) for it. (O is injective: T recovers the argument.)

Only eps mod 3^K matters (eps enters BX2/BX3 only through its residue);
eps = +1 models 3n+1, eps = -1 models 3n-1.

**Per-point preimage counts by branch.** Immediately from BX1 + BX3,
for every x in X: exactly one even-type preimage, exactly
[lambda_1(x) = 2 eps mod 3] odd-type preimages, so

    #T^{-1}(x) = 1 + [lambda_1(x) = 2 eps (mod 3)].

This is the count input of the backward-counting method. At class level
all of BX0-BX3 is AXIOM (fiat); for arithmetic members each clause is a
THEOREM or is REFUTED -- section 4.

## 2. Elementary consequences

**Lemma A (level drop backward).** If O(x) exists then, for
2 <= k <= K, the class 2 lambda_k(x) - eps in Z/3^k is divisible by 3,
and

    lambda_(k-1)(O(x)) = (2 lambda_k(x) - eps) / 3  in Z/3^(k-1).

So the parent's level-k label determines the odd child's label only at
level k-1: each odd backward step LOSES exactly one 3-adic level, while
even backward steps lose none (BX2 gives the child's level-k label
exactly).

*Proof.* Apply BX2 (odd forward) to y = O(x), whose T-image is x:
2 lambda_k(x) = 3 lambda_k(O(x)) + eps in Z/3^k. Subtracting eps,
2 lambda_k(x) - eps = 3 lambda_k(O(x)) is 3 times a class, i.e.
divisible by 3 in Z/3^k. Division by 3 carries 3 Z/3^k onto Z/3^(k-1)
with the quotient determined exactly mod 3^(k-1), and by BX0
lambda_(k-1)(O(x)) is the mod-3^(k-1) reduction of lambda_k(O(x)).
QED.

**Lemma B (odd images are enabled).** If pi(y) = 1 then
lambda_1(T(y)) = 2 eps (mod 3). So every point one odd step into any
orbit lies in the O-enabled class -- BX3's existence clause is
automatic there (y itself witnesses it) -- and the package is
consistent: BX2 and BX3 never conflict.

*Proof.* Reduce BX2 (odd forward) mod 3: 2 lambda_1(T y) = eps
(mod 3), and 2^{-1} = 2 (mod 3), so lambda_1(T y) = 2 eps (mod 3).
QED.

**Lemma G (eps is gauge).** If S satisfies BX(eps, K) with labels
lambda, then for every integer c with 3 not dividing c, S satisfies
BX(c eps, K) with labels lambda' := c lambda.

*Proof.* BX0 is homogeneous (reduction commutes with multiplication by
c); BX1 is label-free. BX2 even:
lambda'(E x) = c (2 lambda(x)) = 2 lambda'(x). BX2 odd:
2 lambda'(T y) = c (3 lambda(y) + eps) = 3 lambda'(y) + c eps. BX3:
lambda_1(x) = 2 eps iff c lambda_1(x) = 2 c eps, since c is a unit
mod 3. QED.

So the sign eps is pure gauge in the package: a member satisfying it
for one unit eps satisfies it for all. In particular T_minus satisfies
BX(eps', K) for EVERY unit eps' (labels c n mod 3^k with c = -eps').
Verdicts in section 4 are stated at the natural gauge eps = b.

**Lemma S (size windows -- from Ax2 alone).** For every x:
|s(E(x)) - 2 s(x)| <= 2 C1, and when O(x) exists,
(2/3)(s(x) - C1) <= s(O(x)) <= (2/3)(s(x) + C1). Consequently, with

    s~ := s + 2 C1,

EVERY backward step is 2-Lipschitz up: s~(E(x)) <= 2 s~(x) and
s~(O(x)) <= 2 s~(x).

*Proof.* y = E(x) has pi(y) = 0 and T(y) = x, so Ax2 gives
|s(x) - s(y)/2| <= C1; multiply by 2. y = O(x) has pi(y) = 1 and
T(y) = x, so |s(x) - (3/2) s(y)| <= C1; solve for s(y). Then
s~(E x) <= 2 s(x) + 2 C1 + 2 C1 = 2 s~(x), and
s~(O x) <= (2/3) s(x) + (2/3) C1 + 2 C1 <= 2 s(x) + 4 C1 = 2 s~(x)
(using s, C1 >= 0). QED.

## 3. The difference-inequality system

Fix a BX(eps, K) member S and a point u0, and let

    Anc(u0) := {z in X : T^m(z) = u0 for some m >= 0}

be the backward tree of u0. For 1 <= k <= K, a in Z/3^k, and x >= 0
define

    f_a^(k)(x) := #{z in Anc(u0) : lambda_k(z) = a, s~(z) <= x},

finite by Ax1 (#{s <= x} <= x + C0 x^(1/2)). For c in Z/3^(k-1) write
F_c^(k-1)(y) := #{z in Anc(u0) : lambda_(k-1)(z) = c, s~(z) <= y}; by
BX0 this is the sum of f_b^(k)(y) over the three level-k lifts b of c.

**Theorem D (the exact difference inequalities).** For every k <= K,
every a in Z/3^k, and every x >= 0:

- **(D1, even step).** f_{2a}^(k)(2x) >= f_a^(k)(x).
- **(D2, odd step, level drop).** If a = 2 eps (mod 3) then, with
  c := (2a - eps)/3 in Z/3^(k-1),
  F_c^(k-1)((2/3) x + 2 C1) >= f_a^(k)(x). Moreover
  a |-> (2a - eps)/3 is a bijection from
  {a in Z/3^k : a = 2 eps (mod 3)} onto Z/3^(k-1), so each target
  class c receives exactly one source class a.
- **(D3, additivity).** The E-image and O-image contributions to any
  common target class and size are disjoint (pi = 0 vs pi = 1
  points), so the two counts ADD.

*Proof.* (D1): z |-> E(z) is injective (BX1), maps Anc(u0) into
Anc(u0) (T(E z) = z, so T^(m+1)(E z) = u0), sends label class a to 2a
(BX2 even), and satisfies s~(E z) <= 2 s~(z) <= 2x (Lemma S). An
injection of the set counted on the right into the set counted on the
left proves the inequality.

(D2): let z be counted by f_a^(k)(x). Its level-1 label is a mod 3
(BX0), equal to 2 eps (mod 3) by hypothesis, so O(z) exists (BX3) and
z |-> O(z) is injective. O(z) is in Anc(u0) (T(O z) = z), and its
level-(k-1) label is (2a - eps)/3 = c by Lemma A. Sizes:
s~(z) <= x means s(z) <= x - 2 C1, so by Lemma S
s(O z) <= (2/3)(s(z) + C1) <= (2/3)(x - C1), hence
s~(O z) <= (2/3) x - (2/3) C1 + 2 C1 <= (2/3) x + 2 C1. So O injects
the set counted by f_a^(k)(x) into the set counted by
F_c^(k-1)((2/3) x + 2 C1). Bijectivity of a |-> (2a - eps)/3 on the
enabled classes: the source set has 3^(k-1) elements, and
(2a - eps)/3 = (2a' - eps)/3 in Z/3^(k-1) forces 2a = 2a' in Z/3^k,
i.e. a = a' (2 is a unit); a surjection follows by counting.

(D3): E-images have pi = 0 and O-images have pi = 1, so the two image
sets are disjoint regardless of label class and size. QED.

**Arithmetic collapse.** For arithmetic members the windows collapse:
genuine T and T_minus have s = id, E(x) = 2x exactly and
O(x) = (2x - eps)/3 exactly, so (D1) holds with argument exactly 2x
and (D2) with argument exactly (2x - eps)/3 -- the classical
backward-counting bookkeeping. The class-level system keeps the
C1-windows, which is all
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] needs.

**What the system is for.** The backward-counting method takes
(D1)-(D3) at a fixed level, assumes by way of certificate a vector of
per-class growth weights, and shows the system forces #Anc(u0) up to a
power x^gamma; the classical work optimizes gamma over deep levels by
nonlinear programming (cited for provenance only -- no constant from it
is used here). The soundness direction at class level -- a certificate
yields a floor, with the explicit gamma = 1/4 our derivation gives from
the level-2 subsystem -- is
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]]; deeper-level
optimization is open and recorded there.

## 4. Compliance

**Theorem M+ (arithmetic membership).** Every Level-M system satisfies
BX1, with E(x) = 2x. Moreover:

- **(a) genuine T (j = 1, b = +1):** satisfies BX(+1, K) for every K,
  with lambda_k(n) = n mod 3^k. The odd preimage is
  O(x) = (2x - 1)/3, existing iff x = 2 (mod 3).
- **(b) T_minus (j = 1, b = -1):** satisfies BX(-1, K) for every K,
  same labels. O(x) = (2x + 1)/3, existing iff x = 1 (mod 3).
- **(c) j = 1, b >= 5 with 3 not dividing b:** BX1 and BX2 hold as in
  (a); BX3 holds in the THRESHOLD form: for x with x = 2b (mod 3) and
  x >= (b + 3)/2 the odd preimage (2x - b)/3 exists and is unique,
  and the finitely many enabled x < (b + 3)/2 have none. So these
  members satisfy BX exactly above the size threshold R0 = (b + 3)/2;
  the package as stated (R0 = 0) holds exactly for b = +-1 -- the two
  mission maps.
- **(d) j = 1, 3 | b:** NO labeling satisfies BX(eps, 1) for any unit
  eps -- Lemma C below.
- **(e) j >= 2 (several odd offsets):** BX1 holds, and BX3's
  UNIQUENESS clause also holds: in EVERY Level-M system each point
  has at most one odd-type preimage. What can FAIL for j >= 2 is
  BX3's EXISTENCE-iff, under offset-class mixing: with offsets in
  different classes mod 3 the odd-preimage-enabled set need not be a
  single class of the natural labels -- e.g. j = 2 with b(1) = 5,
  b(3) = 1 satisfies (WD) and (Nd), yet x = 4 (= 1 mod 3) has odd
  preimage 1 and x = 5 (= 2 mod 3) has odd preimage 3. Conversely,
  if ALL offsets are congruent to one eps mod 3^K, the package holds
  in threshold form (with R0 = max_r (b(r) + 3)/2). So the j >= 2
  obstruction is about offset-class MIXING in the existence law, not
  about multiplicity.

*Proof.* BX1 (any Level-M member): the even-type preimages of x are
the even y with y/2 = x, i.e. exactly y = 2x, and pi(2x) = 0; 2x lies
in the point set Z_{>=1} whenever x does.

(a), (b), (c): take lambda_k(n) = n mod 3^k, eps = b. BX0 is the
compatibility of reductions. BX2 even: (2x) mod 3^k = 2 (x mod 3^k).
BX2 odd forward: for odd y, 2 T_b(y) = 3y + b as INTEGERS, hence mod
3^k. BX3: the odd-type preimages of x are the odd y >= 1 with
(3y + b)/2 = x, i.e. y = (2x - b)/3. Integrality holds iff
2x = b (mod 3) iff x = 2b (mod 3) (multiply by 2 = 2^{-1} mod 3); when
integral, y is odd (2x - b is odd, and an odd multiple of 3 has odd
quotient) and unique; and y >= 1 iff 2x - b >= 3 iff x >= (b + 3)/2.
For b = +1 the enabled class x = 2 (mod 3) has least element 2 =
(b + 3)/2, so the threshold is vacuous; for b = -1 the enabled class
x = 1 (mod 3) has least element 1 = (b + 3)/2, likewise vacuous; for
b >= 5 the threshold is real and cuts off finitely many enabled
points. The enabled class matches BX3's: lambda_1(x) = x mod 3 and
2 eps = 2b (mod 3).

(e), uniqueness: let y != y' be odd with T_b(y) = T_b(y') = x. By
L33's structure step, T_b(n) mod 2^j is a function tau_j of
n mod 2^(j+1), and (Nd) -- injectivity of tau_j on odd classes,
required by Level M for j >= 2 (and trivial for j = 1, where there is
one odd class) -- forces y = y' (mod 2^(j+1)), in particular the same
offset b* = b(y mod 2^j). Then 3y + b* = 2x = 3y' + b* gives y = y'.
The mixing example is the displayed computation:
T_b(1) = (3 + 5)/2 = 4 and T_b(3) = (9 + 1)/2 = 5, so 4 and 5, in
different classes mod 3, both have odd-type preimages. The converse:
if every b(r) = eps (mod 3^K), then integrality of (2x - b(r))/3 for
any candidate offset class holds iff x = 2 eps (mod 3), the enabled
set is that single class above the per-offset thresholds, uniqueness
holds as above, and labels n mod 3^k transport as in (a) since
b(r) = eps (mod 3^k) for all k <= K. QED.

**Lemma C (3 | b refutes every labeling -- BX is strictly beyond
Ax1-Ax3).** Let b be any odd offset with 3 | b (so b >= 3, since (WD)
forces b >= -1). The j = 1 system T_b is Level M, hence class A by
L33's Lemma M. But NO family lambda_k and NO eps with 3 not dividing
eps satisfy BX(eps, 1) for T_b.

*Proof.* The odd-type preimages of x are the odd y >= 1 with
y = (2x - b)/3; since 3 | b, integrality holds iff 3 | 2x iff 3 | x,
and y >= 1 iff x >= (b + 3)/2. So the odd-preimage-enabled set is
{x : 3 | x, x >= (b + 3)/2} -- determined by the system, before any
labeling is chosen. Suppose BX(eps, 1) held with labels lambda_1. Let
x0 be the least multiple of 3 with x0 >= (b + 3)/2. Both x0 and 2 x0
are enabled (3 | 2 x0, and 2 x0 >= b + 3 > (b + 3)/2), so BX3 forces
lambda_1(x0) = 2 eps and lambda_1(2 x0) = 2 eps (mod 3). But
E(x0) = 2 x0 by BX1, so BX2 (even) gives
lambda_1(2 x0) = 2 lambda_1(x0) = 4 eps = eps (mod 3). Hence
2 eps = eps (mod 3), so 3 | eps: contradiction. QED.

The consequence worth naming: **class A does not imply BX**, even
among arithmetic members -- the backward package is genuinely new
structure on top of the forward statistics.

**Proposition S\* (the ghost-ray member fails the package).** S* is
the member of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] (which
constructs it and proves its class-A membership): genuine T on
Z_{>=1}, extended by a disjoint ghost
ray G = {g_i : i >= 0} with T(g_i) = g_(i+1), pi(g_i) = 1, and no
point outside G mapping into G. Then S* does not satisfy BX1, for any
eps and any K: no ghost point has an even-type preimage. Indeed g_0
has no preimage at all (nothing outside G maps into G, and within G
the T-images are g_1, g_2, ...), and each g_(i+1) has
T^{-1}(g_(i+1)) = {g_i} with pi(g_i) = 1. The Z_{>=1}-part alone,
being genuine T, satisfies the full package by Theorem M+(a).

So the FIRST backward axiom already excludes the ghost-ray witness:
even-preimage completeness is a non-statistical input -- S* satisfies
Ax1-Ax3, so none of Ax1-Ax3, nor any consequence of them, can prove
BX1. This is the third independent exclusion of the log-thin
divergent-ray shape recorded in the area, and the strongest, holding
class-wide rather than only for arithmetic members: the 2-adic
affine-integrality kill of
[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]]
excludes the ghost's SHAPE (periodic-itinerary divergence), while BX1
excludes its BACKWARD GEOMETRY (missing even ancestry). What BX does
to REPAIRED -- backward-complete -- divergent witnesses is
[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/_index|L98]], the
ancestry structure theorem this package feeds.

## 5. Machine evidence

`evidence/main.py` checks: the preimage laws (BX1/BX3, both signs,
exhaustively in a range), the label laws (BX2 both directions and
Lemma A's level drop, k <= 5), Lemma B's enabledness, Lemma G's gauge
relabeling on data, the b = 5 threshold, Lemma C's enabled set and its
exhausted no-labeling contradiction, the j = 2 mixing example with its
uniqueness half, Theorem D's (D1)-(D2) on exactly computed ancestor
sets (genuine T at root 8, T_minus at root 2), and the S*
ghost-truncation BX1 failure. Exit 0 = all checks pass.
