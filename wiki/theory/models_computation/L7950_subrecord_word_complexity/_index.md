---
name: theory/models_computation/L7950_subrecord_word_complexity
desc: |
  L7950: parity factors on a literal sub-record path are distinct at
  the endpoint's binary precision. A pure-walk band of width below
  log2(a) therefore has depth at most twice that precision. With chi
  band crossings, the depth is at most 2(chi+1)ceil(log2(y))+chi.
tags: []
sources: []
id: L7950
statement: |
  Fix an odd integer a >= 3 and c in {-1,1}. Let T(x)=x/2 for even
  positive x and T(x)=(a*x+c)/2 for odd positive x. Suppose
  x_0,...,x_m=y is a T-orbit segment, y >= 2, and x_i<y for i<m.
  Let w_i=x_i mod 2, and let p_w(q) count distinct length-q factors
  of w_0...w_{m-1}. For every integer q with 1<=q<=m and 2^q>=y,
  m<=q+p_w(q)-1. Write H_i=log2(a)*sum_{j<i}w_j-i, including
  H_0=0 and H_m. If max_i H_i-min_i H_i<log2(a), then
  m<=2*ceil(log2(y)). More generally, for any real beta, let chi
  count the steps whose endpoints H_i,H_{i+1} lie in different
  half-open bands [beta+j*log2(a),beta+(j+1)*log2(a)), j in Z.
  Then m<=2*(chi+1)*ceil(log2(y))+chi.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:58:22Z
updated: 2026-10-27T13:35:37Z
---

# theory/models_computation/L7950_subrecord_word_complexity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7950_subrecord_word_complexity/_proof|_proof]]: Direct proof of parity-factor injectivity, the logarithmic narrow-band
depth bound, and its crossing-count extension for L7950.

***

The [proof](_proof.md) combines parity-cylinder injectivity with the
factor count of a mechanical word. Both ingredients are proved there.
The parity congruence is the mechanism of
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's remainder-class theorem]],
here derived directly for the stated odd multipliers and signs.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
verification is claimed. The argument is not dependent on a finite census.

**Scope.** The endpoint can lie on a cycle: the strict record condition
already makes the displayed finite segment injective. The bound holds for
3x-1 and 5x+1 as well as 3x+1. It excludes neither their cycles nor divergent
orbits. In particular, the crossing bound leaves paths with many crossings
uncontrolled; it supplies no bound of the form m<=C*log2(y) for unrestricted
sub-record paths.

**Integrality.** Equal q-letter parity factors would put two distinct
positive integers below y in the same residue class modulo 2^q. The proof
uses that contradiction for the actual path, without averaging words or
changing its endpoint.

## Roadmap

The factor and narrow-band bounds are proved. The unresolved total charge
for dense crossings is developed in
[[research/record_depth_duality/band_state|the endpoint-preserving band state]].
