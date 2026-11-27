---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/arithmetic_budget
title: "The full source-dependent nonlinear budget"
desc: "Window curvature, Gibbs transport, word grouping and the mixed root-cycle identity give exact forms of the still-open logarithmic mass supplier."
tags: []
sources: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:03:00Z
---

# The full source-dependent nonlinear budget

## Source and all-word coupling

Use the fixed-source notation and target of the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/_index|whole proof sketch]].
For a length-w parity word omega, its affine formula is
2^w x_(t+w)=3^o x_t+B_omega. The word determines the initial
residue r_omega modulo 2^w: inductively, after w prescribed
branches the numerator is odd in the initial residue and the next
parity selects one of its two lifts. Thus all 2^w words have one
residue each. Set c_omega=(3^o r_omega+B_omega)/2^w and

$$
F_\omega(s,u)=\sum_{\substack{t<N\\\text{word at }t=\omega}}
s^t u^{(x_t-r_\omega)/2^w}.
$$

The actual polynomials satisfy

$$
F_N(s,u)=\sum_\omega u^{r_\omega}F_\omega(s,u^{2^w}),
\qquad
F_{N+w}-F_w=s^w\sum_\omega u^{c_\omega}
F_\omega(s,u^{3^{o(\omega)}}).
\tag{1}
$$

All words and endpoints belong to the same orbit. The second
sampling generally differs by word; (1) does not turn it into
the same-point correlation in the first sampling. Full pd at k
also says the coefficient of s^h in the tail from x_k has no
monomial selected by the residue -1 modulo
2^(d_k+floor(2h/3)+1). These infinitely many restrictions stay in
the proposed supplier. They have not yet bounded its mixed terms.

## Window and dyadic forms

For consecutive shallow cuts k_i let A=F_(k_i), G=F_(k_(i+1))-A,
rho=(|G|^2+2 Re(A conjugate(G)))/(1+|A|^2), and define W,X,Y
as in [[theory/g2_divergence/L4800_cycle_tangent_budget_failure/_index|L4800's exact window identity]].
The required estimate is a bound along an unbounded subsequence for

$$
\sum_{i<J}(W_i+X_i-Y_i)=M_{k_J}-M_{k_1}.
\tag{2}
$$

It is not enough to enlarge the source constant in sum(W+X):
that sum diverges on one fixed cycle. An equivalent bounded
integrand uses
z=(|A+G|^2-|A|^2)/(2+|A|^2+|A+G|^2), |z|<1:

$$
\log\frac{1+|A+G|^2}{1+|A|^2}
=2\operatorname{atanh}z
=2\sum_{r\geq0}\frac{z^{2r+1}}{2r+1}.
\tag{3}
$$

For a finite window the series converges uniformly on the compact
torus, but its truncated signed terms have no asserted favorable sign.

Under divergence, the distinct-state identity of
[[theory/g2_divergence/L4801_dyadic_logarithmic_correlation_identity/_index|L4801]]
gives the alternative sufficient estimate

$$
\sum_q J_q(N_j)\geq\log(N_j+1)-C(n,V).
\tag{4}
$$

This is equivalent to the mass supplier on that hypothesis. It
offers explicit nonnegative integrands and a dyadic recursion;
it does not weaken the target. A repeated-state graph has a
different terminal residue mass, as that claim proves.

## Exact Gibbs transport and its missing gain

For f=E(s,u^2)+uO(s,u^2), pair the two roots of v. Write
C=1+|E(s,v)|^2+|O(s,v)|^2,
R=Re(sqrt(v)O(s,v)conjugate(E(s,v))), and
G=(C^2-4R^2)^(-1/2). It is the geometric mean of
(1+|f|^2)^(-1) on the two roots, so integral log G=-M(f).
For h=Lf=E(s,v)+v^2 O(s,v^3) put z=G(1+|h|^2)>0.
Then the complete identity is

$$
M(h)-M(f)=\int(z-1)-\int(z-1-\log z).
\tag{5}
$$

Its last integral is nonnegative. Dropping it gives the tangent
bound; Jensen also gives integral z>=exp(M(h)-M(f)), which is
a lower bound, not the missing upper bound.

For an actual source sLF_N=F_N+beta_N with |beta_N|<=2. The
largest eigenvalue of the positive two-dimensional translation
quadratic form, or direct maximization over |F_N|, gives

$$
\left|\log\frac{1+|LF_N|^2}{1+|F_N|^2}\right|
\leq c_0=\log(3+2\sqrt2).
\tag{6}
$$

Thus the transfer difference is already bounded. Nevertheless a
new estimate M(LF_N)<=eta M(F_N)+C(n,V), eta<1, on suitable
cuts would still imply (1-eta)M(F_N)<=C(n,V)+c_0. Neither
(5) nor (6) refutes that source-dependent possibility. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/constraints|complete power-source tests]]
refute seed-uniform constants, not this one-source estimate.

## Mixed root-cycle form with every boundary

Use the two components h,k, matching flux Phi and nonnegative
J_in,J_out of
[[theory/g2_divergence/L4803_source_preserving_mixed_channel_identity/_index|L4803]].
Let p_q(F) be the time-integrated logarithmic mean on primitive
2^q-th roots, and p_0 the value at u=1. For q>=4, conjugation
exchanges the two primitive cube cycles and time integration makes
their means equal. Squaring one cycle covers one primitive cycle
at level q-1. Hence ell_in=p_q(F_N) and ell_h=p_(q-1)(LF_N).
Put

$$
\begin{aligned}
e_{N,q}&=p_{q-1}(LF_N)-p_{q-1}(F_N),\\
\mathcal D_{N,q}&=e_{N,q}-\Phi-J_{\rm in}+J_{\rm out}
-\tfrac12(\ell_h-\ell_k).
\end{aligned}
$$

The exact identity is p_q(F_N)-p_(q-1)(F_N)=D_(N,q). Thus
the proposed finite budget is

$$
[p_3(F_N)-p_0(F_N)]+\sum_{q=4}^Q\mathcal D_{N,q}
\leq C(n,V)
\tag{7}
$$

on unbounded shallow-return cuts of the same source. The low
conductor term is retained. The time denominator 1-s gives
p_0(F_N)<=log 4. The spatial Lipschitz bound is at most sum x_t;
primitive-root midpoint quadrature with Q=N has error bounded
by a fixed multiple of (n+1)(3/4)^N. The quinary height bound
has (5/4)^N instead. Consequently (7) would imply the required
mass bound. It is currently **unproved**.

Equation (7) is an exact reorganization of the target, not an
additional theorem. Bounding every e separately by c_0 loses a
factor Q. Deleting k discards energy N per root. Eliminating
cycle means contradicts the certified examples. The needed
arithmetic operation must control the combined signed budget,
including both nonlinear curvatures, using the fixed source and
all pd restrictions. No such operation is supplied here.

Coarse frequencies are not automatically harmless. At u=-1 the
time coefficients are the original integer parity signs. A bounded
logarithmic subsequence there gives bounded type by the time outer
construction of L4405, then rationality by L4404 with constant
integer coefficients, then eventual parity periodicity by the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/spectral_models|finite-alphabet consumer]].
For a period word 2^p x'=A x+B, A odd, let x*=B/(2^p-A).
Its denominator is odd, and v2(x_m-x*)=v2(x_0-x*)-mp would
eventually violate integrality unless x_0=x*. Thus an actual
integer orbit with periodic parity is itself eventually periodic.
This also allows signed positive cycles. No trace bound at u=-1
is inferred from a two-torus average.

## Exact remaining gap and reopening conditions

The full nonlinear window residual (2), the credit production (4),
and the joint mixed budget (7) are open forms of the same supplier.
A proposed repair must estimate one of these quantities, rather
than only a bounded transfer difference, a finite grid error, or
an energy surrogate that diverges on cycles. The fixed integer
first enters the analytical consumer through integer polynomial
Hankel determinants. In a supplier it must enter through the
literal source equation and parity-residue couplings, not merely
through support or a family of finite realizers.
