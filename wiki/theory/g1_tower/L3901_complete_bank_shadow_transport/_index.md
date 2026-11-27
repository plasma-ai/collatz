---
name: theory/g1_tower/L3901_complete_bank_shadow_transport
desc: A complete bank relation transports an actual companion at variable clock advances with its whole offset, exact ternary conductor and binary precision boundary.
tags: []
sources: []
id: L3901
statement: |
  Let m,m' be positive odd integers and D,K,A positive integers with
  2^K m'=3^D m+A. On Z[1/3], define T by the parity of its reduced
  numerator, using (3x+1)/2 at odd parity and x/2 at even parity.
  Let a>=0 and r be integers and c in Z[1/3], with
  X=2^a*3^(-r)m+c a positive integer. Put
  z=c-2^a*3^(-r-D)A and H=a+K. For any integer 0<=h<=H,
  let q be the odd count in the first h iterates of z. The first
  H parities of z and X agree, and
  T^h(X)=2^(a+K-h)*3^(q-r-D)m'+T^h(z).
  Thus a'=a+K-h, r'=r+D-q and c'=T^h(z) give the next full
  state. At time H the next actual and shadow parities are opposite.
  If additionally r>=0, 3^r c is an integer and nu=v3(A)<D,
  the reduced denominator of T^h(z) is exactly
  3^max(r+D-nu-q,0). The statement asserts no merger or source descent.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:10:00Z
updated: 2026-10-27T17:50:30Z
---

# theory/g1_tower/L3901_complete_bank_shadow_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3901_complete_bank_shadow_transport/_proof|_proof]]: Retaining the power of two closes variable-clock transport, while exact binary precision and the good-reset numerator fix its validity boundary and denominator.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary;
no independent verification or formalization is claimed.

For complete pd windows the bank parameters are D=d+o and K=G+d',
where o is the intervening odd count. Thus the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/_index|multiwindow construction]]
retains the companion's actual odd supply q and the nonzero offset even
when a denominator clears. At a good reset with sigma=D-v3(A), the
new denominator exponent is max(r+sigma-q,0) under the stated guards.
Positive phase mass supplies no lower bound on q by itself.

The equal-advance case is a=0,h=K. Taking fewer companion steps stores
the remaining binary precision in a'; using all H steps consumes it.
If a starts at zero at a shared clock, it is the accumulated companion
lag. Retiming preserves the same original companion and its unique
trajectory. Advancing beyond H requires actual bank data, since the
shadow's very next parity is then wrong.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/evidence/_index|exact finite controls]]
compare the rational state against literal integer companion trajectories.
They include a clearance followed by a new conductor and a shallow-burst
schedule. Their finite realizers do not assert an infinite H1 integer.

## Roadmap

The transport identity and its denominator clause are closed at author
standing. The source-descent construction still needs a paid choice of
head and exact common future on the same ordinary H1 source.
