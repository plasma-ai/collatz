---
name: theory/models_computation/L11182_quadratic_odd_coset_height
title: "Affordable odd cosets for the full quadratic source"
desc: "The missing source-specific inhomogeneous height bound after exact nonvanishing and local conductor are known."
tags: []
sources: []
id: L11182
statement: |
  Use L11178's binary source and kernel. Put c=5/3, beta=12/5,
  d=ceil(c*n), J=floor(beta*n), h=8log_2(3),
  H=h*(c/2-1/3)/(c-1)+(h-10)*((c^2+c+1)/6+beta*(c+1)/2),
  G=5*(beta+1)^2-h*beta^2/2-H and G_odd=G+5.
  There exist delta,C>=0 with delta<G_odd and an integer n0>=1,
  all independent of the binary tape, such that for every tape and
  every n>=n0 there is lambda in Gamma with lambda_n odd and
  max_j|W_j lambda_j| <= 2^((H+delta)*n^2+C*n).
status: open
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:25:38Z
---

# Affordable odd cosets for the full quadratic source

[[theory/models_computation/_index|..]]

***

**Standing.** Open. The definition and nonempty odd coset consume
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the exact conductor theorem]].
The stronger uniformity over every binary tape is intentional. Its
relationship to a native positive-integer supplier has not been
proved strictly weaker; no keystone classification is asserted.

**Consequence.**
[[research/models_computation/source_arithmetic_tools/mahler/construction|The complete-price calculation]]
shows that the statement would exclude a rational value of xi for
every tape in this quadratic family. It would in particular supply
nonvanishing at one fixed positive integer original in this family.
It would not acquire arbitrary native itineraries or other grammars.

**Failure of generic geometry.** A saturated graph lattice
{(x_1,...,x_(k-1),y,Qy)} has determinant sqrt(1+Q^2), k-1 unit
directions and an odd-y coset of minimum norm sqrt(1+Q^2). Choosing
Q=2^(k^3) separates that coset from the determinant's k-th root
by an unbounded quadratic surcharge. Thus index two, saturation and
a first-minimum estimate alone do not imply this statement. This
graph lattice is not the specified source kernel.

**Finite evidence.**
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|Exact witnesses]]
include constant, Thue, complementary and seeded binary tapes at
bounded orders. They establish no uniform estimate.

## Roadmap

An inhomogeneous construction substitutes lambda_n=1+2z_n in
A*lambda=0. It is integrally soluble by L11178; its weighted height
is open. A proof must exploit the actual q-exponential coefficients
and their valuation assignment structure beyond determinant volume.
Source-conditioned versions could suffice for a narrower native
consumer if their complete source and endpoint prices are proved.
[[theory/models_computation/L11183_common_root_height_contraction/_index|Common-root removal]]
already supplies a nonzero coefficient pair at the first-minimum
bound, but not a nonzero value. The equivalent metric formulation
up to polynomial factors uses the
[[theory/models_computation/L11185_weighted_odd_dual_distance/_index|full weighted dual distance]];
no source-specific lower bound for that distance is established.
