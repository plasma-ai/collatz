---
name: theory/g2_divergence/c2/L57_quantified_anchor_barrier/_proof
desc: |
  Proof of L57: the value-pinned anchor, the disjointness case
  split, the threshold theorem (witness at 3^k - 1), the matching
  floor, nested-or-disjoint unions, the per-derivation barrier with
  the permanently-clear 2^J*17 witness ray, the canonical split, and
  dilation rigidity at thresholds below 2 with exact scope.
tags: []
sources: []
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T20:11:29Z
---

# theory/g2_divergence/c2/L57_quantified_anchor_barrier/_proof

[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|..]]

***

Throughout, T_eps, tree_eps(b), the level-k axioms (i)-(vii),
certificates, and the soundness theorem are those of
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]] (the certificate
class; its Theorem "soundness" is cited as L15 Soundness, its
level-k model construction from true tree data as L15 Step 1). The
negation map N(a) = -a, the pullback construction N*, the three
cycles Z_1 = {1}, Z_5 = {5, 7, 10}, Z_17 = {17, 25, 37, 55, 82, 41,
61, 91, 136, 68, 34} of T_{-1}, tree disjointness, and certified
growth of the three -1 trees are those of
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] (the
transport machinery; its falsifier corollary is the unquantified
form this claim strengthens). gamma-hat denotes any exponent
certified for the -1 system; by the L15 table, 1093/2500 is
available.

## 1. The value-pinned anchor

**Definition 1 (value-pinned anchor at threshold A).** For a level
k >= 1 and a positive real A, the axiom (vii''_{k,A}) states:
f_{[1 mod 3^k]}(A) >= 1 -- the counting data contains an element of
the residue class of 1 mod 3^k with size at most A.

Two boundary observations calibrate the definition. First, the
anchor axiom (vii) entails (vii''_{k,A}) for A equal to the model's
own anchor constant, but for no threshold fixed in advance: (vii)
is an EXISTS statement, so only thresholds below what a given
witness model provides add constraints. Second, the true tree of 1
satisfies the extreme form (vii''_{k,1}) at every level -- the
element 1 itself, in its own class. The question the barrier must
answer: down to WHICH threshold does the 3n-1 counter-model
machinery follow?

## 2. Disjointness from any base

**Lemma 1 (case split).** Let b be any positive integer, eps = -1.
Then at least one of the three certified trees tree_{-1}(1),
tree_{-1}(5), tree_{-1}(17) is disjoint from tree_{-1}(b).

*Proof.* The three cycle sets Z_1, Z_5, Z_17 are T_{-1}-invariant
(each is a single cycle) and pairwise disjoint, and the three trees
are pairwise disjoint (L16). Case split on b.

Case 1: b in tree_{-1}(c) for some c in {1, 5, 17}. Then
tree_{-1}(b) is contained in tree_{-1}(c) (n reaches b and b
reaches c, so n reaches c), hence disjoint from both other trees --
two certified trees avoid tree_{-1}(b).

Case 2: b in none of the three trees. Then tree_{-1}(b) is disjoint
from all three. Suppose n in tree_{-1}(b) cap tree_{-1}(c), i.e.
T^i(n) = b and T^j(n) = c with c in {1, 5, 17} (T = T_{-1}). If
i <= j then T^{j-i}(b) = c, so b in tree_{-1}(c), contradicting the
case. If i > j then T^{i-j}(c) = b; the forward orbit of c never
leaves the invariant cycle set Z_c, so b in Z_c, which is contained
in tree_{-1}(c) -- again contradicting the case. QED

Basin-exhaustiveness guard: the lemma quantifies over the three
KNOWN cycles only ("at least these"); whether other -1 basins exist
is open and not consumed. The case split includes "none of the
three" precisely so that no exhaustiveness claim is needed.

## 3. The threshold theorem

**Theorem 2 (threshold theorem).** Fix a level k >= 1 and a
threshold A >= 3^k - 1. For every delta < gamma-hat and every
constant C, the co-x^delta completeness statement
("sum_a f_a(x) >= x - C x^delta for all large x") is not derivable
from the +1 axioms (i)-(vii) plus (vii''_{k,A}).

*Proof.* Choose the base b = 3^k - 1: b > 0, b == -1 (mod 3^k), and
b == 2 (mod 3), so b is a unit and 3 does not divide b. By L15
Step 1 applied with eps = -1 and base b, the true counting data of
tree_{-1}(b) is a level-k model of the -1 axioms (i)-(vii). Pull
back along N as in L16: M'_b = N*(true data of tree_{-1}(b)) is a
level-k model of the +1 axioms (i)-(vii) -- the isomorphism maps
axiom instances to axiom instances, (v) and (vi) are class-blind,
and (vii) is preserved since N permutes unit classes.

M'_b satisfies (vii''_{k,A}): the element b of tree_{-1}(b) lies in
-1-class b mod 3^k; its pullback class is N(b) = -b == 1 (mod 3^k),
and its size is b = 3^k - 1 <= A.

Completeness fails in M'_b: the total count sum_a f'_a(x) equals
#(tree_{-1}(b) cap [1, x]), and by Lemma 1 the complement
[1, x] \ tree_{-1}(b) contains one of the three certified trees, of
size >= C' x^{gamma-hat} (each of 1, 5, 17 is a unit, so certified
growth applies to each, per L16). Hence sum_a f'_a(x) <=
x - C' x^{gamma-hat} < x - C x^delta for all large x. A statement
false in a model of the cited axioms is not derivable from them.
QED

**Sharpness: the base-1 witness fails the sharp instance.** The
base-1 pullback (the witness of L16's falsifier corollary) provably
does not satisfy the sharp instances of (vii''). At k = 3 the only
positive integer <= 26 congruent to -1 mod 27 is 26 itself, and 26
is not in tree_{-1}(1): its forward -1 orbit is 26 -> 13 -> 19 ->
28 -> 14 -> 7 -> the cycle {5, 7, 10}, never 1 (machine-checked,
evidence leg 3). So the base-1 pullback fails (vii''_{3,26}), and a
derivation citing (vii''_{3,26}) escapes L16's witness; Theorem 2's
base-26 witness is what catches it. The base-1 pullback does
satisfy SOME class-1 anchor -- e.g. 2^9 = 512 == -1 (mod 27) lies
on the doubling ray of 1 -- which is exactly the (vii)-entailed
effective form. The true class-1 minimum of the base-1 pullback at
k = 3 is 53 (witness chain 53 -> 79 -> 118 -> 59 -> 88 -> 44 -> 22
-> 11 -> 16 -> 8 -> 4 -> 2 -> 1, so 53 == -1 (mod 27) lies in
tree_{-1}(1); 512 is merely the ray-entailed witness); the gap
between 53 and the floor 26 is where the new content lives.

## 4. The matching floor

**Lemma 3 (floor).** In every level-k model obtained as the
N-pullback of true -1 counting data (any base b whatsoever), the
smallest element of the pullback class [1 mod 3^k] has size
>= 3^k - 1. Hence no negation pullback satisfies (vii''_{k,A}) for
any A < 3^k - 1, and Theorem 2's threshold is exact for the
pullback technique.

*Proof.* An element of pullback class 1 is an integer m in
tree_{-1}(b) with N(m mod 3^k) = 1, i.e. m == -1 (mod 3^k). The
smallest positive integer congruent to -1 mod 3^k is 3^k - 1. QED

## 5. The per-derivation form

A DERIVATION is any finite proof object sound over the cited
axioms; it cites finitely many axiom instances, hence finitely many
levels and thresholds. Write S for the finite set of levels at
which it cites sharp anchors.

**Lemma 4 (nested-or-disjoint).** For any positive integers a, b
and either sign: if tree_eps(a) cap tree_eps(b) is nonempty, then
one of the trees contains the other. Consequently any finite union
of backward trees is a disjoint union of finitely many backward
trees, and it is preimage-closed.

*Proof.* If T^i(n) = a and T^j(n) = b with i <= j, then
b = T^{j-i}(a), so every element reaching a reaches b:
tree_eps(a) is contained in tree_eps(b). Preimage-closure: if T(m)
lies in the union then m reaches some part's base, so m lies in
that part. QED

**Lemma 5 (the witness ray is permanently clear).** No integer of
the form 3^k - 1 (k >= 1) equals 2^j * 17 for any j >= 0.

*Proof.* Suppose 3^k - 1 = 2^j * 17. Then 17 divides 3^k - 1. The
order of 3 mod 17 is 16 (3^2 = 9, 3^4 = 81 == 13, 3^8 == 13^2 =
169 == 16 == -1 (mod 17), so the order divides 16 and is not 1, 2,
4, or 8), hence 16 | k, in particular 4 | k. But 3^4 = 81 == 1
(mod 5), so 4 | k gives 5 | 3^k - 1 -- while 5 never divides
2^j * 17. Contradiction. QED

Lemma 5 upgrades the witness construction of Theorem 6 below from
"finitely checkable per derivation" to unconditional at every
level: no floor base 3^k - 1 ever lies on the doubling ray of 17.

**Theorem 6 (per-derivation barrier, union witness).** Let D be a
derivation from the +1 axioms (i)-(vii) at any finite set of
levels, together with sharp anchors (vii''_{k,A_k}) with
A_k >= 3^k - 1 for k in the finite set S, and any inter-level
consistency instances true of integer counting data. Then D does
not conclude co-x^delta completeness for any delta < gamma-hat.

*Proof.* Put b_k = 3^k - 1 for k in S and U = the union over k in S
of tree_{-1}(b_k). By Lemma 4, U is a finite disjoint union of
backward trees and preimage-closed; its counting data (at every
level D cites) is the finite sum of the parts' data, and each axiom
of (i)-(vii) holds: (i)-(iii) and the size laws are per-element
facts inherited from each part; the no-double-counting instances
hold because the parts are disjoint and each is a true tree; the
cap (vi) holds since U is a set of positive integers counted once;
the anchor (vii) holds via any single part (b_k is a unit, so its
doubling orbit anchors every unit class, L15 Step 1). All levels'
data comes from the one integer set U, so every inter-level
consistency instance true of integer counting data holds. Pull back
along N: N*U is a +1-model of everything D cites except possibly
the sharp anchors -- and those hold too: for each k in S, the
element b_k of U has pullback class -b_k == 1 (mod 3^k) and size
3^k - 1 <= A_k.

Why a union is NECESSARY, not stylistic: no single base works under
the sharp anchors. At S = {2, 3} the anchors force the elements 8
and 26 into the model (8 is the only positive integer <= 8 that is
== -1 mod 9, likewise 26 for mod 27 -- Lemma 3's minimality made
pointwise), and the forward -1 orbits of 8 and 26 are disjoint
({8, 4, 2, 1} vs {26, 13, 19, 28, 14, 7} + the cycle {5, 7, 10} --
machine-checked, evidence leg 3), so no single tree_{-1}(b)
contains both.

Completeness fails in N*U: the complement of U must still contain a
certified tree. Since S is finite, the set P = the union of the
forward -1 orbits of the b_k (k in S) is a finite union of
eventually-cyclic orbits. Choose the witness w = 2^J * 17 with J
minimal such that w is not in P. Such a J exists and is effective:
P's pre-cycle segments are finite and its cycles are among the
known invariant sets, so P meets the ray {2^j * 17} in a finite,
computable set. Then w is a unit (17 == 2 and 2^J in {1, 2} mod 3),
and tree_{-1}(w) is disjoint from every part of U: b_k in
tree_{-1}(w) would place w on b_k's forward orbit, excluded by w
not in P; and w in tree_{-1}(b_k) would place b_k on w's forward
orbit {2^j * 17 : j <= J} cup Z_17 -- excluded on the ray segment
by Lemma 5 (no 3^k - 1 is ever of the form 2^j * 17), and on the
cycle because every element of Z_17 congruent to 2 mod 3 is
checked, per cited level k, not to be of the form 3^k - 1 (a finite
check per derivation; machine-checked for k <= 12, evidence leg 4).
By L15 Soundness at base w (a unit),
#(tree_{-1}(w) cap [1, x]) >= C' x^{gamma-hat}, and the complement
bound runs as in Theorem 2. QED

**Corollary 7 (canonical split).** (1) Derivations whose anchor
citations are all at the (vii) grade -- class-blind, or
effective-without-threshold, the form entailed by (vii), including
the unquantified "class-seeing effective anchor" -- are all
defeated by the ONE universal countermodel, the base-1 pullback of
L16, at all levels simultaneously. (2) Derivations citing sharp
thresholds (below what the base-1 pullback provides, down to the
floor 3^k - 1): the countermodel is the per-derivation UNION model
of Theorem 6. (3) Below the floor (some A_k < 3^k - 1): no pullback
or union-of-pullbacks countermodel exists (Lemma 3 applies to each
part of any union); this is the open boundary recorded in the
below_floor_boundary door.

## 6. Dilation rigidity at small thresholds

**Lemma 8 (dilation rigidity).** Let M be a negation pullback model
at level k: the counting data of a true tree tree_{+1}(b) with
b == -1 (mod 3^k) a unit, classes relabeled by N (the transport of
L16 runs in both directions; this is the +1-tree-upstairs
direction, the one the rescaling attack was posed against). Let m_1
be the smallest size of a class-1 element of M -- upstairs, the
smallest w in tree_{+1}(b) with w == -1 (mod 3^k); by the Lemma 3
argument verbatim, m_1 >= 3^k - 1. Then for every threshold A < 2
and every rational lambda >= 1, the dilated data
u_a(x) = f_a(lambda x) fails to be a model value-pinned at
threshold A:

- lambda < m_1/A: no anchor is achieved --
  u_{class 1}(A) = f_{class 1}(lambda A) = 0 since lambda A < m_1,
  so (vii''_{k,A}) fails outright.
- lambda >= m_1/A (hence lambda > m_1/2, since A < 2): the cap
  axiom (vi) is violated at x = max(1, m_1/lambda), which satisfies
  1 <= x < 2 (for lambda <= m_1, x = m_1/lambda <= A < 2; for
  lambda > m_1, x = 1 and lambda x = lambda > m_1). Upstairs, the
  minimal class-1 element is an integer w in tree_{+1}(b) with
  w == -1 (mod 3^k) and size w = m_1. Then w == 2 (mod 3), which is
  exactly the odd-preimage availability residue for eps = +1 (L15:
  an odd T_eps-preimage of m exists iff m == 2 eps (mod 3), and
  equals (2m - eps)/3). So u = (2w - 1)/3 is an integer; it is odd
  (2w - 1 is odd and an odd multiple of 3 has an odd quotient), it
  satisfies T_{+1}(u) = (3u + 1)/2 = w, hence u in tree_{+1}(b),
  and 1 <= u < w (u < w iff w > 1, and w >= 3^k - 1 >= 2).
  Relabeling by N changes classes, never sizes, so M has at least
  two elements of size <= m_1 <= lambda x, whence
  sum_a u_a(x) = sum_a f_a(lambda x) >= 2 > x -- violating the cap
  sum_a u_a(x) <= x.

In particular (A = 1, lambda = m_1) the "anchor rescaled to size
exactly 1" counter is refuted for every pullback witness. The
refutation is witness-independent: the sub-2-scale cap kills every
anchoring lambda regardless of global tree growth. (A premise
correction recorded for the attack as posed: its "certified
sublinear" step read the certified-exponent table of L15 -- LOWER
bounds on growth -- as upper bounds; no sublinear upper bound is
known for any true 3n+-1 backward tree. The refutation above does
not need that repair.)

SCOPE, exactly: thresholds A in [2, 3^k - 1) with lambda <= m_1/2
are NOT decided by this lemma -- there the dilated data does
satisfy (vii''_{k,A}) and killing it needs source-growth
information (that the source tree has more than x elements below
m_1 x / A for some x) that is not available unconditionally; this
open band is recorded with Corollary 7 (3) in the
below_floor_boundary door. What is proven: the cap at sub-2
scales, jointly with backward totality of true +1 trees at the
available residue, is dilation-rigid -- the floor cannot be
cheated down to the true-tree form (vii''_{k,1}) or any threshold
below 2. QED

Companion identity, explicit and machine-checked (evidence leg 5):
for b = 3^k - 1 (the floor-attaining base), the upstairs minimal
class-1 element of tree_{+1}(3^k - 1) at the root is b itself, and
its odd preimage is u = (2(3^k - 1) - 1)/3 = 2*3^{k-1} - 1, with
T_{+1}(2*3^{k-1} - 1) = 3^k - 1 -- verified exactly for k <= 8.
The small-x censuses quoted by the scope discussion (k = 2, base
8), computed by per-candidate FORWARD-orbit membership (bounded
backward search is unsound for exact censuses -- it undercounts;
the forward method is exact): tree_{+1}(8) cap [1, 8] =
{3, 5, 6, 7, 8}, so the lambda = 8 dilation of the +1-tree
pullback counts 5 > 1 already at x = 1; the direct -1-tree reading
of the barrier witness (data of tree_{-1}(8) read as a -1 model,
class 1 = residues 1 mod 9) also fails the cap at sub-2 dilation
scales, e.g. tree_{-1}(8) cap [1, 16] = {8, 11, 15, 16} gives
count 4 > 2 at x = 2 under lambda = 8; and the class-1 minimum of
that direct reading is 64, where #(tree_{-1}(8) cap [1, 64]) = 17.

Per-axiom accounting (the failure point named exactly): (i)-(iv),
(vii), and fixed-composition injectivity survive dilation
untouched; (v)'s size laws are ratio statements with shifts that
shrink under dilation (|eps|/(3 lambda) <= 1/3) and survive; (vi)
alone pins the absolute scale, and by the lemma it pins it PROVABLY
for pullback sources at every threshold below 2 -- not
conditionally on unknown growth. Beyond the lemma's range
(thresholds in [2, 3^k - 1)), deciding the cap needs source-growth
data; that band, and whether below-floor SYNTHETIC models exist at
k >= 2, remain open (Corollary 7 (3); door).

## 7. B1-v2: the boundary as a threshold statement

The B1 class boundary of
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]
(the record of what transports under negation and what does not,
anticipated in L15's anchor discussion) named the class-seeing
variant -- the anchor element lies in the class of 1 specifically --
as the non-transportable form. The quantitative
summary this claim proves:

B1-v2 (threshold form). Anchoring the class of 1 at threshold A
transports into 3n-1 counter-models exactly down to A = 3^k - 1:
Theorem 2 covers every A >= 3^k - 1 (witness attaining the floor),
Lemma 3 shows no negation pullback goes below, and the extreme
true-tree form (vii''_{k,1}) -- the element 1 itself, in its own
class -- sits maximally far below the floor. What any exact cover
must consume, per this technique boundary, is an anchor of the
class of 1 at threshold below 3^k - 1: multiplicative smallness
jointly with the residue, quantified.

Level-1 caveat (sharpens the boundary's meaning). Value-pinning
below the floor escapes the PULLBACK technique, but at level 1 it
does not escape derivability barriers altogether: the synthetic
shunt-ray model of L88 (sibling claim, this area) satisfies
(vii''_{1,A}) for every A >= 8 (its spine root has class 1 and size
8) while its total count is Theta((log x)^2). The floor at k = 1 is
3 - 1 = 2, so thresholds A in [2, 8) are covered by Theorem 2's
co-x^delta witness but have no polylog-count witness in this
corpus; for A >= 8 the caveat stands unconditionally. Hence
the missing ingredient that value-pinning points at is either a
below-8 level-1 anchor or a k >= 2 (or cross-level) phenomenon;
smallness plus the class of 1 at level 1 with A >= 8 is provably
not it. Whether the below-floor question at k = 1 (A < 2), and the
band [2, 8) at polylog-count grade, admit synthetic witnesses is
OPEN -- no rescaling of
the shunt-ray construction settles it (the eps = -1 rescale is
impossible by the Lemma 8 mechanism; an eps = +1 rescale with root
size below 2 is unproved).
