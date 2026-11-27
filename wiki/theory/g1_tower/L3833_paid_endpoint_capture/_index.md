---
name: theory/g1_tower/L3833_paid_endpoint_capture
desc: Exact primitive norm and coefficient optimization for a signed terminal transfer with a prescribed endpoint outside factor, including the infinite-phase tail.
tags: []
sources: []
id: L3833
statement: |
  Let q be an odd prime and out_q remove factors 2 and q. Let z>0,
  y!=0 and t!=0 be integers with lambda=v2(y)<b=v2(t)<N=v2(z)
  and nu=v_q(z)=v_q(t)<=v_q(y). Fix a positive divisor G of out_q(z),
  and put E=out_q(z)/G, C=t/(2^b q^nu), Q0=2^(b-lambda)|C|,
  u0=y/(2^lambda q^nu), d=gcd(G,Q0), Q=Q0/d and
  T=2^(N-lambda)E. For h>=1 the transfers Y=y+ct with integer c,
  v_q(Y)=nu+h and out_q(gcd(Y,z))=G are exactly
  Y=2^lambda q^(nu+h)G w, where w is odd, q does not divide w,
  gcd(w,E)=1 and G q^h w=u0 modulo Q0. The raw congruence has
  solutions iff d divides u0; when it does, w lies in the residue
  class w_h=(u0/d)(G/d)^(-1)q^(-h) modulo Q. Admissible primitive
  solutions exist iff additionally gcd(w_h,Q,E)=1. For the zero
  relation (Y,z-Y,-z), the maximum absolute coordinate after division
  by its full gcd, divided by the product of all three primitive
  outside parts, is max(T,|q^h w|,|T-q^h w|)/(E|w||T-q^h w|).
  For fixed h its maximum is attained among the nearest admissible
  progression points on each side of 0 and T/q^h. If q^h>=2T the
  ratio is at most 2/E. Considering both choices of high-phase group,
  and phases 1 through H with q^(H+1)>=2T, bounds all integer c
  with Y and z-Y nonzero and prescribed outside gcd G by the maximum
  of 2 and these finite-phase maxima. Both groups of relative
  q-valuation zero also have ratio at most 2.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:30:00Z
updated: 2026-10-27T12:39:03Z
---

# theory/g1_tower/L3833_paid_endpoint_capture

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3833_paid_endpoint_capture/_proof|_proof]]: Solving the exact transfer congruence, paying the endpoint cofactor, and reducing the infinite coefficient optimization to boundary neighbors.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary
integer arithmetic. The claim optimizes every integer transfer coefficient
at each retained phase and gives a uniform bound on the omitted phases.
The tail bound is not asserted to be the exact global supremum.

The operation replaces the pair (y,z-y) by (y+ct,z-y-ct). It preserves
the endpoint and the coefficient sum of every original term. The signed
correction, its coefficient c, its ancestry and the new common factor are
all retained. It does not assert a binary support assignment or ranked
source packing, nor optimize over the original partition or the choice G.

The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_transport/_index|application to complete original-bank rows]]
tests endpoint capture, signed suffix packets, partial capture and actual
terminal-block completions in the same primitive norm. Its
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_transport/evidence/_index|rerunnable evidence]]
compares the reduction with direct exact arithmetic, reconstructs every
winning signed correction, and includes q=3 with negative toll and q=5.
Neither finite evidence nor this algebraic lemma resolves L527.

## Roadmap

The stated transfer optimization is proved at author standing. The missing
application is a useful residue forced by one actual H1 chain, or an
upper estimate that also controls the exact norm loss from the original
growing row. Bounding a compressed triple alone does not supply that
comparison.
