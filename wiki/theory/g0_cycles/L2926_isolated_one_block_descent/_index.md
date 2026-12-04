---
name: theory/g0_cycles/L2926_isolated_one_block_descent
desc: "A literal affine substitution lowers primitive block count for every positive ordinary cycle with isolated ones and exponents at most two."
tags: []
sources: []
id: L2926
statement: |
  Let a nontrivial primitive positive ordinary Syracuse cycle have an
  exponent word on {1,2} with no cyclically consecutive ones. Put
  P=(1,2), E=(2). Its cyclic word admits a decomposition into
  W_r=P^r E with r>=0, at least one r positive. For any integer
  h with 0<=h<=min r, replace W_h by (1^(2h),h+2), and W_r for
  r>h by (1^(2h+2),(2,1)^(r-h-1),h+3). At corresponding boundaries
  this substitution is the affine map z=lambda_h*x+mu_h, where
  lambda_h=2/3+(16/9)(4/9)^h-5/(3*2^h) and
  mu_h=7/3+(56/9)(4/9)^h-25/(3*2^h). It produces a nontrivial
  positive ordinary cycle with the same presented odd length and
  total exponent, strictly fewer exponents above one, and strictly
  smaller minimum. Its primitive block count is therefore smaller
  than the source's. In particular a globally least-block nontrivial
  positive cycle, if one exists, contains consecutive ones or an
  exponent at least three. This does not exclude every source cycle
  in the stated subclass, since its target may leave that subclass.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T07:12:28Z
updated: 2026-12-04T04:00:22Z
---

# theory/g0_cycles/L2926_isolated_one_block_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2926_isolated_one_block_descent/_proof|_proof]]: Explicit return-word conjugacy, full ordinary reconstruction and strict block and minimum descent.

[[theory/g0_cycles/L2926_isolated_one_block_descent/evidence/_index|evidence/]]: Exact return identities, complete bounded run lists, the guarded switched source, dictionary repairs and signed controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
literal substitution, the ordinary denominator intersection, positivity,
primitive block decrease and the separate minimum comparison. It uses
no external cycle floor or logarithm estimate.

This supplies a constructive subclass of the
[[research/g0_cycles/affine_reconstruction/_index|integer block supplier]].
The rank in its least-counterexample consequence is primitive block count.
It also handles arbitrary switching of the two bounded-run blocks in
[[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|the order-sensitive return problem]],
without extending that problem's false count-only divisor. It does not
supply the maximum or complete-context bound of L2917.

For h=0 the boundary map is (7x+2)/9. For h=2 it is
(1753x+4313)/2916: W_2 becomes (1,1,1,1,4), while W_r for
r>=3 becomes (1^6,(2,1)^(r-3),5). There is no bound on the
number or order of source blocks.

[[research/g0_cycles/binary_circuit_tower/exact_checks_and_further_statements|A page on the binary circuit tower reports a bound for the image cycle at h=0]].
Let x_min and x_max be the least and the greatest source value at a
boundary between two of the letters P and E. The images of x_min and
of (3*x_max+1)/4, the value at the block boundary that follows x_max,
are run starts of the target, and their ratio exceeds
(7/12)*x_max/x_min. No second reader has read it.

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2926_isolated_one_block_descent/evidence/main.py`
from the repository root. The [evidence specification](evidence/_index.md)
separates the universal algebraic proof from finite checks and controls.

## Roadmap

There is no open obligation in the stated substitution. Its extension to
mixed runs of ones and to larger exponents remains open. The
[[research/g0_cycles/dyadic_hole_lifting/reset_height/literal_block_descent|mixed-return tests]]
show the exact failure of one common affine contraction and of its tested
boundary regroupings, while retaining a source-conditioned carry repair.
