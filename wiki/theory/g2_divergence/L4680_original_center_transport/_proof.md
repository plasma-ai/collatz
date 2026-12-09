---
name: theory/g2_divergence/L4680_original_center_transport/_proof
title: Exact original-center transport and the joint height identity proof
desc: Actual parity words retain the full ternary cancellation, binary contact quotient and whole-word sign surplus.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-12-09T08:21:53Z
---

# Exact original-center transport and the joint height identity proof

***

Write the unshifted affine data of the actual input as

$$
x_s=\frac{3^{k_s}n+A_s}{2^s},\qquad
A_{s+1}=3^{\epsilon_s}A_s+\epsilon_s2^s,\qquad
P_s=3^{k_s}/2^s,\qquad \beta_s=A_s/3^{k_s}.
$$

Here $\epsilon_s$ is the actual parity, $A_0=0$, and $k_0=0$.
The $\beta_s$ are nondecreasing: an odd step adds $1/(3P_s)$ and
an even step leaves them fixed. Congruence of odd-denominator rationals
modulo $2^L$ means that their difference has 2-adic valuation at least
$L$. The parity-cylinder bijection follows inductively from the
invertible odd multiplier at each division by two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus such congruence
with $n$ supplies its first $L$ actual parities, but not the parity at cut $L$.

## Primitive pullback and contact

The raw pullback is

$$
\zeta=-\frac{2^tu+A_tv}{3^kv}.
$$

Since $(u,v)=1$ and $v$ is odd, the raw numerator is coprime to $v$.
The only possible common factor with the raw denominator is a power of
three. If $3\mid v$, the numerator is not divisible by three. Otherwise
the identity

$$
2^tu+A_tv=2^t(x_tv+u)-3^knv
$$

shows that the cancelled power is exactly
$c=\min(k,v_3(x_tv+u))$. Dividing by $3^c$ gives the claimed primitive
$U,V$. Binary contact and oddness of three show that

$$
h=\frac{x_tv+u}{2^K3^c}\in\mathbb Z_{>0},\qquad
nV+U=2^{t+K}h.
$$

In particular, neither the odd denominator nor a cancelled ternary
factor can be omitted from the original charge.

## All sign guards and the joint identity

The image of $-U/V$ at cut $s$ is $P_s(\beta_s-U/V)$. Hence all
images through $t+K$ are negative exactly when
$U>\beta_{t+K}V$. In local coordinates this is $u>\rho v$, where
$\rho=P_t(\beta_{t+K}-\beta_t)$. For any $U,V$,

$$
(n+\beta)(U+V)-(1+\beta)(nV+U)
=(n-1)(U-\beta V).
$$

Set $\beta=\beta_{t+K}$ and substitute
$U-\beta V=2^t(u-\rho v)/3^c$. This gives exactly the displayed
joint identity in the statement. Its surplus is nonnegative, so the
strict budget $U+V<2CM$ forces $h=1$.

For $h=1$ put $N=2^K3^c$. Necessarily $u=N-x_tv$, and the sign
guard is $v<N/(x_t+\rho)$. Primitivity says $v$ is odd and, when
$c>0$, not divisible by three; these conditions suffice since
$\gcd(u,v)=\gcd(N,v)$. They also give the specified exact cancelled
power. The heights are

$$
u+v=N-(x_t-1)v,\qquad U+V=M-(n-1)3^{k-c}v.
$$

Both decrease with $v$, weakly in the indicated cases $x_t=1$ or
$n=1$. The largest permitted $v$ therefore minimizes both at fixed
$c$. If that value fails the strict original budget, every smaller
$v$ fails it too. Taking the best over $0\le c\le k$ proves the
finite decision rule, with an empty candidate set allowed.

## Actual output compensation

For a second fixed positive integer $m$, retain its shifted deposit
$y_t+1=(3^\ell(m+1)+E_t)/2^t$. For any $a_0>0$ set
$a_t=a_0P_m(t)/P_n(t)$ and $q_t=x_t-(y_t+1)/a_t$.
Then $q_0=n-(m+1)/a_0$ and the exact center corresponding to the
original shadow is

$$
\chi_t=\zeta_t+\frac{E_t}{a_0 3^\ell},\qquad
q_0-\chi_t=\frac{q_t-\xi_t}{P_n(t)}.
$$

A negative local center therefore need not have a negative compensated
pullback. The output deposit must remain in any two-source estimate.

For two cuts $i<j$, put $r=t_j-t_i$, $w=k_j-k_i$, and
$A_{ij}=(A_j-3^wA_i)/2^{t_i}$. Their primitive local centers satisfy

$$
B_{ij}=3^wu_iv_j-2^ru_jv_i-A_{ij}v_iv_j,\qquad
\zeta_j-\zeta_i=\frac{2^{t_i}B_{ij}}{3^{k_j}v_iv_j}.
$$

If the matched end precisions satisfy $t_j+K_j\ge t_i+K_i$, a
nonzero $B_{ij}$ has $v_2(B_{ij})\ge K_i$; this follows by subtracting
the two original congruences. Zero is possible. No absolute-value
estimate or favorable real sign follows from this divisibility.

All formulas retain the same positive originals. Auxiliary negative
rationals are comparison devices, never substitute sources. The pure
affine and height arguments also have control-map versions and by
themselves exclude no signed or quinary cycle.
