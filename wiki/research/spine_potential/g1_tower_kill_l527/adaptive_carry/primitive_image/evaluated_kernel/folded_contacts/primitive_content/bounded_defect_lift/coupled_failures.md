---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/coupled_failures
desc: "Exact coupled cancellations, finite negative full-price tests, fixed-operator obstruction and the digital repair's precise scope."
tags: []
sources: []
created: 2026-10-28T16:27:49Z
updated: 2026-10-28T16:27:49Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/coupled_failures

Use the Thue-Morse defect source and constants defined in
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_proof|the complete source derivation]].
Write $t_i=\operatorname{popcount}(i)\bmod2$, $r=2/3$,
$E_i=\sum_{j\le i}t_j$, and

$$
f_i=\sum_{u=0}^1 f_i^{(u)},\qquad
f_i^{(u)}=r^{E_i}c_uq^{\binom i2}z_u^i,\qquad
\Phi=\sum_{i\ge0}f_i.
$$

An affine combination $B\Phi-A$ maps to the original pair
$(27B,35B+16r^7A)$. All reported primitive image gains use its full
rational clearing and gcd, and its nonzero valuation at the source
independently reconstructed from every ordinary macroblock. Full lift
charge is stated separately where calculated. A negative image gain
also defeats the full coefficient-price test, because that price is at
least the image's coefficient norm. A positive image gain alone proves
no positive full-price gain.

## Exact dyadic identity and independent elimination

Let $S_q(Z)=\sum_{n\ge0}(-1)^{t_n}q^{\binom n2}Z^n$ and let
$G_q$ be the same series with all signs positive. Splitting even and odd
indices gives

$$
S_q(Z)=S_{q^4}(qZ^2)-Z S_{q^4}(q^3Z^2).
$$

For $m=2^k$, repeated splitting gives

$$
S_Q(W)=\sum_{j<m}(-1)^{t_j}Q^{\binom j2}W^j
 S_{Q^{m^2}}(Q^{\binom m2+mj}W^m).
$$

The cumulative defect obeys $E_{2l}=l+t_l$, $E_{2l+1}=l+1$.
For $x_l=r^{t_l}$ one has $x_l+r/x_l=1+r$. Thus

$$
\Theta(Q,W)=\Theta(Q^4,QW^2)-W\Theta(Q^4,Q^3W^2)
 +(1+r)W G_{Q^4}(Q^3W^2),
$$

where $\Theta(Q,W)=\sum_l Q^{\binom l2}W^l x_l$.
These identities retain both actual branches and their changed scales;
they do not close the forcing into a periodic sequence.

For each branch $\rho<m$, choose a component-separated convolution
of degree $2b$ cancelling both components at $b$ branch positions after
the branch cutoff. Let its branch sum and head be $B_\rho,A_\rho$.
Eliminating the auxiliary values gives
$\Phi-\sum_\rho A_\rho/B_\rho$. At $m=2,4,8$, $b=1,2$,
and original cutoff $4mb+m$, all six resulting primitive image gains
are negative. The required leading-coefficient divisions are included.
This is an exact failure of these six independently chosen branch kernels.
It does not prove that their numerators are independent primes or that
every coupled construction must pay their product.

The same original-source constant-tail baselines, at cutoffs $4,8,16$,
have valuations $226,600,1828$ and primitive gains approximately
$1.000061,-46.599964,-270.425615$. Their coefficients have one sign,
so this single-row price equals their primitive image norm. These are
reference scales with different cutoffs; comparing their displayed gains
does not prove dominance at matched precision or height. The earlier
one-branch parity product and its exact failure are recorded in
[the polynomial replacement](../hankel_replacement.md).

Separating the two Gaussian components before forming a single
original-index convolution imposes $2n$ contacts on $2n+1$ coefficients.
It is a different restriction from L3969's $n$ aggregate contacts. Its
specified $n=4,12$, $m=4n$ instances have negative original primitive
gain. Their failure therefore leaves L3969's additional directions open.

## Common convolution

To remove the independent-denominator product, set $D=2mn$, $C=2D$
and choose $b_0=1$ with

$$
\sum_{j=0}^{D}b_j f^{(u)}_{m(k-j)+\rho}=0
\quad(\rho<m,\ u=0,1,\ C+1\le k\le C+n).
$$

There are $D$ constraints. The same convolution on every branch has

$$
B=\sum_jb_j,\qquad
A=\sum_jb_j\sum_{i<m(C-j+1)}f_i.
$$

Its exact remaining tails sum to $B\Phi-A$. The original primitive
gains are negative on the complete grid

$$
(m,n)=(2,1),(2,2),(2,4),(2,6),(2,8),(2,12),(4,1),(4,2),(8,1).
$$

For the first case the exact value has valuation $2580$ while the
primitive coefficient norm has bit length $2821$. This is a direct
counterexample to positive gain for this construction at that order.
It is not an upper bound on the complete kernel or an eventual theorem.

## Free branch coefficients and unequal allocation

Give branch $\rho$ independent coefficients $b_{\rho,j}$ through
degree $d_\rho$, but require their sums to equal a common $B$. Impose

$$
\sum_{\rho,j}b_{\rho,j}f_{m(k-j)+\rho}=0,
\qquad C+1\le k\le C+N,\quad N=\sum_\rho d_\rho.
$$

The common branch sum eliminates all auxiliary values to $B\Phi-A$,
where $A$ is the sum of the corresponding complete branch heads. With
$C\ge\max d_\rho$ there are $m-1+N$ equations in $m+N$ variables;
each tested system has the one-dimensional normalized solution used by
the evidence.

Let $w$ be the primitive integer coefficient vector, $I$ the least
clearing of its original image, and $g$ the full image gcd. If
$h_{\rho,j}$ is the branch head, the exact full price is

$$
\frac Ig\sum_{\rho,j}|w_{\rho,j}|
 \left(\frac{62}{m}+16r^7h_{\rho,j}\right).
$$

The common $B$ contributes $27+35=62$ to the original weight. The
triangle inequality proves this price dominates the primitive image
norm, and both coefficient and image clearings are checked independently.

All eleven equal-degree cases have negative full charge gain: $m=2$,
$d=1,2,3,4,6,8,12$ and $m=4$, $d=1,2,3,4$, with $C=2d$.
At $(m,d)=(2,1)$ the original valuation is $787$ and full charge gain
is approximately $-72.503820$.

All twenty-four unequal-allocation cases also fail: $m=2$,
$n=1,2,4,6$, degrees $(2n,n),(n,2n),(n,n)$, and $C$ one or two
times the larger degree. The early balanced cuts give the best absolute
gain among those six cases at each $n$, approximately
$-64.11,-416.80,-2692.64,-8340.66$. The finite allocations do not
bound every weighting of a growing contact kernel.

## Exact cyclotomic ranks and fixed operators

For $n=4,6,8$, $m=4n$, consider the $n$ by $(n+1)$ matrix

$$
r^{E_{k-j}}X^{kj},\qquad m+1\le k\le m+n,\quad 0\le j\le n.
$$

In $\mathbb Q[X]/\Phi_d(X)$, $2\le d\le n$, its pure version
has rank $d$, while the defect version has full row rank $n$. These are
exact field calculations. For $d<n$ they show loss of that pure
common maximal-minor factor in the stated windows. They imply no bound
on other factors, numerical gcds after specialization or useful primitive
directions. Floating evaluations at roots of unity are not used as rank
evidence.

The fixed-operator obstruction is stronger and has a proof. Put
$Q=q^4$, $x_n=r^{t_n}$ and $y_n=x_nQ^{\binom n2}$. Suppose a
nonzero finite family of rational functions $p_j$ obeys

$$
\sum_jp_j(Q^n)y_{n-j}=0
$$

eventually. Clearing denominators and dividing by $Q^{\binom n2}$
gives $\sum_jA_j(Q^n)x_{n-j}=0$ for Laurent polynomials $A_j$,
not all zero. Each finite alphabet block recurring infinitely often
makes one Laurent polynomial vanish at infinitely many distinct $Q^n$.
That polynomial is identically zero. Discard the finitely occurring
blocks and take a nonzero Laurent coefficient: it gives a constant
coefficient recurrence on the tail of $x$. Its first nonzero coefficient
determines the next value from a finite state, so the tail is periodic.

Thue-Morse has no eventual period. An eventual even period reduces by
two. An odd period $2h+1$ applied at $2n$ and $2n+1$ would imply
$\sigma_{n+h}=-\sigma_n$ and $\sigma_{n+h+1}=-\sigma_n$ for
$\sigma_n=(-1)^{t_n}$, making a tail constant and contradicting
$\sigma_{2n+1}=-\sigma_{2n}$. This is the coefficient form of the
[[theory/g1_tower/L3198_automatic_theta_independence/_index|retained finite-alphabet independence mechanism]].
The same argument permits Laurent-polynomial ordinary-Gaussian forcing.

As finite first tests, normalized columns
$Q^{(k-j)n+j(j+1)/2}x_{n-j}$ have full column rank modulo
$1000000007$ for $0\le j\le J$, $0\le k\le K$,
$J=1,2,3,4,6,8$, $K=1,2$. The pure rank is $J+K+1$.
The all-order conclusion comes from the argument, not from this grid.
It excludes fixed finite shift operators, not dyadic Mahler systems,
growing order, nonlinear auxiliary values or all relations among branches.

## Digital nonlinear repair

When $a,b$ have disjoint binary supports and $L$ is a power of two,

$$
\sigma_{L(a+b)+h}=\sigma_a\sigma_b\sigma_h,\qquad 0\le h<L.
$$

For $K=L(a+b)$ set

$$
v_K(X)=q^{-\binom{2K}2}r^{-K}\left(X-\sum_{i<2K}f_i\right).
$$

At $X=\Phi$, the $h$-th pair of terms in component $u$ is

$$
c_ur^h q^{2h^2-h}z_u^{2h}(z_u^2q^{4h})^Kx_{K+h}
 +c_ur^{h+1}q^{2h^2+h}z_u^{2h+1}(z_u^2q^{4h+2})^K.
$$

For $h<L$, each even component splits into at most two rank-one
matrices in $a,b$, and each odd component has rank at most one.
The first $L$ layers have rank at most $6L$.

Take $a_i=i$, $b_j=2^{\lceil\log_2N\rceil}j$ for $0\le i,j<N$
and form $\det(v_{L(a_i+b_j)}(X))$. For $N>6L$ the first $L$
layers alone have zero determinant. Substitute
$X=-(27M+35)/(16r^7)$, clear all denominators and remove the full
coefficient gcd before evaluating. The sparse indices and polynomial
degree are paid.

All eleven tested polynomials have negative gain and coefficients of one
sign: $N=2,3,4$ with $L=1,2,4$, and $(N,L)=(7,1),(7,2)$.
At $(2,1)$ the actual valuation is $403$ and the primitive norm is
approximately $2^{414.81}$. At $(7,1)$, the first test forcing an
entire six-rank layer to cancel, the valuation is $161855$ and the
primitive norm is approximately $2^{194609.52}$. The $(7,2)$ case
kills the first layer but does not force both layers to cancel, since
$7\le12$. No asymptotic impossibility or exclusion of other supports
is inferred.

## Consequence for the sketch

The repairs remove specific constraints successively: independent leading
denominators, identical branch coefficients, balanced allocation and
fixed-shift forcing. The digital construction obtains a genuine separated
tail but loses its first paid tests. These failures do not bound the
complete aggregate image. L3969's uniform rational section supplies a
different coefficient estimate without those constraints. The remaining
source-dependent nonzero selection is precisely the open link in the
[whole sketch](_index.md).

The [evidence entry point](evidence/_index.md) reconstructs every stated
finite grid from exact inputs. Source controls and the positive section
tests are replayed by L3969's separate evidence entry point.
