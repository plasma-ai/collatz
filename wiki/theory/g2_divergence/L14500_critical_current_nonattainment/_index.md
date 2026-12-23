---
name: theory/g2_divergence/L14500_critical_current_nonattainment
desc: |
  For a finite signed imbalance on the positive shortcut graph,
  the critical quadratic cost has a sharp leading coefficient.
  When a component has nonzero total, no single global current
  attains it, even along a subsequence of cutoffs.
tags: []
sources: []
id: L14500
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. For real
  finitely supported b put Dg(y)=sum_(Tn=y) g_n-g_y,
  w_n=n/((e+ln n) ln^2(e+ln n)), E_X(g)=sum_(n<=2X) w_n g_n^2.
  Let Q_X minimize E_X over real currents with Dg=b through X.
  Put J_X=ln ln ln X and c=ln(4/3)/2. For each weak component C
  let p_C be its natural density and B_C its total b.
  Use the ternary densities R_j,R and Haar probability m of
  L13779. Put K=2 lim_(t->infinity) t^2 m(R>t).
  Then Q_X/J_X tends to (K/c^2) sum_C B_C^2/p_C. This equals
  the infimum over Dg=b everywhere of liminf E_X(g)/J_X
  and also of limsup E_X(g)/J_X. If any B_C is nonzero both
  infima are unattained. In that case Q_X minus
  (V_X/c^2) sum_C B_C^2/p_C tends to positive infinity,
  where V_X=E_X(v), v_n=min(R_floor(sqrt(l))(n),l ln^2 l)/n
  for l=floor(log_2 n)>=3 and zero otherwise. At each fixed
  nonperiodic y in C the finite minimizing g_y tends to
  B_C d(P_y)/p_C-sum_(n in P_y) b_n, with P_y the starts
  visiting y, including time zero. [map: positive shortcut T]
status: proved
tier: 0
depends_on:
  - L13756
  - L13778
  - L13779
  - L13897
  - L14132
created: 2026-12-23T07:35:49Z
updated: 2026-12-23T07:35:49Z
---

# theory/g2_divergence/L14500_critical_current_nonattainment

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14500_critical_current_nonattainment/_proof|_proof]]: Approximate a clipped ternary density by differences of
potentials. The local limits forced by equality cost too much
on a branch without charges.

***

**Even for a unit charge at one, every fixed exact current has
strictly larger lower limiting cost than the finite optimizers
after normalization by $\ln\ln\ln X$.**

## Statement

Work on the positive integers with $T(2u)=u$, $T(2u+1)=3u+2$.
The real current $g_n$ is signed in the direction $n\to Tn$.
For finitely supported real $b$ define
$$
 Dg(y)=\sum_{Tn=y}g_n-g_y,\qquad
 w_n=\frac{n}{(e+\ln n)\ln^2(e+\ln n)},\qquad
 E_X(g)=\sum_{n\le2X}w_ng_n^2.
$$
At an integer cutoff $X$ let $Q_X(b)$ be the minimum of $E_X$
subject to $Dg(y)=b_y$ for $1\le y\le X$. The exterior is free.
The two directed edges between one and two are separate.

Write $p_C$ for the positive natural density of a weak component
$C$ and $B_C=\sum_{n\in C}b_n$. For the ternary densities
$R_j,R$ and Haar probability $m$ of
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
put
$$
 K=2\lim_{t\to\infty}t^2m(R>t),\qquad c=\tfrac12\ln(4/3),
 \qquad J_X=\ln\ln\ln X.
$$
Then
$$
 \lim_{X\to\infty}\frac{Q_X(b)}{J_X}
 =\inf_{Dg=b}\liminf_{X\to\infty}\frac{E_X(g)}{J_X}
 =\inf_{Dg=b}\limsup_{X\to\infty}\frac{E_X(g)}{J_X}
 =\frac K{c^2}\sum_C\frac{B_C^2}{p_C}.
$$
Both infima use currents solving every equation. Both are
attained exactly when every $B_C$ vanishes.

Put $\ell=\lfloor\log_2 n\rfloor$ and
$$
 v_n=\frac{\min(R_{\lfloor\sqrt\ell\rfloor}(n),\ell\ln^2\ell)}{n}
 \quad(\ell\ge3),\qquad v_n=0\quad(\ell<3),\qquad V_X=E_X(v).
$$
Then $V_X\sim KJ_X$. If any $B_C\ne0$,
$$
 Q_X(b)-\frac{V_X}{c^2}\sum_C\frac{B_C^2}{p_C}
       \longrightarrow+\infty .
$$
For every fixed nonperiodic $y\in C$ let $P_y$ be the starts
visiting $y$ at any date including zero, and $\lambda_y=d(P_y)$.
The unique finite minimizers on the counted edges satisfy
$$
 g_y^{(X)}\longrightarrow B_C\lambda_y/p_C-\sum_{n\in P_y}b_n .
$$

## What it says

A single global solution can come arbitrarily close to the
leading coefficient. Equality would prescribe every current
on a nonperiodic branch. The squared visitor densities on
that branch force much faster cost growth.

For $b=\delta_1-\delta_x$ a visit to one gives a finite routing.
Otherwise the components differ, so the coefficient is at least
$4K/c^2$ by $p_{C(1)}+p_{C(x)}\le1$.

## What it does not give

The result gives no upper estimate placing every $x$ in the
component of one. The additive assertion uses the specified
$V_X$. An asymptotic equivalent inside the difference could
change its limit. The coordinate assertion leaves cycle edges
unspecified.

## What was on file and what is new

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]]
studies the unweighted operator and its range.
[[theory/models_computation/tao_power_rate/L14322_squared_cost_of_progression_currents/_index|L14322]]
uses nonnegative progression currents and a squared residual.
[[theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs/_index|L14325]]
studies first arrivals under caps. Here the prescribed imbalance
is exact, and the cost is on all signed edge currents. The proof
separates the leading finite optimum from every fixed solution.

**Scope of comparison.** The claim ledger was searched for
signed currents, resistance, minimum energy and nonattainment.
Earlier working arguments on this graph already used clipped
densities and the leading cost of a single source. This page
includes the estimates needed for the signed result. The
comparison is confined to the corpus.

## Standing

Proved at tier 0 under the listed inputs. The proof is analytic.
No numerical certificate is required.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1]]
gives the iteration for changing digit depth.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a,b)]]
gives component densities and the rate on harmonic octaves.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]]
gives the tail constant, the uniform tail bound and the linear
second moment. The individual residue comparison in
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897(1)]]
applies to component and visitor indicators.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives visitor densities and their lower bound on units modulo three.

## How to verify

In the [proof](_proof.md) check the boundary signs in Section 2,
the two summable errors in Sections 3 and 4 and the current out
of a visitor set in Section 5. Section 6 uses the conditional
estimate separately on every ternary residue before averaging
the unbounded square.

## Roadmap

The dipole test leaves open an upper bound strictly below
$4K/c^2$ for the normalized lower limit at every fixed $x$.
