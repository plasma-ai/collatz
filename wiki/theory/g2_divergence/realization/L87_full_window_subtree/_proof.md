---
name: theory/g2_divergence/realization/L87_full_window_subtree/_proof
title: L87 — proof
desc: |
  Proof of L87: construction of W_h, the stationary exact structure
  (full windows, type counts, offsets, marginal closure), strict
  expansion and complete pruned enumeration, the exact counting
  recursion and ray identity, the pairing obstruction with the
  1-vs-13 witness, the certified bracket theta(W_1) in [3/20, 2/5]
  with explicit constants (six-window weighted domination above,
  max-k comparison rows below), and the sign mirror.
tags: []
sources: []
created: 2026-07-23T21:43:19Z
updated: 2026-07-23T21:43:19Z
---

# L87 — proof

***

The windowed full-window subtree W_h: an explicit stationary exact
subsystem of the backward tree of 1 with deterministic per-node
structure, a complete pruned enumeration, an exact counting
recursion, the pairing obstruction (full windows kill the boundary
term, not the 3-adic tower), and a certified growth-exponent
bracket theta(W_1) in [3/20, 2/5]. Map convention: C is the charter
map C(n) = n/2 (n even), 3n + 1 (n odd) on the positive integers; a
UNIT is a positive integer coprime to 3; Anc(1) is the backward
tree of 1. The construction and every comparison system below are
sign-blind; root-membership (FullW_h inside Anc(1)) is the only
+1-specific input.

## 0. Setup

Fix h >= 1. For an odd unit u, the odd C-preimages along its
halving ray form the odd-children family
([[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]], whose
rotation facts this construction consumes):

    v_t = (2^(eps(u) + 2t) u - 1) / 3,   t >= 0,

with eps(u) = 2 if u == 1 (mod 3) and eps(u) = 1 if u == 2 (mod 3);
successive children satisfy v_{t+1} = sigma(v_t) with
sigma(x) = 4x + 1; sigma is a single 3^j-cycle mod 3^j for every j,
so any 3^j consecutive children hit every class mod 3^j exactly
once. Members divisible by 3 have no odd children (sterile).

**Kept window.** The kept window of a unit u is the odd-children
segment t = 1, ..., 3^h: a block of 3^h CONSECUTIVE children that
deliberately excludes t = 0. Two effects, both used below: the
u = 1 self-loop v_0(1) = 1 is dropped uniformly rather than by a
special case, and every kept child is strictly expanding ((b)(i)).

**W_h.** OddW_h is the least set of odd positive integers with (i)
1 in OddW_h and (ii) for every unit u in OddW_h all 3^h kept-window
children of u in OddW_h. Sterile members do not recurse; unit
members do. FullW_h is the ray closure
{ 2^k m : m in OddW_h, k >= 0 }.

Every member of OddW_h is an odd ancestor of 1 — children of
ancestors are ancestors and 1 is an ancestor, by the preimage
characterization
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]] and
the tree structure
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]] as
packaged in the ancestry-first decomposition
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]]
(a)-(b); the rays are disjoint and lie in Anc(1), so FullW_h is a
subset of Anc(1) and

    N_h(x) := #(FullW_h cap [1, x]) = SUM_{m in OddW_h, m <= x} (floor(log2(x/m)) + 1),

an exact disjoint-ray identity (evidence check 9 verifies it as an
equality of enumerated sets).

## (a) Stationary exact structure

For every unit node u of OddW_h:

(i) **Full window.** The kept window is 3^h consecutive children,
so it realizes every class mod 3^h exactly once (the rotation fact
above at t = 1..3^h): per-class counts are exact with zero
boundary, at every node, by construction.

(ii) **Type counts and offsets.** Classes mod 3 advance by +1 with
t (sigma(x) == x + 1 mod 3), so exactly 3^(h-1) kept children are
sterile (== 0 mod 3), exactly 3^(h-1) are units == 1 (their
eps' = 2), exactly 3^(h-1) are units == 2 (eps' = 1), and the three
groups sit at t-offsets t_0, t_0 + 1, t_0 + 2 (mod 3). The sterile
offset t_0(u) in {0, 1, 2} is determined by u mod 9: it is fixed by
v_1 mod 3, and writing u = u_0 + 9s changes 2^(eps+2) u - 1 by
9 s 2^(eps+2), hence v_1 by 3 s 2^(eps+2) == 0 (mod 3) — v_1 mod 3
depends on u mod 9 exactly.

(iii) **Rotation period.** sigma^3(x) = 4(4(4x+1)+1)+1 = 64x + 21
== x + 3 (mod 9): three sigma-steps advance the class mod 9 by
exactly +3, so within each class-fixed t-progression the mod-9 lift
cycles with period 3.

(iv) **Marginal closure at level 2 (h >= 2).** The three mod-9
lifts l, l + 3, l + 6 of a fixed unit class mod 3 map bijectively
onto the sterile offsets {0, 1, 2}: advancing u by 3 changes v_1 by
2^(eps+2) (mod 3), nonzero, so the three lifts give three distinct
v_1 mod 3, i.e. three distinct offsets. Within each fertile type
group of (ii) the members sit at a step-3 t-progression, whose
mod-9 lifts cycle through all three lifts with period 3 by (iii);
the group size 3^(h-1) is divisible by 3, so each t_0' value occurs
exactly 3^(h-2) times. (Evidence checks 5-7.)

## (b) Expansion and complete enumeration

(i) The minimal kept child is t = 1 at eps = 1:
v = (8u - 1)/3 > 2u for every u >= 1; sizes strictly increase in t,
so every kept branch expands by a factor > 2.

(ii) Consequently the finite enumeration from the root that prunes
at values > x generates OddW_h cap [1, x] COMPLETELY: along any
path each step more than doubles, so each ancestor of a member
m <= x is < m/2 < x — no member <= x has an ancestor path passing
above x. (Contrast the t >= 0 variant, which keeps the contracting
branch v_0 = (2u - 1)/3 < u at every eps = 1 node: see the walled
door `doors/t0_window_variant/`.)

## (c) Exact counting recursion

For every x >= 1:

    #(OddW_h cap [1, x]) = 1 + SUM over unit nodes u in OddW_h, u <= x of #{ t in [1, 3^h] : 2^(eps(u)+2t) u <= 3x + 1 }.

Each member other than the root is a kept child of exactly one unit
node: its odd parent is unique (the odd-parent relation is a
function on the odd tree of
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]]'s ambient
decomposition), and membership requires being in that parent's kept
window, so per-window sums count each member once and the +1 counts
the root. The inner count is a closed window condition:
v_t <= x iff 2^(eps+2t) u <= 3x + 1 (clear the denominator), and
sizes strictly increase in t, so the condition selects an initial
t-segment. Finiteness and completeness of the outer sum is (b)(ii).
With the ray identity of section 0 this makes N_h(x) exactly
computable with no inequality anywhere (evidence check 9: recursion
equals enumeration at every checked horizon, h = 1, 2).

## (d) Pairing obstruction — full windows do not close the tower

For j >= 1 the LEVEL-j WINDOW MAP of a unit node u is the
assignment t -> v_t mod 3^j on the kept window.

(i) The level-j class MARGINAL is universal for j <= h: every class
mod 3^j appears exactly 3^(h-j) times, independent of u — restrict
(a)(i) mod 3^j.

(ii) The level-j window MAP is determined by u mod 3^(j+1) and NOT
by u mod 3^j. The map is fixed by v_1 mod 3^j via the rotation, and
u -> u + 3^j changes 2^(eps+2) u - 1 by 2^(eps+2) 3^j, hence v_1 by
2^(eps+2) 3^(j-1) — a unit multiple of 3^(j-1), nonzero mod 3^j. So
the three mod-3^(j+1) lifts of a fixed class mod 3^j carry three
DISTINCT level-j maps: determination one level up,
non-determination at the same level. This instantiates the
child-count mechanism of
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]] (II)
inside a zero-boundary system. Witness inside OddW_2 (evidence
check 8): u = 1 and u = 13 are both == 1 (mod 3), differ mod 9, and
their level-1 window maps are (2, 0, 1) vs (0, 1, 2).

**Consequence, stated exactly.** In W_h the boundary indicator is
identically zero at every node (full windows), yet the data needed
to run the recursion (c) with 3-adic state — which SIZE positions t
carry which next-state (sterile / eps' = 2 / eps' = 1, and
recursively their own offsets) — is the level-1 window map, which
needs u mod 9; the children's maps need their values mod 9,
determined one level higher, and so on: no finite 3-adic level
closes the (size, next-state) PAIRING, for any h. Full windows
eliminate the boundary term; they do not eliminate the tower. The
tower lives in the pairing. In particular any claimed finite-state
exact self-similar cover must carry non-3-adic state (size/phase or
orbit words) or it is refuted by (ii).

## (e) Certified growth-exponent bracket, h = 1

There are explicit constants (below) such that for all x >= 1:

    c_lo x^(3/20) <= #(OddW_1 cap [1, x]) <= C_up x^(2/5),

so the exponent of W_1 is at most 2/5 < 1: the stationary windowed
exact subsystem W_1 is provably SUB-DENSITY. The same certification
scheme applies per fixed h (see the open door
`doors/higher_h_brackets/`); h = 1 is what is certified here.

**Node types.** A unit node u of OddW_1 has type (eps, s), eps in
{1, 2}, s in {1, 2, 3} its sterile position; s is determined by
u mod 9 via (a)(ii). Its two fertile branches sit at the other two
literal positions, the one cyclically after s carrying eps' = 2 and
the next eps' = 1, with size index k = eps + 2t and exact bounds
(7/8) 2^k u / 3 <= v = (2^k u - 1)/3 < 2^k u / 3 (k >= 3). All six
types are realizable and carry the fertile branch table

    (1,1): (k=5, eps'=2), (k=7, eps'=1);  (1,2): (7,2), (3,1);  (1,3): (3,2), (5,1)
    (2,1): (6,2), (8,1);                  (2,2): (8,2), (4,1);  (2,3): (4,2), (6,1)

(evidence verifies the table against every enumerated node).

**Upper half (per-window weighted domination).** Let
w = (w_1, w_2) = (1, 3/4) and theta = 2/5. For every type (eps, s)
the window inequality

    SUM over the two fertile branches (k, eps') of w_eps' * (24 / (7 * 2^k))^theta <= w_eps

holds with strict slack. Certification is by pure integers: each
entry (24/(7 2^k))^(2/5) is bounded above by the least 8-digit
rational r = n/10^8 with n^5 * 49 * 4^k >= 576 * 10^40, and the six
weighted comparisons are verified in exact rational arithmetic
(evidence check 11). The minimal row slack is
delta = 13938251/400000000 (~0.0348), attained at (eps, s) = (2, 3).

*Claim.* F(u, x) := #(subtree of u in OddW_1 cap [1, x]) satisfies
F(u, x) <= C w_eps(u) (x/u)^theta for all x >= u, with C = 3/delta.

*Proof.* Induction on the finite recursion tree of (b), in
decreasing x/u; base case x/u < 1 gives F = 0. The window itself
contributes at most 3 members <= x, and 3 <= C s_row (x/u)^theta
for x >= u once C >= 3/s_row, where s_row is the row's certified
slack — so C = 3/delta absorbs the additive term uniformly. Each
fertile branch v of u — of whatever type u actually has — satisfies
(x/v)^theta <= (24/(7 2^k))^theta (x/u)^theta by the size lower
bound v >= (7/8) 2^k u / 3, so by the induction hypothesis and the
(eps, s)-window inequality,

    SUM over fertile v of F(v, x) <= C (x/u)^theta SUM w_eps' (24/(7 2^k))^theta <= C (w_eps - s_row) (x/u)^theta,

and adding the window term completes F(u, x) <= C w_eps
(x/u)^theta. No cross-window branch matching is used anywhere: the
domination is per-window, uniformly over the six realizable types.
At the root u = 1 (eps = 2): C_up = C w_2 = 900000000/13938251
(~64.6). QED (upper).

**Lower half (renewal induction, constants explicit).** Comparison
system: per target type take the LARGEST k over s and bound sizes
above by 2^k u / 3 — row eps = 1: k = 7 twice; row eps = 2: k = 8
twice — giving M_lo(theta) with entries (3/2^k)^theta. Every
realizable window has exactly one fertile branch per target type
with actual k_act <= k_comp and actual size v < 2^{k_comp} u / 3,
so the comparison undercounts every window regardless of s
(per-branch domination is valid here because the comparison k is
the max over s per type). Take w = (1, 1) and theta = 3/20. Then
M_lo(3/20) w >= w componentwise by two pure-integer inequalities:
row eps = 1 reads 2 (3/2^7)^(3/20) >= 1, i.e. 27 >= 2; row eps = 2
reads 2 (3/2^8)^(3/20) >= 1, i.e. 27 >= 16.

*Claim.* With theta = 3/20 and c = 1/4, every unit node u of
OddW_1 and every x >= u satisfy
F(u, x) >= c w_eps(u) (x/u)^theta. (Sterile members carry no eps
and never instantiate the induction; the root 1 is a unit.)

*Proof.* Strong induction on n = floor(x/u) >= 1, well-founded
because every kept child v > 2u gives floor(x/v) < floor(x/u) for
x >= u. BASE RANGE (1 <= x/u < 2^8/3): F(u, x) >= 1 since u itself
is a member <= x, and c w_eps (x/u)^theta <= (1/4) *
(2^8/3)^(3/20) <= (1/4) * 2 = 1/2 <= 1 (w_eps = 1 for the weight
vector (1, 1)), where (2^8/3)^(3/20) <= 2 is
the pure-integer certificate 2^24/27 <= 2^20, i.e. 2^4 <= 27. This
base-range calibration is what fixes c = 1/4. STEP
(x/u >= 2^8/3): both per-target-type fertile branches v have
v < 2^{k_comp} u / 3 <= 2^8 u / 3 <= x, so the induction hypothesis
applies; dropping u, the sterile child, and every window term (all
nonnegative),

    F(u, x) >= SUM over fertile v of F(v, x) >= c (x/u)^theta [M_lo(theta) w]_eps >= c w_eps (x/u)^theta.

No slack is consumed in the step — M_lo w >= w preserves the
constant exactly, which is why c is set by the base range alone.
At the root, c_lo = c w_2 = 1/4. QED (lower and (e)).

## Sign mirror

The construction, (a)-(d), and the comparison systems of (e)
transfer to the 3x - 1 side with the named swaps: children
(2^(eps+2t) u + 1)/3 with eps swapped by class (1 for u == 1 mod 3,
2 for u == 2), rotation sigma_-(x) = 4x - 1 with
sigma_-^3(x) = 64x - 21 == x - 3 (mod 9), rooted at the real 3x - 1
cycle member 5. Two clauses act on wording literally: (a)(ii)'s
offset pattern holds verbatim in eps'-TYPE terms (sterile at t_0,
eps' = 2 at t_0 + 1, eps' = 1 at t_0 + 2) while the CLASS labels
swap (mirror classes advance by +2 mod 3; witness u = 5: kept
children mod 3 read 0, 2, 1); (a)(iii)'s rotation advance is -3
(mod 9), with (a)(iv)'s bijection consequence unaffected. (c)'s
identity transfers for x >= root (root 5; witness x = 4, where the
formula's root term overcounts — evidence check 10 exhibits both).
Only the root-membership statement (FullW_h inside Anc(1)) consumes
+1-specific input (root-reachability via L12/L13); any use of W_h
toward a cover statement must consume that input separately.

## What this buys (frame, not proof)

- W_h is an explicit exact subsystem: stationary, self-referential,
  generated by one window rule, every count an identity — at
  CERTIFIED sub-density exponent (2/5 at h = 1). Positive-density
  exact covers therefore cannot be fixed-window stationary of this
  shape: fixed windows cap the exponent; density lives in boundary
  consumption (nonzero-boundary mass), which is exactly the
  value-pinned data this system sets to zero.
- The pairing obstruction (d) holds INSIDE the zero-boundary world:
  even with the boundary identically zero, exact transfer needs one
  3-adic level per generation.
- W_h is an exact NON-model of the congruence-counting class: it
  prunes odd children of available elements, which level-2 element
  models never do — the drop witness (512 available with true odd
  child 341 outside the h = 1 window) and the steering-rigidity
  consequence live on
  [[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]
  (a), whose certificates therefore do not bind W_h; the certified
  sub-density bracket here is consistent with the level-2 barrier's
  floor in both directions.
