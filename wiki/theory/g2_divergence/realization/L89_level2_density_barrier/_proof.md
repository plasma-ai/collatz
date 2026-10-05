---
name: theory/g2_divergence/realization/L89_level2_density_barrier/_proof
title: Proof of L89 (level-2 density barrier)
desc: |
  Proof of L89: steering rigidity and the non-model corollary (with
  the 512/341 drop witness), the weight argument bounding
  composition counts by an exact Perron certificate, the 27-schedule
  sweep and the certificate T v <= (191/250) v, modelhood of the
  root-size-normalized M* clause by clause, and the barrier and
  transfer steps giving 283/1000 <= gamma*_2 <= log2(191/125).
tags: []
sources: []
created: 2026-07-23T21:03:59Z
updated: 2026-07-23T21:03:59Z
---

# Proof of L89 (level-2 density barrier)

***

Throughout: the congruence-counting class, its axioms (i)-(vii), the
split-adversary game, certificates, and the certified optima gamma*_k are
those of [[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]];
element models (Definition R1), the certificates-bind-models principle
(Remark R2), model semantics ("level-k model", "level-k derivable" =
sound over the class), and the realization schema (Definition R4) are
those of
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]]; the
negation isomorphism N and its certificate transport are
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]. We
work at level k = 2: classes Z/9, unit classes {1, 2, 4, 5, 7, 8},
available classes {a : a == 2 eps (mod 3)}.

## 1. Steering rigidity and non-models (part (a))

The class axiom (iii), in the element-model packaging: O is defined
EXACTLY on the available elements (Definition R1, clause (O)). Existence
of the odd child is therefore forced per available element; what is
chosen is cl(O n) among the three lifts of cl(n).

**Lemma 1 (shared mod-3 fate).** At k >= 2 the three lifts of an
available class a -- the solutions b of 3b == 2a - eps (mod 3^k) -- differ
by multiples of 3^(k-1), hence share their residue mod 3^(k-1); in
particular (k = 2) they share their residue mod 3, so the child's
availability, deadness, or unit-ness is a function of a alone.
*Proof.* If 3b == 3b' (mod 3^k) then b == b' (mod 3^(k-1)); conversely
adding 3^(k-1) to b preserves the congruence. The three lifts are one
residue mod 3^(k-1) shifted by 0, 3^(k-1), 2 * 3^(k-1) mod 3^k. For
k = 2, 3^(k-1) = 3 divides the differences. QED
(Machine check: k = 2..5, both signs.)

The adversary steers the finer residue; it can never suppress the branch.
This is the exact sense in which the level-1 shunt trick (route odd mass
to the dead class by CHOICE of mod-3 fate) dies at k >= 2, as L88's
schema anticipated.

**Corollary 1 (pruned subtrees are non-models).** Any structure obtained
from a true backward tree by deleting odd children of available elements
violates (O) and is not a model of the class; certificates -- whose
soundness induction consumes per-element odd existence -- do not bind it.
The windowed full-window subtree W_h
([[theory/g2_divergence/realization/L87_full_window_subtree/_index|L87]],
the stationary exact subsystem whose certified sub-density this
corollary insulates from the certificate floor) keeps a finite
window of odd children per unit element and drops the rest. Drop
witness for h = 1, eps = +1: 512 = 2^9 lies in the full-window subtree
(it is a doubling of the root 1), is available (512 == 2 mod 3), and its
true odd child is (2 * 512 - 1)/3 = 341; the odd children of 1 are
(2^s - 1)/3 for even s >= 4, namely 5, 21, 85, 341, ..., so 341 is the
FOURTH odd child of 1, outside the h = 1 window (which keeps three),
while 341 is in the true tree of 1. So W_1 drops a forced branch and is
not a model. W_h's certified sub-density (L87) is therefore consistent
with Remark R2 -- it escapes the certificate floor precisely by being
outside the class -- and no W_h can serve as a realization witness.

Consequently the model-side realization question at k >= 2 reduces to
LIFT STEERING over the forced skeleton, which the rest of this page
optimizes.

## 2. The steering sweep and the exact certificate (part (b), counting half)

Fix eps = -1, the descent-safe sign: the odd size law s -> (2s + 1)/3
maps [1, oo) into itself with fixed point 1, so forced odd chains never
need sizes below 1. (Contrast eps = +1, where an available size-1
element would force a child of size 1/3 < 1; the plus side is handled by
certificate transfer in section 4, never by construction.)

**The schedules.** Available classes mod 9: {1, 4, 7} (a == 1 mod 3).
Lifts (3b == 2a + 1 mod 9): a = 1 -> b in {1, 4, 7}; a = 4 -> b in
{0, 3, 6} (all dead -- class 4 is the k = 2 remnant of the level-1
shunt: an available class whose odd children die by DETERMINATION, not
by choice); a = 7 -> b in {2, 5, 8}. A stationary schedule sigma picks
one lift per available class; there are 3^3 = 27 schedules. The
sigma-unfolding from a root of class r and size s0 is the deterministic
tree in which every node of class a and size s has an even child (class
2a mod 9, size 2s) and, when a is available, an odd child (class
sigma(a), size (2s + 1)/3).

**Sizes vs compositions.** Every node corresponds to a unique root path;
if the path has e even and o odd steps, the node's size is at least
s0 * beta(e, o), beta(e, o) = 2^e (2/3)^o: even steps double exactly,
and odd steps satisfy (2s + 1)/3 > (2/3) s. The path-count analysis
below is size-free; sizes re-enter only through this beta floor, with
s0 = c = 907 in M*.

**The weight argument (all exact).** Give even edges weight 1/2 and odd
edges weight 3/2. Let T be the 9 x 9 nonnegative rational matrix with
T[2a mod 9, a] += 1/2 for every class a and T[sigma(a), a] += 3/2 for
every available a (rows index children, columns parents), and let
P_L = sum_i (T^L)[i, root]. Because the sigma-unfolding is
deterministic, its depth-L nodes are in bijection with the valid
length-L step-type words from the root, and each node at composition
(e, o) contributes weight 2^(-e) (3/2)^o to P_L; nonnegativity gives,
for every (e, o) with e + o = L,

    A(e, o) * 2^(-e) (3/2)^o <= P_L,

where A(e, o) is the number of nodes of that composition. If v > 0
satisfies T v <= lam v entrywise, then T^L v <= lam^L v by induction and
monotonicity, and since the root indicator vector is <= v / v_root
entrywise,

    P_L <= lam^L (sum_i v_i) / v_root =: C0 lam^L.

Hence A(e, o) <= C0 lam^L 2^e (2/3)^o = C0 lam^L beta(e, o), and also
A(e, o) <= C0 lam^L 2^L since beta <= 2^L. Nodes counted by N(y) have
size <= y, hence beta <= y/s0; summing over the at most L + 1
compositions per length L:

    N(y) <= C0 * sum_L (L + 1) lam^L min(y/s0, 2^L).

Taking min <= y/s0 throughout gives the CAP FORM
N(y) <= [C0 / (1 - lam)^2] * (y / s0), valid for all y. Splitting the
sum at L0 = log2(y/s0) gives the EXPONENT FORM: the low half is
dominated by (L0 + 1)(2 lam)^(L0) = O((y/s0)^(1 + log2 lam) log y) and
the high half by (y/s0) (L0 + 1) lam^(L0) / (1 - lam), the same order --
so N(y) <= C(theta') y^(theta') for every theta' > 1 + log2 lam, with
effective C(theta'). The bound at 1 + log2 lam itself carries the log
factor; the barrier only needs theta = log2(191/125) < 1.

**The sweep.** For each of the 27 schedules per sign, exact rational
power iteration produces a positive vector (positivity is automatic:
every class has an even parent, since 2 is invertible mod 9), and the
standard Perron bound rho(T) <= max_i (T v)_i / v_i is re-verified
entrywise from scratch. Result (machine-checked, both signs
independently): a minimizing schedule for eps = -1 is

    sigma*(1) = 4,   sigma*(4) = 0,   sigma*(7) = 2,

tied exactly with the two other dead lifts of class 4 (sigma*(4) in
{0, 3, 6} gives byte-identical live blocks -- dead-block routing
cannot move the Perron root; the same 3-way tie holds on the +1
mirror side),

with certified ratio below 0.7625; the clean quoted bound is
lam = 191/250 = 0.764, verified entrywise directly. So the exponent is
1 + log2(191/250) = log2(191/125), and by exact integer powers
(191^10000 < 125^10000 * 2^6118): log2(191/125) < 6118/10000.
Corroboration (color, not the proof): an independent bracket via the
characteristic polynomial places rho(T_sigma*) in (0.7620, 0.7622), and the
eps = +1 sweep independently returns the mirror schedule
{2 -> 7, 5 -> 0, 8 -> 5} = N(sigma*) at the same certified bound -- the
L16 isomorphism confirmed end to end in a fresh computation.

Why sigma* is optimal in hindsight: sigma*(1) = 4 routes odd mass of
class 1 into class 4, whose own odd children are forced dead;
sigma*(7) = 2 routes into the longest even return path. The adversary's
best play at level 2 is to exploit the one DETERMINED death (class 4)
as often as possible.

## 3. Modelhood of M* (part (b), axiom half)

M* is the sigma*-unfolding with eps = -1, root class 1, ROOT SIZE
c = 907, and the exact Definition R1 size laws -- no law is rescaled.
Verify R1's clauses directly:

- (E): every node has its even child; injective (distinct nodes get
  distinct child nodes -- tree construction); cl(E n) = 2 cl(n) and
  size(E n) = 2 size(n) exactly.
- (O): defined exactly on available elements (construction); injective;
  images of E and O disjoint and excluding the root (tree construction);
  cl(O n) = sigma*(cl(n)), one of the three lifts; size(O n) =
  (2 size(n) + 1)/3 exactly -- the R1 form on the nose. Because M* is
  R1-exact, Remark R2 and the windowed lock (gap R-c on L88's ledger:
  window-schedule certificates bind R1 element models too) apply as
  stated, with no shift-form bridging.
- (F): the edge graph is a tree (a forest a fortiori), so
  fixed-composition injectivity holds.
- (A): the even ray from the root visits classes 1, 2, 4, 8, 7, 5 -- all
  six unit classes -- within five doublings: x_1 = 32 c = 29024.
  (Machine check.)
- (C): by the cap form of section 2 with s0 = c and the exhibited
  certificate (v, 191/250): N(x) <= [C0 / (1 - 191/250)^2] * (x / c)
  <= x for ALL x >= 1, since c = 907 exceeds the certificate's cap
  constant C0 / (59/250)^2 (exact rational comparison machine-checked;
  with the committed vector the constant is about 896.4). Elements BELOW
  the root size exist (odd children shrink toward the size-1 fixed
  point), and the bound covers them: it holds for every x >= 1, not just
  x >= c. Sizes stay >= 1 in Q by induction from the minus-sign descent
  safety ((2s + 1)/3 >= 1 iff s >= 1); machine-checked on the enumerated
  fragment.

All clauses hold: M* is an R1 element model at level 2, eps = -1. This
root-size normalization is the resolution of gap R-a (cap normalization)
of L88's ledger at k = 2: the cap axiom is not automatic for steered
schedules, and it is earned exactly by seeding the root at or above the
certificate's cap constant, keeping every R1 law exact.

## 4. Barrier and transfer (parts (c), (d))

**Barrier.** By Remark R2 (applicable on the nose since M* is R1-exact),
every level-2 certificate forces count >= C x^gamma in M*; by sections
2-3, M* grows at most O(x^(log2(191/125)) log x). Hence no level-2
certificate certifies gamma > log2(191/125): gamma*_2 <= log2(191/125).
A derivation certifying positive density would certify exponent 1 --
excluded, since log2(191/125) < 1. Co-x^delta completeness claims fall
the same way: their transported content asserts complement smallness
against every model, and in M* the total count is sub-density, so
x - C x^delta <= N(x) fails for large x for every delta < 1 (and
delta = 1, C < 1). The consistency floor: gamma*_2 >= 283/1000 by L15's
computed level-2 certificate, and 283/1000 < log2(191/125) by exact
integer powers (191^1000 > 125^1000 * 2^283) -- the bracket

    283/1000 <= gamma*_2 <= log2(191/125) < 6118/10000

is honest, with both ends machine-verified.

**Transfer (part (d)) -- certificates, not models.** By L16's transport
theorem a level-2 certificate (2, +1, e, o, c', r) exists iff its
negation image (2, -1, e, o, c'', r) does, with identical exponent data.
So any +1 certificate beating log2(191/125) would yield a -1 certificate
beating it, which Remark R2 applied to M* excludes. No plus-side model
is constructed: the transferred-model route would carry a +1/3-shifted
odd law -- legal under the class's shift-form size axiom (v) but outside
R1-exact form -- and routing through certificate transfer avoids the
issue entirely. The optimum-to-optimum mirror observation of section 2
remains as independent corroboration of the isomorphism, carrying no
load.

## 5. Scope and what moved

- **Gap R-a of L88's ledger: resolved at k = 2** by the root-size
  normalization (section 3). The normalization sublemma the k >= 2
  program needed is exactly the linear cap form of the weight argument
  plus a root size at least the cap constant.
- **Gap R-b, weak route: delivered at k = 2** (this page). One
  correction to its original phrasing rides part (a): schedules steer
  classes on the forced skeleton; they never prune. With Remark R2:
  283/1000 <= gamma*_2 <= gamma-model_2 <= log2(191/125).
- **Level 3.** The same sweep is finite at every level (3^k classes,
  3^(#available) schedules); the exhaustive k = 3 computation (19683
  schedules per sign) and its bracket are
  [[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113]]
  (which also proves the model projection making the barrier ladder
  monotone).
  Whether inf over stationary schedules of the certified exponent stays
  below 1 as k grows is the sup question sup_k gamma*_k = 1 approached
  from above.
- **Enrichment (gap R-d): unchanged.** The barrier is for the frozen class
  (i)-(vii) exactly. M*'s per-class window counts have not been checked against
  the local cap (viii); the (viii)-enriched level-2 question is open, same
  status as level 1 -- see
  [[research/g2_divergence/realization/level2_density_barrier_l89/doors/enriched_level2_witness/_index|the
  enriched-witness door]].
- **Moduli.** Level exactly 2, moduli 3^k only; no mixed-moduli claim
  (growth soundness at mixed levels is not claimed anywhere in the
  class -- see the wording pins on
  [[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]).
- **Census semantics (honest form).** Any enumeration census of M* used
  as corroboration is a LOWER bound on N(y): a frontier-margin
  enumeration prunes paths that peak above the margin before descending
  (three consecutive odd steps from just above the margin can return
  below y), so "complete on the tested range" is not claimable for any
  margin tested; the checks N_census(y) <= y are refutation-probative
  only. The theorem rests on the exact Perron certificate and the cap
  constants.
