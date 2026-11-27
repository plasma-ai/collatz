---
name: theory/models_computation/pair_trace/L7750_tight_word_integer_renewal
desc: "Unique tight-word factorization gives an exact renewal on the original positive integer, with its congruence selector retained."
tags: []
sources: []
id: L7750
statement: |
  For the shortcut map T, put lambda_u(m)=3^o_u(m)/2^u, where o_u
  counts odd inputs before u, sigma(m)=min{u>=1:lambda_u(m)<1}
  with infinity for the empty set,
  a_m(H)=1_{sigma(m)>H}, and J(m)={u>=1:lambda_u(m)>1 and
  lambda_u(m)<lambda_v(m) for every 1<=v<u}. A word is tight if
  its terminal coefficient kappa is in (1,3/2] and each nonempty
  proper prefix coefficient is greater than kappa. Every finite word
  all of whose nonempty prefix coefficients exceed one has a unique
  factorization into tight words. For every positive integer m and integer H>=0,
  a_m(H)=1_{H=0}+sum_{u in J(m),u<=H} a_{T^u(m)}(H-u).
  Consequently sigma(m)=1+sum_{u in J(m)} sigma(T^u(m)), allowing infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# theory/models_computation/pair_trace/L7750_tight_word_integer_renewal

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7750_tight_word_integer_renewal/_proof|_proof]]: Future prefix minima factor positive words and preserve every ordinary-integer congruence in the renewal.

***

The factorization is ordered by future prefix minima. It is not a stopping
time under the source measure. Its arithmetic operator has the exact selector
$1_{m\equiv-P_w^{-1}B_w\pmod {2^{|w|}}}$; replacing this by its fair mass is
an additional, unproved step.

## Verification

Author-recorded, tier 0. The [proof](_proof.md) includes the fair generating
function and the full character expansion of the selector.
The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|finite evidence]]
checks tight counts independently through length 15 and the actual-source
renewal through the coefficient dips of the five specified fixed starts.

## Roadmap

The stated identities are proved at author standing.
[[theory/models_computation/pair_trace/L7751_negative_carry_potential/_index|L7751 constructs an explicit potential for this kernel]];
its critical finiteness is left open in the
[[research/spine_potential/fixed_source_phase_discrepancy/_index|fixed-source discrepancy argument]].
