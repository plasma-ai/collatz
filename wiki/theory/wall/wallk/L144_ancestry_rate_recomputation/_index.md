---
name: theory/wall/wallk/L144_ancestry_rate_recomputation
desc: |
  L144 (ancestry-rate recomputation): the level-k one-step ancestry
  engine (counting format on unit labels mod 3^k, backward 3n+eps),
  k = 2..5, both signs: tables derived independently per sign,
  two-sided exact-rational Perron brackets pin IDENTICAL per-sign
  rates at every level; gamma_3 in (0.3868, 0.3869); the ladder
  rises strictly yet sits below the windowed 7/16 at every computed
  level. At fixed level, a windowed exponent surplus is format,
  never sign. Proved; map: backward C ancestry format.
tags: []
sources: []
id: L144
statement: |
  Fix k >= 2 and eps in {+1, -1}. The level-k one-step ancestry
  engine E_k(eps) is the counting format on unit labels a mod 3^k
  whose edges read backward 3n+eps ancestry of the charter map C
  (the shared tools package fixes the map definitions; the engine
  reads NO integer orbits -- only congruence tables): every label a
  has an E-edge to 2a mod 3^k; a has an O-edge iff a == 2 eps
  (mod 3) and the determined class c = (2a - eps)/3 mod 3^(k-1) is
  itself a unit (labels failing the unit clause have no O-edge:
  their odd-ancestry subtree leaves the unit tower), and the
  O-target is adversarial among the three lifts
  {c + t 3^(k-1) : t = 0, 1, 2}. The engine's certified rate is
  rho*(k, eps) = max { rho : exists u > 0 with u(2a) + [a live]
  min over the lift trio of u >= rho u(a) for all units a }, and
  gamma_k(eps) = log2 rho*(k, eps) is its certified one-step
  counting exponent. Then, with the tables derived independently
  per sign and every bound certified in exact rational arithmetic
  (floor: a positive rational u with F(u) >= r_lo u, by
  Collatz-Wielandt for the concave min-system; ceiling: a valid
  lift selection sigma and positive rational v with
  M_sigma v <= r_hi v):
  (i) PINNED BRACKETS, IDENTICAL PER SIGN: rho*(k, +1) and
  rho*(k, -1) both lie in [1249851588, 1249851590]/10^9 at k = 2,
  [1307498761, 1307498765]/10^9 at k = 3,
  [1321567143, 1321567147]/10^9 at k = 4, and
  [1325820562, 1325820568]/10^9 at k = 5 -- the same pinned
  integers for both signs at every level.
  (ii) LEVEL-3 EXPONENT: gamma_3(+1) and gamma_3(-1) lie in
  (0.3868, 0.3869), certified by the integer power comparisons
  rho_lo^10000 > 2^3868 and rho_hi^10000 < 2^3869 on the pinned
  grid rationals.
  (iii) LADDER: the pinned brackets rise strictly with k
  (pin_hi(k) < pin_lo(k + 1) for k = 2, 3, 4) with rapidly
  shrinking increments (about +0.0651, +0.0154, +0.0046 of
  exponent), and the entire computed ladder sits strictly below
  the windowed format's 7/16 line: rho_hi(5)^16 < 2^7, so
  gamma_5 < 7/16 = 0.4375.
  (iv) SELECTION LANDSCAPE AT LEVEL 3: every lift selection sigma
  has Perron(M_sigma) >= rho*(3, eps), the adversarial minimum is
  attained at the certified bracket of (i), and the friendliest of
  the 729 selections is certified two-sidedly with exponent
  log2 rho in (0.4612, 0.4614): the lift adversary at level 3 is
  worth about 0.074 of exponent -- more than the entire ladder
  gain from level 3 to level 5 (about 0.020).
  Consequently, at every computed fixed level the certified
  one-step rate carries zero sign dependence in its pinned data
  (exact equality rho*(k, +1) = rho*(k, -1) for all k >= 2 is the
  theorem of L182; the identical per-sign pins here are its
  independent per-sign computational confirmation), and any
  certified exponent surplus of a windowed format over the
  one-step ladder is a property of the FORMAT, not of the sign of
  the additive term [map: counting format on unit labels mod 3^k,
  backward 3n+eps ancestry of the charter map C; no integer
  orbits are read]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:38:15Z
---

# theory/wall/wallk/L144_ancestry_rate_recomputation

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L144_ancestry_rate_recomputation/_proof|_proof]]: Proof of L144: the table derivation from the congruence
definition, the two certificate lemmas (Collatz-Wielandt floor
for the concave min-system, selection ceiling for the adversarial
lift), and the reduction of clauses (i)-(iv) to finite
exact-rational checks carried by the evidence.

[[theory/wall/wallk/L144_ancestry_rate_recomputation/evidence/_index|evidence/]]: Machine evidence for L144: tables re-derived per sign from the
congruence definition, exact floor/ceiling Perron certificates
nested in the statement pins at k = 2..5 both signs, gamma power
checks, ladder integers, and the exactly certified 729-selection
landscape at level 3. Quick ~0.2 s; full ~2.5 s.

***

**Significance.** The calibration floor of the engine stratum: it fixes,
in exact certified rationals, what the one-step ancestry format is worth
at levels 2 through 5 -- for both signs at once. The headline consumer
is the attribution question. A windowed level-3 format certifies
exponents in the high 0.43-0.61 range (the recomputation and its
control are the format family's terrain,
[[theory/wall/format/L160_windowed_format_recomputation/_index|L160]] and
[[theory/wall/format/L175_windowed_format_infeasibility/_index|L175]]), and a
surplus of roughly 0.17 of exponent circulated as a candidate sign
contribution. This page kills that attribution at every fixed level:
the one-step rate is pinned to the same integers for eps = +1 and
eps = -1 at k = 2, 3, 4, 5, so no fixed-level one-step engine sees the
sign at all, and the decomposition of the 0.17 lands entirely inside
the windowed format (it separates genuine certificates from the class
engine within one format at one sign -- a budget-tightness magnitude,
not a sign effect; the exact pricing is
[[theory/wall/format/L160_windowed_format_recomputation/_index|L160]]'s delta
reconciliation). The exact equality behind the identical pins is the
theorem of [[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]]; this
page supplies the per-sign computation that the equality survives
independent implementation, with no gauge shortcut anywhere in the
pipeline. What the fixed-level kill cannot reach -- composition
structure across unboundedly many levels -- is recorded as this claim's
open door.

**Conventions.** The engine is a counting FORMAT on congruence tables:
nodes are unit residues mod 3^k, and no integer orbit is consumed
anywhere. The format specification recomputed here is the level-3
phase-engine format of L103, generalized to level k and both signs;
eps = +1 reads backward 3n+1 ancestry (the odd preimage
u = (2a - eps)/3 of a doubled label) and eps = -1 backward 3n-1, both
as ancestry relations of the charter map C and its 3n-1 twin (the
shared tools package fixes the map definitions). The unit clause is
load-bearing: a label a == 2 eps (mod 3) whose determined class c is
divisible by 3 has NO O-edge -- its odd-ancestry subtree exits the unit
tower (at k = 3, eps = +1 these are exactly the labels {5, 14, 23}).
Dropping the clause changes the live set from 6 to 9 classes and the
entire rate landscape with it. Brackets are pinned on the 10^-9 grid:
integers L <= 10^9 r_lo and H >= 10^9 r_hi bracket the exact
certificate rationals, so rho* in [L, H]/10^9 is certified. Displayed
decimals are shadows; the pinned integers are the record.

**Scope.** Everything certified here is a property of the one-step
format at fixed k <= 5. The strictly rising, rapidly flattening ladder
makes the one-step family look bounded well below 7/16, but no limit
is certified -- only the k <= 5 monotone pattern; the level-unbounded
regime is the open door, not a claim. Sign-blindness is asserted here
as pinned data (identical bracket integers per level, each sign
derived and certified separately); the exact equality theorem and its
gauge proof live in
[[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]], and the class
question -- WHICH engines are forced to be sign-blind -- is
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]]'s terrain.
The 7/16 line named in (iii) is the windowed engine's announced
unconditional exponent threshold (L130's terrain); this page consumes
only the number as a comparison line, not the claim.

**Area frame.** [[theory/wall/_index|The wall chapter's level-k engine
wall cites this claim as its certificate-grade corroboration: the
per-sign recomputation pins identical rate brackets at every
computed level with no gauge shortcut, so a windowed exponent
surplus at fixed level is format, never sign — per-level values
are infrastructure under the chapter's grading]].

**Standing.** Proved (see [_proof.md](_proof.md)): the two certificate
lemmas reduce every clause to finite exact-rational checks, which the
machine evidence re-derives and re-runs from scratch -- tables from the
congruence definition per sign, floor and ceiling certificates, grid
pins, the gamma_3 and gamma_5 power comparisons, the strict-rise
integers, and the exact two-sided certification of the friendliest
level-3 selection. Evidence green in quick and default modes, exact
arithmetic in every check; floats appear only in the searches that
produce candidate vectors, never in a check. On 2026-10-07 Lemma 1's
closing parenthesis on the proof page was corrected from "so the max
is well-defined" to "so the supremum is finite", since a nonempty set
bounded above need not attain its supremum; every clause uses rho*
only through the supremum bounds of Lemmas 1 and 2.

## Roadmap

- [x] Proved: brackets pinned to identical per-sign integers at
  k = 2..5, gamma_3 in (0.3868, 0.3869), the strict ladder below
  7/16, and the 729-selection landscape at level 3 (see
  [_proof.md](_proof.md)).
- [x] Tier 0 (author-recorded). Evidence green in quick and default
  modes: tables re-derived per sign, exact floor/ceiling Perron
  certificates, grid pins, power comparisons -- exact arithmetic in
  every check.
- [x] The fixed-level sign attribution is killed: the 0.17 surplus
  decomposes entirely inside the windowed format (L160's delta
  reconciliation), with no fixed-level one-step engine seeing the
  sign.
- [ ]
  [[research/wall/wallk/ancestry_rate_recomputation_l144/doors/level_unbounded_composition/_index|level_unbounded_composition]]
  (open): the composition regime across unboundedly many levels, which no
  fixed-level bracket constrains.
- [ ] No limit for the ladder is certified -- only the k <= 5
  monotone pattern; the level-unbounded regime is a door, not a
  claim.

**Next:** 1. Push the door in the transport direction: the gauge
nu(a) = -a mod 3^k is compatible across levels, so a sign-blindness
or ceiling theorem for a delimited class of level-unbounded
compositions has raw material. 2. Or the format direction: exhibit a
concrete level-unbounded format whose certified exponent provably
exceeds every fixed-level one-step value, locating what composition
buys and re-opening the attribution question there. 3. Extend the
pinned ladder past k = 5 if the flattening increments merit another
data point before either theorem is attempted.

## Research

Approaches and exploratory work concerning L144 are collected in
[[research/wall/wallk/ancestry_rate_recomputation_l144/_index|its research collection]].
