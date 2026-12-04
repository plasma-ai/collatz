---
name: theory/g0_cycles/L7921_source_denominator_seam_lattice
desc: "An ordinary sum source gives an exact denominator-sensitive seam lattice and a conditional non-reversal bound."
tags: []
sources: []
id: L7921
statement: |
  Let u,v be positive integer t-words of totals a+H,a-H with
  H>0 and D=2^a-3^t>0. Put L=2^H,c=3^t,M=2^a+3^t,
  B=2^(a+H+1), A=rho(u), C=rho(v). Suppose their concatenation
  defines an ordinary positive 3X+d cycle, with X,Y the two half
  starts, d odd, d|M, gcd(X,d)=1, and S=(X+LY)/d=(A+LC)/D
  integral. Put q=X-LY. Every ordinary positive unit pair with words
  u,v and returned normalized sum S is exactly
  x=(X+Bz)/d, y=(S-x)/L, with z=-X B^(-1) modulo d and 0<x<S.
  For its endpoints put delta=x-y_t and k=x-Lx_t. Then
  delta=2L(M/d)z, k=q/d+(2LD/d)z, and reversal occurs exactly when
  z is strictly between -q/(2B) and q/(4cL). In particular if
  d>1 and |q|<=4cL, no such pair reverses order.
status: proved
tier: 0
depends_on: [L7905]
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:59:46Z
---

# theory/g0_cycles/L7921_source_denominator_seam_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7921_source_denominator_seam_lattice/_proof|_proof]]: An ordinary sum source gives an exact denominator-sensitive seam lattice and a conditional non-reversal bound.

***

The [proof](_proof.md) retains the whole binary cylinder and signs.
At d=1, z=0 is permitted and is exactly the ordinary exchanged source.
The last implication deliberately assumes d>1.

**Dependency roles.**
[[theory/g0_cycles/L7905_exchanged_seam_cylinder/_index|L7905 supplies the full ordinary cylinder criterion]].

**Standing.** Author-recorded, tier 0. The bound is conditional; L7906's
general unit non-reversal statement remains open.

**How to verify.** Read the algebra and run [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/_index|the exact source-shadow evidence]].

## Roadmap

The lattice and conditional exclusion are proved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/seam_lattice|ordinary finite witness outside the bound]] leaves
residue location outside it open, and the unit zero-defect point needs a
separate argument.
