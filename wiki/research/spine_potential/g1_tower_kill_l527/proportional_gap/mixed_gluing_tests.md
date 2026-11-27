---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_gluing_tests
desc: "Exact finite quotient splittings and full divided-source lattices test the remaining gluing gap."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_gluing_tests

***

The finite checks below are rebuilt by [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|the mixed-gluing evidence suite]].
All matrices, membership conditions and squared norms are exact. Decimal logarithms
are descriptive, and none of these finite checks proves Q55.

- gluing_matrix.py reconstructs Q, the integral source dual and a
  unimodular splitting (S,R) with 40 B rows and15 pure-A rows. With
  H=G_Q^-1 it verifies, exactly over Q,

      G_A=R H R^T,
      Phi=S H R^T G_A^-1,
      G_0=S H S^T-Phi G_A Phi^T,
      det(G_A) det(G_0) det(G_Q)=1.

  The full norm is n G_0 n^T+(z+n Phi)G_A(z+n Phi)^T for integral
  n,z. Gram reduction only proposes unimodular bases; these identities
  and all fiber lower bounds use the original exact metric. At a3,h6
  the Q_0-dual basis log lengths are -274.806..-273.709, while the
  forty corresponding integral A fibers have lower log bounds
  539.772..541.138. For1560 signed pairs the smallest certified lower
  log bound is539.020. At h12 the projected range is
  -864.101..-863.666 and the forty fiber lower bounds are
  1803.418..1804.442. The h12 pair sweep was not run. These test only
  specified fibers; coefficients in the full relevant ellipsoid can
  be exponentially larger. The reduced Phi denominators have up to
  23021 and76387 bits, respectively; they are not a claimed height
  obstruction, since these depend on the exact orthogonal metric.

- projected_ideals.py computes the actual A-null B projections. At a3,
  the away-2a logarithmic norms divided by20 for B0,B1 are
  (23.027,16.060) at h6 and(86.716,71.932) at h12. These suggested the
  half-dividend, but the proof is (SD)/(PD), not a fitted table.

- coordinate_divisors.py verifies (SD), computes the actual n_A and
  d_h, and checks (PD) on every row of the full HNF A-null module.
  It checks the exact index formula for C', its Smith exponent, and
  a unimodular basis for T'_h. A first-minimum lower certificate is
  1/sqrt(max diagonal(G^-1)), where G is that reduced exact Gram.

  | a,h | d_h | log index(T') | log exponent | first minimum lower | basis upper | mean |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: |
  | 3,6 | 95 | 1797.701 | 277.212 | 41.853 | 46.389 | 44.943 |
  | 3,12 | 28405 | 4958.992 | 1059.309 | 121.022 | 125.400 | 123.975 |
  | 5,6 | 3 | 2185.558 | 386.080 | 51.201 | 55.997 | 54.639 |

  Logs in the last three columns are ordinary coefficient Euclidean
  log lengths for T', not Q or Q_0. The a5,h6 control also verifies
  the divisor and repaired index with d_h=3.

- moment_boundary.py checks128 exact source/cutoff identities at
  (a,h)=(3,6),(3,12),(5,6), including each first forced moment.

- mixed_congruences.py checks200 full-source graph congruences over
  the same domain, (CHAR), the reduced U representatives, the A-term counterexamples and the failed
  extensions outside the stated k range. No omitted residue multiplicity
  or generic scalar source module is substituted for the actual one.


[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_interpolation|The interpolation tests pay full source-line membership and keep the remaining coefficient gap explicit]].
