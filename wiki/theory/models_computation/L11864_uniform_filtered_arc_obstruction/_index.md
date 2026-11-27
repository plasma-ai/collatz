---
name: theory/models_computation/L11864_uniform_filtered_arc_obstruction
desc: "No single nonannihilating integer filter puts all no-000 binary tails into one closed torus arc of width one ninth."
tags: []
sources: []
id: L11864
statement: |
  Let c(x)=sum_(j=0)^d c_j x^j be an integer polynomial with c(9/8)!=0.
  For every infinite binary tape e avoiding 000 define
  z_n=sum_(k>=0)e_(n+k)8^k/9^(k+1), C(e)=sum_j c_j z_j.
  The set of C(e) modulo one is not contained in any closed torus arc
  of length 1/9. The conclusion also holds when the tapes are required
  not to be eventually constant.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:25:51Z
---

# theory/models_computation/L11864_uniform_filtered_arc_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11864_uniform_filtered_arc_obstruction/_proof|_proof]]: No single nonannihilating integer filter puts all no-000 binary tails into one closed torus arc of width one ninth; proof.

***

**Standing.** Author-recorded proof. No independent verification, native
exclusion theorem or proof of Collatz boundedness is asserted.

A fixed filtered-tail arc cannot cover this entire symbolic class.
The actual-band problem with integer nearest parts remains separate.

The argument is in [_proof.md](_proof.md). Its finite witnesses and checks
belong to the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/_index|integer-source evidence owner]].
The analytic proof, rather than a finite sample, supports any infinite or
almost-sure conclusion.

## How to verify

Read the statement and proof, then from the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/main.py
```

The evidence page identifies the exact finite coverage and limitations.

## Roadmap

The stated result has an author-recorded proof. Independent review remains
outstanding. Its use in the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters|positive-filter route]]
does not discharge original-integer coverage or the full boundedness consumer.
