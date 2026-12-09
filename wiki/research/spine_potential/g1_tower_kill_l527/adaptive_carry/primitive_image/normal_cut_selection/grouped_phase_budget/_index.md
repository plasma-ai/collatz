---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget
desc: Complete good-window occurrence is proved; normal and rectangular coefficient constructions still require a cofinal estimate at the original source.
tags: []
sources: []
created: 2026-10-27T13:27:35Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence/_index|evidence/]]: Rerunnable exact controls for full-prefix raw images, complete paid groups, rational normal gaps, tracking and approximation repairs.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/limitations|limitations]]: Exact source, parity, tracking and approximation limitations, with their counterexamples and the remaining arithmetic repairs.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|rectangular_moments/]]: Exact signed moment quotients and source-conditioned contact prices reduce the live construction to a cofinal polynomial estimate at intermediate degree.

***

The target is L527: no divergent positive shortcut-T orbit has depths tending
to infinity along present-dominated times. The current argument uses complete
original-prefix coefficient norms. Its occurrence link is supplied by
[[theory/g1_tower/L3211_complete_good_window_groups/_index|complete disjoint groups between cofinal normal cuts]].
Its coefficient estimate (3) below remains **open**. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|rectangular moment construction]]
also gives a weaker sufficient target: polynomial decay from one fixed
old chart, with all later contacts and the original source composed.
Neither the proved selection nor the finite contracting examples establish
either estimate.
All intermediate claims used here retain author-recorded tier-0 standing.

## The complete argument

Fix one hypothetical positive integer \(M\) with a divergent H1 orbit.
Enumerate every sufficiently late pd anchor \(c_i\), with depth \(d_i\)
and exit \(e_i=c_i+d_i\). Include every letter between the exit and the
next anchor: length \(G_i\), odd count \(o_i\), positive odd toll \(A_i\).
Put \(D_i=d_i+o_i,\ K_i=G_i+d_{i+1}\), and \(\nu_i=v_3(A_i)\).
In the original variable,

$$
F_i(s)=3^{J_i}s+B_i,\qquad F_i(M)=2^{e_i}m_i,\qquad
F_{i+1}=3^{D_i}F_i+2^{e_i}A_i.                 \tag{1}
$$

The integer bank \(M\) never changes. A word with separately chosen finite
realizers does not supply this hypothesis.

1. The
   [[theory/g1_tower/L3598_short_reset_phase_mass/_index|short-reset theorem]]
   gives positive exit-clock depth mass on good edges
   \(D_i-\nu_i>d_i/32\), with \(L_i=d_i+K_i\) relatively short.
   [[theory/g1_tower/L3211_complete_good_window_groups/_index|L3211]]
   carries that mass to every large clock and extracts complete disjoint
   windows between possibly distant normal cuts. It supplies growing support,
   fixed length/depth ratio, positive linear phase mass, and an \(o(B)\)
   budget for a sum of logarithmic depth losses.
2. The full growing kernel and
   [[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|normal-cut quotient isomorphism]]
   retain the complete prefix. At \(N=2n\), a primitive image \(z=(a,b)\)
   has unique rational preimage \(P_z\), cost
   \(h_n(z)=\sum_{j=0}^n2^j3^{n-j}|[q^j]P_z|\), and least integer
   clearing with full image gcd equal to that clearing.
   [[theory/g1_tower/L3207_exact_primitive_clearing_strata/_index|L3207]]
   keeps the direction-dependent odd content and dyadic precision exact.
3. Use
   [[theory/g1_tower/L3206_paid_guarded_source_charts/_index|paid charts]]
   that preserve primitive odd slope and the character \(3\mid a,\ 3\nmid b\).
   Every chart is built from the actual source residue at its horizon.
   [[theory/g1_tower/L3209_coupled_complete_block_correction/_index|The full coefficient correction]]
   is composed with the source refinement before taking its operator norm.
   This gives the exact quantity (2), but no decay rate.
4. **Open input:** establish (3), another estimate giving cofinal
   positive-power decay of products of the complete costs, or
   [[theory/g1_tower/L3216_fixed_chart_polynomial_criterion/_index|the fixed-chart rectangular polynomial criterion]].
   The latter needs no product or return to normal degree. Rank, image
   index, separated raw phases and bounded aspect ratio do not supply
   any of these estimates.
5. Under that input, the argument below gives primitive frontier forms of
   positive-power gain at the same \(M\). The character makes their values
   nonzero, and
   [[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|the H1 subpolynomial ceiling]]
   yields a contradiction. No stronger constant ceiling is required.

## Exact remaining coefficient estimate

In a paid chart write the normalized norm in integer rows as
\(g_n(w)=\sum_j|t_{n,j}\cdot w|/\mathrm{den}_n\).
Both the source residue and the chart change are included in these rows.
For two cuts the complete cost is exactly

$$
C_{n,m}:=\sup_{w\ne0}\frac{g_m(w)}{g_n(w)}
=\frac{\mathrm{den}_n}{\mathrm{den}_m}
\max_{j:t_{n,j}\ne0}
\frac{\sum_l|\det(t_{n,j},t_{m,l})|}
     {\sum_l|\det(t_{n,j},t_{n,l})|}.           \tag{2}
$$

Indeed the old unit ball is a centrally symmetric polygon. Its vertices
lie on lines \(t_{n,j}\cdot w=0\); a convex new norm attains its maximum
on that polygon at a vertex. Evaluating at a perpendicular to \(t_{n,j}\)
gives (2). The denominators are positive because the old norm has rank two.
This is a full original-coordinate calculation after primitive division.

Here is one sufficient, unproved supplier on the complete groups of L3211:

$$
\log_2 C_{n,m}\le B(n)
-b\sum_{i\in I}(D_i-\nu_i)
+A\sum_{i\in I}\log_2(d_i+1).                 \tag{3}
$$

The constants \(b>0\) and \(A\ge0\) must remain fixed as the selected row count
grows; they may depend on the fixed aspect bound. \(B(n)\) must be a finite,
explicit function of the old complete source chart, independent of the
future endpoint. The estimate must be available for arbitrarily late complete
groups after each selected old cut. An endpoint-dependent charge or an
uncontrolled constant \(A_{|I|}\) would not supply this assertion.

The phase identity from
[[theory/g1_tower/L3210_good_reset_primitive_image/_index|L3210]]
controls ternary valuations of the unmerged tolls. It does not control the
real cross-determinant sums in (2). Proving that control is the current
hardest gap. No independently confirmed strictly weaker keystone status is claimed.

## Why the supplier would close the target

Use the disjoint extraction with \(\kappa=13/376960\), group clock length
\(B_{\rm clock}\), phase mass greater than \(\kappa B_{\rm clock}/256\),
and logarithmic loss \(o(B_{\rm clock})\).
For fixed \(A,b\), sufficiently late groups make the last term of (3) at
most half the negative phase term. Thus

$$
\log_2 C_{n,m}\le B(n)-\frac{b\kappa}{512}B_{\rm clock}.
$$

Choose the later normal cut far enough to have
\(B_{\rm clock}\ge1024\max(B(n),0)/(b\kappa)\), in addition to the
occurrence thresholds. Cofinality allows this finite additional requirement.
Then \(C_{n,m}\le2^{-b\kappa B_{\rm clock}/1024}\).
Products telescope in clock length, so decay exponentially in the elapsed
source clock and dominate any required fixed power of the normal-cut index.

The paid guarded construction preserves the admissibility of the fixed
coordinate \(w=(3,1)\). Its primitive images have nonzero value at \(M\)
and acquire the same product gain. Alternatively, transport a pair of
independent admissible vectors. The nonzero integer values are divisible
by their stated powers of two; L3195 bounds their gain subpolynomially.
This is the conditional contradiction. It does not assert (3).

## Controls deciding between repairs

The raw good-reset direction is available and nonvanishing, but
\(h_n(a,b)\ge |a|\). For bounded-increment SG1,
\(a=3^{\Theta(i^2)}\), so even its exact valuation leaves gain tending
to zero. This does not bound the full growing image. The finite comparisons
below have negative raw log gain and positive complete paired log gain;
displayed logarithms are approximate, while the sign comparisons are exact.

| Word and reset | Normal cut | Exact primitive valuation | Raw log gain, approximately | Paired log gain, approximately |
| --- | ---: | ---: | ---: | ---: |
| Thue–Morse, 12 | 190 | 205 | -66.153 | 51.145 |
| Thue–Morse, 20 | 432 | 455 | -180.743 | 110.438 |
| Shallow burst, 4 | 170 | 238 | -4.722 | 103.718 |
| Shallow burst, 8 | 326 | 460 | -23.094 | 201.160 |

The least full kernel clearings have bit lengths 76,321,566,1400 and dyadic
valuations 0,0,11,0. They are not the raw affine gcd \(3^{\nu_i}\).
At Thue–Morse anchor 40 only the schedule and raw upper bound are included
in this evidence domain: cut 1458, exact valuation 1500, log-gain upper
bound approximately -709.438. No full optimum at that cut is inferred.

Short local windows do not bound the distance to the next normal cut.
[[theory/g1_tower/L3212_rational_stretch_normal_gap/_index|L3212]]
gives the exact gap caused by a long rational stretch. For the depth-eight,
96-repeat example the cuts are 16 and 1536. The existing
[[theory/g1_tower/L3204_paid_periodic_continuation/_index|paid periodic form]]
gives the primitive original pair \((6049,6305)\), norm 7073 at cut 16,
and exact valuation 872. Its negative root supplies nonvanishing; it fails
the ternary character and is not substituted into the character-paired proof.

Four full operators across rational gaps pass the exact finite comparison
\(C\le C_{\rm coupled}\le2^{-\lceil\Phi/32\rceil}\).
Here \(\Phi\) counts only complete good windows contained in the operator block.

| Normal cuts | Contained phase mass | Certified bits in that comparison |
| --- | ---: | ---: |
| 8 to 64 | 20 | 1 |
| 16 to 1536 | 744 | 24 |
| 26 to 130 | 44 | 2 |
| 188 to 514 | 152 | 5 |

The same exact inequality passes ten groups on
\(d_i=16+i,\ g_i=\lfloor\log_2(3^{d_i})\rfloor-d_i-1\), before and after
the entire 128-letter orbit prefix of 63728127 and one even separator.
Each complete block multiplier is strictly between two and four. The
unprefixed formal word has bounded real carry; all these resets are good.
From tail anchor 8 the endpoints are 9,12,16,20,28, with phase masses
24,100,217,345,655. These are prescribed formal continuations, not the
infinite orbit of the seed furnishing the initial prefix.

The eleven additional complete ramp/burst groups retain the prefix charge.
For the ramp, the first group's operator exceeds one, while a longer group's
coupled upper bound is below one. A zero prefix charge cannot be extrapolated
from the fourteen contracting cases. A one-sign assumption for coefficient
correction rows also fails in these tests.

## Integrality and preserved limitations

The same original \(M\) supplies every source residue and every nonzero
integer value. The actual seed-seven root is retained, not removed because it
is inconvenient. For multiplier five use \(y=3x+1\), including its congruence
filter before returning to \(x\); its concentration threshold
\(\log_5(5/2)>2/5\) prevents the positive phase-mass argument.
For \(3x-1\), the sign changes the carry and root conditions; its cycles
have bounded depths. The local algebra alone excludes none of these controls.

The [source and approximation limitations](limitations.md) preserve the
parity-minimum correction, exact loss of rational tracking precision, the
SG1 interval reduction, raw-bank collapse, and unchanged-prefix scaling
denominators. Each failure is restricted to its stated construction.
No finite shortest-vector or approximation sample is a universal upper bound.
The next mathematical task is a complete source-conditioned coefficient
estimate on the structured groups, retaining the full original prefix and
simultaneous frontier guards. The
[[theory/g1_tower/L3213_source_conditioned_contact_metric/_index|joint Schur metric]]
and
[[theory/g1_tower/L3214_rectangular_carry_moments/_index|signed moment kernel]]
give an explicit intermediate-degree version. The
[[theory/g1_tower/L3215_endpoint_primitive_saturation/_index|exact maximum-degree endpoint norm]]
explains why simply discarding all contacts saturates the known integer
ceiling. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/repairs|scoped contact and prefix failures]]
do not close the cofinal route.
