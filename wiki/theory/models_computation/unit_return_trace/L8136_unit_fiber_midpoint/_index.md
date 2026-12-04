---
name: theory/models_computation/unit_return_trace/L8136_unit_fiber_midpoint
title: "Native unit-fiber midpoint and lower-half lattice"
desc: "For production three with even thresholds prime to three and positive determinant, the stable fiber of the unit class has even cardinality, complement reversal and central edge Q-2 to 1. Its lower half is exactly the stable states 1-Lz with z>=0 satisfying z_i=floor((3z_(i-1)+1)/Q_i); its bottom is zero exactly when L^(-1)1 is integral."
id: "L8136"
statement: "For production three with even thresholds prime to three and positive determinant, the stable fiber of the unit class has even cardinality, complement reversal and central edge Q-2 to 1. Its lower half is exactly the stable states 1-Lz with z>=0 satisfying z_i=floor((3z_(i-1)+1)/Q_i); its bottom is zero exactly when L^(-1)1 is integral."
status: "proved"
depends_on: ["L8120"]
tier: 0
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Native unit-fiber midpoint and lower-half lattice

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8136_unit_fiber_midpoint/_proof|_proof]]: Argument, exact scope and controls for the stated proposition.

***

For production three with even thresholds prime to three and positive determinant, the stable fiber of the unit class has even cardinality, complement reversal and central edge Q-2 to 1. Its lower half is exactly the stable states 1-Lz with z>=0 satisfying z_i=floor((3z_(i-1)+1)/Q_i); its bottom is zero exactly when L^(-1)1 is integral.

The midpoint conditions and global moment do not exclude integer returns. [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120 supplies the integral native-fiber path and its order]].

**Standing.** Author-recorded tier 0. No independent verification or Lean proof is claimed.

## How to verify

Read the accompanying argument and [[research/models_computation/unit_return_trace/arithmetic_boundary/evidence/_index|Shared evidence gives the exact finite scope and replay command]].

## Roadmap

The stated result is complete at author level. [[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|The remaining exponential-moment assertion stays open]].
