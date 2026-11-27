---
name: theory/models_computation/L11196_source_content_geometry
title: "Exact source content and a useful-vector covering bound"
desc: "The full affine image gives an exact binary evaluation content; a lattice covering estimate retains the second-largest successive minimum."
tags: []
sources: []
id: L11196
statement: |
  Use the source, kernel and full image of L11178. Put Delta=2^D2*3^D3,
  L=W Gamma, R=rank(L)>=2, N2=D2+11+nu. Let g0 be the gcd of all
  coordinates of Delta(27U,35U+cV), and let iota_o be the prime-to-6
  part of the index of that image divided by g0 in Z^2. For M in Z put
  Z_M=(27M+35)U+cV, e=v2(xi-M), g_M=gcd(Delta Z_M(Gamma)), and
  rho_M=norm(P_span(L)(27M+35+cH_(J+j))_j). Then rho_M,g_M>0 and
  g_M=g0*2^min(e,N2)*d_M, where gcd(d_M,6)=1 and d_M divides iota_o.
  With ell=lambda_(R-1)(L), delta=g_M/(Delta*rho_M), and mu the least
  Euclidean norm of a lattice vector on which Z_M is nonzero,
  delta<=mu<=max(ell,sqrt(delta^2+((R-1)*ell/2)^2)).
  In particular, if all vectors of norm at most 2R*ell have zero value,
  then g_M>Delta*ell*rho_M. No bound on ell is asserted.
status: proved
tier: 0
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:23:08Z
---

# Exact source content and a useful-vector covering bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11196_source_content_geometry/_proof|_proof]]: Local evaluation ideals determine content, and a primitive affine level is rounded inside a short kernel parallelepiped.

***

**Standing.** Author-recorded, tier 0. The exact rank, denominator and
local image descriptions come from
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178, the full-image input]].
The conventions and proof of the geometric estimate are in
[[theory/models_computation/L11196_source_content_geometry/_proof|the covering argument]].

The [[research/models_computation/source_arithmetic_tools/mahler/source_geometry|source geometry calibration and limits]]
explain why this statement neither supplies a uniform useful-height
estimate nor prohibits one. The first minimum bound does not bound ell.
The formula is for the linear two-coordinate image; it is not a theorem
about arbitrary polynomial evaluation modules.

**Integrality and controls.** M is one integer. The ternary content
calculation uses that fact, and rational originals need their own
denominator. The statement remains valid at a fixed positive integer
source, where its zero hyperplane can contain every affordable direction.
No native cycle or orbit exclusion follows from the covering statement.

**How to verify.** Read the proof. Finite actual/control calibrations,
including complete saturated bases, projected functionals and exact zero
balls, are reconstructed by the shared evidence with `--part source_geometry`.

## Roadmap

The content and covering formulas are proved. Uniform bounds on the
relevant successive minimum and actual-source useful selection remain open.
