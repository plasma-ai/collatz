---
name: theory/g2_divergence/realization/L113_level3_density_barrier/_proof
title: Proof of L113 (level-3 density barrier and model projection)
desc: |
  Proof of L113: steering rigidity at level 3 (three lifts sharing
  their residue mod 9), the exhaustive 19683-schedule sweep with
  exact Perron certificates (clean bound 863/1000), modelhood of
  the root-size-normalized witness M*_3(-1), the failure analysis
  of the native +1 unfolding cap and the transfer route replacing
  it, the barrier 3881/10000 <= gamma*_3 <= 1 + log2(863/1000) <
  7875/10000, Lemma P (model projection), and the freedom
  stratification (Remark S).
tags: []
sources: []
created: 2026-07-23T22:00:00Z
updated: 2026-07-23T22:00:00Z
---

# Proof of L113 (level-3 density barrier and model projection)

***

Throughout: the congruence-counting class, its axioms (i)-(vii), the
split-adversary game, certificates, and the certified optima gamma*_k are
those of [[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]];
element models (Definition R1), the certificates-bind-models principle
(Remark R2), and model semantics ("level-k model", "level-k derivable" =
sound over the class) are those of
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]]; the
negation isomorphism N and its certificate transport are
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]; the
level-2 instance of the whole construction, whose weight argument is
restated compactly and self-contained in section 4 below, is
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]. We
work at level k = 3: classes Z/27, the 18 unit classes {a : 3 does not
divide a}, available classes {a : a == 2 eps (mod 3)} -- nine residues
mod 27 per sign.

## 1. Steering rigidity at level 3 (part (a))

**Lemma 1 (the 2c-3 rigidity).** For either sign eps, the odd-preimage
congruence 3b == 2a - eps (mod 27) is solvable iff a == 2 eps (mod 3);
the available classes mod 27 are exactly the 9 residues == 2 eps
(mod 3). For available a the solution set is b0 + {0, 9, 18} where
3 b0 == 2a - eps (mod 27): exactly 3 lifts, sharing their residue
mod 9. Consequently, in any element model (Definition R1), every
available element has an odd child whose class is one of the 3 lifts,
and model freedom at level 3 is exactly the choice of mod-27 refinement
of a DETERMINED mod-9 value, per available element: steering, never
pruning, and never steering the mod-9 fate.

*Proof.* Solvability: 3b covers exactly the multiples of 3 in Z/27, so a
solution exists iff 3 | 2a - eps iff a == 2 eps (mod 3) -- as at every
level, the obstruction is mod 3. Structure: if 3b == 3b' (mod 27) then
b == b' (mod 9); conversely adding 9 preserves the congruence, so the
solutions are one residue mod 9 shifted by 0, 9, 18 -- exactly 3 lifts
agreeing mod 9. In an R1 model, (O) is total on the available elements
(its domain is EXACTLY the available set) with cl(O n) among the lifts
of cl(n): the branch itself is forced, the mod-9 value
3^{-1} (2 cl(n) - eps) mod 9 is determined, and only the mod-27
refinement is chosen. Pruning is impossible ((O) total on its domain);
mod-9 steering is impossible (the lifts share their residue mod 9). QED
(Machine check: all 9 available classes, both signs.)

Lemma 1 is the k = 3 instance of the shared-fate lemma of L89 part (a)
(three lifts share their residue mod 3^(k-1)); its non-model corollary
-- pruned subtrees such as the windowed W_h of
[[theory/g2_divergence/realization/L87_full_window_subtree/_index|L87]] are
outside the class -- is proved there and applies verbatim at level 3.

## 2. The sweep and the exact certificates (parts (b), (d), (e))

**The schedules.** A stationary schedule sigma assigns to every
available class one of its 3 lifts: 3^9 = 19683 schedules per sign. The
sigma-unfolding from a root of class r and size s0 is the deterministic
tree in which every node of class a and size s has an even child (class
2a mod 27, size 2s) and, when a is available, an odd child (class
sigma(a), size (2s - eps)/3).

**The certificates.** For a schedule sigma let T_sigma be the 27 x 27
nonnegative rational matrix with T[2a mod 27, a] += 1/2 for every class
a and T[sigma(a), a] += 3/2 for every available a (rows index children,
columns parents). The computation runs an integer-scaled power
iteration: v_{n+1} = 2 T v_n in integers (w[2a] += v[a],
w[sigma(a)] += 3 v[a]), gcd-reduced each round, 24 rounds from the
all-ones vector. Iterates stay strictly positive with no epsilon
adjustment: doubling is a bijection mod 27 (2 is invertible), so every
class keeps one even in-edge and w[i] >= v[2^{-1} i] >= 1 every round.
The certified value is exact: lam_bar(sigma) = max_i (T v)_i / v_i over
the final positive integer vector v, a standard Perron upper bound
rho(T_sigma) <= lam_bar(sigma), computed as a Fraction with no floats
anywhere load-bearing.

**Exhaustiveness and the result (part (e)).** Every one of the 19683
schedules per sign receives an exact certificate -- no screening, no
sampling; the barrier constant is the exact minimum over the full
space, each sign swept independently. The minimum, identical for both
signs:

    rho(T_sigma*) <= 59113/68513   (raw certified ratio, ~0.8628)

with clean quoted bound lam = 863/1000, re-verified entrywise
(T v <= (863/1000) v with v > 0) for both winners. Decimal: the
exponent 1 + log2(863/1000) < 7875/10000 is certified by the integer
inequality (2 * 863)^10000 < 1000^10000 * 2^7875, and 7875 is exact --
the same inequality fails at 7874.

**Mirror correspondence (part (d)).** The negation relabeling of L16
maps the eps = -1 automaton onto the eps = +1 automaton with schedules
corresponding via sigma_+(a) = -sigma_-(-a) (mod 27). The two
independently swept optima correspond under exactly this map --
optimum-to-optimum, machine-checked -- with identical certified bounds,
confirming the L16 prediction end-to-end on a computation neither sign
shares with the other. This corroborates the isomorphism; the +1 half
of the barrier consumes L16's transport theorem itself (section 5),
not this observation.

## 3. Modelhood of the witness M*_3(-1) (part (b))

Fix eps = -1, the descent-safe sign (the odd size law s -> (2s + 1)/3
maps [1, oo) into itself). Let sigma* be the pinned eps = -1
minimizing schedule (a minimizing schedule: the minimum is attained
by an exact 9-way tie per sign, the tie sets mirror-equivariant --
any tie member serves; the construction uses the pinned one) and
M*_3(-1) its unfolding with root class 1 and ROOT SIZE c = 350478,
under the exact Definition R1 size laws -- no law is rescaled.

- (E): every node has its even child; injective; cl(E n) = 2 cl(n),
  size(E n) = 2 size(n) exactly.
- (O): defined exactly on the available elements (sigma* is total on
  the available classes); injective; images of E and O disjoint and
  excluding the root (tree construction); cl(O n) = sigma*(cl(n)), one
  of the three lifts; size(O n) = (2 size(n) + 1)/3 exactly, the R1
  form on the nose.
- (F): the edge graph is a tree (a forest a fortiori).
- (A): 2 is a primitive root mod 27 (order 18 = phi(27),
  machine-checked), so the even ray from the root visits all 18 unit
  classes within 17 doublings: anchor x_1 = 2^17 c.
- (C): the cap, via the weight argument, next.

**The weight argument (compact restatement; all exact).** Give even
edges weight 1/2 and odd edges weight 3/2, and let
P_L = sum_i (T^L)[i, root]. The unfolding is deterministic, so its
depth-L nodes are in bijection with the valid length-L step-type words
from the root, and each node at composition (e, o) (e even steps, o odd
steps, e + o = L) contributes weight 2^(-e) (3/2)^o to P_L;
nonnegativity gives A(e, o) 2^(-e) (3/2)^o <= P_L for the number
A(e, o) of nodes at that composition. The certificate v > 0,
T v <= lam v entrywise, gives T^L v <= lam^L v by induction, and the
root indicator is <= v / v_root entrywise, so P_L <= C0 lam^L with
C0 = sum(v) / v_root. Hence

    A(e, o) <= C0 lam^{e+o} 2^e (2/3)^o = C0 lam^{e+o} beta(e, o)

with beta(e, o) = 2^e (2/3)^o. Sizes: for eps = -1 the odd shift is
positive ((2s + 1)/3 > (2/3) s), so every node at composition (e, o)
has size >= c beta(e, o) -- ">=", not equality; the shifts make deep
sizes strictly larger, and only the direction is used. A node of size
<= y therefore forces beta <= y/c, and summing the A-bound over that
region (at most L + 1 compositions per length L, geometric tail):

    N(y) <= [C0 / (1 - lam)^2] * (y / c) <= y   for all y >= 1,

once c >= C0 / (1 - lam)^2 -- the ROOT-SIZE NORMALIZATION: deflating
sizes is obstructed by the exact R1 laws, but choosing the root size UP
is free, no law is rescaled (the same resolution of L88's gap R-a that
L89 used at k = 2). Exact check with the committed winner vector:
C0 = 9623772/1463 and

    C0 / (1 - 863/1000)^2 = 350477.276...,   c = 350478 >= it,

and the inequality is tight: 350477 fails, so c is the exact ceiling.
(Machine-checked in exact rationals.)

**Size floor.** If A(e, o) >= 1 then 2^(-e) (3/2)^o <= C0 lam^{e+o}
<= C0 (as lam < 1), so beta(e, o) >= 1/C0 and every occupied
composition has size >= c beta >= c/C0 = 53.279... > 1 (direct exact
division, c = 350478, C0 = 9623772/1463 = 6578.107...). So M*_3(-1)'s
sizes live in Q_{>= 1} as R1 requires. [The census corroborates: all
census sizes >= 1.]

**No pure-odd divergence.** An all-available cycle under sigma* would
put a weight-(3/2)^L cycle in T_sigma*, forcing rho >= 3/2; the
certificate rho <= 863/1000 < 1 excludes it, so every pure-odd chain
leaves the available set within 9 steps (there are only 9 available
classes; on the actual winner the longest chain is 3) -- consistent
with the size floor.

All clauses hold: M*_3(-1) is an R1 element model at level 3, eps = -1,
and by Remark R2 every level-3 certificate binds it.

## 4. The +1 side: why the native cap fails, and the transfer route

**The failed accounting (recorded as a wall on the draft argument).**
For eps = +1 the odd size law is s -> (2s - 1)/3: each odd step incurs
a deficit against the shift-free comparison c beta(e, o). A draft
argument asserted sizes >= c beta(e, o) - 1 "because the odd shifts sum
to at most 1". That is FALSE: the -1/3 shift of an odd step is DOUBLED
by every subsequent even step. Exact counterexamples on the +1 winner
unfolding (root size 10059, root class 2): the path O,E,E from the root
has deficit c beta - size = 4/3 > 1, and O,E^10 has deficit 1024/3
(machine-checked). The deficit is unbounded along even runs, so no
argument of the form "sizes >= c beta - (bounded slop)" can stand.

**The corrected constant (route not taken).** Grouping deficits by odd
runs and using the occupancy bound beta >= 1/(C0 lam^d) per occupied
depth-d prefix bounds the NORMALIZED deficit by C0 / (2 (1 - lam)), so
a valid +1 unfolding cap needs root size

    c >= C0 / (1 - lam)^2 + C0 / (2 (1 - lam)) = 10747.21...,

i.e. c >= 10748 -- strictly more than 10059 = ceil(C0 / (1 - lam)^2),
the root size at which the +1 witness was emitted. The emitted +1
unfolding therefore has NO valid cap derivation, and this page claims
R1-exact modelhood for the eps = -1 witness ONLY. (The +1 size floor
does survive the corrected accounting: minimum size
>= (c - C0/(2(1 - lam))) / C0 = 49.63... >= 1 -- corroborative only,
since no +1 modelhood is claimed.) Re-emitting a +1-native witness at
root >= 10748 under the corrected run-grouped deficit lemma is viable unexecuted
work; see
[[research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood/_index|the
+1-native-modelhood door]].

**The transfer route (the +1 barrier as proved).** By L16's transport
theorem, a level-3 certificate (3, +1, e, o, c', r) exists iff its
negation image (3, -1, e, o, c'', r) does, with identical exponent
data. So a level-3 +1 derivation certifying positive density, an
exponent above 1 + log2(863/1000), or co-x^delta completeness would
transport to a level-3 -1 derivation certifying the same -- which
M*_3(-1) refutes (section 5). This is the same certificate-level route
L89 part (d) takes at k = 2, level-for-level; no plus-side model is
constructed. The independently swept +1 optimum and the mirror
correspondence of section 2 stand as corroboration, not as a second
modelhood proof; the emitted +1 witness JSON is the SWEEP certificate
(its Perron inequality is sign-blind and verified), its root-size field
carrying no modelhood claim.

## 5. The barrier (part (c))

By Remark R2 (applicable on the nose since M*_3(-1) is R1-exact), every
level-3 certificate forces count >= C x^gamma in M*_3(-1); by sections
2-3, M*_3(-1) grows at most O(x^theta') for every
theta' > 1 + log2(863/1000) (the exponent form of the weight argument,
with the log factor at the exponent itself, exactly as at k = 2). Hence
no level-3 derivation sound over (i)-(vii) certifies positive density,
a growth exponent above 1 + log2(863/1000), or co-x^delta completeness
-- for eps = -1 directly, and for eps = +1 by the transfer step of
section 4. The consistency floor: gamma*_3 >= 3881/10000 by L15's
computed level-3 certificate row (both signs, exact integer-power
decimal there). The bracket

    3881/10000 <= gamma*_3 <= 1 + log2(863/1000) < 7875/10000

is honest: both ends carry exact integer-power decimals, and
3881/10000 < 7875/10000.

## 6. Lemma P (model projection) and Corollary P1

**Lemma P.** Let M = (X, size, cl, E, O) be a level-(k+1) element model
of (i)-(vii) for sign eps (k >= 1). Let pi : Z/3^{k+1} -> Z/3^k be
reduction and M' = (X, size, pi o cl, E, O). Then M' is a level-k
element model with the SAME underlying element set, sizes, and total
counting function; its per-class counts are the mod-3^k aggregates
g_a = sum over b == a (mod 3^k) of f_b.

*Proof.* Same X, size, E, O; only labels coarsen: cl' = pi o cl.

- (E): cl'(E n) = pi(2 cl(n)) = 2 cl'(n) -- reduction commutes with
  doubling; the size law is label-free.
- (O) domain exactness: availability is the mod-3 condition
  cl == 2 eps (mod 3), invariant under pi (k >= 1), so O's domain is
  EXACTLY the available elements in the projected reading too. The lift
  condition 3 cl(O n) == 2 cl(n) - eps (mod 3^{k+1}) reduces to
  3 cl'(O n) == 2 cl'(n) - eps (mod 3^k). Injectivity and
  image-disjointness are label-free.
- (F): a property of elements and words, label-free.
- (A): refinements of a unit class mod 3^k differ by multiples of 3^k
  (k >= 1), so all are units mod 3; any refinement's anchor element
  works: the same x_1.
- (C): label-free. The counting data aggregates (g_a sums the three
  refinements' f_b); the total count and hence the model's growth
  exponent are unchanged. QED

(Machine instance check, both signs: on the winner unfoldings' censuses
the level-2 aggregates satisfy the (E)-instance inequalities
f2_{2a}(2y) >= f2_a(y) -- the even-child map sends census nodes of size
<= y injectively into census nodes at (2a, <= 2y) on the same
never-exceeding path, so the check is closed under the census by
construction and a failure would refute the (E) transfer or the code.)

**Corollary P1 (model-barriers are monotone and descend).**
gamma-model_k <= gamma-model_{k+1} for all k >= 1 (projection maps
level-(k+1) models to level-k models with identical exponents), and for
every j >= k, any level-j steered witness with certified lam_j gives
gamma*_k <= gamma-model_k <= 1 + log2(lam_j). Numerically the k = 3
witness gives nothing new at k = 2: 863/1000 > 191/250, so the
descended bound 0.7875 is weaker than L89's own 0.6118 -- the content
is structural. One caution at the chain's foot: at k = 1 the projected
lift condition is vacuous (the lift degeneration of L88), and the
(O)-domain-exactness argument still holds since availability is the
mod-3 condition at every level; P1's chain starts at k = 1 harmlessly.

## 7. Remark S (freedom stratification -- why the barrier rises)

At level k the model's steering freedom is the choice of mod-3^k lift
of a mod-3^{k-1}-determined value (Lemma 1 and its analogs at the
other levels): the freedom lives exactly one 3-adic layer above what
level-(k-1) data determines, and level-k derivations see that layer.

**Certified data points -- honest scope.** These are minima of CERTIFIED
UPPER BOUNDS on rho over the stationary-schedule space; no per-schedule
lower bounds were computed, so the true infima could be smaller. Best
steering certifies rho = 1/2 at k = 1 exactly (the lift degeneration
kills the odd channel,
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]]; the
dead-routed unit block is half a doubling 2-cycle, so rho = 1/2 and no
positive-vector certificate can certify below 1/2 -- certified EXPONENT
1 + log2(1/2) = 0, radius 1/2); rho <= 191/250 at k = 2
([[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]);
rho <= 59113/68513 at k = 3 (this page -- exactly the minimum of the
19683 per-schedule certificate values, both signs). The certified-bound
sequence for the model-barrier 1 + log2(.): 0, < 0.6118, < 0.7875 --
rising.

**What is proven to rise.**
gamma-model_1 = 0 < 283/1000 <= gamma*_2 <= gamma-model_2 (L15's certified
level-2 floor), so the barrier genuinely rises from level 1 to 2. A strict rise
2 -> 3 is OPEN: the certified level-3 floor 3881/10000 does not exceed the k = 2
upper bound log2(191/125), and Lemma P gives only non-strict monotonicity -- see
[[research/g2_divergence/realization/level3_density_barrier_l113/doors/strict_rise_2_to_3/_index|the
strict-rise door]]. NO for-all-k claim is made (the class bans tree-wide
uniformity claims); the observed direction is a datum for the sup question:
fixed-level steered witnesses are NOT on track to hold any uniform barrier below
1, consistent with sup_k gamma*_k = 1 remaining open in both directions. What
rises provably in MECHANISM: at each level the mod-3^{k-1} fate is forced, so
the k-level steering cannot reproduce the (k-1)-level winner's strategy; the two
freedoms are disjoint layers.

## 8. Census semantics and scope

- **Census (honest form).** The enumeration census of a winner
  unfolding is a LOWER bound on N(y): the frontier-margin enumeration
  (margin 9/4) prunes paths that peak above the margin before
  descending (three consecutive odd steps from just above the margin
  can return below y), so completeness is not claimable at any margin.
  The census is probative one way: N_census(y) > y would refute the
  cap. Values: N_census = 6 out to y = 350478 (eps = -1), 30 out to
  y = 80472 (eps = +1) -- the steered trees are extremely sparse at
  small sizes, as the large cap constants predict. The theorem rests on
  the exact Perron certificates and cap constants, never on the census.
- **Moduli.** Level exactly 3, moduli 3^k only; no mixed-moduli claim
  (see the wording pins on
  [[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]).
- **Enrichment.** The barrier is for the frozen class (i)-(vii)
  exactly; M*_3(-1) has not been checked against the local per-class
  cap (viii), the same open status as levels 1 and 2 (the general
  enrichment question is L88's R-d door).
- **Higher levels.** The sweep is finite at every level (3^(#available)
  schedules), but 3^27 schedules at k = 4 is a search-engineering
  problem, not a rerun; nothing at k >= 4 is claimed here.
