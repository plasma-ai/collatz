---
name: theory/g1_tower/L12227_jet_and_cut_images
desc: "Homogeneous odd jets preserve the primitive image; scalar tail images and their many-cut sums have exact centered flags and nonpositive paid margins."
id: L12227
statement: |
  Let L be a rank-r integer polynomial coefficient lattice, p an odd
  prime and h>=0. Put L_h=(L intersect p^h Z^(k+1))/p^h.
  Then Sat_odd(L_h)=Sat_odd(L). If sigma_i are the p-adic valuations
  of its r nonzero Smith factors, including valuation zero, the selection index is
  p^(sum_i max(h-sigma_i,0)). For a complete prefix as in L12226,
  the full degree-at-most-k pullback has exponents 0,O,...,kO.
  For one nonzero ordinary integer C, suppose cut i has integral tail
  source C_i, length T_i, and odd-saturated tail image
  E_(w_i)(C_i)={J in Z[Z]:deg J<=k,J(C_i)=0 mod 2^(w_i)},
  with w_i>=N_i. At common precision V>=max_i(N_i+kT_i),
  pad cut i by 2^(h_i), h_i=V-N_i-kT_i.
  The complete pulled sum has basis 2^(e_j)(X-C)^j, 0<=j<=k,
  where e_0=min_i(h_i+kT_i+w_i) and
  e_j=min_i(h_i+(k-j)T_i) for j>=1.
  Its original nonroot norm minimum is exactly 2^(e_0);
  its optimal primitive margin is V-e_0=max_i(N_i-w_i)<=0.
status: proved
tier: 0
depends_on: [L12222, L12226]
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:40:36Z
---

# theory/g1_tower/L12227_jet_and_cut_images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12227_jet_and_cut_images/_proof|_proof]]: Odd saturation of homogeneous jet filters, exact index formulas, centered scalar flags and complete many-cut price.

***

The [proof](_proof.md) identifies whole images, not just their ranks or
indices. Homogeneous jet filtering of a fixed image and selection of a
primitive tail in a specified nonzero coset are different problems.
Only the former is neutral here.

**Dependency roles.**
[[theory/g1_tower/L12226_full_prefix_price/_index|L12226 supplies the complete literal pullback]];
[[theory/g1_tower/L12222_primitive_original_image_price/_index|L12222 converts the odd-saturated original-image minimum to its exact primitive price]].

**Standing.** Author-recorded, tier 0. This rules out strict gain from the
stated scalar-image mixing mechanism. It does not assert that every contact
image is scalar, or that every genuine band or cut change preserves price.

**Controls.** The same calculation applies to five and to integer signed
sources, preserving actual roots. Its hypothesis is equality with the
entire scalar congruence image; equality of evaluation gcds is insufficient.
The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/_index|finite replay]]
checks three distinct literal cuts of one fixed source, with integral
common-clearing lifts, seed seven and the multiplier-five control.

## Roadmap

The scalar and homogeneous-filter cases are settled at the stated scope.
[[theory/g1_tower/L12228_third_reset_price/_index|The next complete reset tests non-scalar images and a positive primitive-conductor layer]].
