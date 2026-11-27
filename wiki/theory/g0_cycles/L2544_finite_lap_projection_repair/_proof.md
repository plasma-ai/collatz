---
name: theory/g0_cycles/L2544_finite_lap_projection_repair/_proof
desc: "A rational split across one lap moves the formal slope through an interval; a dyadic grid and one congruence select a closed dyadic projection."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2544_finite_lap_projection_repair/_proof

All standing here is author-recorded. Use the notation of the
[_index.md](_index.md). Phase subscripts are extended periodically.
The closed denominators q and r are odd and divide the odd integer |D|.

## Lap reduction and necessity

For a finite nonnegative family beta,

$$
2^{S(j-t-nK)}=2^{-nA}2^{S(j-t)},\qquad
x_{j-t-nK}=x_{j-t}.
$$

Thus every window and actual weighted source sum depends only on
$B_t=\sum_n\beta_{t+nK}2^{-nA}$. The crossing correction in
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|L2542's source identity]]
depends only on the target labels, so it too is unchanged. This also
extends that identity from one-lap to arbitrary finite shift support.
Equivalently, reduce the source sum first and apply the one-lap identity;
no infinite rearrangement is needed.

The formal slope need not be invariant: moving an atom from t to t+K
and multiplying its weight by $2^A$ multiplies its contribution to
$\sum_s\beta_s m^{-s}$ by $R=2^A/m^K\ne1$.

If alpha and gamma are dyadic and $y_k=\alpha x_0+\gamma$, then
$q y_k=\alpha(qx_0)+q\gamma$ is dyadic. It also has odd reduced
denominator. Hence it is an integer, proving $r\mid q$.

## An interval of slopes with the same actual target

Suppose $r\mid q$. Let k denote -c_0 modulo K. Choose t with B_t>0 and set

$$
\alpha_0=\frac{\sum_s B_s m^{-s}}{U_0},\qquad
\delta=\frac{B_t m^{-t}(R-1)}{U_0}.
$$

The number delta is nonzero, and both alpha_0 and alpha_0+delta
are positive. For $0<\theta<1$, replace the atom at t by

$$
\beta_t=(1-\theta)B_t,\qquad
\beta_{t+K}=\theta 2^A B_t,
$$

leaving every other nonzero entry at its original shift. The lap
reduction is still B, and the formal slope becomes
$\alpha_0+\theta\delta$. This ranges through the open interval
between the two positive endpoints, whether R is above or below one.

Write $x_0=N_x/q$ and $y_k=N_y/q$. The integers N_x,N_y exist
because q is the source denominator and r divides q, and
$\gcd(N_x,q)=1$. Choose a power of two L such that
$L|\delta|>2q$. In the interval between $L\alpha_0$ and
$L(\alpha_0+\delta)$ choose an integer a satisfying

$$
aN_x\equiv LN_y\pmod q.
$$

The congruence specifies one residue class modulo q, whose spacing is
q, while the open interval has length greater than 2q. Therefore such
an a exists, including q=1. Set

$$
\alpha=\frac aL,\qquad
\gamma=\frac{LN_y-aN_x}{Lq},\qquad
\theta=\frac{\alpha-\alpha_0}{\delta}.
$$

Both affine coefficients are dyadic, theta is rational and strictly
between zero and one, and $\alpha x_0+\gamma=y_k$. The construction
adds exactly one positive atom; zero residues may remain absent.

## Every incident equation and the return

Put $f_i=v_{k+i}$. Propagate

$$
\alpha_{i+1}=\alpha_i2^{w_i-f_i},\qquad
\gamma_{i+1}=\frac{m\gamma_i+b(1-\alpha_i)}{2^{f_i}}.
$$

These are dyadic whenever the current pair is dyadic. Substitution
gives both affine coefficient identities in
$F_{f_i}h_i=h_{i+1}F_{w_i}$, where
$F_a(z)=(mz+b)/2^a$ and $h_i(z)=\alpha_i z+\gamma_i$.
The initial equality of actual values propagates to
$h_i(x_i)=y_{k+i}$. Equal total exponents give
$\alpha_K=\alpha$, the selected initial slope.
Since both literal words close, equality of actual values at step K
then gives $\gamma_K=\gamma$. Thus the full affine state closes.

The target word, target denominator and original primitive rank were
fixed throughout. The theorem repairs a formal projection precisely
when actual conductor containment already holds. It neither obtains
that containment from arithmetic reach nor selects a smaller target.
