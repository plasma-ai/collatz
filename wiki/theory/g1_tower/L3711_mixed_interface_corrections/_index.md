---
name: theory/g1_tower/L3711_mixed_interface_corrections
desc: Complete depth-boundary corrections with separate interface coefficients converge to the normalized finite-prefix Hardy infimum.
tags: []
sources: []
id: L3711
statement: |
  For any finite positive shortcut orbit prefix with odd multiplier
  a>=3, toll c in {-1,1}, and positive depth arguments (a-2)*x_t+c,
  let d_t=v2((a-2)*x_t+c), F=sum_{t<N}s^t*u^d_t,
  Q=(1-s)(1-s/u), and G=Q*F. Decompose G into the initial,
  odd-exit, even-entry and terminal polynomials I,X,R,Z specified
  in the proof. Let P remove the entire time-zero row and let
  A=M_Q^*M_Q+M_G^*M_G on H^2 in time with L2 circle parameters.
  Start with the nonzero directions P*M_Q^*Q and P*M_i^*j for
  i,j in {I,X,R,Z}; at level m include their (P*A)^k images for
  0<=k<m. Exact Gram minimization of the complete energy of Q*(1+v)
  over this finite span gives Laurent-parameter polynomial multipliers
  with time-zero coefficient one. Their energies decrease to the
  infimum of ||h||_2^2+||h*F||_2^2 over all time-Hardy h with h_0=1.
  This convergence is for each fixed N, with no uniform bound or rate
  in N asserted, and includes every initial, internal and terminal row.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:54:52Z
updated: 2026-10-27T02:54:52Z
---

# theory/g1_tower/L3711_mixed_interface_corrections

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3711_mixed_interface_corrections/_proof|_proof]]: Exact boundary decomposition, coupled Gram minimization and a constructive proof of convergence for each fixed prefix.

[[theory/g1_tower/L3711_mixed_interface_corrections/evidence/_index|evidence/]]: Exact finite polynomial replay for mixed depth interfaces, character markings, source equations and signed and quinary controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
complete boundary identity, finite Gram construction and fixed-prefix
convergence argument. The [evidence](evidence/_index.md) reconstructs the
full products with exact rational coefficients. It is an author check,
not independent verification.

For n=65535 and N=23, the cut includes a depth-16 odd run and its full
following even return. The second mixed-interface level has energy

    11409812877940496713505373914542661517714143220886546 /
    1227279822407881806438681937181572999988963302816287.

The multiplier has 361 coefficients; its full product has 616, extending
through time degree 72. This is smaller than the unpartitioned second
Krylov value `2119453807/222185315`. Neither finite value estimates a
hypothetical infinite source.

**How to verify.** Read the proof and run the exact command in the
evidence page. The replay includes the signed and quinary cyclic
controls and records the scope of each finite source.

## Roadmap

The finite construction is complete at author standing. Its
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|H1 application]]
needs a cofinal uniform bound for the exact Gram Schur complements from
one original positive integer. If established, the
[[theory/g1_tower/L3710_depth_multiplier_criterion/_index|depth criterion]]
would consume that bound. Fixed-prefix convergence alone supplies none.
