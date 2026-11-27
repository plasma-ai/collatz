---
name: theory/g1_tower/L3747_normalized_outer_prices/_proof
desc: "The literal source identity, time Jensen and an outer factor give the exact normalized price and a bounded coupled-weight gap, with a strict scope distinction from bidisk normalization."
tags: []
sources: []
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:12:13Z
---

# theory/g1_tower/L3747_normalized_outer_prices/_proof

***

All statements are author-recorded. Integrals are normalized Haar integrals.

Keep a>=3 odd and c in {-1,1}; assume all states of the actual orbit are
positive. Define x_t=T^t(n), F_N=sum_(t<N)s^t u^(x_t), and let E_m,O_m
select its even and odd source rows. For m=N-1, coefficient comparison gives

    F_N(s,u^2)=u^(2n)+s P_m(s,u),
    P_m=E_m(s,u)+u^c O_m(s,u^a)
       =sum_(t<m)s^t u^(2x_(t+1)).                         (1)

At m=N the same right side needs -s^N u^(2x_N). Thus (1) retains all
states through x_(N-1); it is not the result of dropping an unpaid terminal.

For a time-Hardy h with integral_u log|h(0,u)|>=0, time Jensen gives
integral_(s,u) log|h|>=0. For the finite graph, Jensen in the probability
space T^2 then gives

    log E_N(h)=log integral |h|^2(1+|F_N(s,u^2)|^2)
             >=2 integral log|h|+M_N>=M_N.                (2)

Haar invariance under u -> u^2 identifies M_N with the original graph
mass. Both complete Hardy norms occur in E_N; no product rows are truncated.

For any strictly positive trigonometric polynomial W, the time outer factor
b_W with |b_W|^2=1/W and b_W(0,u)>0 is well defined. Put

    h_W=exp((integral log W)/2)b_W,
    V=1+|F_N(s,u^2)|^2,
    B_N(W)=integral log W+log integral(V/W).

Then integral log h_W(0,u)=0 and E_N(h_W)=exp(B_N(W)). For rho=V/W,

    B_N(W)=M_N+log integral rho-integral log rho.          (3)

The last term is nonnegative, with equality just when rho is constant.
Since V itself is a permitted weight, the minimum is exactly M_N.
Finite time truncations of h_W preserve h_W(0,u) and converge in the
complete norm, because multiplication by the fixed F_N is bounded by N.
The truncation length may depend on N, but this does not bound the price.
Explicitly, if ell_j(u) are the time Fourier coefficients of log W, then
b_W=exp(-ell_0/2-sum_(j>=1)ell_j s^j). Strict positivity makes these
coefficients smooth and the construction bounded at a fixed cut. Its
boundary modulus and positive initial value give the asserted identities.

For W_c=1+|P_(N-1)|^2, write z=sP_(N-1)/u^(2n). The ratio is
(1+|1+z|^2)/(1+|z|^2). The two eigenvalues of the corresponding
unit shear are kappa and 1/kappa, where kappa=(3+sqrt(5))/2. Therefore

    kappa^(-1)<=V/W_c<=kappa,
    M_N<=B_N(W_c)<=M_N+2log kappa.                        (4)

The source identity also identifies

    W_c=1+|F_(N-1)^(T(n))(s,u^2)|^2.                    (5)

It is the literal following tail of the same orbit. Equations (3)-(5)
give no new ternary estimate: a unit first term and an arbitrary analytic
tail obey the same comparison. This does not mean that a source-specific
argument estimating M_N is impossible. It locates the remaining work.

These are finite, fully priced parameter-Hardy constructions. For example, at n=4,N=2,

    F_2=u^4+s u^2,
    1+|F_2|^2=kappa |1+kappa^(-1)s u^(-2)|^2.

The logarithmically normalized parameter minimizer is
h=(1+kappa^(-1)s u^(-2))^(-1), of complete energy kappa. Its positive
time coefficients contain negative spatial powers. The bidisk-origin
minimum is instead 3: the only off-diagonal graph-overlap steps are
(1,-2) and (-1,2), neither of which joins the origin to an admissible
nonnegative coordinate. Thus the origin is an isolated Gram component.
This is an exact actual-source counterexample to identifying the two
finite optimization problems. It does not affect the direct mass arm.
