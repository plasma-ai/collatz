---
name: theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments
desc: |
  For positive inverse prices, the exponential rate at order
  log_2 3 tests a strict threshold for the uniform even-step
  floor. Up to that threshold the slope recovers the optimal
  coefficient, with no extra restriction on the source size.
tags: []
sources: []
id: L14329
statement: |
  Use binary logarithms. For T(x)=x/2 on even inputs and
  T(x)=(3x+1)/2 on odd inputs let E_t(y) count even departures
  in t steps from y. Let c_* be the supremum of c>=0 for which
  some H>=0 gives E_t(y)>=ct-H(1+log y) for all integers y>=1
  and t>=0. Put s=log 3, C=3^s/2 and k_*=c_* /(1-c_*).
  Take independent gaps with Pr(g_i=k)=2/3^k for integers k>=1.
  Write G_i=sum_(j=1)^i g_j. For n>=1 let A_n be the unique odd
  integer in (0,2*3^n) congruent to sum_(i=1)^n 3^(i-1) 2^(-G_i)
  modulo 3^n. For real p>0 put B_n(p)=E[(C^n/A_n)^p],
  R(p)=2^((s-1)(sp-1)) and
  P(p)=-limsup_(n->infinity) (1/n) log(B_n(p)/R(p)^n).
  If c_*<=1-1/s then P(p)<=(s-p)k_* for 0<p<=s, P(s)=0
  and lim_(p->s from below) P(p)/(s-p)=k_*.
  If c_*>1-1/s then P is bounded below by a positive constant
  on some interval [s-epsilon,s] with epsilon>0 and the same
  limit is positive infinity. Boundedness of B_n(1) in n implies
  c_*>=1-1/s. Boundedness of B_n(p) in n for some fixed p>1
  implies c_*>1-1/s. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:37:15Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_proof|_proof]]: Decode each word to one odd source. Sum the source powers
near the endpoint. For the reverse bound use one sequence of
words and bound the accumulated correction at repeated sites.

***

**The normalized inverse moment at order $\log_2 3$ has a
positive exponential decay rate exactly when the optimal
uniform even fraction exceeds $1-1/\log_2 3$. Otherwise the
limiting ratio from below recovers the fraction.**

## Statement

Use binary logarithms. On positive integers put $T(y)=y/2$
for even $y$ and $T(y)=(3y+1)/2$ for odd $y$. Let $E_t(y)$
count the even inputs among $y,Ty,\ldots,T^{t-1}y$. Call $c\ge0$
admissible if some $H\ge0$ gives
$$
 E_t(y)\ge ct-H(1+\log y)
 \qquad (y\ge1,\ t\ge0\text{ integers}).
$$
Write $c_*$ for the supremum of the admissible coefficients and
$k_*=c_* /(1-c_*)$. We have $0\le c_*\le1/2$ by the orbit of one.

Put $s=\log 3$ and $C=3^s/2$. Take independent gaps with
$\Pr(g_i=k)=2/3^k$ for each integer $k\ge1$. Write
$G_i=g_1+\cdots+g_i$. For each $n\ge1$ take the unique odd
integer $0<A_n<2\cdot3^n$ with
$$
 A_n\equiv\sum_{i=1}^n3^{i-1}2^{-G_i}\pmod{3^n}.
$$
For real $p>0$ let
$$
 B_n(p)=\mathbb E[(C^n/A_n)^p],\qquad
 R(p)=2^{(s-1)(sp-1)},\qquad
 P(p)=-\limsup_{n\to\infty}\frac1n\log\frac{B_n(p)}{R(p)^n}.
$$
Then
$$
 \lim_{p\uparrow s}\frac{P(p)}{s-p}
 =
 \begin{cases}
 k_* & c_*\le 1-1/s,\\
 +\infty & c_*>1-1/s.
 \end{cases}
$$
In the first case $P(s)=0$ and $P(p)\le(s-p)k_*$ throughout
$0<p\le s$. In the second case $\inf_{s-\epsilon\le p\le s}P(p)>0$
for some $\epsilon>0$.

If $\sup_n B_n(1)<\infty$ then $c_*\ge1-1/s$. If
$\sup_n B_n(p)<\infty$ at some fixed $p>1$ then $c_*>1-1/s$.

## What it says

The coefficient $c_*$ measures even steps per shortcut step.
The corresponding coefficient $k_*$ measures even steps per odd
return. The threshold
$k_*=s-1$ is where the multiplier $(3/2)^n2^{-k_*n}$ is one.
The expectation uses the whole gap law. A single word at each
of a sequence of depths suffices for one bound, while the other
bound sums over all sources represented at each depth.

## What it does not give

The result gives no positive lower bound for $c_*$ on its own.
It does not prove boundedness at order one or finiteness of
the first moment of $\sum_{n\ge1}C^n/A_n$. The starts used to
approach $c_*$ may vary with the duration.

## What was on file and what is new

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (LF)]]
asks for $c_*>0$. Its allowance uses one plus the bit length,
which lies between $1+\log y$ and $2(1+\log y)$.
[[theory/g2_divergence/L14107_moments_of_inverse_prices/_index|L14107]]
tests this positivity by bounded layers at some order above $1/s$.
Here the order approaches $s$ and the normalized rate gives the
optimal coefficient up to and including the threshold.
The strict inequality $c_*>1-1/s$ is the hypothesis in
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (a)]]
for entry into a cycle within $O(1+\log y)$ shortcut steps.

[[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_index|L13711 (c2)]]
bounds a derivative of the forward pressure using the extremal odd
frequency on starts of sublinear bit length.
[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|L13721 (c)]]
tests strict inequalities for $c_*$ by meromorphic continuation
with source weights $(y+1)^{-3/2}$. The inverse sum here has
source weights $x^{-p}$ and a correction from the actual path.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory, research and library pages for inverse prices,
$C^n/A_n$, $B_n(p)$, $R_+(p)$, L14107 and the uniform even-step
floor. The comparison concerns the results above. No outside
literature search was made.

## Standing

Recorded at tier 0. The statement and argument come from working
notes on inverse prices. Two Astra readers independent of the
writer and the card author checked the source argument separately.
One reconstructed the rate bounds and the other tested the
source sum and the threshold case. The card author derived the
full proof, including the consequences for bounded moments.
No step relies on a report alone. No verification record is filed.

**Dependency roles.** The proof is elementary and self-contained.
The five claims above serve only for comparison.

## How to verify

In the [[theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_proof|proof]],
check the inverse word order and its probability in Section 1.
Fix the admissible coefficient before choosing $p$ in Section 2.
In Sections 3 and 4 check the count of completed returns and
the estimate for repeated small sites at $k_*=s-1$. Section 5
uses only the rate inequality and monotonicity of moment norms.

## Roadmap

The endpoint formula is proved. A bound on the moments independent
of the uniform even-step floor would be needed to apply the
implications for bounded layers.
