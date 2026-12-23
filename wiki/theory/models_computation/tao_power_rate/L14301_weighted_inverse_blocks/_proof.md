---
name: theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof
desc: |
  At a short initial cut, excess mass forces distinct translations.
  A change of measure and a comparison on consecutive trits show
  that these translations cannot preserve so much mass.
tags: []
sources:
  - "A. Garcia-Labiad, The growth of 3x+1 trees (2026), Proposition 4.1 and sections 4.2–4.4."
  - "singletaps, Uniform growth of Collatz inverse trees (2026), Lemma 3 and Proposition 4."
created: 2026-12-22T23:24:04Z
updated: 2026-12-22T23:24:04Z
---

# theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof

***

For [[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
All logs are binary. Write $\theta=\log_2 3$. Normalize nonzero
weight vectors to probabilities. Zero total weight is trivial.
A block of only $E$'s can be attached to an adjacent block. If all
blocks are of this kind there is one possible string. We can therefore
suppose $1\le k_i\le K$.

## The cut

For a piece $J$ of consecutive blocks start the sum afresh.
Use $e_J,k_J,d_J$ for its counts and length and $\mu_J$ for
the law of its residue. Put
$$
 c_J=\prod_{i\in J}\max(\|w_i\|_q^q,3^{-(q-1)k_i}),\qquad
 L_J=\log_2(\|\mu_J\|_q^q/c_J)\le(q-1)\theta k_J.
$$
Use subscripts 1 and 2 for a split and no subscript for the whole
product. Since $Y=Y_1+3^{k_1}2^{-e_1}Y_2$, given the lower
$k_1$ trits $u$ the upper trits multiplied by $2^{e_1}$ have
law $\nu_u*\mu_2$. Here $\nu_u$ is the conditional law of
$(2^{e_1}Y_1-2^{e_1}u)/3^{k_1}$ modulo $3^{k_2}$. Thus
$$
 2^{L-L_2}=\sum_u h_u b_u,\qquad h_u=\mu_1(u)^q/c_1,\qquad
 b_u=\|\nu_u*\mu_2\|_q^q/\|\mu_2\|_q^q\le1.
$$
Use only occupied cells. The inequality is convexity. Hence
$L\le L_1+L_2$. Likewise the trits of any piece $J$ conditional
on the lower trits have norm at most $\|\mu_J\|_q$. The conditional
law is a mixture of translates of a unit multiple of $\mu_J$.

Suppose the upper limit $\beta$ of $L/d$ over these products is
positive. Take products with $L=\beta d+o(d)$. Every piece satisfies
$L_J\le(\beta+\epsilon)d_J+O_\epsilon(1)$ for every $\epsilon>0$.
A single block contributes at most $C=(q-1)K\theta$. Cutting around
the longest block and letting $\epsilon$ decrease shows that block
has length $o(d)$. Cut with $d_1=\lambda d+o(d)$ for a fixed
$0<\lambda<\beta/(\beta+q-1)$. Both sides have $L_i=\beta d_i+o(d)$
by subadditivity, giving $\theta k_2>e_1$ for large $d$.

At fixed $u$ the shifts are now distinct. Indeed $2^{e_1}Y_1$
is in $[0,2^{e_1}3^{k_1})$. Its valuation at two recovers
$e_1-a_{k_1}$, since the $a_j$ increase strictly. Subtracting
the last term and repeating recovers every choice at the fixed
cuts. Thus shift differences have absolute value below $2^{e_1}$
before reduction. It follows that
$$
 \sum_u h_u\|\nu_u\|_q^q=
     \prod_{i\text{ in piece 1}}\|w_i\|_q^q/c_1\le1.
$$
Both $\sum h_u$ and $\sum h_u b_u$ equal $2^{\beta\lambda d+o(d)}$.
Choose $0<q\eta<\beta\lambda$. Removing classes with
$\|\nu_u\|_\infty>2^{-\eta d}$ costs at most $2^{q\eta d}$ in
either sum. Some remaining class has $b_u\ge2^{-o(d)}$.

## Changing the law

Set $\nu=\nu_u$, $\mu=\mu_2$, $\psi=\nu*\mu$ and use the law
$$
 \Pr(X=x,Z=z)=\nu(x)\mu(z)\psi(x+z)^{q-1}/\|\psi\|_q^q,\quad V=X+Z
$$
on residues modulo $3^{k_2}$. Write $H$ for entropy and
$R=-\mathbb E\log_2\nu(X)\ge\eta d$. Since the mass at $X=x$
given $V=v$ is $\nu(x)\mu(v-x)/\psi(v)$, expanding $H(X,Z)$
and $H(X\mid V)$ gives
$$
 \log_2\|\psi\|_q^q=H(Z)+q\mathbb E\log_2\mu(Z)
 -(R-H(X\mid Z))-(q-1)(R-H(X\mid V)).
$$
The first two terms sum to at most $\log_2\|\mu\|_q^q$ by Jensen.
Both parentheses are nonnegative since $R\ge H(X)$. As
$\log_2 b_u=-o(d)$, both mutual informations $I(X;Z),I(X;V)$
are $o(d)$, $H(X\mid Z)\ge\eta d-o(d)$ and
$$
 -\log_2 c_2+H(Z\mid X)+q\mathbb E\log_2\mu(Z)=L_2+o(d).
$$

## Consecutive trits

In piece 2, take a window $J$ and its trits $A,B,F$ in $X,Z,V$.
Given the lower trits $G$ of both $X,Z$, equivalently of $X,V$,
we have $F=A+B+c$ with fixed carry modulo $3^{k_J}$. Write $P$
for the conditional law of $B$ and $Q$ for its law under $\mu$
given just the lower trits of $Z$. Then
$$
 D_G=-\log_2 c_J+H(P)+q\mathbb E_G\log_2 Q(B)
   \le\min\{L_J,(q-1)(\theta k_J-H(P))\}.
$$
Use Jensen on $Q^q/P$ and $Q/P$ and the conditional norm bound.
For each partition into pieces, $\sum_J\mathbb E D_G\ge L_2-o(d)$.
Indeed the $Q$ factors multiply to $\mu(Z)$ and the entropies
sum in expectation to at least $H(Z\mid X)$. Also
$\sum_J\mathbb E I_G(A;B)\le I(X;Z)$ by the chain rule, since
giving both pasts can only lower marginal entropies in expectation.
The same holds with $F,V$ in place of $B,Z$.

Take all offsets of windows of $\ell$ blocks, with $\ell$ large
and fixed. Each complete window occurs once. Put $t_G$ equal to the
entropy of the first block of $A$ given $G$, divided by $K\theta$.
Then $0\le t_G\le1$ and $K\theta\sum_J\mathbb E t_G\ge
H(X\mid Z)-O_K(\ell)$ over complete windows, by counting their
first blocks. The two mutual information sums are $o_\ell(d)$.

If both mutual informations vanish at a past with $t_G>0$, two
possible values of $A$ differing in the first block translate
$P$ to the same law. Their difference has valuation at three
less than $K$. Thus $P$ is uniform on each occupied coset of
a subgroup with at least $3^{k_J-K+1}$ elements. Consequently
$$
 \sum_J\mathbb E[t_G((q-1)(\theta k_J-H(P))-C)_+]=o_\ell(d).
$$
Indeed at fixed $\ell$ the trit widths and carries range over
finite sets. On the compact set where the integrand exceeds or
equals any fixed positive number, the two mutual informations
have sum bounded away from zero. The integrand is bounded at
fixed $\ell$ and there are at most $d$ windows.

Use $L_J\le(\beta+\epsilon_\ell)d_J$ on full windows with
$\epsilon_\ell\downarrow0$. Bound $(1-t_G)D_G$ with $L_J$ and
$t_G D_G$ with the entropy bound. For $\beta\ell\ge2C$ this gives
$$
 \ell L_2\le \ell(\beta+\epsilon_\ell)d_2
  -(\beta\ell/2)\sum_J\mathbb E t_G+o_\ell(d)
$$
since end pieces cost at most $2C\ell^2$ from above.
Divide by $\ell d$ and pass to the limit at fixed $\ell$. Then
$\epsilon_\ell\ge\beta\eta/(2K\theta)$, impossible. This proves
the power sum estimate. For the maximum use
$c_{\{i\}}\le\max(\|w_i\|_\infty,3^{-k_i})^{q-1}$.
Taking the $q$th root costs at most $3^{k/q}$ relative to
the desired product. Let $d$ tend to infinity before $q$.
