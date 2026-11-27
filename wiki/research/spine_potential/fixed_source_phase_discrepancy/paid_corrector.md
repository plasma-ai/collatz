---
name: research/spine_potential/fixed_source_phase_discrepancy/paid_corrector
desc: "Finite source-cost certificates replace the uniform coefficient cap; bounded binary features repair one signed dual inventory, while the sublogarithmic estimate remains open."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:02:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/paid_corrector

***

The target is still L529. The sufficient arithmetic input is now
[[theory/models_computation/pair_trace/L7769_sublogarithmic_paid_certificates/_index|a sublogarithmic full source cost]],
which permits different finite certificates at different horizons.
It is weaker than requiring a common coefficient cap; it is not known
to be necessary for L529 or strictly weaker than L529.

## Source payment before norms

Use $x_u=T^u(m)$, $s_u=\log(3^{o_u}/2^u)$ and the first coefficient
dip $\sigma$. Write $x+1=2^k n$, with $n$ odd, and let $B_n(t)$
be its binary digit polynomial, $L(x)=\deg B_n+1$.
The [[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_index|joint-root construction]]
uses a finite pairwise coprime bank and

$$
F_H(x)=a_H\log n+b_H k\log2+\sum_P c_{P,H}\Psi_P(x).
$$

Keep its lower bounds $c_P\ge-M_Hw_P$ for root features,
$c_P\ge-\gamma_{\pm,H}$ for the respective integer-evaluation
features, and $c_P\ge0$ for the unpriced features. Require
$a_H,b_H\ge0$, but impose no upper cap on positive coefficients.
The joint lower bound still holds:

$$
F_H(x)\ge-M_HJ_H-\gamma_H\log L(x),\qquad
J_H=\log\frac1{1-R_H},\quad\gamma_H=\gamma_{+,H}+\gamma_{-,H}.
$$

This uses only the negative coefficient allowances. The positive
coefficients affect the original source value and therefore are not free.
The bank and $R_H<1$ may vary with $H$.

More generally add finitely many globally bounded features
$0\le h_j(x)\le J_j$ with arbitrary signed coefficients $z_{j,H}$.
Put $G_H=F_H+\sum_jz_{j,H}h_j$ and $D_m=1+\operatorname{bit\_length}(m+1)$.
Then the complete nonnegative source payment is

$$
P_m(H)=G_H(m)+M_HJ_H+\gamma_H\log D_m
+\sum_j(-z_{j,H})_+J_j.
$$

Assume the live aligned four-step inequalities

$$
\Delta_4s_u+\Delta_4G_H(x_u)
\le(1-\gamma_H)\log\frac{u+5}{u+1}.
\tag{B}
$$

[[theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer/_index|L7766]]
then proves

$$
\sum_{u<H}\mathbf1_{\sigma>u}s_u
\le\log(H!)+HP_m(H)+3H\log(3/2).
$$

The qualified $40/39$ rank lower bound forces an infinite survivor to
have $\liminf P_m(H)/\log H\ge1/39$. Hence certificates on an
unbounded sequence with liminf below $1/39$ suffice for finite
$\sigma(m)$. In particular $P_m(H)=o(\log H)$ suffices.
This comparison uses the actual endpoint lower bound and initial value,
not a compactness limit or a dropped terminal.

For the older uniformly capped class with fixed $R<1$, the source
has finitely many nonzero features, so $P_m(H)\le C_mM_H$.
A bound $M_H=o(\log H)$ would already suffice. A constant $M_m$
is a stronger sufficient input, not the only permissible construction.

## Complete paid dual

Fix a horizon, bank, radius and bounded features. For arbitrary
nonnegative weights $y_u$ on the actual blocks set

$$
\ell(y)=\sum_u y_u\log\frac{u+5}{u+1},\qquad
g(y)=\sum_u y_u\left(\Delta_4s_u-\log\frac{u+5}{u+1}\right).
$$

For every feature $f$, retain its signed source inventory
$q_f=f(m)+\sum_u y_u(f(x_{u+4})-f(x_u))$.
Multiplying (B) by $y_u$ gives a lower bound $P_m(H)\ge g(y)$
whenever

$$
q_{\log n},q_{k\log2},q_{\Psi_P}\ge0,\qquad
\sum_{P\in J}w_Pq_{\Psi_P}\le J_H,
$$

$$
\sum_{P\in U_\pm}q_{\Psi_P}\le\log D_m+\ell(y),\qquad
0\le q_{h_j}\le J_j.
\tag{D}
$$

For completeness, split each coefficient into positive and negative
parts and form the Lagrangian
$P_m(H)+\sum_u y_u(\Delta_4s_u+\Delta_4G_H
-(1-\gamma_H)\ell_u)$.
Its coefficient of a positive feature price is $q_f$. Its coefficient
of the root budget is $J_H-\sum_Jw_Pq_{\Psi_P}$; the two
integer prices have coefficients $\log D_m+\ell-\sum_{U_\pm}q_{\Psi_P}$.
A signed bounded feature contributes nonnegative cost for every
coefficient exactly when $q_h\in[0,J_h]$. Minimizing over all prices
therefore gives precisely $g(y)$ under (D), and is unbounded below
otherwise. Finite-dimensional separation supplies equality of the
minimum certificate cost and maximum dual advantage whenever this
finite primal is feasible. No passage to an infinite bank is asserted.

The associated signed measure is

$$
\nu_y=\delta_m+\sum_u y_u(\delta_{x_{u+4}}-\delta_{x_u}).
$$

It has mass one, but need not be positive. Preserving all its signed
correlations is essential. The
[[theory/models_computation/pair_trace/L7767_interval_dual_obstruction/_index|interval-test counterexample]]
shows why arbitrary weights cannot simply be replaced by interval indicators.

## Bounded arithmetic repair

Two functions on ordinary odd cores have a universal range:

$$
h_{\rm low}(x)=\log B_n(1/2),\qquad
h_{\rm top}(x)=\log\frac{n}{2^{\operatorname{bit\_length}(n)-1}},
\qquad 0\le h_{\rm low},h_{\rm top}<\log2.
$$

They retain respectively low-to-high binary order and the normalized
leading binary digits. Their dual ranges exclude the signed inventory
$4\delta_{1079}-3\delta_{47}$, whose odd cores are 135 and 3:

$$
4\log(225/128)-3\log(3/2)-\log2>34/100,\qquad
4\log(135/128)-3\log(3/2)<-1.
$$

The first violates the upper range of $h_{\rm low}$ and the second
the lower range of $h_{\rm top}$. These are exact rational-logarithm
comparisons. They exclude this inventory, not all signed inventories.
It comes from the actual source-27 blocks with $y_0=1$,
$y_4=y_8=\cdots=y_{32}=4$ and later weights zero.
The endpoint is $x_{36}=1079$, with $x_4=47$; all source and
interior terms telescope to the displayed signed measure.
The exact checker verifies its old joint and integer-budget dual
constraints before checking that each new bounded range excludes it.

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|retained inputs]]
certify (B) and the full source cost with both features and only
nonnegative polynomial prices. Strict rational upper bounds are:

| Source $m$ | Horizon $H$ | $P_m(H)$ is less than |
| --- | ---: | ---: |
| 27 | 22 | $66/100$ |
| 27 | 55 | $257/100$ |
| 31 | 22 | $2/100$ |
| 31 | 55 | $138/100$ |
| 63728127 | 100 | $482/100$ |
| 63728127 | 375 | $515/100$ |
| $2^{22}-1$ | 21 | $558/100$ |
| $2^{55}-1$ | 54 | $1811/100$ |

The long-source horizon-375 witness uses the negative bounded coefficient
$z_{\rm low}=-529/5000$, fully paid by its range. The horizon-55
source-27 witness uses $z_{\rm top}=1739/2500$.
These are finite certificates, not asymptotic rates or optimality claims.
Adding a depth-ten truncation of the
[[theory/models_computation/pair_trace/L7768_binary_odd_run_primitive/_index|odd-run primitive]]
at radii $1/3$ and $1/2$ produced zero primitive coefficients on these
eight tests. No finite gain from that additional feature is claimed.

## Remaining link and controls

**Open:** bound the maximum of $g(y)$ under (D), or construct
certificates directly, with sublogarithmic full source cost for every
fixed ordinary source. The next arithmetic issue is control of the
signed even resets and arbitrary weight variation, using exact carry
identities beyond the two bounded ranges.

The $3x-1$ cycle $5,7,10$ defeats (B): summing four-step blocks from
time 24 to 36 telescopes the state potential, while
$(9/8)^4>37/25$. Nonnegative $\gamma$ only decreases the available
clock payment. The target's rank and positive-carry premises also do
not hold on that bounded cycle.
For $5x+1$, fair killed-reference decay already fails, as the
[[research/spine_potential/fixed_source_phase_discrepancy/source_scale_phases|explicit fair test]]
shows; no divergent ordinary orbit is presumed.
For an all-odd source $m=2^K-1$ and aligned $v\le H<K$, (B) requires
$P_m(H)\ge v\log(3/2)-\log(v+1)$. The source payment therefore
retains the forbidden translation-uniformity.
