---
name: theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion
desc: |
  Removing sublinearly many terminal values at each sampled depth
  preserves the inverse moment test for an even-step floor. Dense
  samples recover its optimal coefficient up to the critical value.
  Earlier endpoints also give sufficient linear deletion ranges.
  The required moment upper bounds remain open.
tags: []
sources:
  - "Wu and Wang (2014), On the irrationality measure of log 3, Theorem 1"
  - "Corvaja and Zannier (2005), On the length of the continued fraction for values of quotients of power sums, p. 741, Subspace Theorem"
id: L14511
statement: |
  Use binary logs. On positive integers let T(2u)=u, T(2u+1)=3u+2,
  U the next odd return on odds and E_t(x) the even departures in
  t shortcut steps. Let c_* be the supremum of c>=0 admitting K>=0
  with E_t(x)>=ct-K(1+log x) for every x>=1 and t>=0. Put
  k_*=c_* /(1-c_*), s=log 3, g=s-1, alpha=1/s, L=s^2-1, C=2^L,
  M=g(sp-1), R(p)=2^M, B=L(p-1). For independent gaps of mass
  Pr(d_i=d)=2/3^d on integers d>=1 take A_n the odd representative
  in (0,2*3^n) of sum_(i=1)^n 3^(i-1)2^(-d_1-...-d_i) mod 3^n.
  Sample positive integers n_j increasing strictly to infinity with
  D=limsup n_(j+1)/n_j finite. All depth limits use these samples.
  Fix one set F_n of r_n representative values at each sampled n.
  For p>0 put H_n(p)=E[(C^n/A_n)^p 1_{A_n outside F_n}],
  P_F(p)=-limsup log(H_n(p)/R(p)^n)/n, rho=limsup r_n/n.
  Write A(p) for limsup log H_n(p)/n<=0, taking log 0=-infinity.
  (a) For r_n=o(n), c_*>0 iff sup_n H_n(p)<infinity for some
  p>alpha, also iff limsup H_n(p)^(1/n)<R(p) for any one fixed
  g<p<s. For 0<p<=g strict saving is impossible. A(1) implies
  k_*>=g. A(p) for some p>1 implies k_*>g, a repeated site by
  O(1+log x) steps from every x and only finitely many cycles.
  (b) Still with r_n=o(n), if k_*<=g put
  kappa=lim_(e down to 0) liminf_n min_(odd x>=1, log x<=en)
  E_(G_n(x))(x)/n, where G_n(x) counts shortcuts to U^n x.
  Then k_*<=kappa<=min(g,D k_*), P_F(s)=0,
  P_F(p)<=(s-p)kappa for 0<p<=s and
  lim_(p up to s) P_F(p)/(s-p)=kappa. In particular kappa=k_*
  for D=1. For k_*>g, P_F is bounded below by a positive constant
  on some interval [s-e,s], e>0, and the left quotient tends
  to infinity.
  (c) Take eta=s(4-s), or assuming the finite-place rational
  Subspace Theorem take eta=s(u_*-s), where u_*>1 solves
  u_* H_2(1/u_*)=s for binary entropy H_2. For log(1+r_n)=o(n),
  A(p) requires B<=eta. Under A(p), for alpha<p<=s and
  rho<s-1/p+min(1,M/(eta+g(s-p))) we have c_*>0.
  Under A(p), for 1<p<s and rho<(s+1)(1-1/p)+min(1,B/eta),
  every start x repeats by O(1+log x) steps. Assuming also
  Wu and Wang (2014), Theorem 1, in this last case there are
  only finitely many cycles and k_*>g. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13848, L14107, L14329]
created: 2026-12-24T01:18:03Z
updated: 2026-12-24T01:18:12Z
---

# theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_proof|_proof]]: Use distinct terminals from shifted segments and from shorter
segments extended backwards. A small-source minimum gives the
sampled slope. For linear deletion a surviving long advance
forces a drop in height.

***

**The inverse moment test for a uniform linear floor on even
steps survives deletion of every word landing at any $o(n)$
chosen terminal values at depth $n$, even on samples with
bounded successive ratios.**

## Statement

Use binary logarithms. Write $T(2u)=u$, $T(2u+1)=3u+2$ on
positive integers and let $E_t(x)$ count even inputs among
$x,Tx,\ldots,T^{t-1}x$. Call $c\ge0$ admissible if some $K\ge0$
gives
$$
 E_t(x)\ge ct-K(1+\log x)
 \qquad(x\ge1,\ t\ge0\text{ integers}).
$$
Write $c_*$ for the supremum. The cycle of one gives $c_*\le1/2$.
For positive odd $x$ write $U x$ for its next odd return,
$G_n(x)$ for the number of shortcuts through $n$ complete returns
and $f_n(x)=G_n(x)-n=E_{G_n(x)}(x)$. Set
$$
 k_*=\frac{c_*}{1-c_*},\quad s=\log 3,\quad g=s-1,\quad
 \alpha=1/s,\quad L=s^2-1,\quad C=2^L .
$$

Take independent gaps with $\Pr(d_i=d)=2/3^d$ for integers $d\ge1$.
Let $A_n$ be the unique positive odd integer below $2\cdot3^n$
satisfying
$$
 A_n\equiv\sum_{i=1}^n 3^{i-1}2^{-(d_1+\cdots+d_i)}\pmod{3^n}.
$$
Sample at strictly increasing positive depths $n_j\to\infty$
with $D=\limsup_j n_{j+1}/n_j<\infty$. All limits, bounds and
suprema in depth use these samples. At each such $n$ fix **one**
set $F_n$ of $r_n$ representative values, common to all words and
orders. The sets at different depths may be unrelated. Put
$\rho=\limsup_n r_n/n$. For real $p>0$ define
$$
 \begin{aligned}
 M&=g(sp-1),\qquad R(p)=2^M,\qquad B=L(p-1),\\
 H_n(p)&=\mathbb E\left[(C^n/A_n)^p\mathbf1_{\{A_n\notin F_n\}}\right],\\
 P_F(p)&=-\limsup_n\frac1n\log\frac{H_n(p)}{R(p)^n}.
 \end{aligned}
$$
Write $\mathcal A(p)$ for $\limsup_n n^{-1}\log H_n(p)\le0$,
with $\log 0=-\infty$. The surviving sum uses the original
probability of each word.

**(a) Sublinear deletion.** Suppose $r_n=o(n)$. For each fixed
$g<p<s$,
$$
 c_*>0
 \quad\Longleftrightarrow\quad \limsup_n H_n(p)^{1/n}<R(p)
 \quad\Longleftrightarrow\quad
 \exists q>\alpha\quad \sup_n H_n(q)<\infty .
$$
For $0<p\le g$ the strict root inequality is impossible.
Condition $\mathcal A(1)$ implies $k_*\ge g$, equivalently
$c_*\ge1-1/s$. If $\mathcal A(p)$ holds for some $p>1$, then
$k_*>g$, every positive start $x$ repeats a site within
$O(1+\log x)$ shortcut steps and there are only finitely many
cycles.

**(b) Slope.** Keep $r_n=o(n)$. For $k_*\le g$ put
$$
 \kappa=\lim_{\epsilon\downarrow0}\liminf_n
 \min_{\substack{x\ge1\ \mathrm{odd}\\\log x\le\epsilon n}}
 \frac{f_n(x)}n .
$$
Then
$$
 \begin{aligned}
 k_*&\le\kappa\le\min(g,Dk_*),\\
 P_F(s)&=0,\qquad P_F(p)\le(s-p)\kappa\quad(0<p\le s),\\
 \lim_{p\uparrow s}\frac{P_F(p)}{s-p}&=\kappa .
 \end{aligned}
$$
In particular $\kappa=k_*$ when consecutive sample ratios tend
to one, or when $k_*=0$ or $k_*=g$. For $k_*>g$, some
$\epsilon>0$ gives $\inf_{s-\epsilon\le p\le s}P_F(p)>0$ and
the same left quotient tends to $+\infty$.

**(c) Linear deletion.** Take $\eta=s(4-s)$. Alternatively,
assuming the finite-place rational Subspace Theorem, take
$\eta=s(u_*-s)$ with $u_*>1$ the unique solution of
$u_* H_2(1/u_*)=s$, where $H_2$ is binary entropy.
For $\log(1+r_n)=o(n)$, condition $\mathcal A(p)$ requires
$B\le\eta$. In particular the second choice requires
$p\le(su_*-1)/L$.

Under $\mathcal A(p)$ either of the following strict deletion
bounds gives the indicated conclusion.
$$
 \begin{aligned}
 \alpha<p\le s,\quad
 \rho&<s-1/p+\min\left(1,\frac{M}{\eta+g(s-p)}\right)
 &&\Longrightarrow\quad c_*>0,\\
 1<p<s,\quad
 \rho&<(s+1)(1-1/p)+\min\left(1,\frac B\eta\right)
 &&\Longrightarrow\quad \text{repetition in }O(1+\log x)
 \text{ steps from every }x.
 \end{aligned}
$$
In the second line Wu and Wang (2014), Theorem 1, also gives
finitely many cycles and $k_*>g$. Part (a) needs neither
external theorem.

## What it says

An entire terminal class can contain many paths. Shifting the
source supplies different endpoints after $n$ returns. Extending
backwards from a unit supplies additional endpoints before that
date at the same word length. These two counts add in (c).

## What it does not give

The upper moment conditions remain open in the useful ranges.
Repetition permits cycles other than the cycle of one. At order
one the conclusion concerns a supremum and need not give a
floor at that exact coefficient. The linear allowances are
sufficient bounds. Equality at their endpoints is not asserted.

## What was on file and what is new

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (LF)]]
asks for $c_*>0$. For all depths and no deletions,
[[theory/g2_divergence/L14107_moments_of_inverse_prices/_index|L14107]]
gives the existential moment test and
[[theory/g2_divergence/L14329_endpoint_slope_of_inverse_price_moments/_index|L14329]]
recovers the optimal coefficient from the left slope up to the
critical value. Here the sampled slope uses a minimum independent
of the deletions, and the first moment implication survives even
when the samples have bounded ratios greater than one.
[[theory/g2_divergence/L14327_weighted_threshold_for_the_positive_inverse_price/_index|L14327]]
instead weights the critical order across depths.

**The search behind "new".** A search of the ledger, theory,
research and library on 2026-12-24 covered inverse prices, terminal
deletions, L14107 and L14329. The comparison is within this corpus.

## Standing

Proved at tier 0 under the stated inputs. The statements and
arguments come from working notes on deleting terminal values.
A Fable reader examined the initial deletion argument.
Separate GPT-family readers studied the prefix mass and sampled
slope. These readers were independent of the card author.
Independence from the writers of the notes is unverified.
The card author derived the arguments below, including the
formula with the sampled minimum, taking the named inputs
as given. No verification record is filed.

**Dependency roles.** The tier 0 L14107 supplies bounded full
layers at some higher order under a positive floor. The tier 0
L14329 gives the positive rate above the critical floor. The
proof also develops their jump and source identities for the
ranges used here. For the smaller $\eta$ in (c), tier 0
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848 (2)]]
bounds the worst minimum duration into a unit at each odd depth.
It assumes the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated on page 741 of Corvaja and Zannier (2005).
For finiteness in (c) use
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang (2014), Theorem 1]]
with coefficients $(0,-G,l)$ for a lap with $G$ shortcuts and
$l$ odd returns, as in the linear form estimate of
[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_proof|L14033, Section 5]].
Both library statements have read status claims checked. Their
proofs are imported.

## How to verify

In the [proof](_proof.md) check the terminal restriction in
Section 1 and the geometric sum in Section 3. In Sections 4 and
5 track the discarded laps and the order of the sample and
height limits. Section 6 counts inverse continuations at a
single terminal. Sections 7 and 8 charge early and late endpoints
separately. No numerical search is needed.

## Roadmap

For $0<k_*<g$ and $D>1$ it remains open here whether
$\kappa=k_*$. Applying the tests to
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|the uniform linear floor]]
requires an upper estimate on the surviving layers.
