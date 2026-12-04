---
name: theory/g2_divergence/bx/L130_windowed_level3_engine/_proof
desc: |
  Proof of L130 (windowed engine and format ceiling): the ray
  decomposition of the ancestor set, the (4/3)-booking with its grid
  form, the pinned 18-class ray-block certificate (T3R) both gauges,
  the stopped-forest frontier extraction, the max-ratio ceiling with
  tail bound, the corollaries (gap closed, 27/64 in-class, KL-Count
  conversion), and Lemma GT-gen in an appendix.
tags: []
sources: []
created: 2026-07-23T21:15:01Z
updated: 2026-12-04T02:09:24Z
---

# theory/g2_divergence/bx/L130_windowed_level3_engine/_proof

[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|..]]

***

Everything below is about counting floors, certified transfer
systems, and what this engine FORMAT can or cannot certify -- never
about the truth of convergence statements for any system. All
members are in shortcut form; s is the member's size function
(s >= 0), and s~ := s + 2 C1 >= 2 C1 throughout.

## 0. Hypotheses and imported structure

Let S = (X, T, s, pi) be a class-A member (the class axioms Ax1-Ax3
per [[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]]) with branch
constant C1, satisfying the backward package BX(eps, 3) for one sign
eps in {+1, -1} (per
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]], the package
claim). The
proof consumes exactly the following, and nothing else:

- **BX1/BX3 (existence and typing).** Every z in Anc(u0) with
  z != u0 is exactly one of E(Tz) or O(Tz) -- pi splits the two
  backward step types -- and at every live class (below) the odd
  preimage exists.
- **BX2 (label transport).** The level-3 label doubles along
  E-steps: lambda_3(E v) = 2 lambda_3(v) mod 27.
- **Lemma A (one-level drop).** The O-child of a point in live
  class a has DETERMINED mod-9 class (2a - eps)/3 mod 9; its actual
  level-3 label is one of the three lifts of that class, pinned by
  the member and NOT by BX(eps, 3) -- all bookkeeping below is
  adversarial at the lift.
- **Lemma G (gauge).** Negation a -> -a mod 27 carries the
  (-1)-system tables onto the (+1)-system tables.
- **(D1).** s~(E v) <= 2 s~(v), exact.
- **(D2)/Lemma S.** For live v: s(O v) <= (2/3)(s(v) + C1).
- **Distinctness and disjointness
  ([[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] Steps 0
  and 2).**
  For a NON-PERIODIC root u0, the points produced by distinct
  backward itineraries are distinct and the subtrees hanging off
  distinct ancestors are disjoint. Non-periodicity of u0 is consumed
  exactly there and nowhere else.

These are the hypotheses of the one-step level-3 floor
([[theory/g2_divergence/bx/L103_level3_phase_engine/_proof|L103 _proof.md]],
cited here only as the comparison object -- no step below consumes
its theorem): no new axiom enters. What changes is the consumption
FORMAT of (D1)/(D2).

## 1. The level-3 tables (re-derived)

Work in U27, the 18 units mod 27. Doubling a -> 2a is an 18-cycle
(2 is a primitive root mod 27). For eps = +1 the live classes --
those where BX3 provides an odd preimage -- are the a == 2 mod 3
whose determined child class (2a - 1)/3 mod 9 is a unit:

    L3(+1) = {2, 8, 11, 17, 20, 26},
    child classes (1, 5, 7, 2, 4, 8) mod 9 respectively.

Each determined mod-9 class c has three level-3 lifts
{c, c + 9, c + 18}; the six lift sets partition U27. The eps = -1
system is the negation image: live set -L3(+1) mod 27, child
classes negated (Lemma G). The evidence re-derives all of this from
the package algebra (the checks of section 1 of
`evidence/main.py`); it agrees with L103's tables, as it must.

## 2. Lemma R (ray decomposition)

Fix the member S, the sign eps, and a non-periodic point u0 with
unit level-3 label. Every z in Anc(u0), z != u0, is exactly one of
E(Tz) or O(Tz) (BX1/BX3); call z an E-child in the first case, an
O-child in the second. Declare z ~ z' when one is E^k of the other.
The equivalence classes are the maximal E-RAYS. Each ray contains
exactly one point that is not an E-child: descend the ray against E;
the descent stays in Anc(u0) and terminates -- at u0 or at an
O-child -- in finitely many steps, since forward iteration from any
ancestor reaches u0. Call that point the RAY-ROOT. Therefore

    Anc(u0) = disjoint union over ray-roots w of {E^p(w) : p >= 0},

the ray-roots are exactly {u0} together with the O-children in
Anc(u0), and every point of Anc(u0) is E^p(w) for exactly ONE pair
(ray-root w, position p >= 0). Distinctness of all points named and
disjointness of the subtrees used below is L97 Steps 0/2 verbatim
(this is the only place non-periodicity is consumed).

**The O-forest.** By BX2 the label along a ray is
lambda_3(E^p w) = 2^p lambda_3(w) mod 27. At each position p where
2^p lambda_3(w) is live, BX3 gives an odd preimage: an O-child
ray-root z_p with determined mod-9 label (Lemma A) and SOME lift of
it as actual level-3 label -- pinned by the member, so adversarial
below. The ray-roots form a forest rooted at u0: the forest children
of w are the z_p over live positions p = 0, 1, 2, ... The pinned
certificate truncates the credited window at P = 40 positions;
dropping credits is sound for a floor.

## 3. Lemma B (booking)

For every v: s~(E v) <= 2 s~(v), exact ((D1)). For live v, (D2)
gives s(O v) <= (2/3)(s(v) + C1), hence

    s~(O v) = s(O v) + 2 C1 <= (2/3) s(v) + (2/3) C1 + 2 C1
            = (2/3) s~(v) + (4/3) C1 <= (4/3) s~(v),

where the last inequality holds UNCONDITIONALLY because
s~ >= 2 C1 everywhere: the affine absorption
(2/3) y + (4/3) C1 <= (4/3) y holds iff y >= 2 C1, with equality
exactly at the floor y = 2 C1 (evidence check, in C1-units: equality
at y = 2, strict at y = 3, failure at y = 3/2). Consequently the O-child
at ray position p satisfies

    s~(z_p) <= (4/3) s~(E^p w) <= (4/3) 2^p s~(w)
            <= 2^{(64p + 27)/64} s~(w),

the last step being the GRID STEP 4/3 <= 2^{27/64}, equivalent to
the integer inequality 3^64 > 2^101 (evidence). Define the BOOKED
HEIGHT of a ray-root, in 1/64-doubling grid units, by h(u0) := 0 and
h(z_p) := h(w) + 64p + 27 for the O-child of w at position p. By
induction along the forest,

    s~(w) <= 2^{h(w)/64} s~(u0)   for every ray-root w.

Every edge gain 64p + 27 >= 27 is POSITIVE: booked heights strictly
increase along the forest, so the sub-forest below any height bound
is finite (finitely many rays meet any bounded window; each
contributes finitely many live positions). No size-descent
bookkeeping is needed anywhere. Contrast: a finer booking that keeps
the true (2/3)-contraction of an O-step would create height DESCENTS
and a genuine boundary problem -- that is exactly why the
threshold-rung ladder (search data, recorded on the claim card and
in no section of this proof) is NOT claimed.

## 4. The certificate (T3R)

Pin the rate q_cert := 100477/10^5 and the integer potential vector
U_INT on the 18 unit classes:

    u(1)  = 6628631    u(2)  = 8988558    u(4)  = 4847059
    u(5)  = 4744336    u(7)  = 3604869    u(8)  = 6572712
    u(10) = 6433457    u(11) = 8382702    u(13) = 6073374
    u(14) = 4888277    u(16) = 3498720    u(17) = 10000000
    u(22) = 7374520    u(19) = 6181841    u(20) = 8723899
    u(23) = 4558773    u(25) = 3361877    u(26) = 8235619

so u_max = u(17) = 10^7 and u_min = u(25) = 3361877.

**Windowed transfer inequality (T3R).** For every unit class a:

    sum over positions p in {0, ..., P-1} with 2^p a live of
    (1/q_cert)^{64p + 27} min{u(b) : b a lift of the determined
    child class of 2^p a}  >=  u(a),        with P = 40.

This is 18 exact rational inequalities for eps = +1, verified
componentwise by the evidence, AND 18 more for eps = -1 with the
pulled-back vector u^-(a) := u(-a mod 27) verified directly against
the (-1)-system tables (the pullback preserves the value multiset,
also checked). The float search that PRODUCED this vector is neither
relied on nor needed: (T3R) is re-verified exactly from the pinned
integers.

## 5. Theorem (floor)

**Let S be a class-A member satisfying BX(eps, 3) (either eps) and
u0 a non-periodic point with unit level-3 label. Then for every real
x >= s~(u0):**

    #{z in Anc(u0) : s~(z) <= x} >= c_w (x/s~(u0))^{gamma_w},

**with gamma_w := 64 log2(100477/10^5) > 7/16 > 27/64 and
c_w := u_min/(u_max q_cert^2524) > 2^{-20}.**

*Proof.* Write y := 64 log2(x/s~(u0)) >= 0 and
h_x := floor(y) - 2523 in grid units (2523 = 64(P-1) + 27 is the
maximum single-edge gain in the truncated window).

*Small-x window.* If h_x < 0 then y < 2524, so the display demands
fewer than c_w q_cert^y < c_w q_cert^{2524} = u_min/u_max < 1
points, and the root u0 itself (s~(u0) <= x) already supplies one:
done.

*Main window.* Assume h_x >= 0. Grow the STOPPED FOREST from u0:
expand every ray-root of booked height <= h_x; ray-roots first
reached with height > h_x are FRONTIER nodes (kept, not expanded).
Positivity of all edge gains makes the stopped forest finite.
Assign each ray-root w the tilted weight
U(a_w) q_cert^{-h(w)}, where a_w is the U27-class of lambda_3(w)
and U is the pinned vector (for eps = -1, the pulled-back vector).
(T3R) says every expanded node's children carry total tilted weight
at least its own: the member's actual lift value is >= the min over
lifts, and every live position's child exists by BX3. By induction
over the finite stopped forest,

    sum over frontier w of U(a_w) q_cert^{-h(w)} >= U(a_{u0})
                                                 >= u_min.

Every frontier node hangs one edge past a parent of height <= h_x,
so h(w) <= h_x + 2523, while h(w) > h_x gives each frontier tilted
weight <= u_max q_cert^{-h_x}. Hence

    #frontier >= (u_min/u_max) q_cert^{h_x}.

Frontier nodes are distinct points of Anc(u0) (Lemma R), and each
satisfies s~(w) <= 2^{h(w)/64} s~(u0) <= 2^{(h_x + 2523)/64} s~(u0)
<= x since h_x <= y - 2523. Unwinding h_x >= y - 2524 (one grid unit
is spent by floor(y) > y - 1):

    #frontier >= (u_min/u_max) q_cert^{y - 2524}
              = c_w (x/s~(u0))^{gamma_w},

using q_cert^y = (x/s~(u0))^{gamma_w} by definition of y and
gamma_w. The constant: q_cert^{2524} < 2^{18} and
u_min/u_max > 1/4 (both evidence), so
c_w = u_min/(u_max q_cert^{2524}) > (1/4) 2^{-18} = 2^{-20}. The
exponent placements are the exact bigint checks
q_cert^{1024} > 2^7 (gamma_w > 7/16) and q_cert^{4096} > 2^{27}
(gamma_w > 27/64). The eps = -1 case runs identically on the
pulled-back vector against the (-1) tables (evidence, direct). QED

## 6. Theorem (format ceiling)

**ANY pair (u > 0, q > 1) satisfying (T3R) at either eps -- at the
pinned truncation P = 40 or untruncated -- has q <= 100488/10^5.
Hence any exponent THIS format (level-3 ray-block at the
(4/3)-booking) can certify is at most
64 log2(100488/10^5) < 0.4495.**

*Proof.* Fix the selection sigma = SEL := {2 -> 19, 8 -> 23,
11 -> 25, 17 -> 11, 20 -> 4, 26 -> 8}, one lift per live class
(validity checked; it is the SAME selection as L103's ceiling -- the
adversary's optimal lift pattern is format-stable, a structural
datum). Since a minimum never exceeds a selected component, any
(T3R)-feasible (u, q) satisfies u <= M_{sigma,q} u componentwise,
where

    (M_{sigma,q} u)(a) := sum over live positions p of
                          (1/q)^{64p + 27} u(sigma(2^p a)),

summed over the window used by the feasible system (truncated or
not). The evidence pins a positive integer vector V_INT
(v_max = v(17) = 10000001, all 18 values in-page in
`evidence/main.py`) with

    (M^{(P)}_{sigma,q_hi} v)(a) + TAIL < v(a)   for every a,

at q_hi := 100488/10^5, where M^{(P)} is the P = 40 truncation and

    TAIL := (1/q_hi)^{64P + 27} v_max / (1 - (1/q_hi)^{64})

dominates the untruncated tail sum over p >= P of any system
(each term is at most (1/q_hi)^{64p + 27} v_max; geometric sum,
exact rational). Hence (M_{sigma,q_hi} v)(a) < v(a) for every a,
truncated or not.

Now the two-sided max-ratio argument: suppose u > 0 were
(T3R)-feasible at some q >= q_hi. The operator M_{sigma,q} has
nonnegative entries and is monotone DECREASING in q (every weight
(1/q)^{64p+27} is), so u <= M_{sigma,q} u <= M_{sigma,q_hi} u.
Let t := max_a u(a)/v(a), attained at a*. Then

    u(a*) <= (M_{sigma,q_hi} u)(a*) <= t (M_{sigma,q_hi} v)(a*)
          < t v(a*) = u(a*),

a contradiction. So every feasible q is < q_hi <= 100488/10^5 --
in particular q <= 100488/10^5 as claimed. The exponent digit is the
exact bigint check q_hi^{128000} < 2^{899} (and
899 * 64 / 128000 = 0.4495 exactly). The eps = -1 system is carried
by negation: negated selection, pulled-back witness, verified
directly (evidence). QED

**Bracket.** The floor and ceiling BRACKET the format value:

    0.4393 < gamma_w <= gamma_format < 0.4495,

with q_cert = 100477/10^5 feasible and q_hi = 100488/10^5
infeasible; the digits are bigint-certified
(q_cert^{640000} > 2^{4393} on the left, q_hi^{128000} < 2^{899} on
the right).

## 7. Corollary 1 (the engine-format gap is closed, positively)

[[theory/g2_divergence/bx/L103_level3_phase_engine/_index|L103]]'s ceiling
proved the one-step Lemma-S-normalized format certifies nothing
above log2(1307500/10^6) < 0.3869 at level 3, and its honest
interpretation left open whether an in-class windowed engine exceeds
that ceiling. ANSWER: yes, unconditionally, on the same axioms:

    gamma_w > 7/16 = 0.4375 > 0.3869 > gamma(one-step format).

Integer forms: q_cert^{1024} > 2^7; 7 * 10^4 > 16 * 3869; and
2^{7/16} > 1307500/10^6 via (13075/10^4)^{16} < 2^7 (all evidence).
The gap L103 documented was a FORMAT artifact with quantified cost
at least 0.4375 - 0.3869 > 0.05 of exponent: the axioms
(Ax2 + BX(eps, 3)) always carried the windowed grade; the one-step
normalization discarded it.

## 8. Corollary 2 (27/64 reachable in-class; conversions)

gamma_w > 27/64 (q_cert^{4096} > 2^{27}). Hence the 27/64 benchmark
grade ([[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]];
a genuine C-map theorem, cited as
BENCHMARK only -- nothing here consumes it) is not beyond the class
axioms at level 3: every class-A member with BX(eps, 3) carries
native ancestry floors at exponent > 7/16 > 27/64 at every
non-periodic unit root. Three recorded consequences:

**Counting-profile leg.** The class-A counting-profile question's
unconditional leg (previously 0.3867 from the one-step engine) jumps
to > 7/16, PASSING the leg conditional on L52 via order-isomorphism
transport ([[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]]):
the transport route to 27/64 is
dominated in-class. It retains value only as the C-presentation
statement and for profile domination at any exponent above 7/16 the
genuine system may later be proved to satisfy.

**Applications.** The same model members as
[[theory/g2_divergence/bx/L95_level2_phase_engine/_index|L95]] and L103:
genuine T (BX(+1, K), root 8), T_minus (BX(-1, K), roots 2/14/50,
each an attractor), and S_W (package compliance per
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]];
roots 20/4, both attractors) each carry the floor at every
non-periodic unit root; S_W jointly with bad-set lower density
>= 1/5. The wall-side consequence sharpens: counting floors at the
WINDOWED grade -- not just uniform-theta one-step floors -- fail to
separate genuine from dense-bad-set members, since order
isomorphisms transport the floors verbatim
([[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]]'s
exponent-complete covariance).

**KL-Count corollary (converted constant).** Via the
exponent-generic Lemma GT-gen (appendix below; the fixed-exponent
form is [[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]]'s),
the floor converts from s~-normalized
non-periodic-root form to s-normalized every-unit-root form at
multiplicative cost 16^{gamma_w} < 4 (evidence: q_cert^{128} < 2,
i.e. gamma_w < 1/2): S_W, T, T_minus carry
KL-Count(gamma_w, c'_w) with c'_w := c_w 16^{-gamma_w} > 2^{-22},
S_W jointly with bad-set density >= 1/5.
KL-Count(gamma_w, c_w) itself -- the unconverted constant -- is NOT
claimed.

## 9. Appendix: Lemma GT-gen (exponent-generic grade transfer)

[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]] states the
grade-transfer lemma at the
fixed pair (1/4, 1/4); its proof is exponent-generic. The generic
form, stated and proved once so citing pages need not re-derive it:

**Lemma GT-gen.** Let S satisfy BX(eps, 2) and s >= 1, and suppose
the s~-normalized floor
#{z in Anc(u) : s~(z) <= x} >= c (x/s~(u))^g holds at every
non-periodic unit-label root u, for constants c in (0, 1] and
g in (0, 1/2]. Let u be ANY unit-label root (periodic allowed)
possessing a non-periodic unit witness w in Anc(u) with
s~(w) <= 16 s(u). Then for all real x >= s(u):

    #{z in Anc(u) : s(z) <= x} >= c 16^{-g} (x/s(u))^g.

*Proof.* For x >= s~(w): Anc(w) is a subset of Anc(u) and s <= s~
pointwise, so

    #{z in Anc(u) : s(z) <= x} >= #{z in Anc(w) : s~(z) <= x}
        >= c (x/s~(w))^g >= c (x/(16 s(u)))^g
        = c 16^{-g} (x/s(u))^g.

For s(u) <= x < s~(w): the demanded count is
c 16^{-g} (x/s(u))^g < c 16^{-g} (s~(w)/s(u))^g <= c 16^{-g} 16^g
= c <= 1, and the point u itself (s(u) <= x) supplies one. QED

The witness families for S_W, genuine T, and T_minus -- odd-minimum
witnesses with exact ratio <= 16 -- are the cycle certificates of
[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]],
exponent-independent as used in Corollary 2. At
g = gamma_w the conversion divisor is 16^{gamma_w} < 4.

## 10. Hypothesis audit

The proof consumes: BX1/BX3 existence, Lemma A, and BX2 (level 3)
from L96; (D1) and (D2)/Lemma S with the exact constants displayed;
the non-periodicity distinctness/disjointness of L97 Steps 0/2;
nothing else. This is EXACTLY the hypothesis set of L103's floor --
no new axiom, no size lower bounds, no thresholds. What changed is
the FORMAT: the one-step engine books every child at factor 2; this
engine books O-children at their unconditional affine bound (tight
at the s~ floor) and E-runs at their exact powers of 2.

## What a verifier should attack

1. Lemma R: uniqueness of the ray-root, the bijection
   (w, p) -> E^p(w), and whether non-periodicity is consumed exactly
   at L97 Steps 0/2 and nowhere else.
2. Lemma B: the affine absorption chain (universality of s~ >= 2C1;
   the exact (D2) constant), the grid step 3^64 > 2^101, and the
   booked-height induction.
3. (T3R) exact feasibility, both gauges, and the
   stopped-forest/frontier induction (existence of every credited
   O-child via BX3; the member's-lift >= min step; distinctness of
   frontier points).
4. The ceiling: SEL validity, V_INT positivity, the TAIL bound's
   dominance over every untruncated feasible system, monotonicity of
   M_{sigma,q} in q, and the eps = -1 reduction.
5. The placement bigints and the negative controls in the evidence.
6. Corollary 2's scoping: that L52 is consumed nowhere (benchmark
   citation only); that the applications import compliance exactly
   from the package pages; that GT-gen's hypotheses are
   exponent-independent as claimed.
7. The ladder guard: that no threshold-rung value is stated as a
   claim anywhere on this page.
