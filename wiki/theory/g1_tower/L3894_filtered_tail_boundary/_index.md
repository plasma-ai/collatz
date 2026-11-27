---
name: theory/g1_tower/L3894_filtered_tail_boundary
desc: "A source-dependent inverse filter gives an exact small-boundary determinant and inverse recovery with the whole prefix retained."
tags: []
sources: []
id: L3894
statement: |
  In L3892's full-tail notation, set S=B*I_r+R0*G*E.
  Let rational polynomials U,D satisfy U0=1, deg U=d and
  U*g=D modulo q^n, and let U_n,U_r,D_n be lower Toeplitz
  matrices. With Bdry=U_n*E-E*U_r and S0=B*U_r+R0*D_n*E,
  S*U_r=S0-R0*G*Bdry, det U_r=1, and Bdry is supported
  on the first min(d,n-r) rows beyond r and the last d columns.
  The inverse-dependent correction has rank at most min(d,n-r).
  Writing it as V*W and H=S0^(-1), when S0 is invertible,
  det S=det S0*det(I-W*H*V). If S is also invertible,
  S^(-1)=U_r*(H+H*V*(I-W*H*V)^(-1)*W*H).
  All rational denominators, the full original maximal-minor gcd
  and the weighted recovery costs remain. In L3893's alternating
  formal word, at j=2^k, k>=1, n=N_j and D0=9+k, one may take
  U=1+14q+16q^D0+96q^(D0+1), D=1-128q^(2D0). Their weighted
  one-norms at 2/3 are below 13 and 2, respectively, and the
  correction rank is at most D0-1=O(log n). No cofinal normality,
  base-invertibility or actual-H1 recovery bound is asserted.
status: proved
tier: 0
depends_on: ["L3892", "L3893"]
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3894_filtered_tail_boundary

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3894_filtered_tail_boundary/_proof|_proof]]: An exact filtered Schur identity retains a small boundary, full determinant and inverse recovery, with logarithmic filters on a fixed formal word.

[[theory/g1_tower/L3894_filtered_tail_boundary/evidence/_index|evidence/]]: Exact author checks of L3894, with full input scope and control maps.

***

Author-recorded, tier 0. The [proof](_proof.md) establishes the stated
identities and scope. The [executable evidence](evidence/_index.md)
checks the specified finite instances with exact arithmetic. Neither
constitutes independent verification or a solution of L527.

## Roadmap

The exact recovery and formal logarithmic-boundary calibration are proved. Their joint full-odd-content and weighted-direction bound at one actual H1 bank remains open.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/_index|The full-prefix sketch states how this result enters the remaining argument and which bridge is open]].
