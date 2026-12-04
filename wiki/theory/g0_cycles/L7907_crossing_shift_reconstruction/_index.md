---
name: theory/g0_cycles/L7907_crossing_shift_reconstruction
desc: "Crossing coordinates retain both conductors; ordinary low blocks and full D closure reconstruct exactly the ordinary source."
tags: []
sources: []
id: L7907
statement: |
  Let a positive rational literal 3x+1 cycle have a positive word e of
  length 2t and total 2a, with t odd and D=2^a-3^t>0. Use its coupled
  coordinates and suppose U_0=u>0>U_1. Put H=h_0, L=2^H,
  z=x_0, w=x_t, M=2^a+3^t, and let omega,omega_prime be its two
  half words. Then H>0, z=Lw+u, 0<3u+1<L,
  D*z=rho(omega)+2^a*u, D*w=rho(omega_prime)-2^(a-H)*u,
  M*u=L*rho(omega_prime)-rho(omega), and
  D*(2z-u)=rho(omega)+L*rho(omega_prime).
  If u is an ordinary integer, the first exponent is nu_2(3u+1)<H.
  If the source is ordinary, u is odd, H>=3 and w=floor(z/L).
  Conversely, positive half words with totals a+H,a-H, H>=3,
  an integer u with 0<3u+1<2^H, the displayed M identity and
  D dividing rho(omega)+2^a*u reconstruct a positive ordinary
  unit cycle with that crossing. Primitivity and changing height
  are additional conditions. For any legal coupled profile, its
  rational unit source is ordinary exactly when F/D and g/M are
  both ordinary integers, where F=D*S_0 and g=M*U_0.
status: proved
tier: 0
depends_on: [L2100]
created: 2026-10-27T14:39:01Z
updated: 2026-10-27T14:53:49Z
---

# theory/g0_cycles/L7907_crossing_shift_reconstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7907_crossing_shift_reconstruction/_proof|_proof]]: Crossing coordinates retain both conductors; ordinary low blocks and full D closure reconstruct exactly the ordinary source.

***

The [proof](_proof.md) separates algebraic crossing identities, ordinary
low-block information and full ordinary source reconstruction. A real
rational inequality alone gives neither the first-letter identity nor
the literal floor operation.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 defines the coupled profile and its exchanged seam]].
All identities needed for reconstruction are derived in the proof.

**Standing.** Author-recorded proof, tier 0. This is a source encoding;
it does not supply the half target in
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|L7902]].

**How to verify.** Read the proof and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact crossing and conductor evidence]].
Its finite word censuses support only their listed cells.

## Roadmap

The encoding is proved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/crossing_shift|crossing account]] retains rational counterexamples,
failed low-block repairs and the distinction from finite-path reversal.
Full joint trace restoration gives the ordinary source hypothesis back;
the target-producing implication remains open.
