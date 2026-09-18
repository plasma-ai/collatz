---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival
desc: |
  Author proof of the sharp k^(-3/2) survival order and the corresponding
  fixed-weight order. A minimum decomposition gives exact generating
  identities; summable coefficient bounds give the polynomial correction.
  Includes exact phase transfer, conditional failure laws, failure of
  constant-coefficient recurrences, and an affine descent-count interface.
tags: []
sources: []
created: 2026-09-15T06:53:01Z
updated: 2026-09-15T10:12:02Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival

[[research/models_computation/survival_sturmian_cocycle_l47/doors/_index|..]]

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic|arithmetic]]: Exact affine and residue realization of surviving words, a first-failure
threshold for actual descent, and a quantitative stopping-time count
using an exact extremal boundary word and L328. Positive 3n-1 cycles
isolate the integer compatibility information lost by survival counts.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds|effective_bounds]]: Explicit all-length survival bounds, the rational floor (193/100)^(k-23),
uniform boundary mass, and an exponential endpoint tail. A coefficient
recurrence reduces the upper constants to finite exact certificates.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/endpoint_profile|endpoint_profile]]: Marked generating functions give the terminal-excess moment profile.
The equivalent renewal law has an optimal e*q^e tail and a weighted
total-variation error, with the translated lattice and seed explicit.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/evidence/_index|evidence/]]: Exact checks of generating identities, shifted minimum splitting,
record heights, endpoint blocks and renewal atoms, together with the
affine/residue interface and the 3n-1 controls. Finite certificates
supply explicit aggregate constants; conditional failures retain their
crossing weights, residue lifts, empty mass and terminal remainders.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/fluctuations|fluctuations]]: Explicit phase profiles for normalized length and weight survival counts,
with O(k^(-1/2)) errors and controlled truncation tails. The bounded
profiles have nonzero jumps, so neither normalization has a constant
asymptotic prefactor.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/phase_transfer|phase_transfer]]: Exact first-crossing transform between the length and weight phase
profiles. Reversing the phase requires left limits and ceiling crossing
lengths; the empty seed accounts for a separate half-mass correction.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|positive_walk_toolkit]]: A direct translated-lattice ballot bound and a uniform endpoint renewal
expansion. Minimum splitting controls shifted survival; three independent
blocks give the local bound, and the coefficient recurrence gives its
renewal constant with a polynomial error in the endpoint height.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/renewal_profiles|renewal_profiles]]: The complete excess law through the ascending-height renewal potential,
with a weighted total-variation error and an optimal e*q^e tail.
Exact formulas identify the length and weight phase profiles, including
their different one-sided height conventions and the critical moment.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/residual_life|residual_life]]: Conditional time to first coefficient failure after a surviving prefix:
an exact residue-count law, phase limits, and a critical exponential
moment. High-excess residue cylinders obstruct uniform individual bounds.

***

## Target, scope, and standing

For an irrational number $\beta\in(1/2,1)$ and a binary word
$w=v_1\cdots v_k$, put $a_j=\sum_{i=1}^jv_i$ and
$S_j=a_j-\beta j$. A word is positive if $S_j>0$ for every nonempty
prefix. Write $G_\beta(k,a)$ for the number of positive words of length
$k$ and weight $a$, and set

$$
N_\beta(k)=\sum_aG_\beta(k,a),\qquad
W_\beta(d)=\sum_{k=d}^{\lfloor d/\beta\rfloor}G_\beta(k,d).
$$

Both counts at zero are defined to be one, for the empty word. These are
different projections of the endpoint table. The upper limit in $W_\beta$
is strict survival's $k<d/\beta$; irrationality makes the displayed floor
correct for every positive integer $d$.

Let $H(p)=-p\log_2p-(1-p)\log_2(1-p)$ be binary entropy in bits.
Define

$$
r=\beta^{-\beta}(1-\beta)^{-(1-\beta)}=2^{H(\beta)},
\qquad R=r^{1/\beta},\qquad q=\frac{1-\beta}{\beta}\in(0,1).
$$

**Author theorem.** There are positive constants depending only on $\beta$
such that, for every positive index,

$$
N_\beta(k)=\Theta(k^{-3/2}r^k),\qquad
W_\beta(d)=\Theta(d^{-3/2}R^d).
$$

In particular their exponential rates exist and equal $r$ and $R$.
Neither sequence satisfies an eventual linear recurrence with constant
complex coefficients. The normalized sequences have the explicit
phase-dependent asymptotics proved in [fluctuations.md](fluctuations.md);
neither has a single positive constant as its asymptotic prefactor.
The normalized phase error is $O(k^{-1/2})$ in length and
$O(d^{-1/2})$ in weight, with a separate bound for truncating the
profile's summable series.
The [positive-walk toolkit](positive_walk_toolkit.md) proves a uniform
translated-lattice endpoint bound and a renewal expansion, with error
$O_Y(k^{-2})$ at heights at most $Y$. The
[renewal profiles](renewal_profiles.md) identify the complete excess law
with weighted total-variation error $O(k^{-1/2})$, its optimal
$e q^e$ tail, and exact renewal expressions for both phase profiles.
They also give mass comparable to $(1+e)q^e$ through a small
$\sqrt k$ endpoint window and critical moment
$\mathbb E[q^{-E_k}]=\Theta(k)$ with an explicit phase prefactor.
The [terminal-excess moment profile](endpoint_profile.md) retains the
marked generating-function route to the same law.
The [exact first-crossing phase transform](phase_transfer.md) also
connects the two profiles directly: it requires left limits of the
weight profile because the phase orientation reverses, with a separate
half-mass correction at the empty seed. The
[conditional first-failure law](residual_life.md) gives the full
phase-dependent distribution of the remaining time after a uniformly
sampled surviving prefix and independent fair continuation, with
weighted total-variation error
$O(k^{-1/2})$. Its critical exponential moment at $2/r$ is finite
and of order $k$, with an explicit phase prefactor; larger exponential
moments are infinite.

At $\beta=\log_3 2$, the
[effective bounds](effective_bounds.md) make the constants explicit:

$$
\frac{r^k}{16k^{3/2}}\le N_3(k)\le\frac{32r^k}{k^{3/2}},
\qquad N_3(k)\ge(193/100)^{k-23}\quad(k\ge1).
$$

They also give boundary mass at least $1/512$ and the all-length tail
$\mathbb P(E_k\ge h)\le2048(3/4)^h$. The upper constants use exact
finite certificates and a proved recurrence bootstrap, with Robbins'
factorial estimate at its recorded source-read standing.

At $\beta=\log_3 2$, $N_\beta(k)$ is exactly
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47's boundary-seeded survival count]].
L47 and L497 read tier 1 by the acceptance records under their cards'
`evidence/verify/refutation_review_c031baa02/`; L492 is author-recorded
(tier 0). The derivations here are **author-recorded**, without independent
examination or Lean admission. No stronger standing transfers from those
inputs. The exact source-to-weight dictionary is recorded in the
[[library/hikawa_2026_parity_vector_structures/_index|Hikawa source account]],
with its remaining exact-version/page-image obligation. The definition of
$W_\beta$ above is the subject proved here.

This argument replaces the need for a ballot local-limit import for these
aggregate counts. The direct toolkit supplies the stronger local estimate
as well; its proof checks the initial height, translated lattice and strict
renewal cutoff explicitly. The minimum factorization is a discrete positive-walk
identity of the Sparre-Andersen/Spitzer type; the
[[library/janssen_van_leeuwaarden_2017_spitzer_identity/_index|Spitzer source account]]
provides related primary statements and their read coverage. The proof below
is self-contained and does not consume that paper's analytic proof.

## Exact positive-walk generating identity

Keep length and weight as separate markers:

$$
P_+(z,x)=1+\sum_{k\ge1}\sum_{a>\beta k}G_\beta(k,a)z^kx^a.
$$

Define $P_-$ in the same way with every nonempty partial sum strictly
negative. All series are initially formal power series in $z$ with
coefficients in $\mathbb Q[x]$.

**Minimum factorization.** Every binary word has distinct heights
$S_0,\ldots,S_k$: an equality at distinct times would express $\beta$
as a rational number. Split the word at its unique minimum, at time $t$.
Reverse its first $t$ letters. The reversed prefix has partial sums
$S_t-S_{t-j}<0$ for $1\le j\le t$; the suffix has partial sums
$S_{t+j}-S_t>0$ for $1\le j\le k-t$. Either part may be empty.

Conversely, reverse any strictly negative word and concatenate a strictly
positive word. The joining point is its unique minimum, so these operations
are inverse. Reversal preserves length and weight. Therefore

$$
\frac1{1-z(1+x)}=P_-(z,x)P_+(z,x).
$$

Take formal logarithms. Every nonconstant monomial $z^kx^a$ in
$\log P_+$ has $a-\beta k>0$, because this property is closed under
multiplication of monomials. Every nonconstant monomial in $\log P_-$
has negative excess. There is no zero-excess monomial of positive length.
Projecting the logarithm of the last identity onto positive excess gives

$$
P_+(z,x)=\exp\left(
\sum_{j\ge1}\frac{z^j}{j}
\sum_{a>\beta j}\binom ja x^a\right).                       \tag{1}
$$

The argument uses uniqueness of the minimum of a specified word. It does
not assert uniqueness of a positive cyclic rotation. For example, both
1110 and 1101 are positive at $\beta=\log_3 2$.

### Length projection

Let $B_j=\sum_{a>\beta j}\binom ja$. Setting $x=1$ in (1) gives

$$
\sum_{k\ge0}N_\beta(k)z^k
=\exp\left(\sum_{j\ge1}\frac{B_j}{j}z^j\right),\qquad
kN_\beta(k)=\sum_{j=1}^k B_jN_\beta(k-j).                    \tag{2}
$$

These are formal identities, so no convergence or exchange of limits is
needed to extract any coefficient.

### Weight projection

Every positive word of weight $d$ has length less than $d/\beta$.
Consequently setting $z=1$ is legitimate in the positive-excess side of
(1): only finitely many lengths contribute to any weight coefficient.
This evaluation is not applied to the unrestricted all-word series.

Put $L_d=\lfloor d/\beta\rfloor$. The hockey-stick identity yields

$$
\sum_{j=d}^{L_d}\frac1j\binom jd
=\frac1d\sum_{j=d}^{L_d}\binom{j-1}{d-1}
=\frac1d\binom{L_d}{d}.
$$

Thus

$$
\sum_{d\ge0}W_\beta(d)y^d
=\exp\left(\sum_{d\ge1}\frac1d\binom{L_d}{d}y^d\right).
                                                                    \tag{3}
$$

Equation (3) proves a fixed-weight statement directly; it is not inferred
from the asymptotic for $N_\beta$ by exchanging the two projections.

## Uniform binomial estimates

Let $\sigma^2=\beta(1-\beta)$ and $\delta_k=\lceil\beta k\rceil-\beta k$,
so $0<\delta_k<1$. Stirling's formula, with its uniform remainder on a
compact subinterval of $(0,1)$, gives

$$
\binom{k}{\lceil\beta k\rceil}
=\frac{r^kq^{\delta_k}}{\sqrt{2\pi\sigma^2 k}}
\left(1+O(k^{-1})\right).                                    \tag{4}
$$

Indeed the entropy derivative at $\beta$ is $\log q$, and a Taylor
expansion over the bounded displacement $\delta_k$ has an $O(k^{-1})$
error in the logarithm. The square-root prefactor has the same uniform
relative error. Constants absorb the finitely many small indices.

Successive binomial terms at and above $m=\lceil\beta k\rceil$ have ratio
$(k-a)/(a+1)\le q<1$. Hence the terminal tail is between its first term
and that term divided by $1-q$. This already proves

$$
\frac{B_k}{kr^k}=\Theta(k^{-3/2}).                            \tag{5}
$$

For the finer expansion, write the ratio of the $(m+i)$th term to the
$m$th term as $\prod_{h=1}^i r_h$, where
$r_h=(k-m-h+1)/(m+h)$ until the numerator vanishes and $r_h=0$ thereafter.
Uniformly in $h$, $0\le r_h\le q$ and $q-r_h\le C(h+1)/k$.
Telescoping the product gives

$$
0\le q^i-\prod_{h=1}^i r_h
\le \frac{Cq^{i-1}}k\sum_{h=1}^i(h+1).
$$

Summing over $i$ is allowed by the convergent geometric moments. Combining
with (4), and defining $A_N=((1-q)\sqrt{2\pi\sigma^2})^{-1}$, gives

$$
\frac{B_k}{kr^k}
=k^{-3/2}A_N q^{\delta_k}+O(k^{-5/2}).                        \tag{6}
$$

For the weight projection put $\varepsilon_d=d/\beta-L_d\in(0,1)$.
Apply (4)'s Stirling calculation with length $L_d$ and weight
$d=\beta L_d+\beta\varepsilon_d$. Since
$r^{-\varepsilon_d}q^{\beta\varepsilon_d}
=(1-\beta)^{\varepsilon_d}$ and $\sigma^2/\beta=1-\beta$,

$$
\frac{\binom{L_d}{d}}{dR^d}
=d^{-3/2}A_W(1-\beta)^{\varepsilon_d}+O(d^{-5/2}),\qquad
A_W=\frac1{\sqrt{2\pi(1-\beta)}}.                            \tag{7}
$$

The remainders in (6) and (7) are uniform in the endpoint phases. Both
leading phase factors are bounded above and bounded away from zero.

## A reusable coefficient lemma

Suppose $a_0=0$ and $c_{\rm low}n^{-p}\le a_n\le C_0n^{-p}$ for all $n\ge1$,
where $p>1$ and $c_{\rm low},C_0>0$. If

$$
\sum_{n\ge0}c_nz^n=\exp\left(\sum_{n\ge1}a_nz^n\right),
$$

then $c_n=\Theta(n^{-p})$ for $n\ge1$ and
$\sum_{n\ge0}c_n=\exp(\sum_{n\ge1}a_n)<\infty$.

To prove this, put $d_n=n^{-p}$ for $n\ge1$ and $d_0=0$. Splitting a
convolution at $n/2$ gives

$$
(d*d)_n\le K_pd_n,\qquad K_p=2^{p+1}\sum_{j\ge1}j^{-p}.
$$

Induction gives $(a^{*\ell})_n\le C_0^\ell K_p^{\ell-1}n^{-p}$.
All coefficients in the exponential expansion are nonnegative, so

$$
c_{\rm low}n^{-p}\le a_n\le c_n
\le \frac{e^{C_0K_p}-1}{K_p}n^{-p}.                          \tag{8}
$$

The generating function has constant coefficient $c_0=1$. Its value at
$z=1$ follows by monotone summation.

Apply the lemma with $p=3/2$ first to $a_k=B_k/(kr^k)$ in (2), and then
to $a_d=\binom{L_d}{d}/(dR^d)$ in (3). Equations (5) and (7) establish
both asserted sharp orders. In particular $N_\beta(k)^{1/k}\to r$ and
$W_\beta(d)^{1/d}\to R$.

## Consequence for constant-coefficient recurrences

Suppose a sequence with order $\Theta(n^{-3/2}\rho^n)$ satisfied such
a recurrence eventually. Its nonzero terms would then be a finite sum
$\sum_j p_j(n)\lambda_j^n$ for distinct nonzero complex roots.
Let $\rho_*$ be the largest root modulus and let $D\ge0$ be the
largest degree among the polynomials at that modulus. Dividing by
$n^D\rho_*^n$ leaves a nonzero finite sum $\sum_j b_je^{in\theta_j}$,
plus a term tending to zero. The Cesaro mean of the squared modulus of
that finite sum tends to $\sum_j|b_j|^2>0$, so it stays bounded away from
zero along a subsequence. Together with the elementary upper bound for
the exponential polynomial, this proves that its limsup exponential
rate is $\rho_*$. The assumed sharp order forces $\rho_* = \rho$.
But that order also says the quotient by $n^D\rho^n$ tends to zero,
contradicting the same positive Cesaro limit. Thus neither $N_\beta$
nor $W_\beta$ is eventually C-finite, and neither has a rational ordinary
generating function.

## Initial state, tilting, and arithmetic

The two-point increments are $1-\beta$ and $-\beta$. At fixed length $k$
their sums lie on $\mathbb Z-\beta k$, a translated lattice of span one.
Irrationality excludes zero partial sums; it does not justify using a
nonlattice local-limit theorem. With iid Bernoulli($\beta$) letters and
$\lambda=\log(\beta/(1-\beta))$ the exact tilt is

$$
N_\beta(k)=r^k\mathbb E_\beta\!\left[
e^{-\lambda S_k};\ S_j>0\ (1\le j\le k)\right].
$$

Equation (1) supplies a direct replacement for the ballot/renewal import
needed to bound this aggregate expectation. Its coefficient recurrence,
together with a three-block probability bound, also yields the local
renewal expansion in [positive_walk_toolkit.md](positive_walk_toolkit.md).

For $\beta=\log_3 2$, the seed is L47's $g_1=(1,0,\ldots)$.
Starting instead at arbitrarily large excess permits every binary
extension through any specified finite horizon. Thus the unrestricted
$\ell^1$ operator norm is $2^k$ for each $k$-step product; it is not the
boundary-seeded rate $r<2$. No finite-dimensional Mather/JSR bridge is
assumed by this proof.

The [arithmetic interface](arithmetic.md) retains the exact affine
iterate and residue realization. It identifies the unique word maximizing
the affine threshold at each possible first-failure length, making the
finite threshold bound exactly computable. L328 supplies an additional
all-horizon polynomial estimate. Counts alone leave individual integer
compatibility unresolved, as the positive cycles of the $3n-1$ map demonstrate.
The conditional law has an exact interpretation as a fraction of residue
lifts. Nevertheless, a high all-ones prefix permits every continuation
through a specified finite horizon. Thus its averaged decay is not
uniform over individual surviving residue cylinders.
The toolkit gives the same sharp continuation order uniformly on each
bounded set of starting heights, with the dependence on height stated
explicitly.

## Evidence and remaining work

From the repository root run:

```sh
uv run --no-sync python collatz/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/evidence/main.py
```

Its finite scope is stated with the checker. The universal assertions are
carried by the arguments here and in the linked pages, not by a computed
range.

The inspected primary HTML defines the same strict-prefix weight count
for positive weights; the empty-word convention differs. Comparison with
Hikawa's exact v2.1 PDF pages remains necessary before presenting the weight
theorem as a fully source-matched resolution of his conjecture. Precise claim cards need
coordinated IDs. Independent scrutiny and formalization have not been
performed. The arithmetic argument bounds exceptional counts and does not
exclude an individual positive integer exceptional orbit.
Numerical certification of the new local-error and renewal constants remains
separate from the already certified aggregate bounds.
