---
name: theory/g1_tower/L3507_pairwise_theta_branch_independence/_proof
title: "Pairwise independence of signed theta shifts: proof"
desc: Recentering and an invariant-field argument exclude pairwise algebraic closure of distinct signed shifts without asserting joint or specialized-value independence.
tags: []
sources: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:05:55Z
---

# Pairwise independence of signed theta shifts: proof

***

Write $\epsilon_n=(-1)^{s_2(n)}$ for the Thue-Morse signs. The unsigned
and signed series are obtained by taking $a_n=1$ and $a_n=\epsilon_n$.
All fractional exponents below are interpreted in a fixed ramification
of $X$; the notation suppresses that ramification.

## The ring and its invariant field

Let $\mathcal R$ be the ring of bilateral series
$\sum_m a_m(X)Z^m$ whose $X$-orders are bounded below and tend to
infinity as $|m|\to\infty$. Its coefficients at each $X$-power are
finite Laurent polynomials in $Z$, so it embeds in
$\mathbb Q(Z)((X))$. The initial form of a nonzero element is a
nonzero Laurent polynomial. Initial forms multiply, making
$\mathcal R$ a domain. Multiplication is continuous for the
$X$-order topology used below.

For $\lambda\in\mathbb Q^*$, substitution $Z\mapsto\lambda Z$
acts on $\operatorname{Frac}(\mathcal R)$. If $W$ in that field is
algebraic over $\mathbb Q((X))$, the elements $W(X,2^jZ)$ are roots
of one nonzero polynomial. Two coincide, so $W(X,2^hZ)=W(X,Z)$
for some nonzero integer $h$. Each coefficient of the embedding in
$\mathbb Q(Z)((X))$ is then a rational function invariant under
$Z\mapsto2^hZ$. A nonzero finite zero or pole would have an infinite
orbit; after their exclusion the function is a monomial, and invariance
forces its exponent to be zero. Thus

$$W\in\mathbb Q((X)). \tag{1}$$

## A relation gives a bilateral relation

Clear denominators of a supposed relation and write it as a finite sum

$$\sum_{a,b,j}p_{abj}(X)Y^jF_{a,s}^{\,a}F_{b,t}^{\,b}=0.$$

Here the subscripts on the series denote the fixed coefficient sequences;
the superscripts $a,b$ denote the nonnegative polynomial exponents.
Let $D$ be the largest sum of these exponents occurring. Substitute
$Y=X^{-2c}Z$, and recenter $n=c+m$:

$$
F_{a,s}(X,X^{-2c}Z)=X^{-c^2+sc}Z^c\Phi_{a,s,c},\qquad
\Phi_{a,s,c}=\sum_{m\ge-c}a_{c+m}X^{m^2+sm}Z^m.
$$

These substitutions belong to $\mathcal R$ after the displayed monomial
factors. The orders of all $\Phi$ are bounded below uniformly in $c$.
Among terms with $a+b=D$ choose the least slope
$\mu=b(t-s)-2j$. Multiply the relation by
$X^{Dc^2-c(Ds+\mu)}Z^{-Dc}$. Every lower-degree term has order at
least $c^2-O(c)$, and every other top-degree slope tends to infinity
linearly. A factor $Z^{O(c)}$ does not change $X$-order.

Along any subsequence with convergent finite windows, the finite alphabets
give simultaneous bilateral limits $\alpha,\beta$. Quadratic growth of
$m^2+sm$ makes the recentered series converge in $X$-order. The remaining
identity is

$$
\sum_{b\in B}q_b(X)Z^{j_b}\theta_s^{D-b}\eta_t^b=0,
\qquad j_b=\frac{b(t-s)-\mu}{2}, \tag{2}
$$

where $\theta_s=\sum_{m\in\mathbb Z}\alpha_mX^{m^2+sm}Z^m$,
and similarly for $\eta_t$. For each $b$ there is only one $j_b$;
after collecting terms each $q_b$ is nonzero. A single surviving term
contradicts the domain property. Otherwise set
$\gamma=\gcd\{b-\min B:b\in B\}$. Dividing (2) by its term of
least $b$ shows that

$$W=Z^{\gamma(t-s)/2}(\eta_t/\theta_s)^\gamma$$

is algebraic over $\mathbb Q(X)$. The exponent of $Z$ is an integer
because all $j_b-j_{\min B}$ are integers. By (1), $W$ is independent
of $Z$. Let $A(Z),B(Z)$ be the nonzero Laurent-polynomial initial
forms of $\theta_s,\eta_t$. Their identity is

$$Z^{\gamma(t-s)/2}B(Z)^\gamma=cA(Z)^\gamma\quad(c\ne0).$$

Comparing the least powers of $Z$ and dividing by $\gamma$ gives
$(t-s)/2=\operatorname{ord}_{Z=0}A-\operatorname{ord}_{Z=0}B\in\mathbb Z$.
This proves independence when $s-t\notin2\mathbb Z$.

## Even shifts and finite alphabets

Suppose $t=s+2k$. The element $Z^k\eta_t/\theta_s$ has a power
equal to $W$, hence is algebraic over $\mathbb Q((X))$. Equation
(1) makes it independent of $Z$. Reindexing gives

$$
Z^k\eta_t=X^{-k^2-sk}
\sum_r\beta_{r-k}X^{r^2+sr}Z^r.
$$

Comparison with $\theta_s$ gives $\beta_{r-k}=u\alpha_r$ for a
single nonzero rational $u$. This holds for every simultaneous limit,
because the recentering argument works for every convergent subsequence.
When the two original sequences coincide, so do their simultaneous limits.
Iteration along $r,r-k,r-2k,\ldots$ in a finite nonzero alphabet forces
$u=1$ or $u=-1$, and hence $\alpha_{r-2k}=\alpha_r$. If the original
sequence were not eventually $2|k|$-periodic, arbitrarily late mismatches
at that spacing could be centered and passed to a limit, a contradiction.
This is a necessary condition for dependence, not a sufficiency claim.

Thue-Morse is not eventually periodic: a proposed period $p>0$ would,
for every large $h$, give $\epsilon_{2^h-p}=\epsilon_{2^h}=-1$,
whereas $\epsilon_{2^h-p}=(-1)^h\epsilon_{p-1}$ alternates with $h$.
Also each length-three interval contains an aligned complementary pair
$(2j,2j+1)$, so no bilateral Thue-Morse limit is constant. The even-shift
condition therefore fails both for distinct signed shifts and for a mixed
unsigned/signed pair. This proves all the stated conclusions.

## Branch consequence and boundaries

The children $\Psi(X^4,Y^2)$ and $\Psi(X^4,X^4Y^2)$ have shift
difference one in coordinates $(X^4,Y^2)$, so they are independent.
The algebraic extension from $\mathbb Q(X^4,Y^2)$ to $\mathbb Q(X,Y)$
preserves transcendence degree. The identity

$$\Psi(X,Y)=\Psi(X^4,Y^2)-XY\Psi(X^4,X^4Y^2)$$

therefore makes the parent and either child independent as well. An
algebraic order-one scalar equation using the first child is excluded.
Pairwise independence does not imply joint independence: $u,v,uv$ give
a counterexample to that inference. Specializing $Y$ or $X$ need not
preserve it. Approximate relations of growing degree are also outside
the conclusion. The periodic control
$\Theta(X,Y)=1+XY\Theta(X,X^2Y)$ remains valid. Nothing in this
formal-function proof uses a positive integer orbit or gives a value
theorem for its bank.
