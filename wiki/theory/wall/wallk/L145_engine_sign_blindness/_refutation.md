---
name: theory/wall/wallk/L145_engine_sign_blindness/_refutation
desc: |
  Refutation of L145 leg (iii) by the class-counterexample M*: the
  membership check against the frozen definition, the exact rate
  computations (rho*(M*, +1) = 2^(1/6) by parametric two-sided
  certificates, rho*(M*, -1) = 1 by the zero-O-edge cycle
  argument), the certified gap >= 3/25, the weight-robustness
  floor, and the localization of the false proof step.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:45:14Z
---

# theory/wall/wallk/L145_engine_sign_blindness/_refutation

[[theory/wall/wallk/L145_engine_sign_blindness/_index|..]]

***

Setting: k = 2, units U = {1, 2, 4, 5, 7, 8} mod 9, doubling the
single 6-cycle 1 -> 2 -> 4 -> 8 -> 7 -> 5 -> 1. M* is the one-step
engine with feasibility rule "O-steps are permitted only from
parent labels == 2 (mod 9)", constant weights.

**1. M* is a member of the class as delimited.** The rule is a
predicate on a walk's edge types and its raw table labels --
exactly what clause (a) of the frozen definition permits ("any
feasibility rule expressible as a predicate on the walk's
edge-type sequence and its table labels"). The weights are
constant, hence trivially of kind (b) with sign-symmetric inputs.
Nothing signed, no floor, no integer value data is read; the
frozen scope sentence (which excludes engines reading the signed
term against integer value data) does not exclude it. Membership
holds by the definition's own words.

**2. rho*(M*, +1) = 2^(1/6) exactly.** At eps = +1 the live labels
of the underlying table are {2, 8}; the rule keeps only 2 (with
determined class 1 and lift trio {1, 4, 7}), so the system is
F(u)(a) = u(2a) for a != 2 and F(u)(2) = u(4) + min(u(1), u(4),
u(7)).

*Floor (any rational r > 0 with r^6 <= 2).* Take u along the
doubling cycle from 4: u(4) = 1, u(8) = r, u(7) = r^2, u(5) = r^3,
u(1) = r^4, u(2) = r^5. At every a != 2 the constraint
u(2a) >= r u(a) holds with equality by construction; at 2, for
r >= 1, F(u)(2) = u(4) + min(r^4, 1, r^2) = 1 + 1 = 2 >= r u(2) =
r^6 iff r^6 <= 2, and for 0 < r < 1 the min is r^4 and
F(u)(2) = 1 + r^4 > 1 > r^6. So every rational r > 0 with
r^6 <= 2 is a certified floor: rho*(M*, +1) >= 2^(1/6).

*Ceiling (any rational s with s^6 >= 2).* A selection picks one
lift of 2's trio (any one certifies a ceiling); take sigma(2) = 4 and
v = the same geometric vector at parameter s. Then
(M_sigma v)(a) = v(2a) = s v(a) for a != 2, and (M_sigma v)(2) =
v(4) + v(4) = 2 <= s v(2) = s^6 iff s^6 >= 2. So every rational
s with s^6 >= 2 is a certified ceiling (the selected component
dominates the min): rho*(M*, +1) <= 2^(1/6). Between the
parametric families, rho*(M*, +1) = 2^(1/6) (float shadow
1.122462048...). The convenient certified pair: r = 28/25
(28^6 = 481890304 < 2 * 25^6 = 488281250) and s = 9/8
(9^6 = 531441 > 2 * 8^6 = 524288).

**3. rho*(M*, -1) = 1 exactly.** The (-1)-live labels of the
underlying table are {1, 7} (the congruence a == 1 mod 3 gives
candidates {1, 4, 7}; the unit clause kills 4). Both are denied by
M*'s rule ({1, 7} is disjoint from {a == 2 mod 9}), so M* at
eps = -1 has NO O-edge and the system is pure doubling,
F(u)(a) = u(2a). Multiplying the six inequalities
u(2a) >= rho u(a) around the 6-cycle gives rho^6 <= 1, so
rho <= 1; and u == 1 is feasible at rho = 1. Hence
rho*(M*, -1) = 1.

**4. The certified gap.** rho*(M*, +1) - rho*(M*, -1) =
2^(1/6) - 1 >= 28/25 - 1 = 3/25 > 0, the last step certified by
the bigint comparison (28/25)^6 < 2 of step 2. A certified-rate
sign dependence INSIDE the class as delimited: leg (iii) is false.

**5. Weight robustness (the break is not a weight artifact).**
Give M*'s O-step any real weight w (the E-weight stays 1):
F_w(u)(2) = u(4) + w min(u(1), u(4), u(7)). At eps = +1 with the
step-2 floor vector at r = 11/10: the a != 2 constraints are
unchanged, and at 2, 1 + w >= r^6 = 1771561/1000000 holds for
every w >= 78/100 (exact comparison at the endpoint; F_w is
monotone in w, so the floor extends to all w in [78/100, 1]). At
eps = -1 the rule still denies every live label REGARDLESS of w,
so the rate is exactly 1. The gap 11/10 - 1 = 1/10 survives every
real weight in [78/100, 1] -- in particular the class's
sign-symmetric-weights clause cannot repair leg (iii): the failure
lives in the feasibility rule, not the weights.

**6. The false step, localized.** The frozen proof of (iii)
argued: nu induces an edge-type-preserving bijection of walks (true
-- this is [[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]]
(i)), and "a feasibility predicate of kind (a) evaluates
identically on corresponding walks (it reads only the edge-type
sequence and table labels, which correspond under nu)". The
parenthesis is the error: corresponding walks carry nu-image
labels, not equal labels, so a predicate reading raw label values
need not agree across the bijection. Witness inside M*: the
length-one O-walk from label 2 is permitted at eps = +1; its
nu-image is the O-walk from label 7 = nu(2), structurally present
at eps = -1 (7 is (-1)-live) but denied by the rule (7 != 2
mod 9). One named walk breaks the transport, and steps 2-4 price
the break. The argument is sound exactly when the predicate's
truth set is nu-stable -- which is the membership clause of the
repaired class
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]], where
M* reappears as the sharpness witness showing the clause is not
removable.
