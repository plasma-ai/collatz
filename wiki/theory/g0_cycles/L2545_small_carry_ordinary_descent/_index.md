---
name: theory/g0_cycles/L2545_small_carry_ordinary_descent
desc: "A changed ordinary positive 3x+1 target in a nonnegative literal convolution with carry span at most nine has strictly smaller maximum."
tags: []
sources: []
id: L2545
statement: |
  Let w be a primitive positive exponent word of length K and sum A
  for a nontrivial positive ordinary accelerated 3x+1 cycle x. Let v
  be a positive exponent word of the same length and sum whose
  literal cycle y is also positive and ordinary. Extend the prefixes
  S,H by increment A every K steps. Suppose B_t>=0 are rational,
  not all zero, for 0<=t<K, and integer periodic carries c_j satisfy
  sigma(j)=j-c_j bijective modulo K and
  sum_t B_t 2^S(j-t)=3^c_j 2^H(j-c_j).
  If max(c_j)-min(c_j)<=9 and v is not a cyclic rotation of w,
  then max(y)<max(x). In particular (primitive odd period, maximum)
  strictly decreases relative to the original source. There is no
  restriction on gcd(K,A) or the coefficient denominators. Actual
  ordinary target integrality is a hypothesis, not a consequence
  asserted from positivity alone.
status: proved
tier: 0
depends_on: [L2542]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:56:55Z
---

# theory/g0_cycles/L2545_small_carry_ordinary_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2545_small_carry_ordinary_descent/_proof|_proof]]: Crossing distances bound the additive error; integer maximum spacing and three forbidden backward residues exclude every possible increase.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) gives the crossing bound and all maximum-residue
exclusions. No independent review or ordinary-source coverage is claimed.

**Dependency roles.**
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|L2542 supplies the convex source average plus finite crossing correction]].
Positivity, unit forcing and ordinary integer maxima are then used
explicitly; conductor preservation on rational sources is insufficient.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py --only carry-height`.
This checks the native control cells, a rational height-increase
counterexample, an ordinary offset-101 counterexample, and an exact
positive eight-phase descent. The universal implication is proved in
prose rather than inferred from these finite tests.

## Roadmap

The conditional height implication is complete at author standing.
The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/bounded_carries|positive crossed-label repair]]
shows that this carry range contains a full-conductor rational descent
beyond the fixed-order positive cone. Constructing a changed integral
target in this range for every least hypothetical ordinary source remains
open. Nine is not claimed to be optimal.
