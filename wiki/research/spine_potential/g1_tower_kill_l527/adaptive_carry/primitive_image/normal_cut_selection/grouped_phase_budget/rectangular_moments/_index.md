---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments
desc: Exact signed moment quotients and source-conditioned contact prices reduce the live construction to a cofinal polynomial estimate at intermediate degree.
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T18:23:21Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|dual_lattice/]]: Complete source duality for primitive pairs, its polynomial chart criterion, exact certificates and the remaining H1 source-selection gap.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence/_index|evidence/]]: Exact reconstructions of joint contact metrics, signed rectangular lifts, original-source counterexamples and endpoint primitive saturation.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/repairs|repairs]]: Exact limits of diagonal contact pricing, fixed-direction smoothing, finite-prefix promotion and unrestricted endpoint relaxation.

***

The target is L527, excluding a divergent positive integer shortcut orbit
whose depths tend to infinity along pd times. The complete grouped
construction has a proved occurrence input and an **open coefficient
estimate**. Permitting degree between one half and the full contact order
exposes a signed moment kernel with an explicit source-conditioned metric.
Its finite improvements are substantial, but no cofinal rate is proved.
All new results here are author-recorded, tier 0.

## Whole argument and exact gap

Fix one hypothetical original integer $M>0$ satisfying H1. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/_index|complete original-bank sketch]]
retains every shallow letter in its anchor-to-anchor tolls. Its held steps
compose as follows.

1. The exact full-prefix affine recurrence and the pd occurrence inputs
   supply a nonrational carry series $f=\sum c_jq^j$, with $c_j\ge0$.
   [[theory/g1_tower/L3211_complete_good_window_groups/_index|L3211 supplies complete disjoint good windows]]
   between cofinal, possibly distant normal cuts, with bounded
   length/depth ratio, phase mass linear in the block clock and negligible
   logarithmic depth loss. These statements do not estimate a norm.
2. At a normal $N=2m$, use
   [[theory/g1_tower/L3214_rectangular_carry_moments/_index|the full rectangular kernel]]
   at degree $m\le D<N$. Its image has rank two and its rational
   evaluation kernel has dimension $2D-N$. Every original coefficient
   and every contact between $D+1$ and $N-1$ is retained.
3. Use the complete original source at
   $H_N=N+\operatorname{bitlength}(1+\sum_{j\le N}c_j)$.
   For carry coefficients this equals $t_N+1$, where $t_N$ is the
   zero-indexed $N$-th odd time. Put $Q_N=2^{H_N}$,
   $\rho_N=M\bmod Q_N$ and
   $B_N=\bigl(\begin{smallmatrix}1&0\\-\rho_N&Q_N\end{smallmatrix}\bigr)$.
   Select a unimodular chart $U_N$ with the
   [[theory/g1_tower/L3206_paid_guarded_source_charts/_index|paid odd-slope and ternary guards]].
   In particular $B_NU_N(3,1)^t$ is primitive and satisfies
   $3\mid a,3\nmid b$, so its value at $M$ is nonzero.
4. Construct the rational least-quadratic lifts and measure their entire
   l1 operator after $Y_N=Q_N^{-1}B_NU_N$. Full denominator clearing
   has image gcd equal to the clearing. The actual primitive value,
   root and source horizon are unchanged by this operation.
5. **Open input:** after one fixed old chart, prove a cofinal bound (1)
   below for these lifts, or another construction with the same rate.
   The number of available directions, contact rank and good-window
   mass do not imply this bound.
6. [[theory/g1_tower/L3216_fixed_chart_polynomial_criterion/_index|A fixed admissible coordinate gives the closing implication]]:
   the resulting positive-power primitive gain contradicts
   [[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195's subpolynomial ceiling]].
   This uses neither a constant ceiling nor the separate L6000 premise.

Write $g_*$ for the old normalized coefficient norm and $G_*$ for its
quadratic metric. For a matrix $W_{D,N}$ of least-quadratic coefficient
lifts define the **complete** operator

$$
C_N=\sup_{w\ne0}\frac{\|W_{D,N}Y_Nw\|_1}{g_*(w)}.
$$

The sufficient estimate is, for some fixed $\epsilon>0,K<\infty$,

$$
C_N\le K N^{-\epsilon}\quad\hbox{at cofinally many normal }N. \tag{1}
$$

The old chart is fixed. No return from rectangular to normal degree and
no product of successive rectangular operators is required. The stronger
exponential phase-budget supplier on the parent page remains sufficient;
it is not necessary for (1). Unbounded gain without a rate does not
contradict a subpolynomial ceiling.

## Explicit source-conditioned estimate

Set $b_j=c_j(2/3)^j$, $\beta_k=1+\sum_{j\le k}b_j$, and reverse the
weighted coefficients as $u_k=2^{D-k}3^kp_{D-k}$. L3214 gives

$$
\sum_k u_k=a,\qquad \sum_k\beta_ku_k=b,\qquad
\sum_k b_{k+l}u_k=0\quad(1\le l<N-D),\qquad h_1=\sum_k|u_k|.
$$

Let $V$ have rows $(1,\beta_k)$ and let $A_{k,l}=b_{k+l}$.
Then

$$
H_0=(V^tV)^{-1},\quad R=A^tVH_0,\quad
S=A^tA-A^tVH_0V^tA,\quad
H_{D,N}=H_0+R^tS^{-1}R.                         \tag{2}
$$

There are $N-D-1$ independent contacts. The matrix $S$ is positive
definite when this number is nonzero. The
[[theory/g1_tower/L3213_source_conditioned_contact_metric/_index|complete Schur identity]]
therefore supplies the exact scalar

$$
\tau_N=\operatorname{tr}(G_*^{-1}Y_N^tH_{D,N}Y_N)
=\tau_0+\sum_i\frac{Z_iG_*^{-1}Z_i^t}{d_i},\qquad
S=L\operatorname{diag}(d_i)L^t,\quad Z=L^{-1}RY_N. \tag{3}
$$

For the quadratic operator $C_2$, $C_2^2\le\tau_N\le2C_2^2$,
and the constructed l1 operator satisfies $C_N^2\le(D+1)\tau_N$.
Thus one explicit version of the open input is

$$
(D+1)\tau_N\le K^2N^{-2\epsilon}.              \tag{4}
$$

All shallow letters, the final source and the guarded change of basis must
occur together on the left. Taking separate worst-direction bounds for
source change and contact correction can lose the contracting estimate
even in small exact examples. Replacing the conditional covariance by
its diagonal is false; the [repairs and counterexamples](repairs.md)
state precisely what is excluded.

## Finite construction and the choice of degree

The evidence first minimizes the quadratic coefficient cost, then reduces
the actual frontier lattice in that metric and pays the guards. It checks
the entire l1 operator on the old polygon, including full coefficient gcd,
all contacts and primitive valuation. Optimality of the chosen l1 lattice
pair is not asserted. The quotient metrics decrease under degree increase
via the isometric $q/2$ injection; changing the chosen image chart need
not make the displayed l1 operators monotone.

| Complete block | Degrees $D$ | Approximate $\log_2 C_N$ |
| --- | --- | --- |
| Thue--Morse 40 to 80 | 40, 45, 50, 60, 79 | -9.759751, -12.939163, -16.258328, -19.631164, -29.229636 |
| Thue--Morse 40 to 190 | 95, 118, 142, 189 | -35.933329, -52.444499, -64.561179, -86.442820 |
| Shallow burst 120 to 170 | 85, 95, 106, 127, 169 | -27.461159, -29.313028, -29.930834, -32.458193, -40.118093 |
| Actual 27, 20 to 40 | 20, 25, 30, 39 | 0.314947, -0.547479, -0.941291, -1.614930 |
| Actual 16063, 24 to 80 | 40, 50, 60, 79 | 2.788125, 0.003677, -0.188108, -0.687611 |

The actual controls have final horizons 67 and 139. The first two kinds
are formal words; their prefixes do not establish an infinite integer H1
realization. The normal-degree rows use the new quadratic direction
selection and can differ from an earlier l1-selected chart on the same cut.

The intermediate choice $D=\lfloor5N/8\rfloor$ retains many contact
conditions and an evaluation kernel of positive dimension. Direct moment
reconstruction independently agrees with the polynomial-module metric:

| Block | $D$ | Contacts | Evaluation-kernel dimension | $\log_2\sqrt{\tau_N}$ | Certified $\log_2 C_N$ upper bound | Actual $\log_2 C_N$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Thue--Morse 40 to 80 | 50 | 29 | 20 | -17.672531 | -14.836319 | -16.258328 |
| Shallow burst 120 to 170 | 106 | 63 | 42 | -30.988435 | -27.617701 | -29.930834 |

At every intermediate degree in the table there are no silent columns:
no monomial can satisfy all contacts by itself. Nonzero feasible vectors
must have both signs. The improvements therefore involve coupled signed
coefficients, beyond the two-endpoint norm.

At $D=N-1$ every contact disappears.
[[theory/g1_tower/L3215_endpoint_primitive_saturation/_index|L3215 gives the exact endpoint norm and sharp guarded saturation]]:

$$
h_{\rm free}(a,b)=\frac{|b-\alpha a|+|\beta a-b|}{\beta-\alpha},
\qquad G_\chi\sim M+\beta
$$

on an actual integer H1 orbit, with $\alpha=\beta_0,\beta=\beta_{N-1}$.
This is consistent with the existing ceiling. It shows exactly what the
maximum relaxation retains and loses; it does not exclude (4) at an
intermediate degree.

## Controls and next mathematical input

Every form is evaluated at the same original positive integer. Direct
source congruence supplies its precision; clearing denominators alone
supplies no primitive precision. The character supplies nonvanishing.
The seed-seven form remains exactly $9(s-7)/4096$, including its root.

Common polynomial multiplication also preserves the root for multiplier
$a$ and sign $\eta$, with $\theta=2/a$ and
$Q(q)=a^{-s}R_0(aq/2)$. The original form has slope
$\eta(a-2)A$, rather than automatically $A$. The three tested periodic
controls are $3x+1$ at seed 1, $3x-1$ at seed 5, and $5x+1$ at
seed 1. All have bounded depths and repeated states, failing the H1 and
distinct-state premises of the integer ceiling. The minus sign also
changes the positive carry comparison. For multiplier five the coordinate
$y=3x+1$ must retain its congruence filter, and the ternary discount
$3^3<2^5$ has no five-map analogue. The local linear algebra alone
excludes none of these cycles.

The concrete next input is a uniform estimate of the source-weighted
conditional innovations in (3) on L3211's complete disjoint windows,
beginning with $D=\lfloor5N/8\rfloor$. The additional evaluation-kernel
freedom may permit short simultaneous corrections. Counting dimensions,
discarding correlations or merely repeating the finite tests cannot give
that estimate. No counterexample on the actual integer-H1 domain is known
here, and the failed shortcuts are not a no-go theorem for this route.
Optional maximal-content prices, slow SG1 interval exclusion and general
positive-rational-root escape retain their separate open scopes.
