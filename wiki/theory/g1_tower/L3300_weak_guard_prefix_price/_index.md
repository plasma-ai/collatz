---
name: theory/g1_tower/L3300_weak_guard_prefix_price
desc: |
  Exact odd gcd and a first-support price bound for weak ternary guards under a complete original prefix.
tags: []
sources: []
id: L3300
statement: |
  Let d>=1, 0<=D<L and (A,B) in Gamma(D,L), the integral pairs
  of degrees at most D with B Phi-A=O(z^L). Use the literal reset
  source and complete prefix f=F_pre+2^e z^k Phi,
  k=o+d, deg F_pre<=o, with integer evaluations a=3^D A(2/3),
  b=3^D B(2/3) both nonzero and r=v3(a)<d+s, s=v3(b).
  Put delta=max(0,r-s), rho=d-delta, F=3^k F_pre(2/3),
  (u,v)=(3^k b,Fb+2^(e+k)a) and Cfull=N_(D+k)(B)+
  N_(D+k)(B F_pre+2^e z^k A). Then a+3^d bM is nonzero
  for every integer M and oddpart(gcd(u,v))=oddpart(gcd(a,b))*3^delta.
  Writing e(B) for first-support precision, the paid original margin
  is at most e(B)-v2(b)+e-(log2(3)-1)k+delta log2(3).
  If q is the first supported exponent >=L and H(L)=q+v2(phi_q),
  then e(B)-v2(b)<=H(L). On a positive orbit with Y=x_0+1 and
  2^d M=Y(3/2)^o 2^(-e) R, the margin minus log2(Y) is at
  most H(L)+log2(R)-log2(M)-rho log2(3). For a divergent positive
  integer orbit R<=e+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:59:10Z
---

# theory/g1_tower/L3300_weak_guard_prefix_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3300_weak_guard_prefix_price/_proof|_proof]]: Exact odd gcd and a first-support price bound for weak ternary guards under a complete original prefix.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent verification or kernel warrant.

The weak guard extends a unit numerator but does not make a row short.
The support bound applies to the specified guaranteed precision, not to
additional cancellations proved by another construction. Under local
length o(N) and log2(M)>=eta N, eta>0, it blocks closing by short local
weak-guard rows. Neither that growth regime nor an exclusion of H1 is claimed.

## How to verify

Read the proof and run the [shared finite evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/evidence/_index.md)
from the repository root using its documented command. The finite calculations
check the construction and controls; the infinite statement rests on the proof.

## Roadmap

The stated proposition has a complete author argument. The remaining
[original-prefix height and H1 transfer questions](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/_index.md)
are outside it. No proof of L527 or certified keystone is asserted.
