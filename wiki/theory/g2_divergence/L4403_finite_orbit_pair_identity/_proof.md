---
name: theory/g2_divergence/L4403_finite_orbit_pair_identity/_proof
title: Finite pair balance and the two localized endpoint terms
desc: Parity splitting and the exact source-shift relation prove the finite identity; summable cutoff Fourier coefficients pay both endpoints.
tags: []
sources: []
created: 2026-10-26T15:30:00Z
updated: 2026-10-26T15:30:00Z
---

# Finite pair balance and the two localized endpoint terms

This is an author-recorded proof. Use the definitions of the statement.
If x,y have the same parity, their image difference is an odd multiple
of (x-y)/2. If they have opposite parity, v_2(x-y)=0. Therefore

$$
J_q(x,y)=qJ_q(Tx,Ty)\quad\hbox{for equal parity},\qquad
J_q(x,y)=1\quad\hbox{for opposite parity}.                    \tag{1}
$$

The equal-state case has zero on both sides of the first equality.
Put

$$
M_N=\sum_{t,u<N}s^t\overline{s}^{,u}J_q(x_t,x_u),
\qquad
M'_N=\sum_{t,u<N}s^t\overline{s}^{,u}J_q(x_{t+1},x_{u+1}).
$$

The kernels are real and symmetric, so these expressions are real.
Splitting into the two parity classes gives

$$
M_N=qM'_N-2q\operatorname{Re}D_N
                   +\frac{|Z_N|^2-|A_N|^2}{2}.             \tag{2}
$$

For the formal finite measure mu=sum_(t<N)s^t delta_(x_t), its
shift mu'=sum_(t<N)s^t delta_(x_(t+1)) satisfies

$$
s\mu'=\mu-\delta_n+s^N\delta_{x_N}.                       \tag{3}
$$

Expand the J_q form of (3). The two endpoint diagonal terms vanish.
The cross term between the endpoints cancels the t=0 contribution
of the cross term between mu and the terminal endpoint. The result is

$$
qM'_N=M_N-2\operatorname{Re}R_N+2\operatorname{Re}V_N.       \tag{4}
$$

Substitution in (2) proves

$$
|A_N|^2+4q\operatorname{Re}D_N+4\operatorname{Re}R_N
                         =|Z_N|^2+4\operatorname{Re}V_N.   \tag{5}
$$

No injectivity or distinct-state hypothesis entered the calculation.
For example, on the 3x+1 orbit of 1 with N=2 and s=1/2, the two
sides of (5) equal 11/4. Deleting 4Re(V_N)=1/2 leaves a false
identity. At fixed rho<1, |V_N|<=N*rho^(N+1) tends to zero,
and the other sums converge absolutely, giving the corresponding
infinite Abel identity.

## Smooth localization

Write C_eta=sum_(h>=1)|eta_hat(h)|, finite by smoothness. Since
0<=J_q<=1, termwise integration in the finite sum gives

$$
\left|\int\eta R_N\frac{d\theta}{2\pi}\right|
 \leq\sum_{t=1}^{N-1}\rho^t|\widehat\eta(t)|\leq C_\eta.
                                                               \tag{6}
$$

For V_N put h=N-t. The coefficient of eta_hat(h) is
rho^(2N-h)*J_q(x_N,x_(N-h)), of modulus at most one, and each
h occurs once. Thus

$$
\left|\int\eta V_N\frac{d\theta}{2\pi}\right|\leq C_\eta. \tag{7}
$$

Finally Z_N=(1-s^N)/(1-s). On a closed arc disjoint from 1,
|1-rho*exp(i*theta)| is bounded below uniformly in 0<=rho<=1,
so |Z_N| is bounded there. This proves the last clause for eta.

## Scope of the reduction

The identity works on arbitrary 2-adic orbits of the stated maps.
It therefore cannot by itself distinguish one positive integer source
or the multiplier three from five. Signed positive cycles are allowed,
and finite quinary checks assert no infinite quinary behavior.

For general time weights w_t, (3) acquires the extra term

$$
\sum_{t\geq1}(w_{t-1}-w_t)s^t\delta_{x_t}.
$$

Its quadratic contributions must also be controlled. The theorem
justifies sharp time cuts with Abel weights; it does not silently
extend to height-Abel weights or other changing regularizations.
