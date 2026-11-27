---
name: theory/g2_divergence/L4402_coupled_resolvent_space/_proof
title: Coupled rays, bounded transfer, and integer error separation
desc: Corrected radial profiles give bounded operators and an exact norm formula that makes nonzero integer orbit errors uniformly separated.
tags: []
sources: []
created: 2026-10-26T15:30:00Z
updated: 2026-10-26T15:30:00Z
---

# Coupled rays, bounded transfer, and integer error separation

This is an author-recorded proof. Circle means use normalized measure.
Write w(z)=(1+|log z|)^2 and
H_p(zeta,z)=p(zeta*exp(-z))-p(zeta)*exp(-z). All polynomial
exponents are positive integers; coefficients may be complex.

## Definition and the original source

Each H_p is O(z) at zero and decays exponentially at infinity,
uniformly in |zeta|=1. Thus its weighted dz/z integral is finite and
uniform in the angle. The weights beta_q in the statement sum to one,
so every such polynomial has finite norm. If all E_q(p) vanish, p
vanishes on the dense set of dyadic roots, hence is zero. The squared
norm is a positive definite sum of inner products, and its completion
is a Hilbert space X.

For every n>=1 the phase of H_(u^n) factors out. Consequently

$$
\|u^n\|_X^2=1+I_2(n,1).                                      \tag{1}
$$

For b in a fixed bounded set of positive numbers and X tending to
infinity,

$$
I_2(X,b)\asymp(\log X)^3.                                   \tag{2}
$$

For the lower bound choose fixed K large and delta small. On
K/X<=z<=delta, exp(-bz)-exp(-Xz) is bounded below by a positive
constant; the integral of (1-log z)^2 dz/z over this interval has
cubic logarithmic size. For the upper bound, assume X>=b and use

$$
|e^{-Xz}-e^{-bz}|\leq \min(1,Xz)e^{-bz}.
$$

Split the integral at 1/X and 1. The first part is O(1+log^2 X),
the middle part is O((1+log X)^3), and the last is bounded. Adjust
the constant for bounded X. Equation (1) now proves the stated source
bound, without replacing the source by a difference of monomials.

## Corrected transfer on every angle

For odd a>=3 let L=L_a. Direct coefficient algebra gives

$$
(Lp)(w^2)=\frac{p(w)+p(-w)}2
              +w\frac{p(w^a)-p(-w^a)}2.                    \tag{3}
$$

Fix eta^2=zeta, |eta|=1, and abbreviate
e=(p(eta)+p(-eta))/2 and
o=eta*(p(eta^a)-p(-eta^a))/2. Substitution in (3) gives exactly

$$
\begin{aligned}
H_{Lp}(\zeta,z)
={}&\frac{H_p(\eta,z/2)+H_p(-\eta,z/2)}2\\
 &+\eta e^{-z/2}
       \frac{H_p(\eta^a,az/2)-H_p(-\eta^a,az/2)}2\\
 &+e(e^{-z/2}-e^{-z})
       +o(e^{-(a+1)z/2}-e^{-z}).
\end{aligned}                                                \tag{4}
$$

As zeta ranges over the level-q grid, its chosen roots and their
negatives cover the level-(q+1) grid. Raising to the odd power a
permutes that grid. Under t=bz the radial weight satisfies

$$
w(t/b)\leq(1+|\log b|)^2w(t).
$$

The last two radial functions in (4) have finite weighted norm.
Cauchy-Schwarz for the four terms, and the bounded even and odd
projections on the finite grid, therefore give

$$
R_q(Lp)\leq C_a\bigl(R_{q+1}(p)+E_{q+1}(p)\bigr).             \tag{5}
$$

Also E_q(Lp)<=2E_(q+1)(p). To see this without an analytic limit,
group coefficients modulo 2^(q+1). Each output residue modulo 2^q
has precisely two preimages, one even and one odd; apply
|b+c|^2<=2(|b|^2+|c|^2) and sum.

Since beta_(q-1)/beta_q=(q+2)/q<=3 for q>=1, summing (5) and
the boundary estimate proves ||Lp||_X<=C'_a||p||_X. Thus L extends
uniquely to the Hilbert completion. The same proof applies to a=5;
boundedness itself supplies no ternary-specific sign.

## The full dyadic projectors

Let Pi_q select the coefficient exponents -1 modulo 2^q, with Pi_0
the identity. For r>=q, residue orthogonality gives

$$
E_r(\Pi_qp)\leq E_r(p),\qquad R_r(\Pi_qp)\leq R_r(p).          \tag{6}
$$

The second inequality applies the same orthogonality, at each z,
to the polynomial whose coefficient at m is
p_m*(exp(-mz)-exp(-z)). For r<q, the selected polynomial has just
one residue class modulo 2^q. Its level-r energy equals the square
of that class sum, hence is at most E_q(p). The identical argument
gives R_r(Pi_qp)<=R_q(p). It follows that

$$
\begin{aligned}
\|\Pi_qp\|_X^2
&\leq\sum_{r\geq q}\beta_r(E_r(p)+R_r(p))
       +\Bigl(\sum_{r<q}\beta_r\Bigr)(E_q(p)+R_q(p))\\
&\leq\left(1+\frac{\sum_{r<q}\beta_r}{\beta_q}\right)
                  \|p\|_X^2
 =(q+1)^2\|p\|_X^2.                                      \tag{7}
\end{aligned}
$$

This proves boundedness of every full projector, not a bound uniform
in q.

## Exact separation of integer monomials

Let X,Y be distinct positive integers and v=v_2(X-Y). For q<=v
the phases zeta^X and zeta^Y agree on the level-q grid, so the
boundary energy of u^X-u^Y is zero and its radial energy is
I_2(X,Y). For q>v the mean cross phase is zero, so the boundary
energy is 2 and the radial energy is I_2(X,1)+I_2(Y,1).
Since sum_(q>v) beta_q=1/(v+2),

$$
\|u^X-u^Y\|_X^2
 =\left(1-\frac1{v+2}\right)I_2(X,Y)
   +\frac{2+I_2(X,1)+I_2(Y,1)}{v+2}.                        \tag{8}
$$

Put M=max(X,Y). The same nonzero integer difference determines both
the phase agreement and the radial exponents. It satisfies
v<=log_2|X-Y|<=log_2 M. For large M, (2) and the second term in
(8) yield a positive absolute multiple of (1+log M)^2. Finitely
many smaller integer pairs are covered by decreasing the constant,
since their boundary term 2/(v+2) is positive. This proves the
claimed proper lower bound and uniform separation.

For the error series in the statement, Hilbert-valued Parseval gives

$$
\int\|E(\rho e^{i\theta})\|_X^2\frac{d\theta}{2\pi}
 =\sum_{t\geq1}\rho^{2t}
    \|u^{N_t}-u^{T_a(N_{t-1})}\|_X^2.                       \tag{9}
$$

The hypothesis includes convergence as an X-valued analytic series
inside the disk. Equivalently one may assume that the nonnegative
sum on the right is uniformly bounded. Monotone convergence and
uniform separation show that only finitely many summands are nonzero.
This assertion uses one monomial per time with coefficient one;
it does not apply to arbitrarily small scalar multiples of errors.

## Actual resolvents and scope

For one positive integer orbit, T_a(x)+1<=a*(x+1)/2 gives
x_t+1<=(n+1)(a/2)^t. Equations (1)-(2) imply
||u^(x_t)||_X<=C_(n,a)(t+1)^(3/2). Hence

$$
F_n(s)=\sum_{t\geq0}s^t u^{x_t}
$$

converges absolutely in X for every |s|<1 and satisfies
(1-sL_a)F_n=u^n. Every Pi_q is a literal bounded operator on its
coefficients. No statement identifying arbitrary completion vectors
with integer orbits is required or asserted.

After the last nonzero error in (9), the sequence is an actual
positive integer orbit; the theorem does not bound that tail. In
particular it does not solve the zero-error L528 problem. The transfer
proof here concerns a*x+1, not all signed transfers. Positive signed
cycles remain compatible with the intended local conclusion because
their time resolvents are rational on arcs avoiding their period roots.
