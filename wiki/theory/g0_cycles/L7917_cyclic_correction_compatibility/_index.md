---
name: theory/g0_cycles/L7917_cyclic_correction_compatibility
desc: "Cyclic integer corrections have one conductor obstruction; local forcing surgeries have explicit residue classes and conditional positive paths."
tags: []
sources: []
id: L7917
statement: |
  Let alpha be a positive integer t-word of total a and D=2^a-3^t>0.
  On periodic integer rows put (L R)_i=2^alpha_i R_(i+1)-3R_i,
  A_i=sum_(j<i)alpha_j and c_i=3^(t-1-i)2^A_i. Then
  L(Z^t)={f in Z^t: D divides sum c_i f_i}, and its cokernel is Z/D.
  For positive odd d, a canonical integer q with min q=0 and
  v_i=alpha_i+q_(i+1)-q_i>=1, and any integral periodic seed B,
  the correction L E=d*2^q-L B is integral exactly when
  D divides d*sum c_i*2^q_i. On a homogeneous run of length l,
  E_(i+j)=3^j*2^(A_l-A_j)*m with m integral, including wrapped runs.
  Writing g=gcd(d,D), the kernel of L modulo d has g elements indexed
  by R_0=(d/g)*sigma modulo d. Any change fixing one coordinate and
  preserving L R=0 modulo d preserves the whole row modulo d.
  If positive integer B,T have positive forcings divisible by d and
  B=T modulo d coordinatewise, some common dyadic scaling of B,T can
  be joined by single-coordinate moves of size d, keeping all values
  and forcings positive and all forcings divisible by d.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:17:14Z
---

# theory/g0_cycles/L7917_cyclic_correction_compatibility

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7917_cyclic_correction_compatibility/_proof|_proof]]: Exact cyclic cokernel, homogeneous block amplitudes, modular classes and positive digital paths.

[[theory/g0_cycles/L7917_cyclic_correction_compatibility/evidence/_index|evidence/]]: Block, completion and packet witnesses on the retained source words, including every cyclic boundary.

***

The [proof](_proof.md) includes wrapped homogeneous blocks and the full
ordinary target condition. The modular and positive-path statements concern
integer rows with variable forcing; they do not assert literal adjacency
at intermediate points or create an unknown endpoint.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**How to verify.** Read the proof and run the
[[theory/g0_cycles/L7917_cyclic_correction_compatibility/evidence/_index|exact block and packet evidence]].

## Roadmap

The stated algebraic criteria are proved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/cyclic_compatibility|source-conditioned endpoint selection]] remains
open: a fixed target predicate still permits a source-dependent construction.
This claim does not rule out such a construction.
