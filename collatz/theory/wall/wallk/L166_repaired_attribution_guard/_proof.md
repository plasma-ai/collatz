---
name: theory/wall/wallk/L166_repaired_attribution_guard/_proof
title: Proof of L166 (the repaired attribution guard)
desc: |
  Proof of L166: the atom classification behind the class D'_k,
  the semantic nu-equivariance clause, the walk-identification
  proof that every member certifies rho*(+1) = rho*(-1), and the
  sharpness quartet (M* out with the 3/25 gap, t = 2 pin out with
  disjoint rates, t = 1 pin and symmetrized M* in with equal
  rates).
tags: []
sources: []
created: 2026-07-23T22:19:27Z
updated: 2026-07-23T22:19:27Z
---

# Proof of L166 (the repaired attribution guard)

***

Setting as in
[[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|L144]]: for
k >= 2 and eps in {+1, -1}, the level-k one-step ancestry engine
E_k(eps) lives on the unit labels a mod 3^k, with E-edges a -> 2a mod
3^k and, at each eps-live label (a == 2 eps mod 3 with unit determined
class c = (2a - eps)/3 mod 3^(k-1)), an O-edge whose target is
adversarial among the lift trio {c + t 3^(k-1) : t = 0, 1, 2}. The
negation gauge is nu(a) = -a mod 3^k;
[[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]] proves it is an
isomorphism of the signed table graphs -- units to units, E-edges to
E-edges, eps-live to (-eps)-live, lift trios onto lift trios, acting
on canonical lift indices by t -> 2 - t.

## Atom classification

Everything a level-k engine can read decomposes into two kinds of
atoms.

- **Sign-blind atoms**: the edge-type sequence of a walk (its E/O
  positions), walk length, window position, the unordered lift trio
  as a set-valued object (nu maps trios onto trios), and any weight
  or bound invariant under eps <-> -eps (e.g. |additive term| <= 1/3).
- **Oriented-capable atoms**: raw table labels (nu acts a -> -a) and
  canonical lift indices (nu acts t -> 2 - t; t = 1 is the unique
  fixed index). A predicate built from these is oriented unless its
  truth set is nu-stable.

The definitional principle -- the mathematical lesson of the M*
refutation recorded on
[[theory/wall/wallk/L145_engine_sign_blindness/_index|L145]] -- is that a
class guard must constrain the ACTION of the gauge on every reading
surface (feasibility, weights, labels), never the syntax of the rule:
M* is syntactically eps-free and semantically sign-reading.

## The class D'_k

Fix k >= 2. A counting format M is a **nu-equivariant value-free
level-k transfer engine** (M in D'_k) when its certificates are
determined by exactly two data:

- **(a') Path structure with equivariant feasibility.** Finite walks
  in the table graph of E_k(eps) (multi-step and windowed formats
  allowed), with a feasibility rule Phi = (Phi_{+1}, Phi_{-1}) -- a
  predicate on walks per sign -- satisfying, for every walk w of
  E_k(eps): Phi_eps(w) <=> Phi_{-eps}(nu(w)), where nu acts
  vertex-wise, carries E-edges to E-edges and O-edges to O-edges, and
  acts on canonical lift indices by t -> 2 - t. The clause is
  semantic: it constrains the pair of truth sets under the gauge
  action, not the rule's spelling. A member presented by a single
  sign-uniform rule text (the same predicate applied at both signs)
  is in D'_k iff that rule's truth set -- the set of WALKS satisfying
  the predicate; for label rules, the label set restricted to live
  O-sources -- is nu-stable. Dead labels are boundary noise: at
  k = 2 the label set {2, 7, 5} is nu-unstable as a raw set, but 5
  is dead at both signs, so the walk truth set equals the {2, 7}
  member's and the rule is in D'_2.
- **(b) Weights.** Any assignment to walks factoring through the
  walk's edge-type sequence together with sign-symmetric size-law
  inputs, applied as a single sign-independent assignment --
  equivalently w(W(w)) = w(w) for the induced walk bijection W. A
  sign-INDEXED pair of assignments, each individually
  edge-type-factoring, is not a member datum: w_{+1} = 2^{#O},
  w_{-1} = 1 would break the identification below exactly the way
  M* breaks feasibility.

Named exclusions, each with its gap witness in the sharpness section:
raw-label pins (M*'s rule "O-steps only from parent labels == 2 mod
9" has nu-image rule "labels == 7 mod 9", a different truth set) and
the lift-index pins t = 0 and t = 2 (each is the other's nu-image).
Named admissions: label-free rules (trivially equivariant), the t = 1
lift-pin (nu-fixed index), and nu-symmetrized label rules such as
"labels == 2 or 7 mod 9" -- label-reading, yet in D'_k.

## Theorem

Every member M of D'_k certifies the same optimal rate at both signs:
rho*(M, +1) = rho*(M, -1), for all k >= 2. Consequently a
certified-exponent difference between two D'_k members is
attributable to the format difference alone; the sign of the additive
term contributes exactly 0 to any exponent certified inside D'_k.

**Proof.** By
[[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]](i), nu is an
isomorphism of the underlying table graphs of E_k(eps) and E_k(-eps).
Hence nu induces a bijection W of finite walks, preserving edge-type
sequences and carrying lift index t to 2 - t. Let u > 0 certify rate
rho for (M, eps): every Phi_eps-permitted walk constraint holds with
the member's weights. Set u' := u o nu. Take any
Phi_{-eps}-permitted walk w' of E_k(-eps). Its preimage W^{-1}(w')
is Phi_eps-permitted by the equivariance clause (applied at nu, an
involution). The weights agree on w' and W^{-1}(w'), because they
factor through the edge-type sequence -- preserved by W -- and
through sign-symmetric size inputs -- equal at eps and -eps by
definition. The vertex values of u' along w' equal those of u along
W^{-1}(w'). So every constraint of the (M, -eps) system at rate rho
holds for u': the two constraint systems are IDENTIFIED, not merely
dominated. Since nu is an involution, feasibility transports both
ways, and the optimal rates coincide. QED

The predecessor's refuted guard
([[theory/wall/wallk/L145_engine_sign_blindness/_index|L145]] as stated)
silently used exactly this walk identification; M* broke it at the
"permitted walk" transport step. The clause makes that step a
hypothesis, and the refutation shows the hypothesis is not removable:
the theorem is tight at its hypothesis.

## Sharpness

All brackets are exact rationals at k = 2; the machine evidence
verifies every one certificate by certificate.

1. **M* is not in D'_2, and the theorem fails without the clause.**
   The length-1 O-walk from label 2 is Phi_{+1}-permitted; its
   nu-image is the O-walk from label 7 = nu(2), not
   Phi_{-1}-permitted under M*'s sign-uniform rule -- equivariance
   fails on a single named walk. M*'s certified rates are
   rho*(M*, +1) = 2^(1/6) exactly and rho*(M*, -1) = 1 exactly
   (bracket [28061/25000, 112247/100000] straddling 2^(1/6) on the
   +1 side, the zero-O-edge doubling cycle on the -1 side), so the
   sign gap is 2^(1/6) - 1 >= 3/25
   ([[theory/wall/wallk/L145_engine_sign_blindness/_index|L145]]).
2. **The t = 2 lift-pin is not in D'_2.** Its nu-image is the t = 0
   pin (a different truth set): the nu-relabeling of the
   t = 2-pinned sign-(+1) system is exactly the t = 0-pinned
   sign-(-1) system. The pin realizes disjoint per-sign certified
   rates, [1338350132, 1338350133]/10^9 at +1 versus
   [1403602124, 1403602125]/10^9 at -1 -- and, as the identification
   predicts, the t = 2 rate at -1 equals the t = 0 rate at +1 and
   vice versa. The t = 1 pin IS in D'_2 (t = 1 is the unique
   nu-fixed lift index): its two signed systems are nu-identified
   structurally (checked at k = 2 and k = 3), with equal certified
   brackets [1288540586, 1288540587]/10^9 at both signs.
3. **The symmetrized M* is in D'_2 -- the semantic point.** The rule
   "O-steps only from parent labels == 2 or 7 (mod 9)" is
   label-READING with nu-stable truth set; its two signed systems
   are nu-identified, with equal certified brackets
   [28061/25000, 112247/100000] at both signs, straddling 2^(1/6)
   exactly (28061^6 < 2 * 25000^6 and 112247^6 > 2 * 100000^6) --
   the same value as M*'s +1 side: the symmetrization restores to
   the minus side exactly what M* withheld from it. So D'_k is
   strictly larger than the label-free subclass; the clause is not
   label-freeness. The clause is not vacuous at k = 3 either: the
   symmetrized label rule {2, 25} mod 27 (nu(2) = 25) is a
   label-reading member of D'_3 with nu-identified signed systems.

## What would kill this claim

- A member of D'_k as defined with certified UNEQUAL rates would
  refute the theorem; the proof's one load-bearing step is the walk
  identification -- attack there.
- A demonstration that the equivariance clause is vacuous at some k
  (only label-free members) -- refuted at k = 2 and k = 3 by the
  symmetrized members above.
- An engine of genuine program interest provably outside D'_3 would not falsify
  the theorem but would void its applicability to that engine; per-engine
  membership is a hypothesis, never inherited (see the
  [[research/wall/wallk/repaired_attribution_guard_l166/doors/d3_membership/_index|d3_membership]]
  door).
