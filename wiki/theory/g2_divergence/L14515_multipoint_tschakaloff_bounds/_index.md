---
name: theory/g2_divergence/L14515_multipoint_tschakaloff_bounds
desc: |
  A polynomial measure of linear independence for Tschakaloff
  values and derivatives at several points. At the binary place
  the exponent 38 applies to two rational points for lambda at
  most log base two of three. It controls fixed arithmetic runs
  with growing gaps and pairs of alternating schedules.
tags: []
sources: []
id: L14515
statement: |
  Fix a number field K, a place w, q in K with Q=abs(q)_w>1,
  and m>=1 nonzero points alpha_a in K, their pairwise ratios
  outside q^Z. Let s_a>=1 be integers with sum s>=2. Use local
  absolute values extending the usual rational ones, local
  degrees k_v over the corresponding rational completions,
  d=(degree of K over the rationals)/k_w, local maximum norm, and absolute
  multiplicative heights H (projective for nonzero vectors).
  Put lambda=d log_Q H(q), T_q(z)=sum_(i>=0) z^i q^(-i(i+1)/2),
  theta=(1,T_q^(r)(alpha_a): 1<=a<=m, 0<=r<s_a), ordinary
  derivatives. For tau,c>=0, rho=tau+sc<=1/s let
  h=(1-tau)/(s+1), w0=(2 tau+(s+1)c)/4,
  D=2/3-tau+tau^2/2+sc w0^2, beta=(s+1)(h^2/2-s(h-c)^3/6),
  Z(a,b)=sum_(j>=0)(aj+b)^(-2)/(6 sum_(j>=1)j^(-2)),
  C=Z(m+2,s+2)+max(Z(m+2,s+1),(1+sc)^3 Z(s+2,s+1)-sc^3/6),
  A=(2s+1)/(6s^2)-rho/(2s)-sc^2/2, R=D-beta-C, W=D+A.
  For 0<=u<s rho put F(u)=0, for s rho<=u<=1 put
  F(u)=D-((2-tau)^3-(2u-tau)^3)/12+
  (2s+1)u^3/(6s^2)-rho u^2/(2s)-sc^2 u/2.
  R>0. If lambda R<W, theta has K-linearly independent entries.
  For (E,S)=(W,4) or E>lambda R, S>0 with
  E-S(1-u)<=F(u) on [0,1], and every eps>0, the w-absolute
  value of eta dot theta exceeds norm_w(eta) times
  H(eta)^(-dS/(E-lambda R)-eps) for all nonzero eta in K^(s+1)
  of sufficiently large height, under the same lambda condition.
  For (s,1000 tau,1000 c)=(2,193,0),(2,162,14),(3,135,0),
  (3,116,6), W/R exceeds respectively 1.73180, 1.73233,
  1.43504, 1.43514. Over the rationals at w=2, s=2 and
  lambda<=log_2 3, exponent 38 suffices.
  For shortcut T(x)=x/2 on even x and (3x+1)/2 on odd x
  on Z_2 take any fixed finite parity prefix followed by the
  blocks 1^(a+Dj)0^(G+Hj) or 1^(a+Dj)0^G 1^(b+Dj)0^H for
  j>=0 with positive integer a,b,D,G,H. The unique start xi
  is irrational. For two schedules of the second type with
  common a,b,D,G+H and different G, allowing different prefixes,
  1 and the two starts are Q-linearly independent. For theta
  in the stated rational binary case, (1,xi) or (1,xi_1,xi_2)
  as above, every nonzero integer coefficient
  vector of sufficiently large maximum magnitude B gives a
  linear form of v_2 below 38 log_2 B. Hence matching k initial
  parities by a reduced odd-denominator rational requires height
  greater than 2^(k/38) for all large k. Thresholds may depend
  on all fixed parameters. [map: shortcut T on Z_2]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T02:14:26Z
updated: 2026-12-24T03:02:15Z
---

# theory/g2_divergence/L14515_multipoint_tschakaloff_bounds

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_proof|_proof]]: Apply polynomial differences at several points to a bilateral
sequence. Bound its common factors, then use two quadratic
inequalities to bound the translated Hankel determinant.
The product formula gives the linear form estimate.

[[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/evidence/_index|evidence/]]: Enclose the four multipoint thresholds and check the supporting
line for exponent 38. Test derivative costs, column cancellations
and the two series for alternating runs with fixed prefixes.

***

**At $q=3/2$, rational linear forms in $1,T_q(\alpha_1),T_q(\alpha_2)$
have a $2$-adic lower bound of exponent 38 when the nonzero
rational points lie in distinct orbits under multiplication by $q$.**

## Statement

Let $K$ be a number field, $\kappa=[K:\mathbb Q]$ and
$\kappa_v=[K_v:\mathbb Q_{v_0}]$ for a place $v$ above $v_0$.
Absolute values extend the ordinary real modulus or
$|p|_p=1/p$, using modulus at complex places. Use
$$
 \|\eta\|_v=\max_i|\eta_i|_v,\qquad
 H(\eta)=\prod_v\|\eta\|_v^{\kappa_v/\kappa},\qquad
 H(q)=H((1,q))
$$
for nonzero vectors and for the scalar $q$. Fix a place $w$,
$q\in K$, $Q=|q|_w>1$, $d=\kappa/\kappa_w$ and
$\lambda=d\log_Q H(q)$. For $m\ge1$ let
$\alpha_1,\ldots,\alpha_m\in K^\times$ satisfy
$\alpha_a/\alpha_b\notin q^{\mathbb Z}$ for $a\ne b$.
Take integers $s_a\ge1$ with sum $s\ge2$. In $K_w$ put
$$
 T_q(z)=\sum_{j\ge0}z^j q^{-j(j+1)/2},\qquad
 \theta=\bigl(1,(T_q^{(r)}(\alpha_a))_{1\le a\le m,\ 0\le r<s_a}\bigr).
$$
The series and its ordinary derivatives converge at every
point. For $\tau,c\ge0$ with $\rho=\tau+sc\le1/s$ set
$$
\begin{aligned}
 h&=(1-\tau)/(s+1),\qquad w_*=(2\tau+(s+1)c)/4,\\
 D&=2/3-\tau+\tau^2/2+scw_*^2,\\
 \beta&=(s+1)\big(h^2/2-s(h-c)^3/6\big),\\
 Z(a,b)&=\frac{\sum_{j\ge0}(aj+b)^{-2}}{6\sum_{j\ge1}j^{-2}},\\
 C&=Z(m+2,s+2)\\
  &\quad+\max\{Z(m+2,s+1),(1+sc)^3Z(s+2,s+1)-sc^3/6\},\\
 A&=(2s+1)/(6s^2)-\rho/(2s)-sc^2/2,\\
 R&=D-\beta-C,\qquad W=D+A .
\end{aligned}
$$
Put $F(u)=0$ for $0\le u<s\rho$. On $s\rho\le u\le1$ put
$$
 F(u)=D-\frac{(2-\tau)^3-(2u-\tau)^3}{12}
       +\frac{2s+1}{6s^2}u^3-\frac{\rho}{2s}u^2-\frac{sc^2}{2}u .
$$

**Linear forms.** We have $R>0$. If $\lambda R<W$ then the
entries of $\theta$ are linearly independent over $K$.
Under this condition take either $(E,S)=(W,4)$ or any line with
$$
 E>\lambda R,\quad S>0,\quad E-S(1-u)\le F(u)\quad(0\le u\le1).
$$
For every $\varepsilon>0$ and every nonzero $\eta\in K^{1+s}$
of sufficiently large projective height,
$$
 |\eta\cdot\theta|_w>
 \|\eta\|_w H(\eta)^{-dS/(E-\lambda R)-\varepsilon}.
$$
The choice $(W,4)$ works even at $s\rho=1$, where the displayed
line condition alone need not supply a bound.

The following strict lower bounds hold for every multiplicity
pattern of the indicated total size.

| $s$ | $\tau$ | $c$ | lower bound for $W/R$ |
| --- | --- | --- | --- |
| 2 | 0.193 | 0 | 1.73180 |
| 2 | 0.162 | 0.014 | 1.73233 |
| 3 | 0.135 | 0 | 1.43504 |
| 3 | 0.116 | 0.006 | 1.43514 |

**Binary case.** If $K=\mathbb Q$, $w=2$, $s=2$ and
$\lambda\le\log_2 3$, one can use exponent $38$ in the
linear form bound. This includes $q=3/2$, and covers both
two simple points and a value with its first derivative.
The points must still be nonzero and distinct points must
have ratio outside $q^{\mathbb Z}$.

**Parity applications.** On $\mathbb Z_2$ let the shortcut
$T$ send even $x$ to $x/2$ and odd $x$ to $(3x+1)/2$.
Use positive integers $a,b,D,G,H$ as run parameters, separate
from the determinant notation. After any fixed finite binary
prefix prescribe the departure parities by either word
$$
 \prod_{j\ge0} 1^{a+Dj}0^{G+Hj},
 \qquad
 \prod_{j\ge0} 1^{a+Dj}0^G1^{b+Dj}0^H .
$$
Each word specifies a unique irrational start $\xi$. For two
words of the second type with common $a,b,D,G+H$ and different
$G$, even with different prefixes, $1,\xi_1,\xi_2$ are linearly
independent over $\mathbb Q$.

For any of the lists $\theta$ in the binary case, $(1,\xi)$
or $(1,\xi_1,\xi_2)$ above, denote the list by $v$. For all
nonzero integer vectors $b'$ of sufficiently large maximum
ordinary magnitude $B$, including vectors with a common factor,
$$
 v_2(b'\cdot v)<38\log_2 B,\qquad v_2(2)=1 .
$$
A reduced rational of odd denominator matching $k$ initial
parities must have height greater than $2^{k/38}$ for all
sufficiently large $k$. All thresholds may depend on the fixed
data of their respective statements.

## What it says

For each fixed pair of slopes governing the first word, the
estimate controls the two underlying series with arbitrary
rational coefficients. For the second word, changing the split
of a fixed total gap produces a second independent combination
of the same values. The estimate controls cancellations between
the two starts even after independent finite prefixes.

## What it does not give

The estimate gives no uniform height cutoff as the parameters
vary, no estimate for unrestricted schedules and no solution of
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984 on upper odd density]].
The three-point rows in the table do not establish the
hypothesis for three simple points at $\lambda=\log_2 3$.
The exponent 38 is sufficient. No optimality assertion is made.

## What was on file and what is new

The Hankel construction is due to Bézivin. See
[[../library/rochev_2011_q_series_linear_independence/_index|Rochev (2011), §3]],
equations (3.1)–(3.4), and Proposition 3.3, equation (3.26),
for the row and column estimates. Here the recurrence extends
to negative indices and the estimates cover the translated
coefficients.

At $P(y)=y$,
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev (2011), Theorem 1.1]]
has a measure exponential in $-(\log H)^{3/2}$. Its threshold
for simple points agrees with $W/R$ at $\tau=c=0$. With
derivatives its threshold depends on $m$ as well as $s$ and
has a special term for two double points. The table gives
bounds uniform in the multiplicities, without a comparison
against all of those thresholds.
[[theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_index|L14482]]
treats a single value over the rationals at a finite place.

The [[research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|two-point calculation for growing gaps]]
gives irrationality for all positive slopes using Rochev's theorem.
The earlier
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen and Wallisser estimate]]
gives a polynomial bound on a smaller range. For the first word
above the bound here is polynomial for every fixed pair of
positive slopes. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|two-phase series calculation]]
addresses the second word at $G=H=1$.
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539(e)]]
already gives a positive linear height rate for its alternating
runs at every fixed slope. For lengths $4j+5+b_j$ with
period-two bits from $j=1$ and one even step per run,
[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541(b)]]
gives a stronger height rate than $1/38$ per letter.
The simultaneous bounds here apply to general coefficients.

**The search behind "new".** The comparison covers the ledger,
claim cards, research pages and library cards searched for
Tschakaloff, Rochev, bilateral Hankel, alternating ramps,
two-phase arithmetic schedules and the numerical thresholds.
It is confined to the corpus.

## Standing

Proved at tier 0. Working notes supplied the multipoint
construction, the unfiltered Taylor estimate and the parameters.
A GPT-family mathematical reader and a Fable reader
examined the source separately from the card author.
Independence from the source authors is unverified.
The derivation here counts every annihilator in
the derivative induction, fixes the shifts throughout the
order interval, compares two row allocations and proves the
Taylor bound also with the initial filter. It derives the
shortcut applications directly. No independent verification
record is filed.

**Dependency roles.** No claim or printed estimate is a premise.
The proof includes the parity correspondence also stated in
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]].
The printed theorem and earlier ramp results give context.

## How to verify

Read the [proof](_proof.md), especially the fixed order interval
in Section 2, the simultaneous row and column counts in Section 4,
and the two derivative regions in Section 5. Section 8 gives the
rational comparisons and Section 9 the parity identities. The
[exact checks](evidence/_index.md) reproduce the thresholds and
test the filters and alternating words at finite sizes.

## Roadmap

The stated bounds have no open step. Extending the simultaneous
estimate to a growing number of phases would require more than
the fixed-size comparison in the
[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|phase analysis]].
