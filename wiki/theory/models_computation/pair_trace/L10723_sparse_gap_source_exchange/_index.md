---
name: theory/models_computation/pair_trace/L10723_sparse_gap_source_exchange
desc: "Adjacent sparse-gap exchanges retain a nonzero integer source lift and a terminal debit that can cross a fixed cut without an exit."
tags: []
sources: []
id: L10723
statement: |
  Let P>Q>=2 be coprime integers, 0<c0<c1 integers, Delta=c1-c0,
  and d=P-Q. A bit e specifies Q*x'=P*x+c0+Delta*e.
  Let two length-H words have the same prefix of length u and suffix
  of length v, with intervening return words 0^(k-1)1 at gaps
  (K,K+1) and (K+1,K), respectively, where K>=1 and H=u+2*K+1+v.
  Let C,C' be their full carries, so Q^H*x_H=P^H*m+C, and similarly
  for ordinary integral realizers m',x'_H. Then
  C-C'=Delta*d*P^(K+v)*Q^(u+K-1).
  With D=m'-m, A=Delta*d*Q^(u+K-1), B=P^(u+K+1), there is an integer t
  such that B*D-A=t*Q^H and x'_H-x_H=t*P^(H-u-K-1).
  For (P,Q,c0,c1)=(9,8,5,7), (243,128,251,287), (2187,2048,2363,2491),
  or (5,4,1,2), t is nonzero for all K>=1 and u,v>=0.
  At (9,8,5,7), K=2,u=v=0, the realizers m=21739,m'=11131 give
  t=-236 and x'_H-x_H=-19116. At the fixed cut z=11138 the source
  11131 stays inside through all five native blocks, while 21739 is
  outside the original support. There is an exchange boundary but no
  actual exit of the included source during this window.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:33:09Z
---

# theory/models_computation/pair_trace/L10723_sparse_gap_source_exchange

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10723_sparse_gap_source_exchange/_proof|_proof]]: The affine commutator and coprimality retain the full source and endpoint prices of an adjacent gap exchange.

***

The [proof](_proof.md) keeps the complete affine carry and the original
ordinary realizers. It gives an explicit fixed-cut boundary with no exit
of the included source. Thus an exchange boundary cannot in general be
charged to that source's actual exit.

## Standing and verification

Author-recorded, tier 0; no independent review or Lean warrant is asserted.
The proof is direct affine algebra and exact arithmetic, with no external
premise. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/evidence/_index|The evidence recomputes all 48 declared exchanges and their full cut masks]].
This refutes only the local exit-payment rule. It does not refute a
nonlocal source-dependent estimate on the complete current.

## Roadmap

The exact exchange proposition and its counterexample are closed at author
standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/_index|The missing supplier must pay these source-cut boundary terms with their original weights and terminal phases]].
L529 remains open.
