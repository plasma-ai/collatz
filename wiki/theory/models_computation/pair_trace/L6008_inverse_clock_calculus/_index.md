---
name: theory/models_computation/pair_trace/L6008_inverse_clock_calculus
desc: "The maximal inverse clock is attained, obeys an exact branching recurrence, and has no contracting prefix in any maximizing word."
tags: []
sources: []
id: L6008
statement: |
  For the shortcut positive 3x+1 map, let kappa(x) be the supremum of
  3^P/2^M over all positive integer sources y with T^M(y)=x and P odd
  inputs, including the empty word. For every x>=1 this supremum is
  attained and 1<=kappa(x)<=x. It satisfies
  kappa(x)=max(1,kappa(2x)/2,(3/2)kappa((2x-1)/3)), where the last
  term is included only for x=2 modulo 3. Every prefix of a word
  attaining kappa(x) has homogeneous multiplier at least one.
  On an actual orbit x_s with multiplier A_s, put beta_s=kappa(3x_s+1)/
  (3A_s) at odd x_s, beta_s=3kappa((x_s-1)/3)/A_s at x_s=4 modulo 6,
  and beta_s=0 otherwise. Then kappa(x_(s+1))/A_(s+1) is exactly
  max(kappa(x_s)/A_s,1/A_(s+1),beta_s).
status: proved
tier: 0
lean: Collatz.L6008.claim
depends_on: []
created: 2026-10-26T10:34:14Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/pair_trace/L6008_inverse_clock_calculus

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_proof|_proof]]: Attainment, maximizing prefixes, and the exact recurrence for inverse clocks of positive integer shortcut orbits.

[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence/_index|evidence/]]: Exact actual-source inverse maxima, full-conductor joins, run-family tests, and scoped lower-bound counterexamples.

***

The supremum ranges over actual positive integer sources, with every inverse
length and odd count allowed. Attainment is an existence statement; it is not
a general terminating procedure for finding all sources that hit an endpoint.
The [proof](_proof.md) gives the recurrence and the maximizing-prefix lemma.

## Verification

Author-recorded proof, with no independent review. The declaration named
in the `lean:` field, `Collatz.L6008.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); no `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded (tier 0).
The [executable evidence](evidence/_index.md) completes the small-source
orbits used for its finite examples, so those examples have no inverse-depth
cutoff. It also checks the full incoming conductor, the 39-symbol join,
the early-head repair, and the precise scope of failed lower estimates.

From the repository root run:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence/main.py
~~~

## Roadmap

The stated calculus is proved at author standing.
[[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_index|L6012 strengthens maximizing prefixes to prefix optimality and transports an improving head's coefficient stopping time]].
[[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_index|L6009 uses the maximizing-prefix lemma to bound fresh-side clocks]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/fresh_side_clocks|fresh-side construction]]
records the missing actual-source arrival bound.
