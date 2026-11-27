---
name: theory/g1_tower/L12225_local_length_price_obstruction
desc: "Actual finite exit blocks have exponentially large optimal endpoint price, even after genuine adaptive widening and full uniform precision."
id: L12225
statement: |
  No fixed exponent K gives mu_C/2^W <= (1+L)^K for every actual positive
  3x+1 source beginning with a literal block E^r O E O^3 E, where L=r+6,
  mu_C is the complete odd-saturated original-image nonroot norm minimum
  for Y-degree at most four, z-degree cap D=2 and contact order N=5,
  and W is that image's exact uniform binary evaluation conductor.
  Specifically, for all sufficiently large even r, let
  l=36 floor(2^(r/2)/36)+13, m=(16l-1)/3, and x0=2^r(2m-1).
  Then 3 divides C=x0+1, so x0 is an actual odd-run exit, W=r+6,
  mu_C=l 2^W, and log2(l)=r/2+O(1).
status: proved
tier: 0
depends_on: [L12224]
created: 2026-10-29T09:29:01Z
updated: 2026-10-29T09:29:01Z
---

# theory/g1_tower/L12225_local_length_price_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12225_local_length_price_obstruction/_proof|_proof]]: An explicit family of positive integer exits leaves an exponential endpoint factor after the best adaptive local norm reduction.

***

The [proof](_proof.md) refutes the specified unconditioned local price.
It leaves open a theorem using global present-dominated status, cofinal
coverage, or correlations along one actual H1 source. It also leaves open
a different estimate that separately proves and pays additional precision
of an individual vector.

**Standing.** Author-recorded, tier 0; no independent review or formal warrant.

**How to verify.** The proof consumes the explicit minimum conditions of
[[theory/g1_tower/L12224_coupled_reset_images/_index|L12224]]. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence/_index|evidence]]
checks $r=20,l=1021,m=5445,C=11417944065$ directly, including its full
kernel and original image.

## Roadmap

The local-length estimate is excluded at its stated scope. A
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/selection|global source-conditioned quotient bound]]
is the remaining proposed repair.
