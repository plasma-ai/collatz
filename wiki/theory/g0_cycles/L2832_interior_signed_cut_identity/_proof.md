---
name: theory/g0_cycles/L2832_interior_signed_cut_identity/_proof
desc: "Summation by parts on the actual antiperiodic source and the full cleared modulus."
tags: []
sources: []
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T10:00:13Z
---

# theory/g0_cycles/L2832_interior_signed_cut_identity/_proof

***

The height relation $h_{i+1}-h_i=w_{i+t}-w_i$ and
$h_t=-h_0$ give the normalized recurrences

$$
2^{\alpha_i}P_{i+1}=3P_i+d2^{\ell_i},\qquad
2^{\alpha_i}Q_{i+1}=3Q_i+d2^{r_i}.
$$

They also give $\sum_i\alpha_i=a$, $P_t=Q_0$, $Q_t=P_0$, and
$U_t=-U_0$. Positivity of the normalized letters follows directly:
when $h_i,h_{i+1}$ have the same sign, the letter is one of
$w_i,w_{i+t}$; on a sign crossing it is a positive integer between them.
Subtracting the recurrences and multiplying by $c_i$ yields

$$
d c_i(2^{r_i}-2^{\ell_i})=C_iU_i-C_{i+1}U_{i+1}.
$$

For $i<t$ the definition of $\lambda_i$ gives
$2^{q_i}=2^{\ell_i}+\lambda_i(2^{r_i}-2^{\ell_i})$.
At zero height both sides are one. The artificially chosen
$\lambda_t=1-\lambda_0$ is compatible with periodic forcing because
the boundary heights exchange at the source seam. It is harmless when
$H_0=0$, where the interpolation denominator is zero.

Unrolling the first recurrence gives

$$
dN(\ell)=2^aQ_0-3^tP_0=DP_0-2^aU_0.
$$

Set $W=\sum_{j=1}^t(\lambda_j-\lambda_{j-1})C_jU_j$.
Summing the preceding difference identity with weights $\lambda_i$
gives the discrete integration-by-parts formula

$$
d\bigl(N(q)-N(\ell)\bigr)
=\lambda_0C_0U_0-\lambda_tC_tU_t+W.
$$

Using $C_0=3^t$, $C_t=2^a$, $U_t=-U_0$ and
$\lambda_t=1-\lambda_0$, the endpoint terms combine to

$$
dN(q)=D(P_0-\lambda_0U_0)+W.
$$

Each nonzero interpolation denominator is, up to sign,
$2^{H_i}-1$, because one of $\ell_i,r_i$ is zero. Therefore $K$
clears every $\lambda_i$. Ordinary source integrality makes every
$P_i,Q_i,U_i$ integral, so $K(P_0-\lambda_0U_0)$ and $KW$ are
integers. Their combined integer value is exactly $KdN(q)$.
Consequently it is divisible by $KD$ exactly when $D\mid dN(q)$.
Reducing only modulo $D$ can lose information when $\gcd(K,D)>1$.
For example, the forcing-1753 word
$(1,1,1,1,1,1,1,4,1,3,1,4)$ is an ordinary cycle starting at
2599. Its strip has $D=295$, $K=15$, and the legal periodic path
with initial heights $(1,2,0,0,0,1)$ has $N=4366=59\cdot74$.
Since $\gcd(1753,295)=1$, this is not an ordinary target. But
$KdN$ is divisible by $D$. The complete direct trajectory and path
check is part of the retained evidence.

This last predicate is the target-integrality test. Its representation
as cut weights is exact, but the identity does not imply that any legal
periodic $q$ passes it. In particular it does not assert a fixed point
of the source half-swap.

The target interpretation uses
[[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123's exact consumer]]:
the target letters sum to $a$ and obey $2^{q_0}\rho(v)=N(q)$;
$D\mid dN(q)$ is equivalent to a positive ordinary literal target.
Its hypotheses hold for the source normalization: $\alpha$ is
positive, and $\beta_i=\alpha_i+H_{i+1}-H_i$ is the other
positive normalized letter word. This use supplies the ordinary
target meaning, not its existence.
