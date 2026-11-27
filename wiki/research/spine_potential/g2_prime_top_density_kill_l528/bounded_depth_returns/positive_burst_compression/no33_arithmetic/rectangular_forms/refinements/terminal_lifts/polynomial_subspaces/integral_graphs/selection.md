---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/selection
title: "Terminating free inputs and degree padding"
desc: "The residual is exact and its lift is paid; cofinal integral termination, parity and height remain open."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T21:16:09Z
---

# Terminating free inputs and degree padding

***

Use $A(Y)$, $K_L$, the free columns and $\Psi_L$ from
[[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|the uniform graph theorem]].
The map $f\mapsto(-[Gf]_{\le L},f)$ is an integral bijection between
$\ker\Psi_L$ and $K_L$. The nonunit residual contains the missing
arithmetic: an arbitrary formal input does not terminate.

The full-frame selector FS needs cofinally $n+1$ free inputs of degree
$L\le2n^2$ and height at most $2^{6n^2}$ whose values at $8/9$ are
independent. Their price is at most

$$128(n+1)(L+1)2^{3n}72^LH_f<R_n\qquad(n\ge10).$$

An odd determinant of free constants suffices for independence. Such
frames exist at some degree: adjugate relations with free block
$\det B\,I$ have constant matrix $I$. But even the zero-window Gaussian
pivot determinant has degree $n(n^2-1)/6$; this construction can be cubic.
[[theory/models_computation/burst_compression/L4499_corner_paid_frame/_index|The explicit corner correction]]
and the constant formulas give cheap quadratic frames without an adjugate.
For a constant-one window the Gaussian formula has exponent
$m+j(n-m)$; keep $j=0$ and divide each $j\ge1$ vector by its common
$Y^n$. Its exponents become $(j-1)(n-m)$, and its free constants again
form a diagonal matrix of units.

The exact parity obstruction is sharper than rational regularity.
[[theory/models_computation/burst_compression/L4661_rational_degree_odd_frame/_index|Rational maximal minimal degree alone does not supply an odd frame]].
The degree-58 and degree-90 fixtures fail, while degree 59 and 91
respectively admit paid odd frames. Characteristic-two elimination
shows that $L\ge d_{\max}(\mathbb F_2)$ is necessary. The annihilator-sensitive bound in
[[theory/models_computation/burst_compression/L4664_torsion_annihilator_lifting/_index|L4664]]
is sufficient over the integers. A uniform paid bound on its degree and
coefficient height together remains unproved. The permanent
specialization index of L4491 is a separate obstruction to surjectivity
onto the ordinary evaluated lattice, not an obstruction to rational
spanning or an odd character by itself.

The weaker single-input target TO, recorded as
[[theory/models_computation/burst_compression/L4662_cofinal_odd_free_input/_index|L4662]], asks only for

$$f_0(0)\text{ odd},\quad\Psi_L(f)=0,\quad
L\le\lfloor5n^2/2\rfloor,\quad H_f\le2^{\lfloor7n^2/2\rfloor}.$$

The terminal graph price $576\,72^LH_f$ is below $R_n$ for $n\ge6$.
L4486's exact odd coordinate and L4485's weighted tail then avoid the
entire source line. This pays a specified arithmetic class, rather than
assuming a short nonzero vector lies in that class.

Degree padding has a concrete exact operation. Once $L\ge d_{\max}(\mathbb Q)$,

$$K_{L+1}(\mathbb Z)=\operatorname{sat}
\bigl(K_L(\mathbb Z)+YK_L(\mathbb Z)\bigr).$$

Predictable degree proves the rational equality; clearing denominators
and intersecting with the integer coefficient lattice proves the displayed
one. The shift itself does not enlarge coefficient height, but saturation
and the next $9^L$ specialization remain costs. The next construction
must track the odd free image and height through this exact prolongation,
using the binary increments to bound how much padding is needed.
The one-degree repairs are a first test of this mechanism, not its proof.

No exact implication to or from a separately recognized published open
problem is established for FS or TO: none known. Their proved implication
is the stated conditional binary-ramp source exclusion. The converse,
their relation in strength to L528, and actual H2 supply are unknown.
The two selectors are distinct sufficient conditions; no equivalence
between them is asserted.


The scalar replacement $S_{\mathbb Q}-(r-1)d_{\min}(\mathbb F_2)\le5n^2/2$
is [[theory/models_computation/burst_compression/L4663_scalar_degree_surrogate/_index|false on the fixed all-zero word]],
even though that word has cheap odd inputs. The actual torsion annihilator
avoids this imbalance cost. It controls degree, not height.

[[theory/models_computation/burst_compression/L4665_eventually_alternating_ramps/_index|Eventually alternating ramp words]]
have a different cofinal paid construction whose entire tail is directly
nonzero. Its specified free constant can be even; it is not an instance
of the odd selector.

For balanced pairs, [[theory/models_computation/burst_compression/L4666_balanced_pair_gaussian_residual/_index|the exact Gaussian residual]]
reduces the equation count while retaining $Sf=0$ and $UCf\equiv0\pmod D$.
The next step is a paid integral odd input of this residual, using degree
slack and keeping the reconstruction divisibility. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/height_and_frames|tested frame conversions and finite obstructions]]
do not supply a uniform height bound. General binary words and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/scope|whole-target coverage obligations]] remain separate gaps.
