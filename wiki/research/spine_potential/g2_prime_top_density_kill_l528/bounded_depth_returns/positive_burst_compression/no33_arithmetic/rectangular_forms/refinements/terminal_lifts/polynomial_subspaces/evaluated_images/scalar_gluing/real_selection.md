---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/real_selection
title: Real selection and the original integer pair
desc: A conditional interval consumer, exact native failures of uniform non-cancellation and finite
  positive tests.
tags: []
sources: []
created: '2026-10-29T11:17:03Z'
updated: '2026-10-29T11:17:03Z'
---

# Real selection and the original integer pair

***

Fix one binary word and put
$F(X)=\sum_{j\ge0}q^{\binom j2+C_j}X^j$, $q=8/9$, $z=128/243$.
At order $n$ and anchor $M$, use an integral vector on columns
$0,\ldots,2n$ satisfying the original $n$ gap equations. Put

$$Q_r(X)=\sum_k r_kq^{kM}X^k,\qquad P_r=[Q_rF]_{\le M},
\quad z'=q^Mz,\quad K_0=q^{\binom M2+C_M}z^M.$$

The coefficient identity

$$kM+\binom{M+i-k}{2}+C_{M+i-k}
=\binom M2+C_M+Mi+u_{i-k}$$

gives the exact entire remainder

$$Q_r(z)F(z)-P_r(z)=K_0\sum_{i>n}m_i(r)(z')^i,
\qquad m_i(r)=\sum_k r_kq^{u_{i-k}}.$$

All $u_h$ are nonnegative. Hence in the real embedding

$$|Q_r(z)F_{\mathbb R}(z)-P_r(z)|\le
T_r:=\|r\|_1K_0\frac{(z')^{n+1}}{1-z'}.$$

The uniform interval $23/16<F_{\mathbb R}(z)<31/16$ is proved in
L11437. Define the real selector by
$Q_r(z)\ne0$ and $|Q_r(z)|>16|Q_r(z)F_{\mathbb R}(z)-P_r(z)|$.
It implies the finite interval condition

$$1<P_r(z)/Q_r(z)<2.$$

For the original integral pair $(A_r,B_r)=3^E(P_r(z),Q_r(z))$ this
condition is equivalent to $(A_r-B_r)B_r>0$ and $(2B_r-A_r)B_r>0$.
If one fixed ordinary integer $w=F(z)$ has cofinally many paid vectors
satisfying this condition, the source consumer forces $A_r=wB_r$ and
contradicts it. This implication is proved; its cofinal integral supplier
is open. The interval condition supplements, and does not price, the
specified odd-character supplier.

For completeness the same source estimates hold on full support. Every
denominator of a term in $P_r(z)$ or $Q_r(z)$ divides $3^E$ with
$E=M^2+4n^2+6M-2n$. The positive real majorant gives
$|A_r|,|B_r|\le5H(r)3^E$. The entire remainder has two-adic valuation
at least $V=3M(M-1)/2+3M(n+1)+7(M+n+1)$. Thus
$5(|w|+1)H(r)3^E<2^V$ implies the equality. At $M=18n$ and
$H(r)\le R_n$, the leading size surplus is
$(524-330\log_2 3)n^2$, which is positive. The linear term is retained
in each finite check; the inequality holds eventually for fixed $w$.

## A sufficient bottom-coordinate test

Let $k_0$ be the first nonzero coordinate and $H=H(r)$. If

$$|r_{k_0}|\ge4(2n+1)z'H,$$

geometric summation gives
$|Q_r(z)|\ge(z')^{k_0}|r_{k_0}|/2$. The ratio to $16T_r$ is at least
$(z')^{k_0-n}/(16K_0)$. For $M\ge16n$,

$$\frac{(z')^n}{K_0}
=q^{Mn-\binom M2-C_M}z^{n-M}>16.$$

Indeed the exponent of $q$ is negative, $z<2/3$, and $M-n\ge15n$.
Since $k_0\le2n$, the bottom-coordinate test implies the real selector.
The estimate is uniform in the omitted prefix and future.

The exact checker visits all 256, 2048 and 16384 local binary windows
at orders three, four and five. Each has a paid integral vector satisfying
the bottom test. The corresponding uniform finite conditional source
bounds are $|w|\le2^{143},2^{262},2^{415}$, respectively. These are
finite ramp-source exclusions, not verification of Collatz up to those
bounds. No induction extends this census to cofinally many orders.

The retained full-support Thue-Morse order-six polynomial has degree 36
and coefficient height four. Its full $9^{36}$ evaluation is paid and
passes the real and interval tests. The existing terminal inputs at
Thue-Morse order six/degree 45, period-ten order nine/degree 120 and
Thue-Morse order twelve/degree 170 are replayed with their specified
odd character, exact first-tail floor and every clearing factor.

## Failure and repaired selection

L11437 supplies paid native vectors for which the real selector fails,
including one that passes the interval condition. Their genuine nearby
poles defeat a uniform zero-free assertion for the whole paid family,
not existential selection. Also a small value alone does not prove a
comparably close zero: $(X-1)^2$ at $1+t$ has value $t^2$ and nearest
zero distance $|t|$. A stronger proximity estimate needs an additional
degree, multiplicity or derivative argument.

A valid conditional geometric repair is the following. Let
$V=\operatorname{span}_{\mathbb R}\Lambda$ have dimension $d$ and
be spanned by integral vectors of height at most $R_n/(2d)$. Define
$L_V=\max\{|Q_r(z)|:r\in V,\ \|r\|_\infty\le1\}$. Scale a
maximizer by $R_n/2$ and round its coefficients in a basis selected from
the short spanning family. The error has height at most $R_n/4$ and
evaluation at most $R_nL_V/4$. The resulting integral $r$ has
$H(r)\le3R_n/4$ and $|Q_r(z)|\ge R_nL_V/4$. Therefore

$$L_V>96mK_0(z')^{n+1}$$

is sufficient for a real-selector vector, since $z'<1/2$ and
$\|r\|_1\le3mR_n/4$. Both the cofinal short-span hypothesis and the
quantitative lower bound are open. Pair rank gives only a nonzero
functional. A rational dual annihilator exists, but no bound on a
prescribed short dual complement follows from this calculation.

Value-group discreteness does not repair the tested absolute slab bound.
Put $a=2^{3M+7}$, $b=3^{2M+5}$ and compute, on a full integral basis,

$$g_Q=\frac{\gcd_{r\in\Lambda}\sum_{k=0}^{2n}r_ka^kb^{2n-k}}{b^{2n}}.$$

For the full-support Thue-Morse orders six and twelve and period-ten order
nine, the exact quantum is smaller than
$16(2n+1)R_nK_0(z')^{n+1}/(1-z')$. The corresponding numerator
three-adic valuations are 60, 264 and 136, respectively. The checker
recomputes these finite comparisons. They defeat this threshold comparison,
not every joint arithmetic and geometric bound, and do not price a selected
integral representative.

The arithmetic repair must retain the integral preimage in the original
pair image. A cone point, real projection, rational span, image index or
covolume mean is not its price. The same ordinary integer and multiplier
controls in the whole-target sketch remain necessary.


[[theory/models_computation/burst_compression/L11437_paid_real_selector_counterexamples/_index|L11437 supplies the exact counterexamples and real interval]]; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/remaining_gap|the cofinal odd-image obligation remains the primary open supplier]].
