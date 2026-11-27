---
name: theory/spine_potential/L8968_transported_image_resolution
desc: "High-resolution transported birth laws concentrate near zero while exact residue transfer consumes its input resolution."
tags: []
sources: []
id: L8968
statement: |
  Use T,lambda,v and phi as in L8963. Normalize the band measure
  assigning weight v(m)lambda_K(m)^(1/4)
  to T^K(m), 2^K<=m<2^(K+1). Put
  c_*=log_2(3)3^(1/4)/(1+3^(1/4)). For every c>c_* the first
  Fourier character modulo 2^floor(cK) tends to one, and total
  variation distance from the uniform residue law tends to one.
  Separately, for integers J,k>=0 the weighted k-step residue
  kernel P_(J,k) sends the uniform probability U_(J+k) to phi_s^k U_J.
  For a nonnegative input vector mu of mass m0,
  ||P_(J,k)mu-m0 phi_s^k U_J||_1
  <= (3/2)^(ks)||mu-m0 U_(J+k)||_1, with s=1/4.
status: proved
tier: 0
depends_on: [L8963]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T16:50:37Z
---

# theory/spine_potential/L8968_transported_image_resolution

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8968_transported_image_resolution/_proof|_proof]]: High-resolution transported birth laws concentrate near zero while exact residue transfer consumes its input resolution. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination,
formal verification, or solution of L529 is asserted.

**Dependency roles.** [[theory/spine_potential/L8963_transported_seed_moment/_index|L8963 supplies the weighted product estimate and endpoint bracket]]. The finite residue kernel is derived directly.

The [complete argument](_proof.md) gives the hypotheses, boundaries and
scope. The [[research/spine_potential/late_source_green/transported_seed/evidence/_index|shared executable evidence]]
retains exact inputs, coefficient certificates and selected finite controls.
The finite checks do not replace the universal analytic arguments.

## Roadmap

The stated result is proved at author scope.
The [[research/spine_potential/late_source_green/transported_seed/_index|transported-source sketch]]
keeps the remaining all-horizon source-price estimate explicit.
