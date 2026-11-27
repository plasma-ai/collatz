---
name: theory/models_computation/sparse_transport/L5164_negative_seventeen_cycle_heads
title: "L5164: paid heads from the negative seventeen cycle"
desc: "A countable literal two-burst head and its excursion composition retain exact ternary guards and pay an original-record correction."
tags: []
sources: []
id: L5164
statement: "Use T, pi, Q and H from L5150. For c in {17,25,37,55,41,61,91}, k>=1 and positive odd n with 3^(7k) dividing n+c, the positive odd integer p=2^(11k)(n+c)/3^(7k)-c satisfies T^(11k)p=n and Q^(2k)pi(p)=pi(n). With rho=(2048/2187)^k, p+1=rho(n+1)-(1-rho)(c-1)<rho(n+1), and 9^(2k)*(p+1)^8<8^(2k)*(n+1)^8. If H is the canonical height of a core state, d=v3(H-1)>=1, u=(H-1)/3^d and n=1+4^i*3^(d-i)*u for 0<=i<=d, then Q^(i+2k)pi(p)=pi(H) and p+1<(4/3)^i*rho*(H+1). The sufficient payment condition is 2^(82k+13i)<=3^(52k+6i); k>=9i suffices for i>=1. For the cylinder H(z)=2^16*(28223+2^60*81z)-1, the class 1+8*(22834846+2^76*z)=0 mod 3^117 has d=4,s=v3(1+128u)=1 and a paid choice i=2,c=17,k=17. All payment statements compare against H+1 at this source; use at an evolved source still requires the actual original-record guard of L5162."
status: proved
tier: 0
depends_on: [L5150, L5162]
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:37:56Z
---

# L5164: paid heads from the negative seventeen cycle

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5164_negative_seventeen_cycle_heads/_proof|_proof]]: Literal cycle words, exact excursion composition and an eighth-power contraction test.

***

This supplies another countable integer head to the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_prefixes|source-labelled transport sketch]].
The guard is on the actual positive source. Choosing a successful residue
elsewhere in its cylinder cannot move an uncovered original atom.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is claimed. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes/_index|exact evidence]]
replays the head, its coupled class and its finite failure scopes.

## Roadmap

The stated head and payment are proved. Its occurrence along every
original source is unproved. The cylinder's least source z=0 is not
covered by the displayed congruence.
