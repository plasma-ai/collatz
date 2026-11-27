---
name: research/spine_potential/fixed_source_phase_discrepancy/joint_root_corrector
desc: "Ordered digit-polynomial blocks admit exact finite correctors paid by one joint Jensen budget; the source-dependent bound uniform in horizon is the missing arithmetic input."
tags: []
sources: []
created: 2026-10-27T14:30:00Z
updated: 2026-10-27T14:44:16Z
---

# research/spine_potential/fixed_source_phase_discrepancy/joint_root_corrector

***

The target remains
[[theory/spine_potential/L529_no_divergent_orbit/_index|no divergent positive shortcut Collatz orbit]].
An exact digit-polynomial potential gives a concrete sufficient construction,
with finite rational certificates and a factor-count-independent lower bound.
Its coefficient bound uniform in the horizon is **open**. The finite tests
do not prove extinction, the homogeneous supplier, or a target theorem.

## Argument to the target

Put $x_u=T^u(m)$, $\lambda_u=3^{o_u}/2^u$,
$s_u=\log\lambda_u$, and
$\sigma=\min\{u\ge1:\lambda_u<1\}$. The source $m$ is one
fixed ordinary positive integer at every horizon. The killed Abel mean is
$B_m(z)=(1-z)\sum_{u\ge0}z^u\mathbf1_{\sigma>u}s_u$.

1. [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|The qualified coefficient-stopping bridge]]
   reduces the target to finiteness of $\sigma(m)$ for every positive $m$.
   It consumes [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|the finite distinct-prefix rank and reciprocal bound]].
   Both are author-recorded premises. A particular divergent source need
   not itself have infinite $\sigma$; the bridge extracts a later actual
   source. The all-source quantifier is essential.
2. [[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|The escape consumer]]
   gives $B_m(z)\ge(40/39)\log(1/(1-z))-O_m(1)$ if
   $\sigma(m)=\infty$. Its proof uses distinct integer ranks and a
   finite shifted carry. Thus a ceiling of coefficient one suffices.
3. [[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_index|The joint-root block criterion]]
   supplies that ceiling from a fixed arithmetic block certificate.
   Its lower bound, telescoping, and finite-to-infinite compactness
   implication are proved at author standing.
4. **[GAP]** [[theory/models_computation/pair_trace/L7763_uniform_joint_root_certificates/_index|Construct the certificates with one finite bound $M_m$ at all horizons]],
   holding the radius, polynomial features and block length fixed.
   Rational finite certificates supply first tests of this antecedent,
   not its proof. Necessity of this particular construction is unknown;
   it has no strictly-weaker keystone warrant.

The earlier all-source Abel ceiling with $0\le\theta_m<40/39$ is
win-equivalent under the qualified bridge. The more structured block
construction is only known to be sufficient. This distinction keeps the
new arithmetic obligation separate from a restatement of the target.

For the original $I_N=(N,2N]$, with $N=2^k\ge2$ and the admissible
horizons $H>h_N=\log_2N+2$, finite stopping for all its actual sources
also produces a finite discrepancy constant: compute their stopping times
and take their maximum $S$. Before $S$, any actual coefficient survivor
has a fair surviving word from its original selected cut, so the selected
fair mass $\mu_0$ is positive and at least $2^{-H}$. Then
$C_N(H)-\mu_0\le N\le N2^S\sqrt{\mu_0}$. At $H\ge S$ the
actual count is zero; if $\mu_0=0$, it is also zero. This construction
is conditional on proved stopping, not a definition using an unproved
finite maximum. It preserves the original cuts in
[[theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_index|the source-boundary identity]]
and fits [[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|the homogeneous consumer]].
The stronger open FACT input has a separate
[[research/spine_potential/fixed_source_phase_discrepancy/factorial_supplier|explicit symbolic stopping construction]].

## Full ordered digits and carries

For $y>0$ let $D_y(t)=\sum_j b_j(y)t^j$. Let $C_y(t)$ be the
polynomial of carries out of each column when adding $y$ and $2y$;
let $E_y(t)$ record the carries when adding one. A carry out of column
$j$ replaces $2t^j$ by $t^{j+1}$, giving exactly

$$
D_{3y}(t)=(1+t)D_y(t)-(2-t)C_y(t),\qquad
D_{y+1}(t)=D_y(t)+1-(2-t)E_y(t).
\tag{C}
$$

For the actual shifted orbit $y_u=x_u+1$,

$$
tD_{y_{u+1}}(t)=
\begin{cases}
(1+t)D_{y_u}(t)-(2-t)C_{y_u}(t),&x_u\text{ odd},\\
D_{y_u}(t)+1-(2-t)E_{y_u}(t),&x_u\text{ even}.
\end{cases}
\tag{T}
$$

These are polynomial identities before any absolute value is taken.
On the unit circle they are exact Fourier sums of the ordered bit
positions. All zero gaps remain. Writing $y=2^k n$ with $n$ odd removes
the monomial $t^k$ but retains $k$ as a separate feature. The finite
replay checks (C) and (T) as full coefficient identities, including
states after the coefficient dips of 27 and 31.

## The norm and the arithmetic obligation

For $B_x=D_n$, use a fixed bank of pairwise coprime monic integer
polynomials with constant term one. Irreducible factors of binary
polynomials provide a natural such bank. A root $|\alpha_P|\le\rho_P<R$
and a weight $w_P\log2\le\log(R/\rho_P)$ give the **joint** budget

$$
\log2\sum_P w_P\nu_P(B_x)\le\log\frac1{1-R}.
\tag{J*}
$$

The proof and rational root-disk checks are in
[[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_proof|the block criterion's derivation]].
The same proof gives two integer budgets: selected positive-evaluation
charges sum to at most $\log L(x)$, and selected negative-evaluation
charges divided by $e(x)+1$ sum to at most $\log L(x)$, where
$e(x)=\nu_{1+t}(B_x)$ and $L(x)=\deg B_x+1$.

Thus
$F_m(x)=a_m\log n+b_m k\log2+\sum_P c_{m,P}\Psi_P(x)$ has

$$
F_m(x)\ge-M_m\log\frac1{1-R}-\gamma\log L(x),
\qquad \gamma=\gamma_++\gamma_-.
\tag{LB}
$$

All negative root coefficients obey $c_{m,P}\ge-M_m w_P$.
The two evaluation families obey $c_{m,P}\ge-\gamma_+$ and
$c_{m,P}\ge-\gamma_-$; their feature definitions retain the derivative
denominator. Unpriced features have nonnegative coefficients. The
nonnegative scalar parameters and every positive feature coefficient
are at most $M_m$. Factors outside the chosen root disk receive no
unpaid negative cost.

Fix four-step blocks. The missing arithmetic inequality is

$$
s_{u+4}-s_u+F_m(x_{u+4})-F_m(x_u)
\le(1-\gamma)\log\frac{u+5}{u+1},
\quad u=0,4,8,\ldots,\quad u+4<\sigma.
\tag{B4}
$$

Its local coefficient $1-\gamma$ may be negative. The lower-bound
loss adds back $\gamma$ on telescoping, leaving final coefficient one.
The term $F_m(m)$ is retained, as is the endpoint potential. A common
$M_m$ on finite horizons suffices by diagonal compactness, because each
fixed integer uses only finitely many features. Neither increasing
$M_m(H)$ nor choosing $R(H)\to1$ satisfies that premise.

A monic irreducible integer factor with constant term one which is not
cyclotomic has a root inside the unit circle. Indeed, if all its roots
have modulus at least one, their product in modulus is one, so all lie
on the circle. The monic polynomials whose roots are the $j$th powers
of these roots have integer coefficients and uniformly bounded
coefficients. There are only finitely many such polynomials, hence
only finitely many powers of each root; every root is a root of unity.
This proves the assertion directly. It does not locate a root inside
one fixed smaller radius $R$: that restriction still matters.

## Exact finite first tests

`evidence/assets/joint_root_certificates.json` retains nonzero rational
costs, fixed radii, dyadic root weights and rational root disks. A
linear program proposed the costs; exact polynomial and integer-power
checks establish the finite certificates. Coefficients set to zero
were removed from the stored data, preserving the certified functions.
The entire retained polynomial bank is checked pairwise coprime by
modular Euclidean calculations over explicitly checked prime fields.

With $R=9/10$ and block length four, the exact certificates give:

| Source | Horizon | Certified $M$ or common upper bound |
| --- | --- | --- |
| 27 | 22 | $122/125$ |
| 27 | 55, 58 | $42368/11625$ |
| 31 | 22 | $3968/4875$ |
| 31 | 55 | $229/100$ |
| 63728127 | 55, 100, 200, 375 | $137/25$ |
| 1008932249296231 | 160 | $768/125$ |
| $2^{22}-1$ | 21 | $107/250$ |
| $2^{55}-1$ | 54 | $527/1000$ |

The asset also retains the nine principal tests at each of
$R=19/20,49/50$, and 26 fixed stress sources with horizon capped at
120 and $R=9/10$. The actual stopping boundary is reconstructed,
so a requested horizon beyond the first dip contributes no later live
blocks. There are 56 distinct source/horizon/radius triples in total.
Their exact coverage is declared by the checker; the finite certificates
do not warrant an optimum or an asymptotic bound.

The all-odd translated sources do not give source-translation-uniform
constants. Their initial trailing valuations are 22 and 55, and the
term $b_m k_0\log2$ remains in $F_m(m)$ and hence in the Abel constant.
The fixed-source distinction is essential even when the normalized
coefficient bound is small.

## Failed local forms and the controls

[[theory/models_computation/pair_trace/L7760_one_run_histogram_obstruction/_index|The nonlinear one-run histogram correction fails]]
on the actual four-edge segment $91\to137\to206\to103\to155$
inside source 27. Ordered zero gaps cannot be discarded.
[[theory/models_computation/pair_trace/L7761_pointwise_factor_obstruction/_index|The pointwise factor correction with nonnegative cyclotomic costs fails]]
by an exact weighted polynomial identity on the same source. That
witness allows arbitrary signed noncyclotomic costs. It does not apply
to (B4), since its weights are not sums of aligned blocks.

Allowing negative unit-circle costs with their derivative price is a
further repair. Pointwise feasibility searches for that enlarged class
still fail on the horizon-55 cases of 27 and 31. Those solver failures
are diagnostics, not an impossibility theorem. Two- and three-step
tests also leave failures, whereas the four-step certificates above
are exact positive witnesses. Separate-root budgets charge each factor
individually; (J*) removes that accumulation but does not prove the
coefficients demanded by (B4) stay bounded.

For the $3x-1$ control, the actual cycle $5,7,10$ returns to the same
state from time 24 to 36. Three aligned four-step inequalities would
make their potential telescope, requiring

$$
(9/8)^4\le(37/25)^{1-\gamma}\le37/25.
$$

This is false since $9^4\,25>8^4\,37$. The analytic root budget
also holds for the control's polynomials; the arithmetic block
inequality is exactly where that control must be defeated.
For $5x+1$ the fair coefficient drift is
$\tfrac12\log5-\log2>0$, since $5>4$. No divergent five-map
orbit is assumed. The original
[[research/spine_potential/fixed_source_phase_discrepancy/phase_corrector|selected-source phases]]
and [[research/spine_potential/fixed_source_phase_discrepancy/abel_area|cut and dip-terminal terms]]
remain unchanged.

## Next missing estimate

The next attack is the dual of the **joint-budget** block feasibility
problem. Bound its ordered signed block-advantage functional using the
actual four-step composition of (T), with one fixed ordinary source.
The independent root-count price is already removed by (J*); the
remaining issue is the size of the signed coefficients needed by the
actual ordered blocks. No such uniform arithmetic estimate is proved
here. The explicit norm, exact certificates and control obstruction
make this an unrefuted first-tested construction, rather than a claim
that every aggregate method fails.

All completed arguments on this page are author-recorded. No external
arithmetic theorem is an unexamined premise.
