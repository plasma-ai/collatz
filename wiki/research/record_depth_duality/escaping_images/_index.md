---
name: research/record_depth_duality/escaping_images
desc: "Open boundedness routes through escaping images, signed dyadic deficits or cofinal cutoff windows, with matching FAST and exact native barriers."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T14:54:46Z
---

# research/record_depth_duality/escaping_images

[[research/record_depth_duality/_index|..]]

[[research/record_depth_duality/escaping_images/ancestry_pressure|ancestry_pressure]]: Exact failures of local ancestry pressure and the remaining source-preserving certificate for pruned sibling heights.

[[research/record_depth_duality/escaping_images/cutoff_windows/_index|cutoff_windows/]]: A cofinal first-passage route to boundedness, exact maximum-class cutoff compression, narrow-window depth and scoped local charge obstructions.

[[research/record_depth_duality/escaping_images/dyadic_comparison|dyadic_comparison]]: A complete conditional depth/FAST sketch using signed dyadic ranks, with exact gluing and scoped local obstructions.

[[research/record_depth_duality/escaping_images/evidence/_index|evidence/]]: Reconstruct native escaping images, signed dyadic comparisons, complete ancestry witnesses and original-root interval exclusions.

[[research/record_depth_duality/escaping_images/record_clocks/_index|record_clocks/]]: Record clocks and first exits have an exact crossing interface; joint native excursion charges and a binary macro floor remain open suppliers.

[[research/record_depth_duality/escaping_images/residue_fast|residue_fast]]: Canonical signed endpoints, density-matched FAST, and the precise failures of separate run and full-period image estimates.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|boundedness
of every positive integer shortcut Collatz orbit]]. This is an alternative
supplier for arbitrary-path depth in the
[[research/record_depth_duality/characteristic_hard_factors/_index|complete
hard-factor sketch]]. It bypasses the hard-factor floor if its own
image bound can be proved; no implication from that floor to pressure
or a dyadic deficit budget is known. The depth suppliers and matching
FAST remain open.

## Complete conditional consumer

Write $D(y)$ for the greatest length of a literal path ending at $y$
whose preceding values are positive and below $y$. A divergent orbit's
strict record times satisfy $\tau_i\le D(R_i)$. Define $E_0(Y)$ as all
integers in $[1,Y)$ whose orbit first exits that interval, and put
$E_{m+1}=T(E_m)\cap[1,Y)$ and $N_m=|E_m|$.

1. **Finite interface, proved.**
   [[theory/models_computation/L9548_escaping_image_depth/_index|L9548]]
   gives $D(y)\le m+N_m(Y)$ when $y\le Y$ is a divergent endpoint,
   and gives the exact loss $N_m-N_{m+1}=e_m+c_m$ from exits and native
   collisions. The image is exactly the set of escaping vertices with
   ancestry height at least $m$.
2. **Pressure [GAP EP].** Prove an integer $b\ge1$, constants $0<\rho<1$, $B>0$
   and $q_0$ such that, for $q\ge q_0$ and every $m\ge0$,

   $$N_m(2^q)>Bq\quad\Longrightarrow\quad
   N_{m+b}(2^q)\le\rho N_m(2^q).$$

   This concerns the full maximal escaping images. Then L9548 gives
   $D(y)\le C_0\log_2y+O(1)$ at divergent endpoints, where
   $C_0=b/\log_2(1/\rho)+B$.
3. **Matching FAST [GAP F].** For some $C>C_0$, exclude divergent orbits
   with $\tau_i\le C\log_2R_i$ eventually. One sufficient input is
   the distinct-source floor of
   [[theory/models_computation/L9551_distinct_residue_fast/_index|L9551]]:
   at a density $p<(1+1/C)/\log_2 3$, every sufficiently long canonical
   distinct path with at least $pm$ odd inputs has original source at
   least $2^{\beta m}$ for a fixed $\beta>0$.
4. **Conclusion, conditional.** The depth bound places every divergent
   orbit in the class excluded by the matching FAST theorem. Therefore
   these two open inputs would prove boundedness.

The finite pressure candidate is $(b,\rho,B)=(16,3/4,4)$. It would
give $C_0=16/\log_2(4/3)+4<43$. The choice $C=43$, $p=16/25$
satisfies $(16/25)\log_2 3<44/43$. These strict comparisons are
exactly $3^{39}<2^{62}$ and $3^{688}<2^{1100}$. Neither the pressure
nor the source floor at this density has been proved. A floor at one
density near one need not match this depth coefficient.

The [[research/record_depth_duality/escaping_images/dyadic_comparison|signed
dyadic comparison]] supplies a second complete conditional route.
[[theory/models_computation/L9553_dyadic_deficit_depth/_index|L9553]] proves
that a cumulative deficit bound with parameters $b,B$ gives coefficient
$C_0=b+B$. Its antecedent is the open
[[theory/models_computation/L9558_dyadic_deficit_budget/_index|L9558]].
The same matching FAST requirement applies, with the coefficient actually
supplied. In either route, a logarithmic residual image size after a
logarithmic number of steps suffices; sub-unit counting error is unnecessary.

The [[research/record_depth_duality/escaping_images/cutoff_windows/_index|cofinal cutoff-window route]]
needs logarithmic first-exit control only at unbounded selected cutoffs.
L9559 proves its matched fixed-start consumer; L9560 compresses bad cutoffs
by capped future-maximum classes. L9561 bounds distinct paths within a
ratio-three window, while L9563 and L9564 record local charge failures.
The cofinal supplier L9562 and matching source floor remain open; the
finite compression does not provide either uniform estimate.

## Current mathematical standing

The [[research/record_depth_duality/escaping_images/ancestry_pressure|ancestry
analysis]] proves that local sibling balance and uniform exponential
ancestry volume cannot supply pressure. The
[[theory/models_computation/L9550_unary_root_interval_cover/_index|original-root
unary cover]] gives exact finite exclusions through dyadic exponent 665.
Its open extension must retain the heights of siblings removed by pruning.
Full-tree unary guards alone do not cover the pruned images.

[[theory/models_computation/L9555_dyadic_forest_gluing/_index|Exact dyadic
gluing]] retains the native root-to-leaf returns between complete forests.
[[theory/models_computation/L9556_retained_unary_grafts/_index|Complete unary
destinations]] nevertheless admit unbounded retained join excess, and
[[theory/models_computation/L9557_separable_deficit_cost/_index|separate positive
component maxima]] have linear cost in the interval size for every fixed lag.
The signed global budget keeps cancellations that these stronger local
budgets discard. Its finite test is unrefuted, and its uniform estimate
remains open. The [[theory/models_computation/L9554_flat_word_cover_cost/_index|flat
full-forest word-cover obstruction]] has a specified representation scope;
it does not prohibit every compact representation or induction.

The [[research/record_depth_duality/escaping_images/residue_fast|residue
analysis]] identifies the fixed integer and matching density needed by
FAST. Signed reflection and single-run valuation estimates are exact,
but neither supplies the necessary uniform source floor.

Sublinear depth is already available at author standing from
[[theory/models_computation/L7954_odd_window_depth_bound/_index|L7954]]:
$D(y)=O(y^{H(1/\log_2 3)}\sqrt{\log(y+1)}+\log^2(y+1))=o(y)$.
That bound does not justify replacing the actual height $Y$ by the image
cardinality $N_m$: relabeling vertices by their ranks changes the map.

The claims L9547 through L9557 are author-recorded tier 0; L9558 is open. Their
[[research/record_depth_duality/escaping_images/evidence/_index|executable
evidence]] checks the finite native interfaces and counterexamples. There
is no strict-weakness certification, proof of the uniform inputs, or proof
of L529. Native $3x-1$ and $5x+1$ cycles remain intact. Their finite
escaping graphs can satisfy the same tested pressure while the forward
FAST problem and its required density differ.
