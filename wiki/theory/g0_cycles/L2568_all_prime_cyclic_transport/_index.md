---
name: theory/g0_cycles/L2568_all_prime_cyclic_transport
desc: "Cyclic-order multiplication is exactly the mass-row system at every prime, including primes dividing the odd period."
tags: []
sources: []
id: L2568
statement: |
  For positive exponent words w,v with the same length K and sum A, let s_i,t_i be their prefixes, extended by s_(i+K)=s_i+A. In R=Q[X]/(X^K-2^A), with lambda the image of X, put u_w=sum_i 2^s_i lambda^(K-1-i), M_ij=2^(s_(i+j)-s_j), d_i=2^t_i and P=sum_j c_j 2^(-s_j)lambda^j. Then M c=d iff u_w P=u_v, including singular M. Full dyadic c is equivalent to P in Z[1/2][lambda]. For odd m>=3 and nonzero odd b, the literal cycle element gamma_w=sum_i 2^s_i x_i lambda^(K-1-i) satisfies (lambda-m)gamma_w=b u_w, and gamma_w is integral iff all x_i are integers. A dyadic mass transport produces a literal same-count target whose conductor divides the source conductor. Integrality away from 2K alone does not imply this containment: w=(1,1,4,3,2), v=(1,1,1,1,7), c=(-128,124,-65,173,-64)/40 have conductors 361 and 1805.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:09:20Z
---

# theory/g0_cycles/L2568_all_prime_cyclic_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2568_all_prime_cyclic_transport/_proof|_proof]]: Cyclic-order multiplication is exactly the mass-row system at every prime, including primes dividing the odd period.

***

**Standing.** Author-recorded, tier 0.  No independent verification or promotion is asserted.



The [proof](_proof.md) gives the hypotheses, derivation and limits. The
[[research/g0_cycles/higher_support_literal_descent/source_surgery/_index|source-surgery sketch]] uses this result at its stated scope;
ordinary-source nonemptiness remains open.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/_index|evidence index]] specifies exact inputs and finite coverage.
The executable checks supplement the written argument; they do not certify the universal supplier.

## Roadmap

The stated result has no open mathematical clause. Extending it to a uniform
ordinary-source descent requires the separate supplier in the linked sketch.
