---
name: theory/g2_divergence/bx/L95_level2_phase_engine/_proof
desc: |
  Proof of L95 (level-2 phase-average engine): the mod-9 transfer
  system, the integer certificate (vector u, rate 1249/1000, both
  gauges), the generation-population recursion, the KL-Count
  conversion, and the level-2 method ceiling with integer brackets.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:02:51Z
---

# theory/g2_divergence/bx/L95_level2_phase_engine/_proof

[[theory/g2_divergence/bx/L95_level2_phase_engine/_index|..]]

***

## Setting and consumed inputs

S = (X, T, s, pi) is a class-A member
([[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] is the class
interface: Ax1 counting, Ax2 two-branch geometry with branch constant
C1, Ax3 itinerary equidistribution) satisfying the backward package
BX(eps, 2) of [[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]]
(the package claim, where the hypotheses are stated and
proved). The facts consumed are restated here so the page
reads alone; their proofs live on the cited claims and the short ones are
reproved inline.

From **BX(eps, 2)** (L96): labels lambda_k : X -> Z/3^k for k = 1, 2
with lambda_2 mod 3 = lambda_1 (BX0); every x has exactly one even-type
preimage E(x), pi(E(x)) = 0 (BX1); label transport
lambda_k(E(x)) = 2 lambda_k(x), and for odd-type y (pi(y) = 1),
2 lambda_k(T(y)) = 3 lambda_k(y) + eps in Z/3^k (BX2); x has an odd-type
preimage iff lambda_1(x) = 2 eps (mod 3), and then it is unique, written
O(x) (BX3).

- **Lemma A (one-level drop; L96).** If O(x) exists then
  lambda_1(O(x)) = (2 lambda_2(x) - eps)/3 in Z/3 -- the parent's mod-9
  class pins the O-child's class only mod 3. (From BX2 odd forward at
  k = 2: 2 lambda_2(x) = 3 lambda_2(O(x)) + eps; subtract eps, divide
  the congruence by 3.)
- **Lemma S (size windows; L96, from Ax2 alone).** With
  s~ := s + 2 C1: s~(E(x)) <= 2 s~(x), and s~(O(x)) <= 2 s~(x) when
  O(x) exists. (Ax2 gives |s(x) - s(E(x))/2| <= C1 and
  |s(x) - (3/2) s(O(x))| <= C1; solve each and absorb into s~.)

From the **engine lineage**
([[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]], the tree
floor whose lineage facts this engine reuses): if u0 is
non-periodic, every z in Anc(u0) is non-periodic, and preimages of
points of Anc(u0) stay in Anc(u0). (Inline: T(y) = z in Anc(u0) gives
T^{m+1}(y) = u0, so y in Anc(u0); if some z in Anc(u0) were periodic,
u0 = T^m(z) would lie on z's cycle, making u0 periodic.) L97 is also the
claim this one sharpens: same hypotheses, same conclusion shape, exponent
1/4 -> gamma.

Throughout, **unit classes** are the six residues
U9 = {1, 2, 4, 5, 7, 8} of Z/9 not divisible by 3; a point is
**unit-label** when lambda_1 != 0 in Z/3, equivalently (BX0)
lambda_2 in U9.

## The mod-9 transfer system (exact)

Everything below is recomputed from the package axioms; `evidence/main.py`
re-derives every table entry from scratch in both gauges.

**Doubling.** E-children double the label exactly (BX2), and doubling is
the 6-cycle [1, 2, 4, 8, 7, 5] on U9 (2 is a primitive root mod 9).
Units stay units.

**O-births.** O(v) exists iff lambda_1(v) = 2 eps (mod 3) (BX3), and
then lambda_1(O(v)) = (2 lambda_2(v) - eps)/3 (Lemma A) -- pinned only
mod 3. Call v **live** when its O-child is a unit (lambda_1(O(v)) != 0).
With a := lambda_2(v):

- eps = +1: O-enabled classes {2, 5, 8}; child classes
  (2a - 1)/3 mod 3 = 1, 0, 2 respectively; live set L(+1) = {2, 8}.
- eps = -1: O-enabled classes {1, 4, 7}; child classes 1, 0, 2
  respectively; live set L(-1) = {1, 7}.

Every unit residue mod 3 refines to three unit classes mod 9:
CLASS(1) = {1, 4, 7}, CLASS(2) = {2, 5, 8}. The O-child of a live
parent of class a lies in SOME b in CLASS(childclass(a)) -- WHICH b is
the member's choice, not the package's. All bookkeeping below is
adversarial at that refinement: it books the worst compatible b.

(Cross-check, verified by the harness: along the doubling 6-cycle the
O-enabled positions carry the pattern live-live-dead in both gauges.)

## The certificate

Rate rho = R/S with (R, S) = (1249, 1000); integer potential
(eps = +1)

    u(1) = 1562,  u(2) = 1952,  u(4) = 1441,
    u(5) = 1250,  u(7) = 1000,  u(8) = 1800.

For eps = -1 use the pullback u^-(a) := u(8a mod 9): the map
a -> 8a mod 9 is an isomorphism of the (-1)-transfer system onto the
(+1)-system (it intertwines doubling with itself and carries the live
set {1, 7} onto {8, 2}; this is the level-2 face of L96's eps-gauge
lemma). Both vectors have the same value multiset, so u_min = 1000 and
u_max = 1952 in both gauges.

**Transfer inequality (T).** For every unit class a:

    u(2a mod 9) + [a in L(eps)] * min{ u(b) : b in CLASS(childclass(a)) }
        >= (R/S) u(a).

Multiplying through by S, these are 12 integer inequalities (six per
gauge), all machine-checked; the six for eps = +1, written out
(min over CLASS(1) is u(7) = 1000, min over CLASS(2) is u(5) = 1250):

    a = 1:  1000 * 1952        = 1952000 >= 1249 * 1562 = 1950938
    a = 2:  1000 * (1441+1000) = 2441000 >= 1249 * 1952 = 2438048
    a = 4:  1000 * 1800        = 1800000 >= 1249 * 1441 = 1799809
    a = 5:  1000 * 1562        = 1562000 >= 1249 * 1250 = 1561250
    a = 7:  1000 * 1250        = 1250000 >= 1249 * 1000 = 1249000
    a = 8:  1000 * (1000+1250) = 2250000 >= 1249 * 1800 = 2248200

(eps = -1 is the same list under the gauge pullback.)

## Proof of the floor

Fix S, eps, and u0 as in the statement; write L = L(eps),
lambda = lambda_2, and u for the gauge's certificate vector.

**Step 0 (structure inherited from the lineage).** Every point produced
below lies in Anc(u0) and is non-periodic (setting section). E and O are
injective (T(E(x)) = x and T(O(x)) = x recover the argument), and no
E-child equals any O-child (pi = 0 vs 1).

**Step 1 (generations).** Define G_0 := {u0} and, for d >= 0, G_{d+1}
:= the set consisting of, for each v in G_d: its E-child E(v), and --
when lambda(v) in L -- its O-child O(v). By BX2 the E-child's class is
exactly 2a; by BX3 + Lemma A the O-child of a live parent exists, is a
unit, and its class is some b in CLASS(childclass(a)). By Lemma S every
child satisfies s~(child) <= 2 s~(parent), so s~(z) <= 2^d s~(u0) for
every z in G_d. All children generated in one round are pairwise
distinct (injectivity of E and of O; E-children never equal O-children),
so #G_{d+1} = sum over v in G_d of (1 + [lambda(v) in L]).

*(Remark. The source lineage routes this distinctness through the
non-periodic tree structure; at uniform depth the injectivity argument
above already suffices, so non-periodicity is consumed only through
Step 0's lineage facts. The hypothesis is retained exactly as pinned --
it is what the conversion below is priced on.)*

**Step 2 (potential recursion).** Set
Phi_d := sum over z in G_d of u(lambda(z)). A vertex of class a
contributes to Phi_{d+1} its E-child's u(2a) plus, if live, its
O-child's u(b) for the member's actual refinement b -- which is at least
the min over the compatible class. By (T), each vertex's contribution is
>= (R/S) u(a). Summing over G_d:

    Phi_{d+1} >= (R/S) Phi_d,  hence
    Phi_D >= (R/S)^D u(lambda(u0)) >= (R/S)^D u_min

(u0 is unit-label, so lambda(u0) is a unit class and u(lambda(u0)) is
one of the six values, all >= u_min).

**Step 3 (count).** #G_D >= Phi_D / u_max >= (u_min/u_max) (R/S)^D.
Given real x >= s~(u0), take D := floor(log2(x/s~(u0))) >= 0. Every
z in G_D has s(z) <= s~(z) <= 2^D s~(u0) <= x, and since R/S > 1,

    (R/S)^D >= (R/S)^{log2(x/s~(u0)) - 1}
             = (S/R) (x/s~(u0))^{log2(R/S)}.

Chaining, with gamma := log2(R/S) = log2(1249/1000):

    #{z in Anc(u0) : s(z) <= x} >= #G_D
        >= (u_min S / (u_max R)) (x/s~(u0))^gamma
        =  c0 (x/s~(u0))^gamma,

with c0 = (1000 * 1000)/(1952 * 1249) = 10^6/2438048 (the product
1249 * 1952 = 2438048 is pinned by the harness; c0 is in (0.41, 0.42)).
QED (floor).

**Exponent certificates (integers only).** gamma > 1/4 iff
(1249/1000)^4 > 2 iff 1249^4 = 2433603120001 > 2 * 10^12. gamma > 8/25
iff (1249/1000)^25 > 2^8 iff 1249^25 > 2^8 * 1000^25. Both are integer
comparisons, machine-checked; every transcendental comparison in this
page reduces to integer powers.

**Applications (inherited verbatim from the lineage's roots).** The
floor applies wherever the engine lineage's roots apply, with the same
verification (each root non-periodic and unit-label): genuine shortcut
T at u0 = 8 and T_minus at u0 in {2, 14, 50}, one off-cycle root per
attractor, both with C1 = 1, so s~ = s + 2; S_W at u0 in {20, 4},
both attractors of the two-track witness, with C1 = 4, so s~ = s + 8
(S_W is the
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]] member; its
full-package compliance is
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]]). Each application
inherits gamma and c0 unchanged.

## KL-Count corollary (converted constant)

KL-Count(theta, c) is the schema of
[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]] (the interlock
claim supplying the grade-transfer pipeline consumed below): every
unit-label root u -- periodic included -- satisfies
#{z in Anc(u) : s(z) <= x} >= c (x/s(u))^theta for all real x >= s(u).
L100's grade-transfer pipeline (Lemma GT) converts s~-normalized
non-periodic-witness floors into this form: for the members S_W, genuine
T, and T_minus it supplies, at every unit root u, a non-periodic unit
witness w in Anc(u) with s~(w) <= 16 s(u).

Apply the floor at w: for x >= s~(w),

    #{z in Anc(u) : s(z) <= x} >= c0 (x/s~(w))^gamma
        >= c0 (x / (16 s(u)))^gamma
        =  c0 16^{-gamma} (x/s(u))^gamma,

and 16^{-gamma} = 2^{-4 gamma} = (1000/1249)^4 exactly (from
2^gamma = 1249/1000). So the three members carry

    KL-Count(gamma, c')  with
    c' = c0 (1000/1249)^4 = (10^6/2438048) * (10^12/2433603120001),

and c' > 1/6 is an exact rational comparison (machine-checked). The
small-x window s(u) <= x < s~(w) closes because u itself is counted:
the count is >= 1, while c' (x/s(u))^gamma < c0 16^{-gamma} 16^gamma =
c0 < 1 there. For S_W the corollary holds jointly with the member's
bad-set lower density >= 1/5 (the L49 witness property -- the same
member carries both).

**Not claimed.** KL-Count(gamma, c0) with the UNCONVERTED constant: the
engine's floor is s~-normalized and requires a non-periodic root; the
conversion factor is the price of covering periodic roots, and it is
paid, not waved.

## The level-2 method ceiling (sharpness)

**Theorem (ceiling).** Any pair (u, rho) with u : U9 -> R_{>0} and
rho > 1 satisfying (T) at eps = +1 has rho^6 <= 1 + rho + rho^2.
(eps = -1 is identical via the gauge isomorphism.)

*Proof.* Three relaxations of the min terms: in the a = 8 constraint
replace min over CLASS(2) by u(5); in the a = 2 constraint replace min
over CLASS(1) by u(7); the a = 4 constraint's min is not present (4 is
not live). The dead constraints give pure rotations:

    a = 1: u(2) >= rho u(1),   a = 5: u(1) >= rho u(5),
    a = 7: u(5) >= rho u(7),   a = 4: u(8) >= rho u(4),

hence u(1) <= u(2)/rho, u(5) <= u(2)/rho^2, u(7) <= u(2)/rho^3, and
u(4) <= u(8)/rho. The relaxed a = 8 constraint gives
rho u(8) <= u(7) + u(5) <= u(2) (1 + rho)/rho^3, so
u(8) <= u(2)(1 + rho)/rho^4 and u(4) <= u(2)(1 + rho)/rho^5. The
relaxed a = 2 constraint closes the loop:

    rho u(2) <= u(4) + u(7) <= u(2) [ (1 + rho)/rho^5 + 1/rho^3 ].

Divide by u(2) > 0 and multiply by rho^5: rho^6 <= 1 + rho + rho^2. QED.

So the level-2 phase-average method tops out at gamma* = log2(rho*),
rho* the positive root of rho^6 = rho^2 + rho + 1. Integer
certificates (all machine-checked):

- 1249/1000 is feasible for the scalar relation:
  1000^6 + 1000^5 * 1249 + 1000^4 * 1249^2 > 1249^6.
- 5/4 is infeasible: 4^6 + 4^5 * 5 + 4^4 * 5^2 = 15616 < 15625 = 5^6.
- Brackets: 12497/10^4 < rho* (feasible side:
  RL^6 < RL^2 SL^4 + RL SL^5 + SL^6 at (RL, SL) = (12497, 10^4)) and
  rho* < 1249866/10^6 (infeasible side, reversed inequality at
  (1249866, 10^6)).
- Ceiling gap: log2(rho*) - gamma < log2(1249866/1249000) < 1/1000,
  certified by 1249866^1000 < 2 * 1249000^1000.

(Near-ceiling sufficiency is a remark, not a claim: the tight-chain
vector u(2) free, u(1) = u(2)/rho, u(5) = u(2)/rho^2, u(7) = u(2)/rho^3,
u(8) = u(2)(1+rho)/rho^4, u(4) = u(2)(1+rho)/rho^5 is feasible with
self-consistent min cases for rho near 1.25 satisfying the scalar
relation; the rational certificate above is what is actually shipped,
so nothing rests on general sufficiency.)

Any lift of gamma beyond gamma* needs level >= 3, where label transport
pins O-children mod 9 and shrinks the adversary's choice sets: that is
L103 (one-step level-3 engine and its format ceiling) and
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]] (windowed
level-3 engine), both in this theme.

## Machine checks

`evidence/main.py` (exact integer arithmetic only; see the module
docstring for the full check list): tables from scratch both gauges,
ray-pattern cross-check, the 12 certificate inequalities, exponent and
constant certificates, feasibility/infeasibility and bracket
certificates, the ceiling-gap power comparison, the KL-Count conversion
constant, and 24 rounds of worst-case adversarial dynamics (the
adversary always refines an O-birth to the u-minimal compatible class)
from every start class in both gauges, verifying
Phi_24 S^24 >= Phi_0 R^24 in integers.
