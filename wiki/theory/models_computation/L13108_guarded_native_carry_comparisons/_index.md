---
name: theory/models_computation/L13108_guarded_native_carry_comparisons
desc: "Bounded native carry paths give guarded comparison sources, with finite lookahead, denominator-17 examples and the original-time price."
tags: []
sources: []
id: L13108
statement: |
  Let 0<u<v be coprime integers. Suppose positive ordinary g_t obey
  8g_(t+1)=9g_t+e_t, e_t in {0,1}, and integer carries -v<=c_t<=u
  obey 8c_(t+1)=9c_t+v eta_t-u e_t, eta_t in {0,1}.
  Set h_t=(u g_t+c_t)/v. If the paths are infinite and h_0 is a
  positive integer, every h_t is a positive integer and obeys the
  native recurrence with digits eta. For a finite path through N,
  integral h_0 implies integral h_t for 0<=t<=N-ceil(v_2(v)/3).
  In particular, an input tiled by 00 and 11 with g_0>8 and
  g_0=8 mod17 has the smaller source (g_0-8)/17 with output tiles
  01 and 10 respectively. An input tiled by 0 and 11 with
  0<g_0=0 mod17 has smaller sources 8g_0/17 and 9g_0/17, with
  respective tile maps (0,11)->(0,01) and (0,11)->(0,10);
  their states and digits add to the original ones. A comparison
  begun at input time s has h_0<g_0 whenever theta=(u/v)(9/8)^s<1
  and g_0>theta/(1-theta), provided its integral positive output
  guard holds. No coverage of all positive sources is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T08:05:35Z
updated: 2026-10-30T08:05:35Z
---

# theory/models_computation/L13108_guarded_native_carry_comparisons

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13108_guarded_native_carry_comparisons/_proof|_proof]]: Bounded denominators recover the output guards; explicit carry edges prove the three denominator-17 rules and retain the original clock.

***

**Standing.** Author-recorded proof, tier 0; no independent verification or
Lean proof. The [proof](_proof.md) keeps the original source, the finite
denominator guard and the later-start bill separate.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/_index|research owner states the missing least-original coverage theorem and distinguishes this repair from uniform local recoding]].
The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/evidence/_index|evidence replays the explicit ordinary comparison sources and the even-denominator guard counterexample]].

## Roadmap

The guarded comparisons and their stated price are proved at author scope.
They do not exclude arbitrary eternal originals. Coverage of every possible
least positive eternal original by sufficiently cheap comparisons remains
open.
