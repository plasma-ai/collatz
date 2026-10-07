---
name: theory/g2_divergence/c2/L58_window_schedule_certificates/_proof
desc: |
  Proof of L58: window schedules and generalized certificates
  (Definition G1), the one-step difference inequalities (Lemma A),
  windowed size bookkeeping (Lemma B), the coefficient-flow round
  inequality (Lemma C), the three-step soundness theorem, the
  trivial-window identification (P1), persistence of the level-1
  emptiness (P2), sign transport (Corollary S), and the consumption
  audit.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T19:38:34Z
---

# theory/g2_divergence/c2/L58_window_schedule_certificates/_proof

[[theory/g2_divergence/c2/L58_window_schedule_certificates/_index|..]]

***

Everything is stated for both signs at once. For eps in {+1, -1},
T_eps acts on positive integers by T_eps(n) = n/2 for n even,
(3n + eps)/2 for n odd. The backward tree of a base b >= 1 is
tree_eps(b) = {n >= 1 : T_eps^j(n) = b for some j >= 0}. At level
k >= 1, for classes a, d in Z/3^k the counting functions and split
flows of the true data are

f_a(x) = #{n in tree_eps(b) : n <= x, n == a (mod 3^k)},

g_{a,d}(y) = #{m in tree_eps(b) : m <= y, m == a, odd child of m == d
(mod 3^k)},

extended by 0 below 1 (so negative arguments are harmless). A class
a is a **unit** class when 3 does not divide a; a is **available**
when a == 2 eps (mod 3), the exact condition for tree elements of
class a to have an odd preimage
([[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]], the parent
claim whose backward-step and residue-system lemmas are consumed
throughout: its Lemma 1 gives the unique even preimage 2m and the
unique odd preimage u = (2m - eps)/3 at available classes, its
Lemma 2 gives the level-k edge relation -- the even edge a -> 2a
and the 3 lifts carrying the odd edge -- and its Definitions 3-4
give the split-adversary game and fixed-composition certificates
this claim generalizes).

## 1. Window schedules and generalized certificates

Composition cells are pairs (e, o) of nonnegative integers with
scale factor beta(e, o) = 2^{e+o} / 3^o -- the exact size scale of a
backward word with e even and o odd steps (L15 Lemma 4).

**Definition G1 (window schedule; generalized certificate).** Fix
k >= 1, a sign eps, a depth cap D >= 1, and a window [Blo, Bhi] with
0 < Blo <= Bhi rational and Bhi > 1. **Window cells** are the cells
(e, o) with 1 <= e + o <= D and Blo <= beta(e, o) <= Bhi. A **window
schedule** is a family of retirement vectors rho(e, o) in
Z_{>=0}^{Z/3^k}, supported on window cells, subject to the flow
constraints: with F(0,0) = c (the weight vector) and, for
1 <= e + o <= D,

F(e,o)_d = phi(e-1,o)_{2d} + [avail(d)] * min{ phi(e,o-1)_b : b a lift of d },

(terms with a negative index absent; avail and lifts per L15
Definition 1 and Lemma 2), the split

phi(e,o) = F(e,o) - rho(e,o) must be >= 0 pointwise

("retire or continue, never both"). Flow reaching depth D unretired
is forfeited. The retired totals are T_d = sum over window cells of
rho(e,o)_d.

A **generalized certificate** is (k, eps, D, [Blo, Bhi], rho, c, r)
with c >= 0 integral, not identically zero and positive on at least
one unit class (L15 Definition 4's nondegeneracy, verbatim), r > 1
rational, and T_d >= r * c_d for every d with c_d > 0.

Remarks. (a) The adversary is UNCHANGED: the min in the flow recursion ranges
over the same 3 lifts as L15 Definition 3; the window and the retirement
schedule are prover-side choices. The generalization is class-conservative. (b)
Rational rho and c reduce to integral by clearing denominators (all constraints
are homogeneous of degree 1), so integrality loses no generality. (c) Definition
G1 allows per-class partial retirement (the generality this claim reads in the
difference-inequality iteration of
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov-Lagarias
2003]]); the searched engine family retires binarily per cell (rho(e,o) = F(e,o)
or 0), a strict subfamily. (d) Only Bhi is consumed by the soundness proof
below; the lower edge Blo is schema shape (it prunes the search space; width-2
windows [Bhi/2, Bhi] cannot be jumped over by an ascending path, since an even
step doubles beta).

**Semantics.** Reading top-down, F(e,o)_d is the coefficient of the
term f_d evaluated at argument about X/beta(e,o) in the expansion of
Phi(X) = sum_a c_a f_a(X) obtained by composing the one-step
difference inequalities of Lemma A; retirement freezes a coefficient
as a final term. This functional reading -- not a count of
(source, word) endpoint pairs -- is forced: see Remark R1.

## 2. Two obstructions that shape the definition

**Remark R1 (bottom-up counting is unsound for variable depth).**
L15's soundness Step 2 sums per-source word counts and consumes its
Lemma 3 (fixed-composition injectivity of (source, word) ->
endpoint). For variable-depth stop sets this map double-counts.
Explicit counterexample (eps = +1): from source 2, the words [E]
(2 -> 4, scale 2) and [O, E, E] (2 -> 1 -> 2 -> 4, accumulated scale
8/3) both end at 4; any window of multiplicative width >= 4/3 admits
both as stopped leaves, and prefix-freeness does not exclude them
(they diverge at the first letter). Across distinct sources n and
T^d(n) the same collision shape occurs with scale ratio
2^{e+o}/3^o arbitrarily close to 1 (e.g. 8/9), so no usable window
width restores injectivity. A sound windowed schema therefore cannot
count (source, word) pairs; it must compose counting-function
inequalities (Lemma A), where each substitution consumes
disjointness once, at its own level.

**Remark R2 (the split constraint is load-bearing).** Retiring AND
continuing the same coefficient would use the term f_d(z) twice --
the claim f_d(z) >= f_d(z) + (further expansion) -- the classical
double count. Concretely, at k = 1 with retire-and-continue
permitted, retiring at both cells (1,0) and (2,0) inside the window
[2, 4] would fake T = 2c on units, i.e. r = 2 at Bhi = 4 and
"gamma >= 1/2 at level 1", contradicting gamma*_1 = 0 (L15's
emptiness theorem and Proposition P2 below). With the split
constraint the same policy yields T = c (the first retirement
exhausts the flow), r = 1, no certificate. The split is enforced
structurally: retired cells forward zero flow.

## 3. The one-step difference inequalities

For a class d write 2^{-1}d for its halving class (2 is invertible
mod 3^k) and a'(d) = 2^{-1}(3d + eps) mod 3^k. Then a'(d) is the
unique class whose lifts contain d -- from 3d == 2 a'(d) - eps
(mod 3^k), the defining congruence of the lift relation (L15 Lemma
2b) -- and it is always available: 2 a'(d) = 3d + eps == eps
(mod 3), so a'(d) == 2 eps (mod 3).

**Lemma A (difference inequalities).** For the true counting data of
tree_eps(b), every class d mod 3^k, and every real z:

f_d(z) >= f_{2^{-1}d}(z/2) + g_{a'(d), d}((3z + eps)/2),

and for every available class a and every real y the partition
identity holds:

sum over the 3 lifts d of a of g_{a,d}(y) = f_a(y).

*Proof.* Both right-hand terms count subsets of the class-d tree
elements <= z, of opposite parities.

Even part: for n in the tree with n <= z/2 and n == 2^{-1}d, the
even child 2n is in the tree (closure under the even backward step,
L15 Lemma 1a), even, of class d, and <= z; n -> 2n is injective, so
the even class-d tree elements <= z number at least
f_{2^{-1}d}(z/2).

Odd part: let m be counted by g_{a'(d), d}((3z + eps)/2) -- a tree
element of class a'(d), available, with odd child u = (2m - eps)/3
of class d. Then u is in the tree (T_eps(u) = m), odd (L15 Lemma
1b), u >= 1 (the boundary case is m = 1 at eps = -1, giving u = 1),
and u <= z exactly because m <= (3z + eps)/2 (equivalently
2m - eps <= 3z); m -> u is injective. So the odd class-d tree
elements <= z number at least g_{a'(d), d}((3z + eps)/2).

The two parts are disjoint by parity, giving the sum. Only these
inclusions are claimed -- no equality; nothing is asserted about
which class-d elements arise as children.

Partition identity: every tree element m of an available class a has
its odd child u = (2m - eps)/3 in the tree, integral, >= 1, and of a
class that is one of the 3 lifts of a (L15 Lemma 2b); the g's
classify the elements m counted by f_a(y) by that child class, so
the three terms partition the count. QED

Scope note, stated honestly: the STATEMENT of Lemma A uses only the
class-axiom vocabulary of L15 (counting functions, split flows, the
two size laws), but its PROOF consumes integer-level parity
disjointness of the two parts, which is not among the class axioms
(i)-(vii). This claim is therefore a true-tree soundness theorem
proved directly, not an in-class derivation. (L15's soundness Step 2
likewise uses integer-level word distinctness, its Lemma 3, although
L15's proof describes Steps 2-3 as derivations within (i)-(vii).)
(Over any abstract element model of the class, the same proof reads
its ingredients off the axioms instead: even/odd-part disjointness
from the odd-step image being disjoint from the even-step image,
injectivity from the two step maps' injectivity, and the partition
identity from the odd step being defined exactly on available classes
with child class among the 3 lifts. See the consumption audit, section 7.)

## 4. Windowed size bookkeeping

Define the shift s(o) = 0 for eps = +1 and s(o) = (3/2)^o - 1 for
eps = -1, and the canonical cell argument

x(e,o) = X / beta(e,o) - s(o)

for a round top X > 0.

**Lemma B (argument compatibility).** For all cells:

(i) x(e,o)/2 >= x(e+1,o);

(ii) (3 x(e,o) + eps)/2 >= x(e,o+1);

(iii) for every window cell, x(e,o) >= X/Bhi - s(D).

*Proof.* (i) x(e,o)/2 = X/beta(e+1,o) - s(o)/2 and s(o)/2 <= s(o).
(ii) Since beta(e,o+1) = (2/3) beta(e,o), we have
(3 x(e,o) + eps)/2 = X/beta(e,o+1) - (3/2) s(o) + eps/2; the claim
is (3/2) s(o) - eps/2 <= s(o+1). For eps = +1: 0 - 1/2 <= 0. For
eps = -1: (3/2)((3/2)^o - 1) + 1/2 = (3/2)^{o+1} - 1 = s(o+1), with
equality -- the all-odd path is the extremal case, exactly as the
shift in L15's Lemma 4 is driven by the odd steps. (iii) On window
cells beta(e,o) <= Bhi and s(o) <= s(D) since o <= e + o <= D and s
is nondecreasing. QED

This lemma is the windowed replacement of L15 Lemma 4's size
bookkeeping; it is the only place the window geometry enters the
argument.

## 5. The round inequality and the soundness theorem

**Lemma C (round inequality).** Let (k, eps, D, [Blo, Bhi], rho, c,
r) be a generalized certificate and Phi(x) = sum_a c_a f_a(x) for
the true counting data of any tree_eps(b). Then for every X > 0:

Phi(X) >= r * Phi(X/Bhi - s(D)).

*Proof.* By induction on N = 0, ..., D maintain the master
inequality

Phi(X) >= (retired pile through depth N) + (active layer at depth N),

where the retired pile through depth N is the sum over window cells
with e + o <= N of sum_d rho(e,o)_d f_d(x(e,o)), and the active
layer is the sum over cells with e + o = N of sum_d phi(e,o)_d
f_d(x(e,o)).

Base N = 0: equality -- F(0,0) = c, x(0,0) = X, and the cell (0,0)
does not retire (window cells have e + o >= 1).

Step N -> N+1: to every active term f_d(x(e,o)) with coefficient
phi(e,o)_d apply Lemma A at z = x(e,o).

Even parts: sum_d phi(e,o)_d f_{2^{-1}d}(x(e,o)/2) re-indexes by
d = 2d' to sum_{d'} phi(e,o)_{2d'} f_{d'}(x(e,o)/2), and
f_{d'}(x(e,o)/2) >= f_{d'}(x(e+1,o)) by Lemma B(i) and monotonicity.

Odd parts, grouped by the available class a (the classes d with
a'(d) = a are exactly a's 3 lifts): the group contributes sum over
lifts d of phi(e,o)_d g_{a,d}((3 x(e,o) + eps)/2). Bound each
coefficient below by the group minimum and apply the partition
identity of Lemma A -- its three g-terms must share one argument,
and they do, because every term at a cell carries the SAME canonical
argument x(e,o); this is what the canonical arguments are for. The
group is then >= (min over lifts d of phi(e,o)_d) *
f_a((3 x(e,o) + eps)/2) >= (min ...) * f_a(x(e,o+1)) by Lemma B(ii)
and monotonicity; the nonnegative excess of each phi over the min is
dropped. This minimum is L15's adversary, surfacing functionally.

Summing over the depth-N cells: the incoming contributions at each
depth-(N+1) cell add up to exactly the flow recursion's F(e,o), by
construction. Split F = rho + phi there: the rho part joins the
retired pile at its canonical argument; the phi part is the new
active layer. At N = D drop the remaining active terms (all
coefficients and counting functions are >= 0). This yields the chain

Phi(X) >= sum over window cells of sum_d rho(e,o)_d f_d(x(e,o))
>= sum_d T_d f_d(X/Bhi - s(D)) >= r * sum_d c_d f_d(X/Bhi - s(D))
= r * Phi(X/Bhi - s(D)),

using Lemma B(iii) with monotonicity for the second inequality and
the certificate inequality on {d : c_d > 0} for the third (classes
with c_d = 0 are dropped; T_d >= 0). QED

**Theorem (soundness of window schedules, sign-uniform).** Let
(k, eps, D, [Blo, Bhi], rho, c, r) be a generalized certificate and
let b be a positive integer whose tree contains an element of some
unit class mod 3^k (any b with 3 not dividing b qualifies via b
itself; if 3 | b the tree is a doubling ray, the hypothesis is
unsatisfiable, and nothing is claimed -- L15's soundness theorem
carries the same discussion verbatim). Then there are effective
constants C > 0 and x_0 with

#( tree_eps(b) cap [1, x] ) >= C x^gamma for all x >= x_0, where
gamma = log r / log Bhi,

and for rationals p/q: gamma >= p/q iff r^q >= Bhi^p, an exact
integer comparison.

*Proof.* Three steps, two of them L15's.

Step 1 (anchor): verbatim L15's soundness Step 1 -- 2 is a primitive
root mod 3^k, so the doubling orbit of a unit-class tree element
meets every unit class, giving f_a(x_1) >= 1 for every unit class a
with effective x_1. Nothing here involves words or windows.

Step 2 (round): Lemma C above -- the step the windows change, proved
fresh; it replaces L15's Step 2 (source-word counting), which is
unavailable here by Remark R1.

Step 3 (iteration): verbatim L15's soundness Step 3 with
beta := Bhi and s := s(D). Iterate y_{t+1} = Bhi (y_t + s(D)) from
y_0 = Bhi (x_1 + s(D)); then Phi(y_0) >= r Phi(x_1) >= r
(nondegeneracy plus Step 1), inductively Phi(y_t) >= r^{t+1},
y_t <= C_1 Bhi^t, and monotonicity interpolates between the y_t:
Phi(x) >= C_2 x^{log r / log Bhi}, and #tree(x) >=
Phi(x) / max_a c_a. The rational test: r, Bhi > 1, so
log r / log Bhi >= p/q iff r^q >= Bhi^p. L15's algebra applies with
the two substitutions; no other change. QED

Sign-uniformity is Corollary S below: the certificate itself
transports between the signs, so the best windowed exponent per
level is sign-independent. The effective constants (C, x_0) depend
on the anchor element and are not claimed equal across signs
(exactly as in
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]], the
transport machinery cited here).

## 6. Strict extension and the k = 1 boundary

**Proposition P1 (L15 certificates are the trivial-window case).**
Let (k, eps, e, o, c, r) be a fixed-composition certificate (L15
Definition 4, which requires beta(e,o) > 1). Take D = e + o, the
point window [beta(e,o), beta(e,o)], and full retirement at the
single cell (e, o). The point window contains exactly one cell: in
lowest terms beta(e', o') has numerator 2^{e'+o'} and denominator
3^{o'}, so beta(e', o') = beta(e, o) forces o' = o and
e' + o' = e + o. With no earlier retirement, phi = F everywhere
below the top cell, and the flow recursion coincides index-by-index
with the game recurrence of L15 Definition 3:

F(e', o')_d = W_c(e', o', d) for all cells (e', o'),

(same base F(0,0) = c, same even term, same 3-lift min), so
T = W_c(e, o, .) and Definition G1's certificate inequality is
exactly Definition 4's. Both notions of gamma agree
(Bhi = beta(e,o)). Hence every L15 certificate IS a generalized
certificate with the same certified exponent, and conversely a
point-window full-retirement schedule at a single cell certifies
exactly the L15 pairs (partial retirement at the single cell only
lowers T). The extension is strict at the definition level (windows
with Blo < Bhi admit schedules that are not fixed-composition), and
computed instances separate the SEARCHED FAMILIES at comparable caps
already at k = 2 (917/2500 windowed versus 283/1000 fixed); whether
fixed composition reaches 917/2500 at some larger uncapped
composition is not settled, so that separation is a statement about
the searches, not the classes' suprema.

**Proposition P2 (level 1 stays empty).** For k = 1 and either sign,
no generalized certificate exists -- L15's emptiness theorem
gamma*_1 = 0 persists under windows.

*Proof.* (1) First, c_0 = 0 for any certificate. At k = 1 the even
edge fixes the class 0 (2 * 0 = 0) and avail(0) is false (0 is
never == 2 eps mod 3), so class-0 flow lives on the o = 0 row only:
F(0,o)_0 = 0 for o >= 1 (no even term at e = 0; the odd term
requires avail(0)), and F(e,o)_0 = phi(e-1,o)_0 reads only class 0
of the same row. The o = 0 chain starts at c_0, is reduced by each
retirement, and is never replenished; hence T_0 <= c_0. If c_0 > 0,
the certificate demands T_0 >= r c_0 > c_0 -- contradiction.

(2) With c_0 = 0, class-0 flow is identically zero (the o = 0 chain
starts at zero, the o >= 1 rows start at zero, and both propagate
only from class 0). At k = 1 the 3 lifts of the available class are
ALL of Z/3 (L15 Lemma 2c), so every odd-term min is bounded by
phi_0 = 0 and all odd flow vanishes. The remaining flow is
even-only, and the even step permutes classes (d -> 2d is a
bijection on Z/3^k), so total mass is conserved along the flow and
only reduced by retirement: sum_d T_d <= sum_d c_d. But the
certificate inequality on the support of c gives sum_d T_d >=
r sum_d c_d > sum_d c_d (nondegeneracy: sum c > 0, r > 1) --
contradiction. QED

The mass argument in (2) locates the schema's power: only the
odd-merge term of the flow recursion can amplify total coefficient
mass, and at k = 1 the dead class chokes every merge -- the windowed
schema inherits L15's k = 1 collapse for the identical structural
reason.

**Corollary S (sign transport).** With N(a) = -a mod 3^k,
(N*c)_a = c_{-a}, and (N*rho)(e,o)_a = rho(e,o)_{-a}: the tuple
(k, +1, D, [Blo, Bhi], rho, c, r) is a generalized certificate iff
(k, -1, D, [Blo, Bhi], N*rho, N*c, r) is. This is the certificate
transport of
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] (whose
structure lemma provides all three ingredients) applied to the flow
recursion by the same induction: the even term transports because N
commutes with doubling, the odd min because N bijects the 3 lifts of
d onto the 3 lifts of N d and the two mins range over equal value
sets, and availability because N exchanges the two signs'
availability conditions; depth, window, and beta are class-blind,
and nondegeneracy transports because N permutes unit classes. Cited,
not re-derived: no step is new beyond substituting the flow
recursion for the game recurrence. Consequently the best
windowed-certifiable exponent at each level is the same for the
3n + 1 and 3n - 1 systems.

## 7. Consumption audit

The soundness proof consumes NO datum beyond the class axioms
(i)-(vii) of L15; in particular no window-resolved size data exists
anywhere in it. Itemized:

- Window membership is a property of the CELL: "(e, o) is a window
  cell" means beta(e, o) = 2^{e+o}/3^o lies in [Blo, Bhi], rational
  arithmetic on the composition. No quantity of the form "count of
  elements whose size lies in the window" is ever formed; the
  windows gate which cells may retire coefficient mass, nothing
  else.
- All size reasoning enters through (a) Lemma A's argument maps
  z -> z/2 and z -> (3z + eps)/2, which are literally the class's
  two size laws (exact scale 2; scale 2/3 with bounded shift), and
  (b) the canonical arguments x(e, o) = X/beta - s(o) of Lemma B,
  whose three inequalities are data-free rational arithmetic.
- Over any abstract level-k element model of the class, Lemma A
  holds with the same proof, reading its ingredients off the axioms
  instead of the integers (see the scope note in section 3); Lemma B
  is model-free arithmetic; Lemma C is Lemma A plus Lemma B plus
  monotone nonnegative counting; the Theorem's Step 1 is the class's
  anchor axiom and Step 3 is algebra. Hence every level-k element
  model for sign eps satisfies the windowed lower bound for every
  generalized certificate, and every realization bound built from
  synthetic models of the class caps windowed derivations too, with
  the level exponent replaced by the windowed value. (The synthetic
  models and realization bounds that consume this interface live
  with the realization-barrier claims L88, L89, L113 of this area.)
- One respect in which the windowed proof consumes strictly LESS
  than L15's Step 2: the flow route never counts source-word pairs
  (Remark R1 records why that route is unsound here), so it needs
  only the ONE-STEP instances of injectivity -- injectivity of the
  even step, of the odd step, and disjointness of their images --
  never multi-step compositions.
