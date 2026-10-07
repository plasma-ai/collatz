---
name: theory/wall/wallk/L145_engine_sign_blindness
desc: |
  L145 (engine sign-blindness with frozen attribution guard):
  REFUTED as stated. Legs (i)-(ii) -- the negation gauge and the
  exact rate equality rho*(k, +1) = rho*(k, -1) -- are true and
  stand as L182. Leg (iii), the guard over the syntactically
  delimited value-free engine class, is FALSE: the member M*
  (O-steps only from labels == 2 mod 9, k = 2) has
  rho*(+1) = 2^(1/6) against rho*(-1) = 1, a certified sign gap
  >= 3/25 inside the class. Repair: L166.
tags: []
sources: []
id: L145
statement: |
  Setting as in L144: E_k(eps) the level-k one-step ancestry engine
  on unit labels a mod 3^k (counting format, backward 3n+eps
  ancestry of the charter map C; the shared tools package fixes the
  map definitions), nu(a) = -a mod 3^k the negation gauge,
  rho*(k, eps) the optimal certified rate. The claim, as a
  three-legged conjunction:
  (i) nu carries the eps-tables onto the (-eps)-tables (E-edges to
  E-edges, live sets to live sets, lift trios onto lift trios);
  (ii) rho*(k, +1) = rho*(k, -1) exactly for every k >= 2;
  (iii) ATTRIBUTION GUARD, over the class of "value-free level-k
  transfer engines" -- counting formats whose certificates are
  determined by (a) path structure: finite walks in the table graph
  of E_k(eps), with any feasibility rule expressible as a predicate
  on the walk's edge-type sequence and its table labels
  (multi-step/windowed formats included), and (b) weights factoring
  through the edge-type sequence together with sign-symmetric
  size-law inputs -- every member certifies the same optimal rate at
  eps = +1 and eps = -1, so certified-exponent differences between
  members are attributable to format, never to the sign of the
  additive term.
  THE CONJUNCTION IS REFUTED: leg (iii) is FALSE for the class as
  delimited. Witness M* at k = 2: the one-step engine with
  feasibility rule "O-steps are permitted only from parent labels
  == 2 (mod 9)" and constant weights is a member by the
  definition's own words (the rule is a predicate on edge types and
  raw table labels; nothing signed or value-typed is read), yet its
  certified rates are sign-dependent: rho*(M*, +1) = 2^(1/6)
  exactly (parametric two-sided certificates: for every rational
  r with r^6 <= 2 an explicit positive u has F(u) >= r u, and for
  every rational s with s^6 >= 2 an explicit positive v has
  M_sigma v <= s v for the selection pinning 2's lift to 4), while
  rho*(M*, -1) = 1 exactly (the rule denies every (-1)-live label,
  and doubling on the units mod 9 is a single 6-cycle), so
  rho*(M*, +1) - rho*(M*, -1) = 2^(1/6) - 1 >= 3/25, certified by
  (28/25)^6 < 2. The gap is weight-robust: with any real O-weight
  w in [78/100, 1] the +1 rate keeps an exact floor 11/10 while the
  -1 rate stays exactly 1. Legs (i) and (ii) are TRUE and are
  carried, with their proof, as L182; the guard's repair -- the
  semantic nu-equivariance clause the argument actually needs -- is
  L166 [map: counting format on unit labels mod 3^k, backward
  3n+eps ancestry of the charter map C; no integer orbits are read]
status: refuted
tier: 0
depends_on: [L182]
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:45:14Z
---

# theory/wall/wallk/L145_engine_sign_blindness

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L145_engine_sign_blindness/_refutation|_refutation]]: Refutation of L145 leg (iii) by the class-counterexample M*: the
membership check against the frozen definition, the exact rate
computations (rho*(M*, +1) = 2^(1/6) by parametric two-sided
certificates, rho*(M*, -1) = 1 by the zero-O-edge cycle
argument), the certified gap >= 3/25, the weight-robustness
floor, and the localization of the false proof step.

[[theory/wall/wallk/L145_engine_sign_blindness/evidence/_index|evidence/]]: Machine evidence for the L145 refutation record: the k = 2
tables, the non-equivariance witness, the parametric exact
certificates pinning rho*(M*, +1) = 2^(1/6) and
rho*(M*, -1) = 1, the 3/25 gap, and the weight-robustness
floor. No floats anywhere. Quick and full identical, ~0.05 s.

***

**Significance.** The refutation is the content: this page is the
record of exactly WHERE a class-quantified sign-blindness guard breaks,
and the counterexample M* is the sharpest object in the stratum for
calibrating class definitions. The intended theorem -- "engines that
read no signed data certify sign-free exponents" -- delimited its class
by the syntactic SOURCE of the feasibility rule's inputs ("a predicate
on the walk's edge-type sequence and its table labels"), while the
transport argument needs the semantic INVARIANCE of the rule under the
negation gauge. M* separates the two: its rule is syntactically
eps-free (the same words at both signs, no signed quantity anywhere),
yet its truth set {a == 2 mod 9} is not nu-stable (the gauge image is
{a == 7 mod 9}), and the rate computation shows the mismatch is worth
a certified gap of exactly 2^(1/6) - 1 at k = 2. The load-bearing
false step in the frozen proof is the sentence asserting that a
feasibility predicate of the named kind "evaluates identically on
corresponding walks": corresponding walks carry nu-IMAGE labels, so
the sentence silently upgrades "labels correspond" to "predicates
agree" -- false for every label-reading rule. What survives is
precise: the gauge transport itself (legs (i)-(ii)) is unconditionally
true and stands as
[[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]], and the guard
holds verbatim once membership carries the nu-equivariance clause as a
hypothesis -- the repaired class D'_k of
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]], for which
M* is one half of the sharpness pair.

**Conventions.** Tables, rates, and the gauge as on
[[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|L144]] and
[[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]]. At k = 2 the
units mod 9 are {1, 2, 4, 5, 7, 8}; doubling is the single 6-cycle
1 -> 2 -> 4 -> 8 -> 7 -> 5 -> 1; the (+1)-live labels are {2, 8}
before M*'s rule and exactly {2} after it (8 == 8 mod 9 is denied),
with determined class 1 and lift trio {1, 4, 7}; the (-1)-live labels
are {1, 7}, both denied by the rule. "Certified rate" always means
the optimal rate of the min-system with the engine's feasibility rule
applied, certificates exact as on the claim statement.

**Scope.** The refutation touches leg (iii) as stated -- the
class-quantified guard over the syntactically delimited class --
and nothing else. It does not touch: the gauge transport (legs
(i)-(ii), [[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]]);
label-free engines (for weights factoring through edge types, the two
signed systems are isomorphic weighted graphs under nu -- sign-blind
for any weights, real included); or the repaired guard of
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]], whose
theorem M* cannot reach because M* is not a member of the repaired
class. A consumer wanting any attribution-guard sentence consumes
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]], never this
page.

**Area frame.** [[theory/wall/_index|The wall chapter carries this
refutation as the boundary lesson of its level-k engine wall: the
guard over the syntactically delimited class is false — the
in-class member M* carries a certified sign gap — so the class
boundary the chapter's grading rests on is semantic
nu-equivariance, never syntax, and the repaired guard is the brick
that stands]].

**Standing.** Refuted (see [_refutation.md](_refutation.md) for the full
counterexample; the machine evidence certifies every numeric of the
statement in exact arithmetic -- the truth-set instability, the denied
gauge-image walk, the parametric two-sided certificates pinning
rho*(M*, +1) = 2^(1/6), the zero-O-edge cycle argument pinning
rho*(M*, -1) = 1, the 3/25 gap certificate (28/25)^6 < 2, and the
weight-robustness floor at w = 78/100). A dead end reads like a
textbook: a class delimited by what its rules are ALLOWED TO MENTION
cannot support a gauge-transport proof; the delimitation must
constrain what the rules DO under the gauge action -- semantic
equivariance, exactly the clause
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]] adds, and
by M* the clause is not removable. On 2026-10-07 the refutation's
step-2 floor computation was corrected from min(r^4, 1, r^2) = 1 for
every rational r with r^6 <= 2 to that value for r >= 1, with the
case 0 < r < 1 (min r^4, 1 + r^4 > r^6) argued beside it and the
family stated for r > 0 ([_refutation.md](_refutation.md) step 2); the
conclusion rho*(M*, +1) >= 2^(1/6) is unchanged.

## Roadmap

Closed -- nothing open; the refutation is the content, and every
successor lives elsewhere (the surviving legs as
[[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]], the repaired
guard as
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]]).

- [x] Refuted by the class-counterexample M*, every numeric of the
  statement certified in exact arithmetic (see
  [_refutation.md](_refutation.md)).
- [x] The false proof step is localized; M* stands as one half of
  the sharpness pair for L166's repaired class.
