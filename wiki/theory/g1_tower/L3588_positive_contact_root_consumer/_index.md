---
name: theory/g1_tower/L3588_positive_contact_root_consumer
desc: Positive finite-source evaluation gives primitive and directional root exclusion, an exact residual-fibre lower bound, and odd-denominator approximation preserving dyadic gain.
id: L3588
statement: |
  Let q0=2/3, n,N>=0, r>=1, and f in Z[q] have nonnegative
  coefficients. Let P,B,C_2,...,C_r be integer polynomials with
  deg P,deg B<=n and H=P*f+(3q-2)*sum_(j=2..r) C_j*f^j-B
  divisible by q^N. Suppose (a,b)=(3^n P(q0),3^n B(q0)) is
  nonzero. Put g=gcd(a,b)>0, alpha=a/g, beta=b/g,
  Rw=(3^n/g)*sum_k |H_k|q0^k, and R0=(3^n/g)*q0^N*||H||_1.
  Then |alpha*f(q0)-beta|<=Rw<=R0. A positive integer root Y
  of alpha*Y+beta obeys Rw>=|alpha|*(f(q0)+Y).
  In particular Rw<1 excludes all such roots, as does alpha=0
  or Rw<|alpha|*(f(q0)+1). If f(q0)+Y is divisible by 2^N
  in Q_2 for one positive integer Y and that root is excluded, then
  2^(N-v2(g))/(|alpha|+|beta|)<=Y.
  On any finite rational coefficient kernel with this residual and
  evaluation map, the same lower bound holds on the entire real fibre
  of (a,b). Every real section in this fibre can be approximated in
  normalized residual norm by integral sections with image d(a,b),
  d positive odd. Their primitive pair, v2(image content), and the
  displayed dyadic gain are unchanged.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T01:05:27Z
updated: 2026-10-27T01:05:27Z
---

# theory/g1_tower/L3588_positive_contact_root_consumer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3588_positive_contact_root_consumer/_proof|_proof]]: Exact finite evaluation, positive roots, and odd-denominator approximation prove the residual-fibre consumer without an infinite-source estimate.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary and has not been independently reviewed or formalized.

**Scope.** The nonzero image is a hypothesis. The source polynomial is
finite; no real convergence of an infinite word series is assumed.
The same positive ordinary integer must satisfy every congruence used
in a cofinal application. A finite realizer is not such an application.

The fibre assertion compares actual residual norms. It does not identify
a coefficient-lift norm with evaluated height. Its approximation may
require large raw coefficients, and it claims no shortest integral lift.

**How to verify.** Read the proof and the controls in the
[[research/spine_potential/g1_tower_kill_l527/positive_contact/_index|positive-contact sketch]].
Its [[research/spine_potential/g1_tower_kill_l527/positive_contact/evidence/_index|retained exact evidence]]
checks finite kernels, positive integer realizers and integral fibre lifts;
it does not prove a cofinal supplier.

## Roadmap

The finite implication is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/positive_contact/_index|whole-target application]]
still needs root-free changing images with cofinal unbounded gain and a
paid extension to arbitrary H1 returns. No strictly weaker keystone or
proof of L527 follows from this consumer alone.
