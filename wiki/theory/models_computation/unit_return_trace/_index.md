---
name: theory/models_computation/unit_return_trace
title: "Integer-height unit-return constructions"
desc: "Literal firing complexes, raw binary maps, exact obstructions and the uniform boundary equation."
created: 2026-10-27T16:48:27Z
updated: 2026-10-28T05:34:54Z
---

# Integer-height unit-return constructions

[[theory/models_computation/_index|..]]

[[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120_native_height_complex/]]: An integral native-fiber chain map has a lattice-derived monomial trace and an explicit vanishing finite-height trace.

[[theory/models_computation/unit_return_trace/L8121_relative_prefix_maps/_index|L8121_relative_prefix_maps/]]: Literal cubical halving and unit addition retain phases, denominators and maximum integer height, but do not yield a cycle separator.

[[theory/models_computation/unit_return_trace/L8122_raw_binary_core/_index|L8122_raw_binary_core/]]: All raw power traces factor through the cyclic lattice quotient; an anchored insertion recovers the exact return height.

[[theory/models_computation/unit_return_trace/L8123_integral_cartier_adjoint/_index|L8123_integral_cartier_adjoint/]]: Odd-coefficient extraction with the exact binomial multiplier descends integrally and is adjoint to squaring.

[[theory/models_computation/unit_return_trace/L8124_even_threshold_halving/_index|L8124_even_threshold_halving/]]: A 26-site positive integral return gives a stable state different from half its even thresholds.

[[theory/models_computation/unit_return_trace/L8125_binary_potential_obstructions/_index|L8125_binary_potential_obstructions/]]: Exact cyclic-word ranks and a positive rational dependence rule out the specified globally monotone potentials.

[[theory/models_computation/unit_return_trace/L8126_uniform_height_correction/_index|L8126_uniform_height_correction/]]: An explicit open boundary equation is equivalent to excluding every nonterminal positive integer Collatz cycle.

[[theory/models_computation/unit_return_trace/L8127_literal_height_quotient/_index|L8127_literal_height_quotient/]]: For every odd H>=3, the same-successor reduction R(4n+1)=R(n) gives a split integral chain quotient of the height-truncated odd Collatz map, provided its unreduced successor height is retained. It preserves determinants det(I-zF), positive-power traces and cycles exactly.

[[theory/models_computation/unit_return_trace/L8128_residue_rational_rigidity/_index|L8128_residue_rational_rigidity/]]: Fix k>=1. If real rational functions R_r, one for each unit class modulo 3^k, are weakly monotone along all sufficiently large genuine odd Collatz edges, then they are one common constant. For any fixed numerator and denominator degree bound, the same conclusion holds on every sufficiently large finite height interval, even with height-dependent coefficients and poles.

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|L8129_arithmetic_density_boundary/]]: Compatible affine residue laws with an explicit precision residual and literal ordinary-height boundary.

[[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_index|L8130_subcritical_green_criterion/]]: Let h_k be the plus-three densities, s=log_2(3), lambda=3^s/6 and G_beta(y)=sum_{k>=0} beta^(-k)h_k(y). If G_(21/20)(y) is finite at every positive odd integer y>=1025, then every positive integer Collatz cycle is terminal.

[[theory/models_computation/unit_return_trace/L8131_critical_green_convergence/_index|L8131_critical_green_convergence/]]: For any deterministic map T on positive odd integers satisfying Q(n)T(n)=mn+1 with m>0 and Q(n)>=2, and any s>1, the sum of (product m/Q)^s over all finite integer paths ending at y is finite and at most y^s sum_{n odd>=1}n^(-s)/(1-(my/(my+1))^s). In particular the plus-three series sum lambda^k h_k(y), with lambda=3^(log_2(3))/6, converges without assuming cycle exclusion.

[[theory/models_computation/unit_return_trace/L8132_critical_incoming_correction/_index|L8132_critical_incoming_correction/]]: For G_c(y)=sum_{k>=0}lambda^k h_k(y), lambda=3^(log_2(3))/6, put g_c(y)=G_c(y)/(y+1/3)^(log_2(3)). For every positive odd y>=1025 with 3 not dividing y, g_c(y) is strictly greater than the sum of g_c(n) over genuine predecessors n>=1025 with 3 not dividing n.

[[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|L8133_integer_word_exponential_moment/]]: For every positive odd integer y>=1025, the critical inverse-word length distribution pi_y(k)=lambda^k h_k(y)/G_c(y) has finite exponential moment at 1/((21/20)lambda), where h_k is the plus-three arithmetic density and lambda=3^(log_2(3))/6.

[[theory/models_computation/unit_return_trace/L8134_finite_pole_majorant_barrier/_index|L8134_finite_pole_majorant_barrier/]]: Let P be the plus-three inverse operator with weights 6/3^a and beta=21/20. There is no finite positive R on positive odd integers with P R<=beta R of the form R(n)=M(n)F(n), where M is positive and nondecreasing in ordinary height and F has a finite positive 3-adically continuous extension at all but finitely many rational points of Z_3.

[[theory/models_computation/unit_return_trace/L8135_finite_arithmetic_certificates/_index|L8135_finite_arithmetic_certificates/]]: For each binary, additive, residue-polynomial and band-polynomial class specified in the proof tables, the indicated finite genuine Collatz graph has no strict forward or positive incoming correction of that class. Complete nonnegative rational dependencies of the corresponding constraints certify these assertions.

[[theory/models_computation/unit_return_trace/L8136_unit_fiber_midpoint/_index|L8136_unit_fiber_midpoint/]]: For production three with even thresholds prime to three and positive determinant, the stable fiber of the unit class has even cardinality, complement reversal and central edge Q-2 to 1. Its lower half is exactly the stable states 1-Lz with z>=0 satisfying z_i=floor((3z_(i-1)+1)/Q_i); its bottom is zero exactly when L^(-1)1 is integral.

[[theory/models_computation/unit_return_trace/L8137_source_height_remainder/_index|L8137_source_height_remainder/]]: For T(n)=oddpart(3n+1) on positive odd integers, s=log_2(3), R=6/3^s, odd B>=1 and integer k>=0, let H_(k,B)(y) sum the weights 6^k/3^A of the complete length-k words starting at positive odd n<=B and ending at a fixed positive odd y. Then 0<=h_k(y)-H_(k,B)(y)<=R^k*y^s*B^(1-s)/(2(s-1)). With u=3076/3075 and rho=R*u^(-s), the normalized remainder bound contracts by a factor less than 7/8 on B_j=256*2^j-1, k_j=128+512j.

[[theory/models_computation/unit_return_trace/L8138_integer_light_subsequence/_index|L8138_integer_light_subsequence/]]: Let h_k be the plus-three arithmetic density, s=log_2(3), R=6/3^s, u=3076/3075 and rho=R*u^(-s). For every positive odd integer y>=1025 with 3 not dividing y, liminf as k tends to infinity of h_k(y)/rho^k is zero.

[[theory/models_computation/unit_return_trace/L8139_green_first_hit_bound/_index|L8139_green_first_hit_bound/]]: Fix a positive odd integer y and 0<beta<R=6/3^(log_2(3)). If G_beta(y)=sum_(k>=0) beta^(-k)h_k(y) is finite, then every positive odd first-hit source n reaching y in k odd steps satisfies k <= (log_2(3)/log(R/beta))*log n + O_(y,beta)(log log(n+3)) as n tends to infinity through those sources.

[[theory/models_computation/unit_return_trace/L8140_repeated_word_height/_index|L8140_repeated_word_height/]]: Let a_1,...,a_r be positive integers, A=sum a_i and 2^A>3^r. If a positive odd integer n realizes J>=2 consecutive copies of this exact valuation word under T(n)=oddpart(3n+1), then either T^r(n)=n or n>2^(A(J-1)+1).

[[theory/models_computation/unit_return_trace/L8141_first_visit_cycle_boundary/_index|L8141_first_visit_cycle_boundary/]]: For T(n)=oddpart(3n+1), an odd cutoff N>=1 and s>1, kill paths below N and define F_N(y) as the sum of alpha^s over first-visit sources n>=N reaching odd y>=N, where alpha=3^k/2^A and the source y has weight one. Then F_N(y)<=y^s sum_(n>=N,n odd)n^(-s)<infinity. With K(y,p)=(3/2^a)^s for T(p)=y and p>=N, sum_p K(y,p)F_N(p)=F_N(y)-1 for acyclic y, and equals F_N(y)-1+gamma^s J_N(y) on a cycle Gamma, where gamma is its lap slope and J_N(y)=1+sum_(p outside Gamma,T(p)=y,p>=N)K(y,p)F_N(p).

[[theory/models_computation/unit_return_trace/L8142_moving_cut_first_visit_drift/_index|L8142_moving_cut_first_visit_drift/]]: Let s=log_2(3). For a positive odd y, let F_diag(y) sum (3^k/2^A)^s over all positive odd sources n>=y at their first hit of y under T(n)=oddpart(3n+1), without killing intermediate paths; include the zero-step source y. Put g_diag(y)=F_diag(y)/(y+1/3)^s. For every positive odd n>=1025 with T(n)>=1025, g_diag(T(n))>g_diag(n).

[[theory/models_computation/unit_return_trace/L8143_heavy_proper_descents/_index|L8143_heavy_proper_descents/]]: Let s=log_2(3), u=3076/3075 and rho=(6/3^s)u^(-s). For every integer r>=1 with u^r>2 there is a positive odd integer n whose first value below n occurs at odd step r and whose length-r density weight 6^r/3^A is greater than rho^r, where A is the total dyadic exponent. Thus proper first descents of arbitrarily large lengths need not contract the normalized density weight.

[[theory/models_computation/unit_return_trace/L8144_ladder_source_decay/_index|L8144_ladder_source_decay/]]: Set s=log_2(3), rho=(6/3^s)(3076/3075)^(-s), B_j=256*2^j-1 and k_j=128+512j. For every positive odd integer y>=1025 not divisible by three, H_(k_j,B_j)(y)/rho^(k_j) tends to zero, where H sums the actual density weights of complete length-k_j paths from positive odd sources at most B_j ending at y.

[[theory/models_computation/unit_return_trace/L8145_phase_height_separation/_index|L8145_phase_height_separation/]]: Phase separation and dyadic spread.

[[theory/models_computation/unit_return_trace/L8146_strip_word_certificate/_index|L8146_strip_word_certificate/]]: Exact strip counts and a width-two limitation.

[[theory/models_computation/unit_return_trace/L8147_reduced_balance_sufficiency/_index|L8147_reduced_balance_sufficiency/]]: Reduced phase constraints force local balance.

[[theory/models_computation/unit_return_trace/L8148_commuting_radix_height/_index|L8148_commuting_radix_height/]]: Commuting radix chains and the ordinary-height boundary.

[[theory/models_computation/unit_return_trace/L8149_anchored_unit_extension/_index|L8149_anchored_unit_extension/]]: The terminal rank-one anchor extends to a chain map.

[[theory/models_computation/unit_return_trace/L8150_phase_quotient_unit_trace/_index|L8150_phase_quotient_unit_trace/]]: A moving unit phase restores quotient commutation.

[[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_index|L8151_mechanical_word_denominator/]]: A denominator divisor for mechanical exponent words.

[[theory/models_computation/unit_return_trace/L8152_edited_word_coprimality/_index|L8152_edited_word_coprimality/]]: One mechanical edit above the height cutoff preserves full denominator.

[[theory/models_computation/unit_return_trace/L8153_sparse_rotation_defect/_index|L8153_sparse_rotation_defect/]]: A sparse signed defect from finitely many mechanical edits.

[[theory/models_computation/unit_return_trace/L8154_character_triangle_barrier/_index|L8154_character_triangle_barrier/]]: The character triangle bound cannot certify an empty zero fiber.

[[theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_index|L8155_cyclic_height_ceiling/]]: A uniform cyclic-range height ceiling.

[[theory/models_computation/unit_return_trace/L8156_minimum_split_count/_index|L8156_minimum_split_count/]]: Exact word counts by the unique walk minimum.

[[theory/models_computation/unit_return_trace/L8157_low_range_cycle_exclusion/_index|L8157_low_range_cycle_exclusion/]]: Low cyclic range and narrow ordinary height exclude cycles.

[[theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_index|L8158_mechanical_edit_exclusion/]]: Cycle exclusions for specified mechanical edit classes.

[[theory/models_computation/unit_return_trace/L8159_wide_pair_sieve_witnesses/_index|L8159_wide_pair_sieve_witnesses/]]: Wide positive rational profiles survive the pair and prime tests.

[[theory/models_computation/unit_return_trace/L8160_unit_carry_height_complex/_index|L8160_unit_carry_height_complex/]]: The exact unit carry lift and its finite height complex.

[[theory/models_computation/unit_return_trace/L8161_negative_exit_obstructions/_index|L8161_negative_exit_obstructions/]]: Three exact obstructions to the proposed height-boundary repairs.

[[theory/models_computation/unit_return_trace/L8162_local_range_cycle_exclusion/_index|L8162_local_range_cycle_exclusion/]]: A restricted local-range extension at slowly growing global range.

[[theory/models_computation/unit_return_trace/L8163_ordered_phase_cover/_index|L8163_ordered_phase_cover/]]: An ordered-phase mechanical cover at narrow spread.

***

These claims construct phase-aware maps on ordinary integer firing data. [[theory/models_computation/unit_return_trace/L8126_uniform_height_correction/_index|The uniform height correction]] remains open. The [[research/models_computation/unit_return_trace/_index|research argument]] states the full cycle-exclusion consumer and the exact limits of the constructed traces.

[[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_index|The local rotation divisor excludes a specified infinite word family]].
[[research/models_computation/unit_return_trace/word_boundaries/_index|The word-boundary sketch retains the tested signed-defect extension and the unresolved literal-height compatibility]].
