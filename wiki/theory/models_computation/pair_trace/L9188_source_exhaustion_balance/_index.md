---
name: theory/models_computation/pair_trace/L9188_source_exhaustion_balance
desc: "Least-source exhaustion has an exponential remainder and summable entry, but aggregate killing remains open."
tags: []
sources: []
id: L9188
statement: |
  For S(x)=(3x+1)/2^v2(3x+1) on positive odd integers, write
  x_k=S^k(y), A_k=sum_(i<k)v2(3x_i+1), c_k=3^k/2^A_k and L_k=x_k/c_k.
  For 1<p<=2 let H_k=sum_(odd y>0)L_k(y)^(-p), and let P_k restrict
  this sum to y<2^(A_k(y)+1). Then
  0<=H_k-P_k<=2^(-(p-1)(k+1))/(2(p-1)).
  The nonnegative entry flux in P_(k+1)=(1-theta_k^P)P_k+Entry_k satisfies
  sum_(k>=K)Entry_k<=2^(-(p-1)(K+1))/(2(p-1)).
  With theta_k=1-H_(k+1)/H_k and theta_k^P the relative loss of the
  already exhausted sources, H_k->0 iff sum theta_k=infinity iff
  sum theta_k^P=infinity. At L6000/L7552 scope these are equivalent to L529.
  Uniform approximation by finitely many original sources follows from L_k>=y;
  it is not a prohibition on proving aggregate decay directly.
status: proved
tier: 0
depends_on: [L6000, L7552]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:16:18Z
---

# theory/models_computation/pair_trace/L9188_source_exhaustion_balance

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9188_source_exhaustion_balance/_proof|_proof]]: Complete argument and scope for L9188.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite completion on divergent fixed sources]];
[[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552 supplies the original-source trace interface]].

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the full guards, exact identities and stated finite witnesses]].
Run its documented `main.py` from the repository root. Finite checks support
the algebraic interfaces; the proof supplies the infinite statements.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/_index|source-bank construction retains the unpaid cumulative cofactor term and the actual aggregate excursion alternative]].
No bound proving L529 is asserted.
