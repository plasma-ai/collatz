---
name: theory/models_computation/L5623_native_one_seam_cycle_decoder
title: "L5623: native one-seam cycle decoder"
desc: "An exact signed divisor condition gives a closed integer cycle with all valuations checked, without asserting descent."
tags: []
sources: []
id: L5623
statement: "Let m>=3 be odd, c in {-1,1}, and let positive odd integers x_0,...,x_(n-1), n>=2, form a literal mx+c cycle with exponents a_1,...,a_n>=1. Put P_0=1, P_j=2^(a_1+...+a_j), Q=P_(n-1), E=sum a_i, and D=2^E-m^n. If integers t,b>=1 satisfy c(2^b-1)=tD and b<a_n, then z_j=x_j+t m^j Q/P_j for 0<=j<=n-2 and z_(n-1)=(x_(n-1)+t m^(n-1))/2^b form a positive odd integer cycle with exponents (a_1,...,a_(n-2),a_(n-1)+b,a_n-b). No maximum decrease or nonterminality is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:25:26Z
---

# L5623: native one-seam cycle decoder

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5623_native_one_seam_cycle_decoder/_proof|_proof]]: Exact signed closure condition and actual valuations.

***

Let m>=3 be odd, c in {-1,1}, and let positive odd integers x_0,...,x_(n-1), n>=2, form a literal mx+c cycle with exponents a_1,...,a_n>=1. Put P_0=1, P_j=2^(a_1+...+a_j), Q=P_(n-1), E=sum a_i, and D=2^E-m^n. If integers t,b>=1 satisfy c(2^b-1)=tD and b<a_n, then z_j=x_j+t m^j Q/P_j for 0<=j<=n-2 and z_(n-1)=(x_(n-1)+t m^(n-1))/2^b form a positive odd integer cycle with exponents (a_1,...,a_(n-2),a_(n-1)+b,a_n-b). No maximum decrease or nonterminality is asserted.

**Standing.** Author-recorded tier 0. No independent review or Lean
verification is asserted. The proof and its qualifications are in
[[theory/models_computation/L5623_native_one_seam_cycle_decoder/_proof|the argument for this statement]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/arithmetic_frieze/evidence/main.py

The shared evidence driver states its exact finite coverage. Its symbolic
checks support the written proofs; they do not replace a general-rank
argument or certify a solution of cycle exclusion.

## Roadmap

This scoped statement has no remaining author-proof obligation.
[[research/models_computation/arithmetic_frieze/seam_repairs|The related construction and failed repairs]]
explain the unresolved whole-cycle return and the limits of this result.
