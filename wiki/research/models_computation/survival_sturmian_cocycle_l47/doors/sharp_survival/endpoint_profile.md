---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/endpoint_profile
desc: |
  Marked generating functions give the terminal-excess moment profile.
  The equivalent renewal law has an optimal e*q^e tail and a weighted
  total-variation error, with the translated lattice and seed explicit.
tags: []
sources: []
created: 2026-09-15T07:01:34Z
updated: 2026-09-15T07:01:34Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/endpoint_profile

***

Use the notation and author standing of the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]].
Choose a length-$k$ surviving word uniformly, and define the nonnegative
integer excess

$$
E_k=a_k-\lceil\beta k\rceil.
$$

At $\beta=\log_3 2$, its law is exactly $g_k(e)/N_3(k)$ in L47.
This page concerns the boundary-seeded distribution. Arbitrary initial
excess is not averaged into it.

The [renewal description](renewal_profiles.md) gives the stronger full-law
statement: its phase probabilities are proportional to
$q^{\delta+e}V_+(\delta+e)$, where the ascending-height potential
uses a strict cutoff. The approximation has weighted total-variation
error $O(k^{-1/2})$ for every exponential weight below $1/q$.
It also proves the optimal limiting tail proportional to $e q^e$
and $\mathbb E[q^{-E_k}]=\Theta(k)$ with an explicit phase prefactor.
The marked proof below gives
a separate useful route to the moment formulas and effective bounds.

## Uniform tails and mass in each fixed stratum

For every $x\in(1,1/q)$ there is a finite constant $K_x$, depending
only on $\beta,x$, such that

$$
\mathbb E[x^{E_k}]\le K_x,\qquad
\mathbb P(E_k\ge h)\le K_xx^{-h}\quad(k\ge1,\ h\ge0).       \tag{1}
$$

For each fixed integer $e\ge0$ there are $\eta_e>0$ and $k_e$ such
that

$$
\mathbb P(E_k=e)\ge\eta_e\quad(k\ge k_e).                  \tag{2}
$$

For $e=0$ one can take $k_e=1$ after adjusting the positive constant.
Thus the boundary mass is uniformly positive as a fraction of survivors,
while the distribution remains exponentially tight above the boundary.

For $\beta=\log_3 2$, [effective_bounds.md](effective_bounds.md) proves
the explicit choices $\mathbb P(E_k=0)\ge1/512$ for all $k\ge1$,
$\mathbb P(E_k=e)\ge1/(512\,3^e)$ for $k\ge10(e+1)$, and
$\mathbb P(E_k\ge h)\le2048(3/4)^h$ for every $k\ge1$.

**Weighted proof of (1).** For a fixed real $x\in(0,1/q)$ put

$$
N_k(x)=\sum_aG_\beta(k,a)x^a,\quad
B_k(x)=\sum_{a>\beta k}\binom ka x^a,\quad r_x=rx^\beta.
$$

The exact bivariate identity specializes to

$$
\sum_{k\ge0}\frac{N_k(x)}{r_x^k}z^k
=\exp\left(\sum_{j\ge1}\frac{B_j(x)}{jr_x^j}z^j\right).
                                                                    \tag{3}
$$

The binomial-tail ratios are at most $qx<1$. The same uniform Stirling
calculation, with $\delta_k=\lceil\beta k\rceil-\beta k$, gives

$$
\frac{B_k(x)}{kr_x^k}
=k^{-3/2}A_x(qx)^{\delta_k}+O_x(k^{-5/2}),\qquad
A_x=\frac1{(1-qx)\sqrt{2\pi\beta(1-\beta)}}.                \tag{4}
$$

The coefficient lemma therefore gives $N_k(x)/r_x^k=\Theta_x(k^{-3/2})$.
Since $N_k(1)=N_\beta(k)$,

$$
\mathbb E[x^{E_k}]
=x^{-\delta_k}\frac{N_k(x)/r_x^k}{N_k(1)/r^k}.
                                                                    \tag{5}
$$

For $1<x<1/q$ the right side is bounded uniformly in $k$; Markov's
inequality proves the tail bound.

**Proof of (2).** Positivity of the exponential's coefficients in the
bivariate identity gives

$$
G_\beta(k,a)\ge\frac1k\binom ka\qquad(a>\beta k).
$$

For fixed $e$, set $a=\lceil\beta k\rceil+e$, which is at most $k$
for all sufficiently large $k$. Stirling's formula has the bounded
displacement $\delta_k+e$ and gives
$k^{-1}\binom ka=\Theta_e(k^{-3/2}r^k)$. Divide by the sharp upper
bound for $N_\beta(k)$. Finitely many smaller valid indices can be
included by reducing the constant.

## The endpoint moment profile

For fixed $x\in(0,1/q)$ let $c_s(x)=N_s(x)/r_x^s$, including
$c_0(x)=1$, and define

$$
\Phi_x(t)=A_x\sum_{s\ge0}c_s(x)(qx)^{1-\{t-\beta s\}}.
                                                                    \tag{6}
$$

This is a uniformly convergent, positive, bounded function. The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/fluctuations|convolution lemma that preserves endpoint oscillations]]
applied to (4) gives

$$
k^{3/2}N_k(x)/r_x^k=\Phi_x(\beta k)+O_x(k^{-1/2}).
$$

Consequently the generating function of the actual integer excess has
the full-sequence asymptotic

$$
\boxed{\displaystyle
\mathbb E[x^{E_k}]
=x^{-\delta_k}\frac{\Phi_x(\beta k)}{\Phi_1(\beta k)}
+O_x(k^{-1/2}).}                                             \tag{7}
$$

Here $\Phi_1$ is precisely the length profile already proved. The factor
$x^{-\delta_k}$ records the translation between the real excess
$a_k-\beta k$ and L47's integer ladder coordinate. Omitting it would
give the moment function of a different random variable.

In particular, along a subsequence with $\{\beta k\}\to t$ away from
the countable jump phases $\{\beta s\}$, the excess distributions
converge to a probability law with generating function
$x^{-(1-t)}\Phi_x(t)/\Phi_1(t)$ for $0<x<1$.
To justify existence, (1) gives tightness on the nonnegative integers;
every subsequential limit has this generating function by bounded
convergence. Generating functions on $(0,1)$ determine the probabilities
uniquely, so all extracted limits coincide. The renewal law specifies the
one-sided values at jump phases too; convergence of a sequence approaching
a jump still depends on the side of approach.

## What the endpoint information supplies

Equation (2) gives an eventually uniform positive fraction above any
fixed excess threshold. This supplies an existence result of the kind
sought by the
[[research/models_computation/m3_survival_growth_floor_l497/doors/beat_the_worst_window/_index|window method that carries boundary excess between blocks]].
The [effective refinement](effective_bounds.md) supplies explicit mass
constants and the resulting block-column formula. It also obtains the
all-length rational floor $(193/100)^{k-23}$ directly, without a larger
window computation. Optimizing the finite-window gain remains a separate
calculation.

Neither the excess distribution nor its moment profile records $C(w)$
or the residue of a word. Their role in actual descent remains the
separate [[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic|affine and residue interface]].
