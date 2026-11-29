---
name: theory/models_computation/L11184_positive_integer_profile_control
title: "A positive-integer source with the quadratic valuation profile"
desc: "Positive deposits can match both local source valuations while summing 2-adically to one fixed positive ordinary original."
tags: []
sources: []
id: L11184
statement: |
  For every binary tape epsilon, put E_k=sum_(i=0..k)epsilon_i,
  a_k=10binom(k,2)+38k+E_k and b_k=8binom(k,2)+30k+E_k+15.
  There are positive integers N_k, prime to 6, with
  N_k<2^(10k+42), such that f_k*=2^a_k*N_k/3^b_k has 2-adic
  sum S*=-(27M*+35)/(2^11/3^7), where M*=1895 if epsilon_0=0
  and M*=8039 otherwise. For every k, the tail starting at k
  has valuation a_k. The real series of these same positive
  rational deposits converges. The sequence h_k*=f_k*/q^binom(k,2),
  q=2^10/3^8, has exactly v2(h_k*)=38k+E_k and
  v3(h_k*)=-30k-E_k-15 and grows at most exponentially in real
  absolute value. Thus those valuation, denominator and growth
  conditions do not exclude a positive ordinary integer original.
status: proved
tier: 0
lean: Collatz.L11184.claim
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# A positive-integer source with the quadratic valuation profile

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11184_positive_integer_profile_control/_proof|_proof]]: Six consecutive lifts suffice to enforce the next binary tail valuation and exclude a ternary factor.

***

**Standing.** Author-recorded, tier 0. The [inductive proof](_proof.md)
fixes M* once, before choosing any deposit. It does not splice finite
sources or use a varying positive lift. The declaration named in the
`lean:` field, `Collatz.L11184.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded.

**Scope.** The sequence has the valuations used by
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the quadratic conductor argument]]
and the denominator and real-growth inputs used by
[[theory/models_computation/L11179_rectangular_weighted_height/_index|the rectangular height argument]].
It does not have the actual numerator
(7*2^(5k+28)-51*3^(3k+15))/5. Therefore it is a control for
profile-only upgrades, not a refutation of
[[theory/models_computation/L11182_quadratic_odd_coset_height/_index|the source-specific odd-height problem]].

The common-root operation also applies to this control. A retained
quotient has primitive pair (1,-1895), hence vanishes at its actual
fixed positive original; see the
[[research/models_computation/source_arithmetic_tools/mahler/contact|source-value obstruction]].

**How to verify.** Read the induction and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part profiles
```

Finite checks verify 120 terms on each of four tapes. The induction,
not the finite checks, proves the infinite equality.

## Roadmap

The control is constructed. A successful source-value argument must
use arithmetic beyond this common profile, for example the actual
numerator recurrence together with a paid height constraint.
