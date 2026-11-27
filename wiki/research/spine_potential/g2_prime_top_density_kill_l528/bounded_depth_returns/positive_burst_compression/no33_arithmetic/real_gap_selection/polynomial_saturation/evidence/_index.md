---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/evidence
title: "Exact polynomial families and specialization certificates"
desc: "Reconstruction of retained integer polynomial rows, complete specialization images, exact minima, point defects and paid Gaussian corrections."
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:46:37Z
---

# Exact polynomial families and specialization certificates

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/evidence/main.py|main.py]]: ...

***

The [research sketch](../_index.md) gives the scope and the repository-root
command for main.py. Its exit status is the verdict. All mathematical
obligations use explicit checks and remain active under Python optimization.

The six assets/joint_*.json files contain exact polynomial coefficients,
their complete homogenized vectors, the absolute local words, and integer
margin thresholds. They were constructed by joint integral coefficient-kernel
reduction. Verification does not rely on that reduction algorithm:
it checks every polynomial equation, exact evaluation, evaluated rank and
the full original denominator inequality directly.

The file assets/specialization_indices.json contains order-four words, cutoffs,
expected degree profiles, indices, coordinate ideals and exact integral
bases. The checker reconstructs the coefficient matrix and its saturated
kernel, the complete specialization image, and the saturated original
kernel. It checks equality of row lattices for each retained basis, then
matches a coordinate-ideal lower bound with that basis's height. These are
exact last minima, not just upper bounds from lattice reduction.

The compressed asset assets/canonical_13_tm.json.gz retains every primitive
integer polynomial row of the order-thirteen Thue--Morse canonical family,
its pivots, reduced evaluated basis, complete image index and height.
The checker verifies polynomial residuals, row and off-pivot degrees,
agreement with an exact modular kernel's degree profile, equality of the
integer image lattices and the specified reduction output. It certifies
the failed paid inequality without reconstructing the rational basis by
many-prime CRT. The large index is stored as an exact hexadecimal integer.

The rank-drop, balanced-digit and Gaussian families are reconstructed from
their formulas. The corner tests retain exact common polynomial division,
check every residual and evaluated rank, and decide payment by integer
comparison.

Optional construction helpers are retained under util/. For example,
from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/evidence/util/reconstruct.py joint 4 center 32
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/evidence/util/reconstruct.py canonical 13 tm
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/evidence/util/reconstruct.py corner 10 5
~~~

The optional canonical reconstruction is substantially slower than finite
witness checking. It reconstructs rational coefficients by CRT and accepts
only exact polynomial residuals and Popov conditions. Modular degree
equality then bounds every filtered rational kernel dimension in the other
direction, certifying a full rational polynomial basis. The complete
integer image index is measured after individual row clearing.

The optional joint construction eliminates only singleton and signed-pair
coefficient equations, then uses a unimodular integer reduction. It selects
rows whose exact evaluations increase rank. It is a search procedure, not
the universal theorem. Any requested output belongs in the ignored
evidence/output/ directory until a concrete witness is selected for retention.

These are author checks. They supply no independent tier and no cofinal
binary-word or actual-orbit conclusion.
