---
name: theory/models_computation/fixed_source_rigidity/L11325_superexponential_binary_spanning
title: "L11325: Superexponential binary spanning"
desc: "Explicit binary circulants with at most nine cokernel generators force superexponential primitive spanning height, even after odd-normal completion."
tags: []
sources: []
id: "L11325"
statement: "For every fixed real rho>1, there is an explicit sequence of binary words of length 2N-1, with k tending to infinity, N=ceil(rho*k)+1 and k=floor((N-1)/rho), for which the N-by-N Hankel determinant is odd and the saturated lattice L=ker_Z(H^t), H_(j,i)=e_(j+i) for 0<=j<N, 0<=i<k, has last Euclidean successive minimum at least h, where log h >= (1/18+o(1))*k*log k. There is an integer z outside col_R H with dist(z,col_R H)=1/h. Consequently no fixed C>0, real A and kappa>0 give either lambda_last(L)<=C*N^A*kappa^k or dist(z,col_R H)>=kappa^(-k)/(C*N^A) for all such binary windows and integer z outside col_R H."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-30T06:10:00Z
updated: 2026-10-30T06:11:00Z
---

# L11325: Superexponential binary spanning

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11325_superexponential_binary_spanning/_proof|_proof]]: Bounded cokernel generator number controls the entire primitive cofactor content in the binary circulant obstruction.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is claimed.

For every fixed real rho>1, there is an explicit sequence of binary words of length 2N-1, with k tending to infinity, N=ceil(rho*k)+1 and k=floor((N-1)/rho), for which the N-by-N Hankel determinant is odd and the saturated lattice L=ker_Z(H^t), H_(j,i)=e_(j+i) for 0<=j<N, 0<=i<k, has last Euclidean successive minimum at least h, where log h >= (1/18+o(1))*k*log k. There is an integer z outside col_R H with dist(z,col_R H)=1/h. Consequently no fixed C>0, real A and kappa>0 give either lambda_last(L)<=C*N^A*kappa^k or dist(z,col_R H)>=kappa^(-k)/(C*N^A) for all such binary windows and integer z outside col_R H.

The proof is in [_proof.md](_proof.md). Here the last successive minimum is the least radius containing a real spanning family of the lattice; it is not the least norm of a useful source row.

The construction realizes each finite tape at a positive ordinary source of every native ratio. Those sources change with the tape, and each realization admits a useful contact of l1 norm two. Thus it refutes the universal word-only spanning supplier, not an eventual useful-row estimate whose constants depend on one unchanged original.

## Roadmap

The stated barrier is complete at author scope. The [[research/models_computation/source_arithmetic_tools/rigidity/quotient_transport/_index|augmented useful-quotient construction]] retains the source-conditioned cofinal metric as an open replacement. Its [[research/models_computation/source_arithmetic_tools/rigidity/quotient_transport/evidence/_index|deterministic evidence]] checks the exact content, projections, odd completion and full native realization.
