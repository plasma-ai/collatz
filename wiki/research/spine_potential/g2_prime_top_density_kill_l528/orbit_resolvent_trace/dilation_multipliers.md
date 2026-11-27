---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/dilation_multipliers
title: Source-preserving dilation and its unresolved scale energy
desc: Exact Frullani and shifted-log identities, a positive scale kernel, and counterexamples to the unweighted and scalar closures of the orbit trace estimate.
tags: []
sources: []
created: 2026-10-26T12:24:10Z
updated: 2026-10-26T12:24:10Z
---

# Source-preserving dilation and its unresolved scale energy

These are author-recorded identities and scoped failures for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/_index|fixed-source
orbit-resolvent route]]. They supply no proof of its open H2 trace
estimate. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer|localized
transfer sketch]] gives a different quadratic sum whose original-source
contribution is bounded.

## Exact dilation with the forcing and endpoints retained

Let T be shortcut a*x+c, with odd a>=3 and c in {-1,1}, acting on
positive integers. For one orbit x_t=T^t(n) put
F(s,u)=sum_t s^t*u^{x_t}, A_n(s)=F(s,-1), and, for Re z>0,

$$
B(s,z)=F(s,e^{-z}),\qquad A(s,z)=F(s,-e^{-z}),
\qquad\gamma=\frac{c}{a-1},\qquad H(s,z)=e^{-\gamma z}A(s,z).
$$

The monomial transfer equation evaluated at exp(-2z), with its
even and odd parts separated, gives

$$
A(s,z)-e^{-cz}A(s,az)=R(s,z),\qquad
R(s,z)=\frac2s\bigl(B(s,2z)-e^{-2nz}\bigr)
                             -B(s,z)-e^{-cz}B(s,az).          \tag{1}
$$

The singularity at s=0 is removable. Since c=(a-1)*gamma,

$$
H(s,z)-H(s,az)=e^{-\gamma z}R(s,z).              \tag{2}
$$

All x_t+gamma are positive. Integrating (2) over epsilon<z<M
with measure dz/z telescopes to the integrals of H over
[epsilon,a*epsilon] and [M,a*M]. Their limits are log(a)*A_n(s)
and zero. Equivalently each coefficient is
(-1)^{x_t}*(exp(-(x_t+gamma)z)-exp(-a(x_t+gamma)z)), whose
absolute dz/z integral is log(a). Geometric summability in time
therefore justifies all exchanges and proves

$$
\log(a)A_n(s)=\int_0^\infty e^{-\gamma z}R(s,z)\frac{dz}{z}.
                                                               \tag{3}
$$

For a time sum ending at N-1, replace the parentheses in (1) by
B_N(s,2z)-exp(-2nz)+s^N*exp(-2x_N z). Dropping this terminal
monomial changes the identity, including on the 24-step 5x+1
control from 7 to 68354.

## A shifted logarithmic identity with a small correction

Set b=c/[2(a-1)]. Directly on each branch,

$$
x_{t+1}+b=\frac{a^{\epsilon_t}}2(x_t+2b),\qquad
\epsilon_t=x_t\bmod2.                           \tag{4}
$$

Let ell_t=log(x_t+b), delta_t=log((x_t+2b)/(x_t+b)),
L_n(s)=sum ell_t*s^t, and D_n(s)=sum delta_t*s^t. The increment
of ell is -log(2)+epsilon_t*log(a)+delta_t. Summing it gives

$$
\log(a)A_n(s)=\frac{\log(a/4)}{1-s}
 -\frac2s\bigl((1-s)L_n(s)-\log(n+b)\bigr)+2D_n(s). \tag{5}
$$

The series for L_n converges since ell_t=O(t+1). For a finite
sum through N-1 multiply the first term by 1-s^N and add
s^N*log(x_N+b) inside the parentheses. The original n and the
endpoint both remain explicit.

On a divergent positive 3x+1 orbit all the x_t are distinct, and

$$
0<\delta_t\leq\frac1{4x_t},\qquad
\sum_t\delta_t^2\leq\frac{\pi^2}{96},\qquad
\sum_{t<N}\delta_t\leq\frac14\sum_{m=1}^N\frac1m. \tag{6}
$$

Thus D_n has globally bounded Hardy H2 norm. This is a single-orbit
use of distinct positive integers. For 5x+1 the corresponding square
bound is pi^2/384. For 3x-1, |delta_t|<=1/(2x_t) suffices under
the same distinctness assumption. These distinctness estimates do
not apply to periodic cycles.

On an arc away from 1 the unresolved term in (5) is precisely
((1-s)L_n(s)-log(n+b))/s. Its local quadratic bound is equivalent
to the parity trace bound after the bounded terms have been removed.
Small delta does not supply that bound. For example, follow the
prescribed affine branches of
[[theory/g2_divergence/L4902_three_period_banks_slow_depth_limit/_index|L4902's
slow-depth H2 grammar]] from the fixed real value 3. The first
values are 3,5,8,25/2,77/4,235/8. In stage j their sizes are at
least a constant times 2^{j/3}, with O(sqrt(j)+1) steps, so delta
is even summable. The tape nevertheless has a half-step right
limit and no regular parity arc. Literal parity fails at time two
and integrality at time three. This refutes only the relaxed
real-affine implication.

For the true integer resolvent the same function obeys
B(s,z+2*pi*i)=B(s,z) and A(s,z)=B(s,z+pi*i). The real-affine
example loses this coupling: its time-three coefficient in
B(s,z+2*pi*i)-B(s,z) is -2*exp(-25z/2). Coupling and the exact
monomial source must remain in any attempted repair.

## A positive scale kernel and its zero-mode obstruction

For X,Y>0 the elementary product Frullani integral is

$$
\begin{split}
J_a(X,Y)&=\int_0^\infty
 (e^{-Xz}-e^{-aXz})(e^{-Yz}-e^{-aYz})\frac{dz}{z}\\
&=\log\frac{(X+aY)(aX+Y)}{a(X+Y)^2}
 =\log\left(1+\frac{(a-1)^2XY}{a(X+Y)^2}\right).
\end{split}                                                     \tag{7}
$$

It is a positive semidefinite Gram kernel, bounded and decaying
with the ratio of unequal sizes. For X_t=x_t+gamma,

$$
\int_0^\infty|H(s,z)-H(s,az)|^2\frac{dz}{z}
 =\sum_{t,t'}(-1)^{x_t+x_{t'}}s^t\overline{s}^{,t'}J_a(X_t,X_{t'}).
                                                               \tag{8}
$$

The bounded kernel and |s|<1 justify absolute convergence. But a
uniform inequality bounding |H(0)|^2 by (8) is false even on
integer-frequency polynomials. For a=3 take

$$
H_L(z)=e^{-z/2}\frac1L\sum_{j=1}^L e^{-2^jz}.
$$

Its endpoint is one, while (7) gives
J_3(2^j+1/2,2^k+1/2)<=C*2^{-|j-k|}. Therefore its scale energy
is O(1/L). These polynomials are not fixed-source orbit solutions;
they refute an unrestricted endpoint inequality. In the coordinate
y=log z the multiplier is 1-exp(i*tau*log a), which fails to
control the zero mode extracted by (3).

A weighted repair is valid as an inequality. For positive w with
C_w=integral w(z)^{-1} dz/z finite, Cauchy-Schwarz in (3) gives

$$
\int_I|A_n(s)|^2\frac{d\theta}{2\pi}
\leq\frac{C_w}{(\log a)^2}
 \int_I\int_0^\infty w(z)|e^{-\gamma z}R(s,z)|^2
                        \frac{dz}{z}\frac{d\theta}{2\pi}.       \tag{9}
$$

One may take w(z)=(1+|log z|)^2. A bound for its right side
uniform in the time radius would suffice for a regular parity
arc and thus boundedness by L4270. Conversely, a bounded orbit
has a finite exponent set and a rational time formula, so (9)'s
right side is uniformly finite on an arc avoiding its cycle poles:
each spatial coefficient is O(z) at zero and decays exponentially
at infinity. Thus this sufficient condition has not weakened the
original orbit problem.

The scalar real-affine tests do not bound that right side, and
[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_index|L4401's
integer error construction]] defeats the specified weak
inhomogeneous repair. In its logarithmic identity the extra term
kappa_t=log((N_{t+1}+1/4)/(T(N_t)+1/4)) is summable and supported
only at resets; the delta term is still square summable by
distinctness. Neither controls the logarithmic potential. In the
dilation identity the added term is -(2/s)E(s,exp(-2z)), with the
same gauge. Its finite weighted radial norm does not pay (9).

## Local damping and controls

Spatial damping need not decrease energy on a time arc. The
complete positive cycle gives
F_1(s,-r)=(-r+s*r^2)/(1-s^2) and F_1(s,-1)=-1/(1+s).
At s=9/10, r=1/2 these are -55/38 and -10/19, a squared ratio
121/16. By continuity the inequality persists on a small arc.
Moreover the damped function has a pole at s=1 that the boundary
trace cancels. A regular boundary arc cannot automatically be used
unchanged for the mixed two-radius bound; existence of some arc
is what L4270 supplies.

The coefficient log(3/4) in (5) differs in sign from log(5/4),
but the same negative ternary coefficient occurs in the failed
real-affine controls. It is not by itself a coercive estimate.
For the signed cycle 5,7,10 the sum of delta over one period is
log(8/9), balancing the two odd steps in (4); for the positive
cycle 1,2 it is log(4/3). Both are allowed by the identities.
Complete basin sources (4^j-1)/3 also satisfy them with their
own source-dependent constants. No uniformity as the source
changes, and no infinite quinary behavior, is inferred.
