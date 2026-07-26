---
name: wall/wallk/L166_repaired_attribution_guard
desc: |
  L166 (repaired attribution guard): D'_k = value-free level-k
  transfer engines with SEMANTICALLY nu-equivariant feasibility
  (Phi_eps(w) <=> Phi_{-eps}(nu(w)) on walks). Theorem: every D'_k
  member certifies rho*(+1) = rho*(-1), all k >= 2 -- certified
  exponent differences inside the class are format; sign
  contributes exactly 0. Sharp both ways: M* and the t = 2
  lift-pin sit outside with certified sign gaps; the symmetrized
  M* sits inside with equal rates. Proved; map: backward C
  ancestry format.
tags: []
sources: []
id: L166
statement: |
  Setting as in L144/L182: for k >= 2 and eps in {+1, -1}, E_k(eps)
  is the level-k one-step ancestry engine on unit labels a mod 3^k
  (counting format reading backward 3n+eps ancestry of the charter
  map C; the shared tools package fixes the map definitions), with
  negation gauge nu(a) = -a mod 3^k acting on canonical lift
  indices by t -> 2 - t (L182). DEFINITION: a counting format M is
  a nu-equivariant value-free level-k transfer engine (M in D'_k)
  when its certificates are determined by exactly two data.
  (a') PATH STRUCTURE WITH EQUIVARIANT FEASIBILITY: finite walks in
  the table graph of E_k(eps) (multi-step and windowed formats
  allowed), with a feasibility rule Phi = (Phi_{+1}, Phi_{-1})
  satisfying the SEMANTIC nu-equivariance clause: for every walk w,
  Phi_eps(w) <=> Phi_{-eps}(nu(w)), where nu acts vertex-wise. The
  clause constrains the truth sets under the gauge action, never
  the rule's spelling: a member presented by one sign-uniform rule
  text is in D'_k iff that rule's WALK truth set is nu-stable (for
  label-reading rules, the label set restricted to the LIVE
  O-sources -- dead labels are boundary noise).
  (b) WEIGHTS: a single sign-independent assignment to walks
  factoring through the edge-type sequence together with
  sign-symmetric size-law inputs (a sign-indexed pair of
  assignments is not a member datum).
  THEOREM: every member M of D'_k certifies the same optimal rate
  at both signs, rho*(M, +1) = rho*(M, -1), for all k >= 2.
  CONSEQUENCE: a certified-exponent difference between two D'_k
  members is attributable to the format difference alone; the sign
  of the additive term contributes exactly 0 to any exponent
  certified inside D'_k.
  SHARPNESS (all brackets exact rationals, k = 2): (1) M* ("O-steps
  only from parent labels == 2 mod 9") is NOT in D'_2 -- its truth
  set {2} has nu-image {7}, a different set, and it realizes the
  certified sign gap rho*(M*, +1) - rho*(M*, -1) = 2^(1/6) - 1
  >= 3/25 (L145) -- so the equivariance clause is not removable.
  (2) The t = 2 lift-pin is NOT in D'_2 -- its nu-image is the
  t = 0 pin -- and realizes disjoint per-sign certified rates:
  [1338350132, 1338350133]/10^9 at +1 versus
  [1403602124, 1403602125]/10^9 at -1. (3) The t = 1 lift-pin IS
  in D'_2 (t = 1 is the unique nu-fixed lift index), with equal
  certified brackets [1288540586, 1288540587]/10^9 at both signs.
  (4) The nu-SYMMETRIZED M* ("O-steps only from parent labels == 2
  or 7 mod 9") IS in D'_2 although label-reading, with equal
  certified brackets [28061/25000, 112247/100000] at both signs,
  straddling the exact common value 2^(1/6): D'_k is strictly
  larger than the label-free subclass [map: counting format on
  unit labels mod 3^k, backward 3n+eps ancestry of the charter
  map C; no integer orbits are read]
status: proved
tier: 0
depends_on:
  - L145
  - L182
created: 2026-07-23T22:25:00Z
updated: 2026-07-23T22:20:20Z
---

# wall/wallk/L166_repaired_attribution_guard

[[wall/wallk/_index|..]]

[[wall/wallk/L166_repaired_attribution_guard/_proof|_proof]]: Proof of L166: the
atom classification behind the class D'_k, the semantic nu-equivariance clause,
the walk-identification proof that every member certifies rho*(+1) = rho*(-1),
and the sharpness quartet (M* out with the 3/25 gap, t = 2 pin out with disjoint
rates, t = 1 pin and symmetrized M* in with equal rates).

[[wall/wallk/L166_repaired_attribution_guard/doors/_index|doors/]]: Doors of
L166: the open per-engine D'_3 membership door -- whether any concrete engine of
program interest (in particular the windowed level-3 engine) satisfies the
nu-equivariance clause is a hypothesis, never inherited.

[[wall/wallk/L166_repaired_attribution_guard/evidence/_index|evidence/]]:
Machine evidence for L166: the sharpness quartet exact -- M*'s non-equivariance
witness, bracket, and 3/25 gap; the lift-pins' nu-image structure with disjoint
(t = 2) and identical (t = 1) per-sign certified brackets; the symmetrized M*'s
identified systems, equal brackets, and 2^(1/6) straddle -- plus the dead-label
boundary and k = 3 non-vacuousness. Quick ~0.05 s; full ~0.1 s.

***

**Significance.** The class theorem that pins where genuine
sign-consumption must happen. The refuted guard of
[[wall/wallk/L145_engine_sign_blindness/_index|L145]] quantified over
a class whose feasibility clause was syntactic ("the rule text does
not mention eps") -- and M* showed that a syntactically eps-free rule
can read the sign semantically through the labels. This claim is the
repair: membership constrains the ACTION of the gauge on every reading
surface -- feasibility truth sets, weights, labels -- never the
spelling of the rule. Within the repaired class the attribution
statement is exact: certified exponent differences are format effects,
and the sign of the additive term contributes exactly 0. The class
boundary is sharp in both directions, exhibited by engines a hair
outside (M*, the t = 2 lift-pin) that realize certified sign gaps, and
an engine inside (the symmetrized M*) that reads labels yet certifies
equal rates. Together with the level ladder of
[[wall/wallk/L144_ancestry_rate_recomputation/_index|L144]] this
closes the one-step stratum's account of the "sign contribution":
whatever a fixed-level counting engine certifies differently across
signs, it does so by reading oriented atoms -- and then it is outside
D'_k.

**Conventions.** Tables, rates, and the gauge as on
[[wall/wallk/L144_ancestry_rate_recomputation/_index|L144]] and
[[wall/wallk/L182_engine_gauge_transport/_index|L182]]; the format
reads no integer orbits. Atoms of the walk surface classify as
sign-blind (edge-type sequences, walk length, window position,
unordered lift trios as sets, any eps-symmetric weight or bound) or
oriented-capable (raw labels, on which nu acts a -> -a; canonical lift
indices, on which nu acts t -> 2 - t with t = 1 the unique fixed
index). A predicate built from oriented-capable atoms is admissible
exactly when its truth set is nu-stable -- the clause is semantic, and
membership of a sign-uniform rule text is decided on its truth set
restricted to live O-sources (at k = 2 the label set {2, 7, 5} defines
the same member as {2, 7}: the label 5 is dead at both signs).

**Scope.** The theorem quantifies over certificates produced inside D'_k at a
fixed level k. It does not assert that any concrete engine of interest is a
member: per-engine membership is a hypothesis to be established engine by
engine, never inherited from the class words (see the
[[wall/wallk/L166_repaired_attribution_guard/doors/d3_membership/_index|d3_membership]]
door for the windowed level-3 engine). It also says nothing about
level-unbounded composition, the open door of
[[wall/wallk/L144_ancestry_rate_recomputation/_index|L144]].

**Area frame.** [[wall/_index|The wall chapter's level-k engine
wall stands on this claim as its brick: within the semantically
nu-equivariant class, certified exponent differences are format,
never sign — sign contributes exactly zero — and the sharpness
quartet marks the class boundary the chapter calls semantic, not
syntactic]].

**Standing.** Proved (see [_proof.md](_proof.md)); the proof consumes
the gauge isomorphism of
[[wall/wallk/L182_engine_gauge_transport/_index|L182]] and is a walk
identification: nu induces a bijection of permitted walks preserving
edge-type sequences and weights, so the two signed constraint systems
of a member are identified, not merely dominated. The machine evidence
checks the sharpness quartet exactly -- M*'s named non-equivariance
witness and gap, the t = 2 pin's nu-image and disjoint per-sign
brackets, the t = 1 pin's structural sign-identification (k = 2 and
k = 3) and equal brackets, the symmetrized M*'s nu-stable truth set,
identified systems, equal brackets, and 2^(1/6) straddle -- plus the
dead-label boundary case and a k = 3 symmetrized member ({2, 25} mod
27), so the clause is not vacuous at k = 3 either. Evidence green in
quick and default modes, exact arithmetic in every certificate.

## Roadmap

- [x] Proved: the class theorem (every D'_k member certifies
  rho*(+1) = rho*(-1), all k >= 2) by walk identification through
  L182's gauge isomorphism, with the four-part sharpness exhibit
  (see [_proof.md](_proof.md)). Tier 0 (author-recorded).
- [x] Evidence green in quick and default modes: the sharpness
  quartet exact, the dead-label boundary, and k = 3
  non-vacuousness.
- [ ]
  [[wall/wallk/L166_repaired_attribution_guard/doors/d3_membership/_index|d3_membership]]
  (open): per-engine D'_3 membership -- in particular whether the windowed
  level-3 engine is a member; a hypothesis engine by engine, never inherited.
- [ ] The theorem says nothing about level-unbounded composition
  (L144's door carries that regime).

**Next:** 1. Build the windowed engine's membership certificate:
express its feasibility rule as a predicate on walks, check the
truth set nu-stable exactly, and exhibit the weights as
edge-type-factoring and sign-symmetric -- the door names the
favorable evidence shape. 2. Failing that, prove the engine outside
D'_3, which pins its sign-reading to a named oriented atom --
progress of a different kind. 3. Any attack on the theorem itself
lands on the walk identification or nowhere; keep candidate
"members with unequal rates" triaged against the semantic clause
first.
