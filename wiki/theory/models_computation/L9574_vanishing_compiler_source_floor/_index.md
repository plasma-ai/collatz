---
name: theory/models_computation/L9574_vanishing_compiler_source_floor
desc: "A uniform family of native affine compilers with maximal slope tending to zero excludes one fixed positive binary source."
tags: []
sources: []
id: L9574
statement: |
  Let p=3^h>q=2^b with integers 0<h<b, and d>=0 integral.
  Consider qg'=pg+d+epsilon, epsilon in {0,1}, with its exact integer
  guards. A uniform t-symbol native affine compiler means rational maps
  y=u_s g+c_s, u_s>0, integral on each full binary source cylinder,
  and nonempty shortcut words on every de Bruijn edge preserving the
  affine endpoints and all parities. Put delta=max_s u_s.
  Every positive integer g with an infinite input path satisfies
  g>2/delta-(d+1)/(p-q). Hence a sequence of such compilers with
  delta tending to zero excludes every positive infinite input source.
  This is a conditional implication; existence of the compiler family
  is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:30:15Z
---

# theory/models_computation/L9574_vanishing_compiler_source_floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9574_vanishing_compiler_source_floor/_proof|_proof]]: A uniform family of native affine compilers with maximal slope tending to zero excludes one fixed positive binary source.

***

**Standing.** Author-recorded, tier 0; no independent verification or Lean proof.

Read the [complete argument](_proof.md).

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/_index|native-compiler sketch]] states the complete consumer and its unpaid inputs. Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|executable evidence]] reconstructs the finite certificates; it does not establish an infinite positive integer orbit or exclude one.

## Roadmap

The stated result is closed at author standing. The uniform original-source exclusion and the complete boundedness problem remain open.
