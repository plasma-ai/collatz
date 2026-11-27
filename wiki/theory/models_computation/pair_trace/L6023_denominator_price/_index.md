---
name: theory/models_computation/pair_trace/L6023_denominator_price
desc: "Clearing a formal head gives the sharp price of each missing ternary digit; the priced envelope equals the legal inverse-clock envelope."
tags: []
sources: []
id: L6023
statement: |
  For the shortcut 3x+1 map, fix a positive integer endpoint x and A>0.
  For a binary word v of length M, odd count P and carry C_v, write
  q=(2^M*x-C_v)/3^P in lowest terms with denominator 3^e, and set
  E(v)=(3^P/2^M)*(2/3)^e/A. If h is the position of the e-th odd
  letter, with h=0 for e=0, the suffix v[h:] is an actual positive
  integer head into x with relative clock E(v)*2^(h-e)>=E(v).
  Thus for every length cap D, and also without a cap, the supremum
  of E(v) equals the supremum of relative clocks of actual positive
  integer heads into x. If e>0, prepending any word a of length r
  and odd count Q gives denominator exponent e+Q and
  E(av)=E(v)*2^(Q-r). The price 3/2 per missing ternary digit is
  sharp: no smaller positive universal price implies a legal gain.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:59:57Z
---

# theory/models_computation/pair_trace/L6023_denominator_price

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6023_denominator_price/_proof|_proof]]: Exact denominator clearing, clock factorization and the branchless endpoint three prove the price identity and sharpness.

[[theory/models_computation/pair_trace/L6023_denominator_price/evidence/_index|evidence/]]: Exact finite envelopes, the sharp endpoint-three witness and full incoming-prefix defect checks.

***

The [proof](_proof.md) retains the full conductor of the surviving
suffix. It permits a nonpositive rational provisional source, but the
cleared integer source is positive. The sharpness witness already has
a positive rational source, `5/3` at endpoint `3`.

This is an exact identity for an optimization problem, not a lower
bound producing its first strict gain. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/_index|guarded-head construction]]
uses it to separate valid denominator clearing from an unsupported
all-source selector.

## Verification

Author-recorded, tier 0; no independent review or Lean proof.
The [evidence](evidence/_index.md) compares all formal words through
length ten with separately generated legal inverse trees and checks
the entire incoming guard on a failed coherent lift. The universal
statement follows from the written algebraic proof.

## Roadmap

The identity is proved. Forcing its value above one on a fixed
minimum-completion source remains the original first-gain problem.
