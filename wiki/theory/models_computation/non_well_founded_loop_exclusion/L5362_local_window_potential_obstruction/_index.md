---
name: theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction
desc: "No finite binary window sum with signed weights and finite endpoint tables weakly decreases under every large Collatz step with one parity always strict."
tags: []
sources: []
id: L5362
statement: |
  Fix k>=1 and real functions g on k-bit words and b_top,b_bottom on
  (k-1)-bit words. For integers n with binary length L>=k, write
  bin(n)=a_1...a_L, including the leading 1, and put
  H(n)=sum_{i=1}^{L-k+1} g(a_i...a_{i+k-1})
  +b_top(a_1...a_{k-1})+b_bottom(a_{L-k+2}...a_L).
  Empty endpoint words are allowed when k=1. There is no N>=2^{k+1}
  such that H(n)>=H(T(n)) for every n>=N and either H(n)>H(T(n))
  for every even n>=N or H(n)>H(T(n)) for every odd n>=N,
  where T(n)=n/2 for even n and (3n+1)/2 for odd n.
  No sign condition or uniform strict margin is assumed.
status: proved
tier: 0
lean: Collatz.L5362.claim
depends_on: []
created: 2026-10-27T00:27:35Z
updated: 2026-11-10T01:57:08Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction/_proof|_proof]]: Finite periodic integer alignment, a doubling-graph coboundary, and Fourier telescoping prove the obstruction for every window length.

***

This excludes finite local signed additive outputs from the
[[research/models_computation/non_well_founded_loop_exclusion/_index|whole-cycle interpretation construction]].
It applies to every finite window length, without a coefficient bound.
It does not exclude arbitrary finite automata or arbitrary matrix products.
The cycle-exclusion target remains open.

The [proof](_proof.md) first derives a periodic multiplication-by-3
constraint from actual finite integer trajectories. A finite doubling
graph and a Fourier calculation show that every window weight satisfying
that constraint is a constant plus a binary-shift coboundary. Even and
all-odd integer segments remove the constant, leaving a finite-valued
potential that cannot be strict on either entire parity.

## Standing and verification

Author-recorded, tier 0. The written analytic proof is the warrant;
no independent review is claimed. The declaration named in the `lean:`
field, `Collatz.L5362.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). Its proof takes from the periodic identity only
g(1^k)=g(0^k) and the length law for H(3^K), so it does not formalize
the doubling-graph coboundary or the Fourier step. No `Fidelity.lean`
pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays 0. There is no
computational premise. The key statements to check are the treatment
of partition boundaries in the finite graph, the Fourier telescoping
identity, and the finite-integer alignment used to obtain its hypothesis.

The [[research/models_computation/non_well_founded_loop_exclusion/periodic_rigidity|periodic-rigidity discussion]]
explains why this local theorem does not supply general automaton or
matrix rigidity from odd-period comparisons.

## Roadmap

No gap remains in the stated local obstruction at author standing.
A general finite-state replacement requires additional phase information;
a general nonnegative matrix construction remains open.
