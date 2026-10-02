---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/gamma_fixed_point_quantization
desc: |
  Open lead: the Bezout generator's cyclic action Gamma = <g> on
  Z/N quantizes hit counts at the distinguished phase 0 — counts on
  free equations are Gamma-orbit-constant with |Gamma| dividing F(0),
  and the closure-word fiber at 0 is rotation-invariant with A
  dividing the admissible hit count. Exact lemma survived toy
  exhaustion; the dihedral (reversal) upgrade is killed by an exact
  twin witness. Upgrade path: a phase-specific upper bound beating the
  quantum.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T15:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/gamma_fixed_point_quantization

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/gamma_fixed_point_quantization/evidence/_index|evidence/]]: The quantization probes: probe.py exhausts free-count and
closure-fiber quantization at forward (5,8), (8,13) and twin (7,11);
symmetry_deepening.py kills the dihedral upgrade with the exact
(7,11) reversal witness. Exit 0 = green.

***

**Status: open.** Tier-0 throughout; tiers cited are read live from
`collatz/lemmas.md`. The observation: the corner scan read as orbit
geometry — with coprime (K, A), N = |2^A - 3^K|, and the Bezout
generator g = 2^x 3^y (mod N) for Kx + Ay = 1, the cyclic group
Gamma = <g> acts on targets, and the distinguished phase 0 is its
unique multiplicatively rigid point.

## The lemma-shaped statement (evidence/formulation.md, with proof-level deductions)

If G_d = gcd(N, 2^d - 1, 3^d - 1) = 1 for every 1 <= d <= D, then:
(i) g^d - 1 is a unit mod N through D, so 0 is the unique fixed target
and every nonzero target has Gamma-orbit longer than D; (ii) for every
fixed signed free equation over Gamma, the count F(t) is constant on
Gamma-orbits and |Gamma| divides F(0); (iii) the L2 closure-word fiber
at 0 (L2 tier 1, the cycle-equation carrier) is rotation-invariant,
and since gcd(K, A) = 1 every weight-K word has full period A, so A
divides the admissible hit count. The elementary group-action proof is
recorded in the formulation; the toys corroborate rather than prove.

## Probe record (evidence/, re-run from this location)

Exact enumeration at forward (5,8), (8,13) and twin (7,11)
(`evidence/probe.py`, `evidence/assets/fixed_point_census.json`): in all six free-count
tests F(gt) = F(t) for every target and F(0) mod |Gamma| = 0; the unit
prefix agrees exactly with the succinct G_d test (11 at (5,8), 5 at
(8,13) — the live small-order stratum — and beyond the bound 30 at the
twin). The inhabited twin realizes the nonzero branch honestly: exactly
11 words in one full rotation orbit. The deepening pass
(`evidence/symmetry_deepening.py`, `evidence/deepening.md`) kills the
natural dihedral upgrade with an exact witness: at twin (7,11) the
closing word 00011110111 has carry 18904 = 136*139 while its reversal
has carry 2579 = 77 (mod 139) — reversal does not preserve closure, and
rotation-invariance means no rotation repairs it. Rotations remain the
only exhibited admissible symmetry; an enriched non-word-level symmetry
is not ruled out, but none was constructed.

## What would upgrade it

Composed with the recorded corner scan (the small_order_strata_sieve
route's G_d = 1 through 100000), the quantization buys the exact
dichotomies F(0) = 0 or F(0) > 100000, and N_adm(0) = 0 or
N_adm(0) >= A — it does not select zero. The upgrade is a
phase-specific UPPER bound at 0 that beats the quantum: L371's T = F
window (tier 0) is the named carrier for such a bound, and L2 carries
the closure-word fiber. A proved upper bound below |Gamma| (or below A
on the admissible fiber) at the corner would convert the quantization
into an exclusion — that composition is the concrete open question.

## Lens, twin, fences

Consumes the distinguished phase 0 by construction (the fixed point of
the multiplicative action — not a magnitude summary), passing the
relative_phase_wall pre-filter; it does not distinguish signs, and the
twin answer is honestly positive (recorded above) — the sign must enter
through the separate upper bound, whose named site is L371's window.
Works at the full modulus N with no divisor named (fixed-conductor
respected), no expected count (counting-saturation respected), no real
relaxation or local-profile inference (L5/L118/L167 respected, tier 0).
Not a carry form (carry-collapse pre-filter not applicable); creates no
cover (cover-pricing not engaged).
