---
name: theory/models_computation/pair_trace/L6069_changing_label_forest
desc: "A backward-complete changing-label forest has an exact minus-map boundary selector; its size price retains the original positive-integer heads."
tags: []
sources: []
id: L6069
statement: |
  Start with an odd-type spine g_t=((3/2)^t-1,(3/2)^t), t>=0.
  Complete its inverse forest by E(u,v)=(2u,2v) and, iff u=2 mod 3,
  O(u,v)=((2u-1)/3,2v/3), identifying O(g_(t+1)) with g_t.
  The resulting coordinate pairs are distinct, u>=0 and v>0, and
  lambda=u satisfies the coherent unique-predecessor and transport
  laws BX0-BX3. For each rho>0, s_rho=ceil(u+rho*v) satisfies the
  affine size estimate Ax2 with constant 2 and every vertex escapes
  forward. No local finiteness or class-A membership is included here.
  Let R(b)=3b/2 for even b and (b-1)/2 for odd b, B_0={0}, and
  B_(k+1) be the disjoint union, over c in B_k, of
  {(2c+1)*2^h/3^h:0<=h<=v_3(2c+1)}. The first integer boundaries
  are exactly (a,3^k), a in A_k={3^k-1-b:b in B_k}; for k>=1,
  3^k-2^k<=a<3^k. Every noninteger-label vertex is uniquely
  (u,v)=(3^k*(3/2)^q-1-b,3^k*(3/2)^q), q>=1, b in B_k.
  Their count with s_rho<=B is O_rho(B^(log(2)/log(3))).
  For the actual positive shortcut map T, put A_t(m)=3^O_t/2^t,
  L_t(m)=T^t(m)/A_t(m), and G_s(a)=sum_(m,t:T^t(m)=a)A_t(m)^s.
  For s>1 the sum of v^(-s) over all integer-label forest vertices
  equals 1/(1-2^(-s))+sum_(k>=1)3^(-ks)sum_(a in A_k)G_s(a),
  as an identity in the extended nonnegative reals. With A=union_(k>=1)A_k,
  the forest is locally finite iff every divergent positive T-orbit
  visits A finitely often. If a fixed forest ancestor basin has positive
  upper size density, some ordinary positive integer has an actual
  ancestor set of positive upper natural density.
status: proved
tier: 0
depends_on: [L6000, L6001, L6066]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:34:16Z
---

# theory/models_computation/pair_trace/L6069_changing_label_forest

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6069_changing_label_forest/_proof|_proof]]: Proof of the changing-label forest, its exact selector and its actual-integer counting obligations.

[[theory/models_computation/pair_trace/L6069_changing_label_forest/evidence/_index|evidence/]]: Exact selector, complete finite inverse forest, original-source and control checks for L6069.

[[theory/models_computation/pair_trace/L6069_changing_label_forest/source_price|source_price]]: The forest discount cancels on fixed-source selector hits, and late selector splices fail the original binary guard.

***

The forest repairs the missing predecessors of an added escaping ray.
It does not supply a class-A countermodel: Ax1, Ax3 and a positive-density
ancestor basin remain unproved. In particular the algebraic BX0-BX3
laws are asserted separately from the class-A hypothesis in
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96's definition of the full backward package]].
Here positive upper size density means a positive limsup of the number
of basin vertices of size at most B, divided by B; it does not assume
that the whole forest satisfies Ax1.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal carry on nonrepeating positive integer orbits]], and
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 uses that bound to obtain finite completion on divergent orbits]].
These supply the bounded L used in the local-finiteness equivalence.
[[theory/models_computation/pair_trace/L6066_green_source_flux/_index|L6066 supplies the actual-integer Green function, including repeated cycle visits]].

## Verification

Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md).
[source_price.md](source_price.md) gives the exact source sum and the
binary obstruction to a late splice. From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6069_changing_label_forest/evidence/main.py`.
The finite checks test the formulas and guards; the written argument
supplies the infinite conclusions. No independent or Lean warrant is asserted.

## Roadmap

The stated construction and equivalences are proved at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/ancestry_amplification|The ancestry-amplification sketch]] keeps actual-source avoidance,
weighted head summability, Ax1, Ax3 and basin density separate. None is
provided by the selector recursion or the sublinear fractional count.
