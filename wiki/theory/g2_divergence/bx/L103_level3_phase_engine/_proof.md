---
name: theory/g2_divergence/bx/L103_level3_phase_engine/_proof
desc: |
  Proof of L103 (level-3 engine and ceiling): the mod-27 transfer
  system derived from the BX algebra, the pinned 18-class integer
  certificate both gauges, the max-ratio ceiling argument with the
  pinned positive witness, the 27/64 placement, and the KL-Count
  conversion.
tags: []
sources: []
created: 2026-07-23T21:10:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/bx/L103_level3_phase_engine/_proof

[[theory/g2_divergence/bx/L103_level3_phase_engine/_index|..]]

***

## Setting and consumed inputs

Exactly the setting of
[[theory/g2_divergence/bx/L95_level2_phase_engine/_proof|L95's proof]] one
level deeper: S = (X, T, s, pi) a class-A member
([[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] interface) satisfying
BX(eps, 3) of [[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]]
(the package claim, where the hypotheses are stated and proved) --
labels lambda_k : X -> Z/3^k for k = 1, 2, 3, coherent
under reduction (BX0); unique even-type preimage E(x) (BX1); label
transport lambda_k(E(x)) = 2 lambda_k(x) and, for odd-type y,
2 lambda_k(T(y)) = 3 lambda_k(y) + eps (BX2); odd-type preimage O(x)
exists iff lambda_1(x) = 2 eps (mod 3), unique when it exists (BX3).
Consumed consequences, restated: **Lemma A** (one-level drop): when
O(x) exists, lambda_2(O(x)) = (2 lambda_3(x) - eps)/3 in Z/9 -- the
parent's mod-27 class determines the O-child's class only mod 9.
**Lemma S** (from Ax2 alone): with s~ := s + 2 C1, both backward steps
are 2-Lipschitz up: s~(E(x)) <= 2 s~(x), s~(O(x)) <= 2 s~(x). From the
engine lineage ([[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]],
the tree floor whose lineage facts this engine reuses): non-periodicity
of u0 propagates to
all of Anc(u0), and preimages of Anc(u0)-points stay in Anc(u0).

The derivation below was redone from the BX algebra at K = 3, not
projected from level 2; the harness re-derives both levels from scratch
and checks that the level-3 tables project onto the level-2 ones.

## The level-3 transfer system (exact)

Work mod 27. U27 := the 18 residues prime to 3. Doubling a -> 2a mod 27
is an 18-cycle on U27 (2 is a primitive root mod 27). Fix eps.

- **E-children.** lambda_3(E(v)) = 2 lambda_3(v) mod 27 exactly (BX2 at
  level 3). Units stay units.
- **O-children.** Exist iff lambda_1(v) = 2 eps (mod 3) (BX3); the
  child's LEVEL-2 label is then determined (Lemma A):
  c := lambda_2(O(v)) = (2 lambda_3(v) - eps)/3 in Z/9. The child's
  level-3 label is NOT determined: it is SOME lift
  b in {c, c + 9, c + 18}. Call v **live** when c is a unit.
- eps = +1: live set L3(+1) = {2, 8, 11, 17, 20, 26} with determined
  child classes (1, 5, 7, 2, 4, 8) mod 9 respectively; the six lift
  sets partition U27 (six sets of three). eps = -1: negation
  a -> -a mod 27 carries the (-1)-system onto the (+1)-system (live
  sets and lift sets) -- the level-3 face of the package's eps-gauge
  lemma with c = -1. Projection mod 9 reproduces L95's level-2 tables
  exactly. Along the doubling 18-cycle the live pattern is
  (N, L, N, L, N, N) repeated three times.

As at level 2, all bookkeeping is ADVERSARIAL at the O-child's level-3
refinement: BX(eps, 3) pins only the mod-9 class, so a sound
class-level count must survive the worst compatible lift.

## The certificate (floor)

Rate rho_cert = R/S := 1307498/10^6, and the pinned integer potential
on U27 (u_max = u(17) = 10^7, u_min = u(25) = 3978104):

    u(1)  = 7151017   u(2)  = 9349946   u(4)  = 5424262
    u(5)  = 5323739   u(7)  = 4182975   u(8)  = 7092216
    u(10) = 6960783   u(11) = 8892012   u(13) = 6475564
    u(14) = 5469234   u(16) = 4071697   u(17) = 10000000
    u(19) = 6800780   u(20) = 9101215   u(22) = 7648190
    u(23) = 5201366   u(25) = 3978104   u(26) = 8466793

**Transfer inequality (T3).** For every unit class a:

    u(2a mod 27) + [a in L3(eps)] * min{ u(b) : b a lift of the
        determined child class of a }  >=  (R/S) u(a),

verified componentwise in integers (multiply through by S) for eps = +1
with u, AND for eps = -1 with the pulled-back vector
u^-(a) := u(-a mod 27) verified DIRECTLY against the (-1)-system tables
-- 36 integer inequalities in all; the pullback preserves the value
multiset, so u_min and u_max are shared. (The search that produced u
used floating point and is not relied on; every inequality is re-verified
exactly from the pinned integers.)

## Theorem (floor)

Let S satisfy BX(eps, 3) (either eps) and let u0 be non-periodic with
unit level-3 label. Then for every real x >= s~(u0):

    #{z in Anc(u0) : s(z) <= x} >= c0_3 (x/s~(u0))^{gamma_3},

with gamma_3 := log2(1307498/10^6) > 0.3867 and
c0_3 := u_min/(rho_cert u_max) = 3978104/13074980 in (3/10, 31/100).

*Proof.* Verbatim the proof of L95 with level 3 in place of level 2; no
step changes shape. Step 0: inherited structure (all of Anc(u0)
non-periodic; E and O injective; E-children never equal O-children).
Step 1 (generations): G_0 := {u0}; each v in G_d of class a
contributes its E-child (class exactly 2a mod 27) and, when
a in L3(eps), its O-child, whose class is SOME lift b of the determined
mod-9 class; Lemma S gives s~(z) <= 2^d s~(u0) on G_d; within-generation
distinctness by injectivity. Step 2 (potential): with
Phi_d := sum of u(lambda_3(z)) over G_d, the member's actual lift is
>= the min, so (T3) gives Phi_{d+1} >= (R/S) Phi_d, hence
Phi_D >= (R/S)^D u_min. Step 3 (count): #G_D >= Phi_D/u_max and
D := floor(log2(x/s~(u0))) give the display with
c0_3 = u_min S/(u_max R). The exponent bound gamma_3 > 0.3867 is the
integer comparison 1307498^10000 > 2^3867 * 10^60000. QED

## Theorem (method ceiling at level 3)

ANY pair (u > 0, rho > 0) feasible for (T3) at either eps satisfies
rho <= r_hi := 1307500/10^6; hence any exponent this engine format can
certify at level 3 is <= log2(r_hi) < 0.3869.

*Proof.* Fix the lift selection SEL := {2 -> 19, 8 -> 23, 11 -> 25,
17 -> 11, 20 -> 4, 26 -> 8} (one valid lift per live class) and let M
be the nonnegative linear map with row a:
(M u)(a) := u(2a mod 27) + [a live] u(SEL(a)). Since a min never
exceeds a selected component, any (T3)-feasible (u, rho) satisfies
M u >= rho u componentwise. The pinned integer witness v > 0:

    v(1)  = 715101755   v(2)  = 934994659   v(4)  = 542426270
    v(5)  = 532373966   v(7)  = 418297501   v(8)  = 709221677
    v(10) = 696078301   v(11) = 889201263   v(13) = 647556489
    v(14) = 546923466   v(16) = 407169766   v(17) = 1000000001
    v(19) = 680078091   v(20) = 910121518   v(22) = 764819080
    v(23) = 520136699   v(25) = 397810472   v(26) = 846679308

satisfies M v <= r_hi v componentwise (18 integer inequalities).
Max-ratio argument: let t := max_a u(a)/v(a), attained at a*. Then
u <= t v componentwise and u(a*) = t v(a*), so

    rho t v(a*) = rho u(a*) <= (M u)(a*) <= t (M v)(a*)
                <= t r_hi v(a*)

(the middle inequality uses the nonnegativity of M's entries); divide
by t v(a*) > 0 to get rho <= r_hi. The eps = -1 system is carried onto
eps = +1 by negation, so the same bound holds there. The exponent bound
is the integer comparison 1307500^10000 < 2^3869 * 10^60000. QED

**Brackets and ladder.** The floor and ceiling bracket the level-3
value: rho*_3 in [1307498, 1307500]/10^6 -- only this pinned two-sided
bracket is claimed. Matched with L95's level-2 brackets:
rho*_2 < 1249866/10^6 < rho_cert (integer check), i.e. the ladder rises
strictly: certified floors log2(1249/1000) > 8/25 at level 2,
gamma_3 > 0.3867 at level 3. Mechanism of the rise: at level 2 the
adversarial min ranges over half the unit classes (3 of 6); at level 3
over a sixth (3 of 18) -- the adversary weakens one 3-adic level per
rung.

## Corollary (placement of 27/64; the format no-go)

2^(27/64) > r_hi, certified in integers by 1307500^64 < 2^27 * 10^384.
Hence no level-3 instance of this engine -- the one-step,
Lemma-S-normalized generation count over BX(eps, 3) + Ax1-Ax3 -- can
certify an ancestry exponent >= 27/64 for the class. The 27/64 grade
(the windowed-system exponent recorded at
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]) is
not reachable by this format at this level. The floor side confirms the
gap is real, not rounding: rho_cert^64 < 2^27 * 10^384 too.

**What carries the gap (corrected interpretation).** The original
reading -- a missing axiom -- was withdrawn in the source audit history
and is not asserted here. Genuine windowed systems exceed this ceiling
because each odd backward step gains height: the genuine odd child
u = (2^s w - 1)/3 is a factor ~3 smaller than its branch node. The
class axioms DO see this contraction -- Lemma S's odd branch is
s(O(x)) <= (2/3)(s(x) + C1) from Ax2 alone, and the package's
difference system (D2) carries it in KL shape. What THIS engine
consumes is only the coarse 2-Lipschitz normalization
s~(child) <= 2 s~(parent). The ceiling is therefore a bound on the
ONE-STEP LEMMA-S-NORMALIZED FORMAT, not on what the axioms support --
and [[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]]'s
windowed engine exceeds it on identical
hypotheses, closing the format question positively. The residual
size-law comparison (the SL(eps) upper face and its additive constant)
is fenced by the W-SAT witness
[[theory/g2_divergence/bx/L156_wsat_engine_witness/_index|L156]]. The
companion attack shape -- a member saturating Lemma S's 2-Lipschitz
odd step -- is Ax2-infeasible (walled door on the claim index).

## Corollary (KL-Count at the converted constant)

Via the grade-transfer pipeline of
[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]], exactly
as in L95's corollary: the periodic roots are covered by the pipeline's
cycle witnesses, whose ratio-16 certificates are exponent-independent,
so the level-2 application members -- genuine T (from 8), T_minus (from
2, 14, 50), S_W (from 20 and 4; level-3 labels per the S_W package's
variants, [[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]]) -- carry
native KL-Count(gamma_3, c'_3) at
every unit root, with the CONVERTED constant

    c'_3 = c0_3 * 16^{-gamma_3} = c0_3 / rho_cert^4 > 1/10

(exact rational: 16^{gamma_3} = (2^4)^{log2 rho_cert} = rho_cert^4, so
the conversion is exact; the small-x window closes since c0_3 < 1). S_W
carries it jointly with bad-set lower density >= 1/5. KL-Count at the
UNCONVERTED constant c0_3 is NOT claimed -- the engine floor is
s~-normalized with non-periodic roots.

## Machine checks

`evidence/main.py` (exact integer/Fraction arithmetic; see the module
docstring): the level-3 system derived from scratch both gauges, the
level-2 projection against L95's tables, gauge negation carrying (-1)
onto (+1), the lift-set partition, the 18-cycle, the live pattern, the
36 floor inequalities, a corrupted-certificate negative control, SEL
validity, the 18 ceiling inequalities with v > 0, bracket sanity, the
27/64 placement both sides, the gamma brackets, the ladder rise, the
c0_3 arithmetic, and the converted constant c'_3 in (1/10, 1).
