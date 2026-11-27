---
name: theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail
desc: "Strictly negative zero-map cycles force a common finite reset and a stronger Collatz tail inequality."
tags: []
sources: []
id: L5988
statement: |
  Let G_0(x)_i=max(0,max_j(x_j+w_ij)) on a finite nonempty-support
  graph, with finite real weights, and suppose every directed cycle has
  strictly negative total weight. Every finite starting vector reaches the
  same fixed vector q in finitely many zero updates. For any constant-free
  additive floored min/max map G_1 with finite real weights, and states
  p(2n+b)=G_b(p(n)) from a fixed nonnegative initialization p(1),
  if the canonical value W(n)=floor(log_2 n)+p_0(n) is weak on every
  shortcut Collatz edge n>=2, then phi(v)=Q(v)_0 obeys
  phi(v)>=phi((3v+1)/2)+1 for every odd v>=1, where Q reads all bits of v
  from q. If G_0's readout contains a self edge of weight at least -1,
  then phi(2v)>=phi(v)-1. Any nonnegative phi satisfying both inequalities
  forces every positive integer orbit to reach 1, with stopping time
  O(log n+phi(n)); for finite additive maps this is O(log n).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:00:00Z
updated: 2026-11-17T00:21:39Z
---

# theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/_proof|_proof]]: Negative-cycle path potentials, literal high-prefix edges, and a quantitative tail descent.

[[theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/evidence/_index|evidence/]]: Exact finite interface checks; the infinite mathematical arguments retain author standing.

***

## Scope and argument

The [proof](_proof.md) removes negative cycles from path maxima, obtains
an explicit reset bound, and inserts arbitrarily long zero gaps into the
actual edge `3*2^b+v -> 9*2^(b-1)+(3v+1)/2`. The target has one more bit.
Positive individual zero edges and a nonzero reset vector are allowed.
Zero or positive zero-cycle weights are outside the reset theorem.

This is a conditional interface, not the construction of such a weak
value. Its tail condition is strong enough for full convergence, so it
is not presented as a strictly weaker keystone for boundedness. No
previous claim is a logical premise; the proof is included in full.

## Standing and verification

Author-recorded, tier 0. The [exact tests](evidence/_index.md) check
112 zero maps in dimensions 1 through 7, including 84 with positive
enabled edges, and 1792 actual integer tail identities. They check local
interfaces, not universal weakness of these sample maps. No independent
examination or finite UNSAT certificate is asserted.

## Roadmap

The reset and conditional tail conclusions have an author proof. The
weakness hypothesis of the tail conclusion never holds in its own format:
G_0 and G_1 are floored min/max counters from a nonnegative p(1), which
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]]
and `Collatz.L5980.not_weak` exclude, so the tail conclusion holds
vacuously. A bounded control cycle can obstruct this stronger tail format
without obstructing boundedness itself.
