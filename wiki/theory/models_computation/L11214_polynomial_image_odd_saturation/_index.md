---
name: theory/models_computation/L11214_polynomial_image_odd_saturation
title: "Explicit polynomial image after odd saturation"
desc: "Two supported polynomial relations realize the entire expected binary source lattice at an explicit degree, with individual pair refunds."
tags: []
sources: []
id: L11214
statement: |
  Use the complete Thue source and specialization X_j(P)=
  2^(38d)*6561^D*z0^(-j)P_j(q0) of L11207. Let n>=1, d>=n+1,
  J>=0, J+n-1=4m and epsilon_m=0. Put A_n=n(n-1)(n-2)/6,
  Dstar=A_n+(n-1)d, L_j=C(j)+Jj, D2=10L_d,
  D3=8C(J)+22(J+d-n-1)+E_(J+d-n-1)+22, Delta=2^D2*3^D3,
  and Kstar=D2+11+nu+38(d-n), where nu is as in L11212.
  For every D>=Dstar, form U,V from the complete specialization X as
  in L11178 and I_D={Delta*(27U,35U+cV):P in M_D} subset Z^2.
  Then Sat_odd(I_D)={(a,b) in Z^2:a*xi+b=0 mod 2^Kstar},
  where Sat_odd(I)={v in Z^2:ov in I for some positive odd integer o}.
  Two explicit polynomial tuples supported on {0,...,n-1,n} and
  {0,...,n-1,d} have image determinant of binary valuation Kstar.
  Every nonzero vector in the saturated image has an integral polynomial lift
  whose complete individually normalized source pair is that vector's
  primitive pair up to sign. A suitable J exists in [J0,J0+11] for
  every integer J0>=0. No integral-image equality, affordable bound
  on arbitrary polynomial preimages, source irrationality or native
  realization is asserted.
status: proved
tier: 0
depends_on: [L11178, L11207, L11212]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T01:15:37Z
---

# Explicit polynomial image after odd saturation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11214_polynomial_image_odd_saturation/_proof|_proof]]: Two supported polynomial relations realize the entire expected binary source lattice at an explicit degree, with individual pair refunds.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete source identity and common denominator]],
[[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|the formal polynomial equations and specialization]], and
[[theory/models_computation/L11212_quadratic_newton_pivots/_index|the exact Cramer source valuations]].

The result makes
[[theory/models_computation/L11208_polynomial_specialization/_index|rational-direction lifting]]
explicit at a uniform degree and identifies the binary image. The cubic
degree remains costly in a coefficient-norm bound. It does not impose
that cost on a complete source pair once its individual content is
calculated exactly.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part polynomial_refunds
```

The finite replay reconstructs eight cofactor image bases and sixteen
integral polynomial preimages, plus three boundary or larger-degree cases
with six further lifts. The universal statement rests on the proof.

## Roadmap

The image description and individual refunds are complete. The
[[theory/models_computation/L11202_binary_image_useful_consumer/_index|Gauss consumer]]
still needs unbounded first minimum, which is exactly irrationality of
the actual value. The
[[research/models_computation/source_arithmetic_tools/mahler/polynomial_pivots|source-line and coefficient-metric suppliers]]
remain open, as do all native transfers.
