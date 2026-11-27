---
name: research/spine_potential/late_source_green/labelled_windows
desc: "Labelled second windows, source-grouped finiteness, and the remaining complete incoming-measure correlation."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:54:55Z
---

# research/spine_potential/late_source_green/labelled_windows

[[research/spine_potential/late_source_green/_index|..]]

[[research/spine_potential/late_source_green/labelled_windows/diagnostics|diagnostics]]: Finite Fourier, ancestry, cost-moment and original-price controls with explicit truncation and arithmetic limits.

[[research/spine_potential/late_source_green/labelled_windows/evidence/_index|evidence/]]: Exact labelled-window guards and finite Fourier, incoming-measure and cost-moment diagnostics.

[[research/spine_potential/late_source_green/labelled_windows/failed_implications|failed_implications]]: Scoped failures of critical-balance, full-window uniformity and bounded-profile closures, with the live ancestry repair.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|absence of divergent positive shortcut orbits]].
The complete fixed-source Green norm remains open. All proved links below
are author-recorded; none establishes that norm.

Put s=1/4, lambda_t(n)=3^o_t(n)/2^t and
v(n)=2^v_3(n+1)/(n+1)^(5/4). Let sigma(n) be the first t>=1 with
T^t(n)<=n/2, infinity allowed, and h(n)=floor(log_2 n). The completed
half-descent transfer Q and b=sum_j Q^j v are those of
[[theory/spine_potential/L8953_half_descent_green_identity/_index|the exact half-descent construction]].
The original source and its price remain attached after every reset.

## Complete sketch

1. L8953 pays the complete incoming measure b, its source tail, and every
   power moment below 1/4. It does not pay unfinished heads.
2. [[theory/spine_potential/L8956_paid_half_descent_windows/_index|The finite-horizon split]]
   pays the first h(n) steps of every head and the full head at 1.
   The remainder is sum b(n)L(n), where
   L(n)=sum_(h(n)<=t<sigma(n))lambda_t(n)^s.
3. [[theory/spine_potential/L8959_labelled_second_window_bounds/_index|The labelled second-window bounds]]
   pay the second window under the original v, and under complete b
   on the cohort z=T^h(n)(n)<n. The incoming factor and original
   threshold n/2 are retained. The canonical coasting row witnesses
   already terminate by their first size window.
4. **[GAP 1]** Lift the source-weighted estimate to complete b on the
   expanded cohort z>=n and control every subsequent boundary.
   [[theory/spine_potential/L8962_late_head_moment_bound/_index|A uniform higher-moment bound]]
   is a tested sufficient supplier. Its required ancestry/cost
   correlation remains unproved.
5. Such a bound implies
   [[theory/spine_potential/L8957_late_head_summability/_index|LATE-HEAD]],
   hence the full Green norm. The
   [[theory/spine_potential/L8952_finite_norm_excursion_consumer/_index|distinct-integer consumer]]
   then gives EXC(36/5) and L529.

The [[theory/spine_potential/L8958_source_grouped_green_finiteness/_index|source-grouped finiteness theorem]]
shows that each late head being finite is already equivalent to L529.
Summability is an additional requirement, not known necessary for L529.
This implication is not a prohibition on aggregate or finite-window methods.

The [[theory/spine_potential/L8960_full_window_fourier_concentration/_index|whole-band Fourier concentration theorem]]
refutes full h-bit uniformity for the whole band with flat or v weights.
It does not refute a survivor-conditioned law, a nonuniform main term,
or lower-resolution estimates with the threshold labels retained.

The [[theory/spine_potential/L8961_half_descent_ancestry_tail/_index|omitted-ancestry bound]]
makes the limitation of a finite incoming-measure experiment explicit.
The [[research/spine_potential/late_source_green/labelled_windows/diagnostics|finite tests]]
and [[research/spine_potential/late_source_green/labelled_windows/failed_implications|scoped failed implications]]
retain the evidence and exact remaining gaps.

## Required hard instance

Write GE_bin for exclusion of a positive integer whose whole parity word
is an infinite concatenation of 1101110 and 1110110, with 1 meaning odd.
The Green route must exclude these trajectories. Each block has five odd
inputs and seven steps, so at block boundaries its coefficient is
(243/128)^j. If such a source m existed, its un-killed contribution would
include v(m) sum_j (243/128)^(j/4), which is infinite. Finiteness of the
proposed norm would therefore exclude it.

This is a conditional exclusion by the still-open supplier. No ordinary
integer realization or nonrealization of those infinite words is established
here. GE_bin remains an explicit hard instance for the expanded-cohort
and all-horizon estimate; paying finitely many windows does not settle it.
No bounded-depth or recurring local-clearance observation is used to
discard its cost.

## Controls and continuation

Native minus retains the expanding 5,7,10 cycle with coefficient 9/8;
its head is not killed. Native five loses the positive fractional mean
and large-source contraction. Exact integer parity words, positive
predecessor guards, strict descent of reset sources and distinct integer
states remain essential.

The next mathematical task is the complete-b correlation on the expanded
labelled cohort, using its actual ancestor paths. A uniform integrable
cost-level estimate or the stated higher-moment supplier would suffice.
The first tests do not refute these candidates; a larger unstructured
orbit census would not supply the missing uniform estimate.
