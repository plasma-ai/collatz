---
name: theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction
desc: "Rational costs on exact integer prefixes give only the zero weak interpretation; proper rational residue costs have an infinite zero-margin progression."
tags: []
sources: []
id: L5384
statement: |
  Let f,t,a,b,c be real-valued functions on the positive integers. For every
  positive integer n suppose
  f(n)+a(2n)>=a(n)+f(3n),
  f(n)+b(2n)>=a(n)+t(3n),
  f(n)+c(2n)>=b(n)+f(3n+1),
  t(n)+a(2n+1)>=b(n)+t(3n+1),
  t(n)+b(2n+1)>=c(n)+f(3n+2),
  t(n)+c(2n+1)>=c(n)+t(3n+2),
  f(n)>=0, and t(n)>=c(n). Also suppose
  a(1)>=t(1), b(1)>=f(1)+f(2), and c(1)>=f(1)+t(2).
  (i) If all five functions are restrictions of real rational functions
  having no pole at a positive integer, all five rational functions are
  identically zero.
  (ii) Fix a positive integer m. If, on each residue class modulo m,
  each function agrees with a real rational function tending to zero at
  infinity and having no pole at a positive integer in that class, then
  f(n)=0 and t(n)=c(n) for every positive integer n congruent to -1 modulo m.
  Thus neither dynamic comparison can be strictly positive at every
  positive integer prefix in this second class either.
status: proved
tier: 0
lean: Collatz.L5384.claim
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-10T01:57:08Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction/_proof|_proof]]: Exact prefix heights, a constant binary limit, and rational dyadic-tail rigidity.

***

The functions are signed height increments for the exact numeral maps
2n, 2n+1, 3n, 3n+1 and 3n+2. The state keeps the ordinary positive
integer n and an unrestricted real height. The six displayed inequalities
are its literal carry comparisons; the three comparisons at one are its
leading-unit rules. This is the
[[research/models_computation/non_well_founded_loop_exclusion/typed_prefix_heights|typed prefix-height construction]].

The [proof](_proof.md) removes polynomial growth and constant terms in
part (i), constructs a uniformly convergent binary-prefix limit, and
proves that this limit is constant. An exact dyadic tail then contradicts
the weak odd comparison unless its rational leading coefficient vanishes.
Part (ii) uses the same tail on one fixed residue class.

## Standing

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L5384.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and
there is no independent whole-statement review, so the tier stays as
recorded. The prose proof uses elementary rational asymptotics,
finite numeral normalization, and the Fourier proof of ergodicity of an
irrational circle rotation, which is supplied in the argument. It does
not use a solver verdict or the earlier measure, reset or Mahler arguments.

This is a construction obstruction, not cycle exclusion. It permits
signed heights and margins tending to zero; no positive uniform margin
is assumed.

## How to verify

Check the six leading-coefficient inequalities, the comparison between
the binary and ternary encodings of 3^k, and the uniform binary-prefix
limit. In particular, check right continuity at dyadic endpoints and
the passage from actual odd integers to rotation invariance. For part
(ii), check that the finite residue orbit of -1 under doubling gives
one positive asymptotic coefficient for the whole dyadic tail, or an
identically zero tail on that progression.

## Roadmap

The stated author argument has no remaining gap. Costs with unbounded
arithmetic dependence, nondecaying residue-dependent rational costs,
and heights that retain several coupled coordinates are outside its
scope. Part (ii) does not exclude a different scheme that proves every
nonterminal cycle must encounter a strictly decreasing state despite
zero margins elsewhere; that would require a further integer argument.
