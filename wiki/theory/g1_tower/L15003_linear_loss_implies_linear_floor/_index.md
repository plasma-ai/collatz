---
name: theory/g1_tower/L15003_linear_loss_implies_linear_floor
desc: |
  The linear-loss hypothesis of L1453, a route to L527, contains a uniform
  linear floor for the even steps, with an explicit constant in its slope
  A(eps). For eps < 2 - log2 3, a slope below (1 - eps) log 3/log(3/2)
  would leave no divergent orbit and, up to a margin, give the whole
  conjecture; no slope is below 2(1 - eps). It also gives an admissible
  slope for L13523. The hypothesis stays open for every slope, so no
  floor is proved.
tags: []
sources: []
id: L15003
statement: |
  T is the shortcut map on the positive integers, alpha = log2 3 and
  c_0 = 1 - 1/alpha. An anchor of an orbit x_t = T^t(n) is the start r
  of a maximal odd run; x_r + 1 = 2^d m with m odd, and e(r) = r + d.
  For anchors r_0 < ... < r_k of one orbit, k >= 1, with depths d_i and
  odd parts m_i, put K = e(r_k) - e(r_0) and X = 2^K m_k, and let
  w_0, ..., w_(k-1) be the tolls of the k stretches, written A_u in
  display (2) of the proof of L1452.
  For eps > 0 and reals A and B >= 0 let U(eps, A, B) be: for every
  orbit and every such choice of anchors,
  K <= log2 m_0 + sum_l log2 w_l + eps log2 X + A k + B. The uniformity
  hypothesis of L1453 is that for every eps > 0 there are A, B with
  U(eps, A, B). O_t(n) and E_t(n) count the odd and the even terms
  among the first t terms of n, and b(n) is the bit length. For c > 0,
  (LF_c) is: there is B' >= 0 with E_t(n) >= c t - B' (1 + b(n)) for
  every n >= 1 and t >= 0. Let 0 < eps < 1/alpha, assume U(eps, A, B)
  and put A* = max(A, alpha).
  (a) (LF_c) holds with c = (1 - eps alpha)/(A* - 2 (alpha - 1) eps),
  which is positive.
  (b) A >= 2 (1 - eps). If A = 2 (1 - eps) and eps <= 1 - alpha/2,
  the constant of (a) is 1/2.
  (c) Put theta = alpha (1 - eps) - (alpha - 1) A* and suppose
  theta > 0. Then (LF_c) holds for some c > c_0, no positive orbit
  tends to infinity, and the least element of every positive cycle is
  less than 1/theta. If moreover every positive integer below 1/theta
  has an orbit that reaches 1, then every positive orbit reaches 1;
  this is so when theta >= 2^-20.
  (d) Every real a > A/(1 - eps alpha) is admissible in the sense of
  L13523.
  The proof uses U(eps, A, B) only for chains of consecutive anchors.
  U(eps, A, B) is not proved for any eps < 1/alpha and any A, B.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L1452, L1453, L13523]
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/L15003_linear_loss_implies_linear_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L15003_linear_loss_implies_linear_floor/_proof|_proof]]: Proof that a linear loss on chains of consecutive anchors gives a
linear floor for the even steps. The loss A per hop is compared with
the even gap of the hop, and the height of the chain with the odd
steps. The cycle 1, 2 bounds the slope from below. For small slopes
the floor and the height identity force a descent.

[[theory/g1_tower/L15003_linear_loss_implies_linear_floor/evidence/_index|evidence/]]: Exact checks of the constants of the claim, of the identities and
inequalities of its proof on orbits with their measured loss, and of
the starts to 2^20. The hypothesis itself is open, so no instance of
it is tested.

***

**The hypothesis that L1453 uses to exclude towers already contains a
linear floor for the even steps of every orbit. At a small
$\varepsilon$ and with a small enough slope it contains the Collatz
conjecture.**

## Statement

$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, on the positive
integers. Put $\alpha=\log_23$ and $c_0=1-1/\alpha=0.36907...$ An
anchor of an orbit $x_t=T^t(n)$ is the start $r$ of a maximal odd run;
$x_r+1=2^dm$ with $m$ odd, and $e(r)=r+d$. For anchors
$r_0<\dots<r_k$ of one orbit, $k\ge1$, with depths $d_i$ and odd parts
$m_i$, put
$$
 K=e(r_k)-e(r_0),\qquad X=2^Km_k,
$$
and let $w_0,\dots,w_{k-1}$ be the tolls of
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452, whose chain inequality is the object here]].
Between two consecutive anchors with $g$ even steps between their runs
the toll is $2^g-1$. L1452 writes $c_i$ for the anchors and $A_u$
for a toll; here $c$ is the constant of a floor and $A$ is a slope.

**The hypothesis.** For $\varepsilon>0$ and reals $A$ and $B\ge0$,
$U(\varepsilon,A,B)$ says that for every orbit and every choice of
anchors
$$
 K\le\log_2m_0+\sum_{l<k}\log_2w_l+\varepsilon\log_2X+Ak+B .
$$
The uniformity hypothesis of
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453, which concludes L527 from it]],
is that for every $\varepsilon>0$ there are $A,B$ with
$U(\varepsilon,A,B)$.

**The floor.** $O_t(n)$ and $E_t(n)$ count the odd and the even terms
among the first $t$ terms of $n$, and $b(n)$ is the bit length. For
$c>0$, (LF$_c$) says that there is $B'\ge0$ with
$E_t(n)\ge ct-B'(1+b(n))$ for all $n\ge1$ and $t\ge0$.

**Claim.** Let $0<\varepsilon<1/\alpha$, assume $U(\varepsilon,A,B)$
and put $A^*=\max(A,\alpha)$.

- **(a)** (LF$_c$) holds with
  $c=\dfrac{1-\varepsilon\alpha}{A^*-2(\alpha-1)\varepsilon}>0$.
- **(b)** $A\ge2(1-\varepsilon)$. If $A=2(1-\varepsilon)$ and
  $\varepsilon\le1-\alpha/2$, the constant of (a) is $\tfrac12$.
- **(c)** Put $\theta=\alpha(1-\varepsilon)-(\alpha-1)A^*$ and suppose
  $\theta>0$. Then (LF$_c$) holds for some $c>c_0$, no positive orbit
  tends to infinity, and the least element of every positive cycle is
  less than $1/\theta$. If moreover every positive integer below
  $1/\theta$ reaches 1, then every positive orbit reaches 1. This is
  so when $\theta\ge2^{-20}$.
- **(d)** Every real $a>A/(1-\varepsilon\alpha)$ is admissible in the
  sense of
  [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523, which defines a slope for the odd steps per run]].

The proof uses the hypothesis only for chains of consecutive anchors.

## What it says

**The route through L1453 is not easier than the linear floor.** L1453
needs the hypothesis at one $\varepsilon$ and accepts any slope $A$. By
(a) any such slope already gives (LF$_c$) for some $c>0$, and with it
the explicit form of
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, an absolute gap below odd density one]].
Both are open.

**At a small $\varepsilon$ a small slope gives the conjecture.** By (b)
and (c) the slopes that matter split at one ratio:
$$
 2(1-\varepsilon)\ \le\ A,\qquad
 \theta>0\iff A^*<\frac{\alpha}{\alpha-1}(1-\varepsilon),
 \qquad \frac{\alpha}{\alpha-1}=2.7095...
$$
Take $\varepsilon=\tfrac1{100}$, the value in the proof of L1453. No
slope below $1.98$ is possible. A slope of at most $2.682$ would prove
the Collatz conjecture, since then $\theta>2^{-20}$. At $2.683$ clause
(c) says nothing, and (a) still gives a floor. The condition
$\theta>0$ needs $\varepsilon<2-\alpha=0.4150...$, since
$A^*\ge\alpha$. For larger $\varepsilon$ clause (c) says nothing at any
slope.

**The constant in (a) is met by the cycle $\{1,2\}$.** At the least
possible slope $2(1-\varepsilon)$, with
$\varepsilon\le1-\alpha/2$, clause (a) gives $c=\tfrac12$, and
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|clause (a) of L13553 shows that no floor has a constant above one half]].
On that cycle the inequality (14) of the proof, which gives the bound
for cycles in (c), is an equality at this slope. The final bound
$1/\theta$ is not attained there: it exceeds 2, and the least element
is 1.

**The order of three hypotheses.** By (d) the hypothesis gives an
admissible slope, and
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|clause (b) of L13535 passes from an admissible slope to a linear floor]].
That passage gives a constant of at most $c_0$. The constant of (a)
can be larger. Clearing denominators, it exceeds $c_0$ exactly when
$$
 A^*<\frac{\alpha}{\alpha-1}(1-\varepsilon)-(2-\alpha)\varepsilon ,
$$
which is stricter than $\theta>0$ by the last term. At
$\varepsilon=\tfrac1{100}$ this bound is $2.6782...$, so at the slope
$2.682$ the constant of (a) is below $c_0$. On the whole range
$\theta>0$, Section 5 of the [proof](_proof.md) gets a constant above
$c_0$ from the descent and from the shares of even elements in the
finitely many cycles, not from (a).

## What it does not give

- **No floor and no exclusion.** The hypothesis is not proved for any
  $\varepsilon<1/\alpha$ and any slope. L1452 supplies a constant for
  each number $k$ of terms, with no bound as $k$ grows.
- **Nothing against L1453.** The implication there stands. What
  follows is that its hypothesis asks for at least a linear floor.
- **No refutation.** For large $A$ the constant of (a) is of the order
  of $1/A$, and no orbit on file contradicts such a floor.
- **No converse.** A linear floor is not shown to give the hypothesis.
  The threshold on $A$ in (c) is sufficient. It is not shown to be
  necessary for the exclusion of divergent orbits.
- **Nothing for restricted hypotheses.** Inequalities asked only on
  selected anchors, such as successive present-dominated ones, are not
  covered. The proof needs every pair of consecutive anchors on every
  orbit.

## What was on file and what is new

- [[research/spine_potential/g1_tower_kill_l527/linear_loss_strength/_index|The page on the strength of the hypothesis derives L527 from it and leaves the converse open]].
  It also has the bound $A\ge2(1-\varepsilon)$ of (b), from the same
  cycle. Apart from this claim, it has no link to the linear floor.
- [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_proof|The proof page of L1457 also has the bound of (b)]]:
  it repeats the cycle $k$ times and finds an error of at least
  $2(1-\varepsilon)k$. Two more research pages have a bound of this
  kind from the same cycle,
  [[research/spine_potential/g1_tower_kill_l527/residue_lifts/packet_arithmetic|one for the packets of residue lifts]]
  and
  [[research/spine_potential/g1_tower_kill_l527/normalized_tail/height_interfaces|one for the heights of unit-gap prefixes]].
- [[research/kills_and_linear_floor/targets|The page on the three kills and the linear floor lists statements that imply the floor]].
  Apart from this claim, the hypothesis of L1453 is not among them.
- [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|Clause (a) of L13553 (tier 0) has the consequences of a floor above $c_0$]].
  From any (LF$_c$) with $c>c_0$ it derives that no positive orbit
  tends to infinity (a1), a bound in terms of $c$ for the least odd
  element of a cycle (a2), and a linear time to enter a cycle (a3).
  So once (c) has a floor above $c_0$, its exclusion of divergent
  orbits is on file. The proof here obtains it directly, on the way to
  that floor.
- [[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|Clauses (b) and (c) of L15001 (tier 0) treat the floor at $c=c_0$]]:
  it already leaves every positive orbit bounded.
- [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page on equivalent forms of the floor has the same number as a threshold]].
  It reports that a linear floor is equivalent to a bound
  $\kappa\log_3v+K$ on backward paths from $v$, with
  $\kappa<\log3/\log(3/2)=\alpha/(\alpha-1)$. There the number bounds a
  coefficient of the height of $v$. Here, times $1-\varepsilon$, it
  bounds a loss per hop.
- [[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index|Clause (3b) of L13772 derives a linear floor from another estimate that it also calls (U)]].
  That implication assumes Theorem 2 of Evertse (1984). Its
  hypothesis (U) bounds the time spent in deep runs of small
  relative depth.
- New here are (a), the passage from the hypothesis to a floor above
  $c_0$ in (c) with its threshold on the slope, the bound $1/\theta$
  for cycles, the passage (d), and the equality at one half in (b).

**The search behind "new".** Run on 2026-12-24 over the ledger, the
theory and research pages and the library cards, for `L1453`, `L1452`,
`linear loss`, `linear-loss`, `linear term-count`,
`admits constants`, `supplier U`, `2(1-epsilon)`, `2.7095` and
`log 3/log(3/2)`. The pages that cite L1453 were also searched for
L984, L13535, L13553 and `(LF`. No page found derives a floor from the
hypothesis of L1453. No search of the literature was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claims. No review under
`docs/verification.md` is
filed.

**Dependency roles.**

- [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 (tier 0) supplies the terms of the hypothesis]]:
  the anchors, the tolls of display (2) and the chain inequality (4) of
  its proof page. Its theorem is not used. In particular its published
  input, Evertse's theorem on sums of S-units, is not a premise here,
  because the inequality is assumed with a linear loss.
- [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 (tier 0) supplies the hypothesis in its statement]].
  Its proof is not used.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0) supplies the definition of an admissible slope in (d)]].
  None of its clauses is used.

L13553 (tier 0) is named above only for comparison. Its statement
(LF$_c$) is restated here, the conclusions of (c) are proved directly,
and none of its clauses is used.

The proof is elementary and complete on its page, so no clause rests
on an unreviewed result of another claim. Clause (c) at
$\theta\ge2^{-20}$ uses the finite check of the starts below $2^{20}$
in the evidence.

## How to verify

Read the [proof](_proof.md). The step to test first is its display (4),
where the loss of each hop is compared with its gap. Then run the
evidence from the repository root, in both modes:

    uv run --no-sync python \
        wiki/theory/g1_tower/L15003_linear_loss_implies_linear_floor/evidence/main.py

The [[theory/g1_tower/L15003_linear_loss_implies_linear_floor/evidence/_index|evidence checks the constants, the inequalities on orbits with their measured loss, and the starts below $2^{20}$]].

## Roadmap

- [ ] Review under the verification contract.
- [ ] Whether a linear floor gives the hypothesis back for some slope.
- [ ] Whether some slope below $\alpha(1-\varepsilon)/(\alpha-1)$ can
  be excluded by orbits that reach 1. The cycle $\{1,2\}$ excludes
  only those below $2(1-\varepsilon)$.

The hypothesis is a route to
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, the exclusion of towers]],
by L1453. The floor of (a) would settle the explicit form of
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]].
