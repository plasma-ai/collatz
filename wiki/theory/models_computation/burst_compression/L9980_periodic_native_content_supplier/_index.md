---
name: theory/models_computation/burst_compression/L9980_periodic_native_content_supplier
title: "An integral periodic basis excludes eventual binary periods through nine"
desc: "A full integral periodic point basis pays rational-source exclusion through period nine after exact native-content division."
tags: []
sources: []
id: L9980
statement: |
  For period p>=2 local binary data, support d=pn and center M>=pn, the explicit Q,Q_i interpolation rows in the proof are integral polynomials, have full point rank 1+n(p-1) at 8/9, coordinate coefficient-l1 height at most 2^n, and degree at most p(p-1)n^2/2+floor((pn+s)^2/(2p(p+1)))+(p-1)(p-2)/2, where s is the number of ones per period. At M=18n, 2<=p<=9, n>=2, exact native-content pricing gives every original pair surplus at least c_p n^2+b_p n+a_p, with c_p=541.5-1.5p-(324+p)log2(3)>0, b_p=160.5-1.5p-(106+3p)log2(3), a_p=7-log2(5)-(p-1)(p-2)log2(3). Consequently no fixed eventually periodic binary word of period at most nine is an eligible increasing-ramp source; its full two-adic series value F_2(128/243) is irrational. The exceptional prefix remains unchanged and fully charged.
status: proved
tier: 0
depends_on: [L9978, L9979, L4467]
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:22:16Z
---

# An integral periodic basis excludes eventual binary periods through nine

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9980_periodic_native_content_supplier/_proof|_proof]]: Exact author argument, with its mathematical scope and controls.

***

The [argument](_proof.md) uses
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed word, exact coefficient body, and original-pair conventions]].
The statement is author-recorded at tier 0. No independent review or whole-pillar
conclusion is asserted. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/_index|The executable evidence]]
checks its finite instances and controls, not the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|L9978 supplies full original-image rank two and the fixed-rational-source consumer]]; [[theory/models_computation/burst_compression/L9979_native_content_original_pair_price/_index|L9979 supplies exact coordinate and native-content pricing]]; [[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467 identifies an eligible increasing-ramp source with a fixed rational series value]].

## Roadmap

The stated proposition is closed at its recorded scope.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|The source-exclusion sketch]] keeps the stronger uniform
integral-height and original-image obligations explicit.


**Relation to the integer exclusion.** [[theory/models_computation/burst_compression/L4475_periodic_binary_ramp_windows/_index|L4475 already excludes ordinary integer values on cofinal periodic windows through period nine]], allowing the phase and period to vary between windows. The eventual-period integer-source class is therefore already covered. The present result supplies an actual full integral point span and rational-value exclusion at the charged profile price. It does not enlarge the known periodic integer-source class. L4475 is comparison context, not a premise in this proof.
