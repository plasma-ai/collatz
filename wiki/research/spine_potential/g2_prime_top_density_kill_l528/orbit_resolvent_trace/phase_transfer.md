---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/phase_transfer
title: A phase-retaining valuation identity
desc: An exact finite identity keeps literal spatial parity and both source endpoints; its new same-parity dispersion has both signs even on a complete shallow source.
tags: []
sources: []
created: 2026-10-26T20:26:18Z
updated: 2026-10-26T20:26:18Z
---

# A phase-retaining valuation identity

This extends
[[theory/g2_divergence/L4403_finite_orbit_pair_identity/_index|L4403's
finite pair identity]] without discarding the integer spatial phase.
It is an author-recorded identity, not a proof of the mixed lower bound
in the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer|localized
sketch]]. The extra same-parity term has no fixed favorable sign.

Fix an actual positive shortcut orbit x_t under T_(a,c), a>=3 odd,
c in {-1,1}. Put s=rho exp(i theta), q=rho^2, and

$$
J_q(x,y)=\begin{cases}q^{v_2(x-y)}&x\ne y,\\0&x=y.\end{cases}
$$

Repeated states are permitted. For real phi set

$$
P_N(s,\phi)=\sum_{t<N}s^t e^{i\phi x_t},\qquad
A_N(s,\phi)=P_N(s,\phi+\pi).
$$

Let E and O denote the even-input and odd-input time indices below
N. For B=E or O define the real form

$$
M'_B(\alpha)=\sum_{t,u\in B}s^t\bar s^u
 J_q(x_{t+1},x_{u+1})e^{i\alpha(x_{t+1}-x_{u+1})}.
$$

Use the exact terms

$$
\begin{split}
H_N(\phi)&=M'_E(2\phi)-M'_E(\phi)
                      +M'_O(2\phi/a)-M'_O(\phi),\\
D_N(\phi)&=\sum_{t\in E,u\in O}s^t\bar s^u
 J_q(x_{t+1},x_{u+1})e^{i\phi(x_{t+1}-x_{u+1})},\\
R_N(\phi)&=\sum_{1\leq t<N}s^t
 J_q(x_t,n)e^{i\phi(x_t-n)},\\
V_N(\phi)&=\sum_{1\leq t<N}s^N\bar s^t
 J_q(x_N,x_t)e^{i\phi(x_N-x_t)}.
\end{split}
$$

Then the finite identity is

$$
|A_N(s,\phi)|^2+4q\operatorname{Re}D_N(\phi)
                    +4\operatorname{Re}R_N(\phi)
=|P_N(s,\phi)|^2+4\operatorname{Re}V_N(\phi)+2qH_N(\phi).
\tag{1}
$$

## Derivation and endpoints

For equal input parity, J_q(x,y)=q J_q(Tx,Ty), including the
zero diagonal. The differences satisfy x-y=2(Tx-Ty) on the even
branch and x-y=(2/a)(Tx-Ty) on the odd branch. Opposite input
parities have J_q(x,y)=1. The input J form is therefore

$$
qM'_E(2\phi)+qM'_O(2\phi/a)
                   +\frac{|P_N(s,\phi)|^2-|A_N(s,\phi)|^2}{2}.
\tag{2}
$$

The successor J form at phase phi is
M'_E(phi)+M'_O(phi)+2 Re D_N(phi). Shift the finite orbit sum:
the time-shifted successor sum is the original sum minus its
source atom e^(i phi n)delta_n, plus its terminal atom
s^N e^(i phi x_N)delta_(x_N). Expanding its J form changes
the original form by -2 Re R_N(phi)+2 Re V_N(phi). The
source-terminal cross term cancels against the source component
of the original sum; this is why V_N starts at t=1.
Substituting (2) gives (1).

For any fixed smooth time cutoff eta, the endpoint localization
bounds of L4403 remain uniform in N,rho and phi: each new factor
has modulus one, and the same absolutely summable Fourier
coefficients bound the source and terminal sums. At phi=0,
H_N=0 and P_N=sum_(t<N)s^t, recovering L4403. At other phases
P_N is no longer a harmless geometric sum. Both it and H_N
must remain in any estimate using (1).

## Counterexample to bare dispersion positivity

For the complete source 4,N=2 and real s=rho, both input states
4,2 are even and their successors are 2,1. Thus exactly

$$
H_2(\phi)=2\rho\,[\cos(2\phi)-\cos\phi].
\tag{3}
$$

At rho=1/2 it is 2 at phi=pi and -1 at phi=pi/3. Time zero
is pd of depth zero, and the complete orbit eventually cycles.
Consequently neither fixed sign of H_N follows from being a
complete shallow source. This rejects dropping H_N with a
favorable sign, not a source-dependent bound on its full contribution.

Literal integrality is also load-bearing. Prescribing the real
branches 111 from height 3 gives 3,5,8,25/2. The prescribed
odd sign at time two is -1, whereas e^(i pi 8)=1. A formula
with an independent branch-signed A cannot replace A=P(phi+pi).
For a separate integer reset test, replace the true transition
767 -> 1151 by 767 -> 1663 and continue to 2495. The two possible
successors have the same depth seven, but the reset inserts
s(u^1663-u^1151) into the transfer equation. The error-free
identity fails at phi=pi/512. This is the first reset pattern of
[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_index|L4401]];
scalar depths cannot hide its additional source term.

## Localize before taking the product-formula bound

There is a separate valid estimate for the complementary kernel
K_q=1-J_q, including K_q(x,x)=1. Its congruence-kernel expansion
makes it positive semidefinite. For distinct states,

$$
0\leq K_q(x,y)\leq(1-q)v_2(x-y).
$$

Suppose now that the actual ternary orbit diverges, so all states
are distinct. The height bound x_t+1<=(n+1)(3/2)^t implies

$$
v_2(x_{t+1}-x_{u+1})\leq A+b\max(t,u),\quad
b=\log_2(3/2),\quad A=\log_2(n+1)+b.
$$

Let K_mix be the E,O mixed form on successors with coefficients
s^t bar(s)^u. If C0=sum_(h!=0)|eta_hat(h)| and
C1=sum_(h!=0)|h eta_hat(h)|, smooth localization gives

$$
\left|\int\eta\,K_{\rm mix}\right|
 \leq AC_0+bC_1+\frac{bqC_0}{1-q}.
\tag{4}
$$

To verify it, write |t-u|=h, min(t,u)=m. The Fourier coefficient
contributes rho^(2m+h)eta_hat(t-u). Multiply by
(1-q)(A+b(m+h)) and sum q^m and m q^m. Dropping the
parity restriction and the finite cutoff only increases the
absolute bound. This is of order (1-q)^(-1), rather than the
larger cost obtained by discarding localization first. It still
diverges and supplies neither the sign nor the cancellation needed
for a uniform lower bound on the mixed J form. No universal
asymptotic size of that mixed form is asserted.

For completeness the proposed full-form comparison has the
opposite sign on the zero-sum subspace. Put
R_alpha(x,y)=(1+|x-y|)^(-alpha), alpha=log_2(1/q)>0.
It is positive semidefinite: its Laplace integral is a positive
mixture of exp(-t|x-y|), whose Fourier transform is nonnegative.
Off the diagonal J_q(x,y)>=|x-y|^(-alpha)>=R_alpha(x,y)
for distinct integer x,y. This pointwise inequality does not
give the same order for quadratic forms. Since J_q=1-K_q,
on every finite zero-sum coefficient vector v,

$$
\langle v,(J_q-R_\alpha)v\rangle
 =-\langle v,(K_q+R_\alpha)v\rangle\leq0.
$$

This rejects using that particular full-form comparison as a
positive lower correction. It does not exclude an arithmetic
estimate on the actual even/odd mixed block.

The phase identity holds for the signed and base-five controls as
well. The factor 2phi/a records the different dilation, but alone
gives no ternary coercive inequality. The depth structure or the
27/32 height margin must enter a further estimate. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|finite
evidence]] includes 144 numerical checks of (1) and its exact
sign and source-error witnesses. Those checks are diagnostics;
the displayed derivation proves (1). No finite quinary history
establishes divergence.
