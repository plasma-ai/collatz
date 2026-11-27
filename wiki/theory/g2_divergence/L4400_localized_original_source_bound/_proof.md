---
name: theory/g2_divergence/L4400_localized_original_source_bound/_proof
title: The fixed integer difference pays the localized source term
desc: An exact dyadic balance, its terminal term, and a summable Fourier bound for nonreturn to the original source.
tags: []
sources: []
created: 2026-10-26T12:24:10Z
updated: 2026-10-26T12:24:10Z
---

# The fixed integer difference pays the localized source term

The argument is author-recorded. All circle integrals below use normalized
measure. The nonreturn hypothesis is essential to this estimate.

## The integer and height bound

For the maps in the statement, positive integer inputs stay positive and

$$
T(x)+1\leq \frac a2(x+1),\qquad
x_h+1\leq(n+1)(a/2)^h.
$$

Since x_h-n is a nonzero ordinary integer, its valuation
v_h=v_2(x_h-n) is finite and satisfies

$$
v_h\leq\log_2|x_h-n|
\leq1+\log_2(n+1)+h\log_2(a/2).                 \tag{1}
$$

The second inequality follows, for example, by bounding the absolute
difference by x_h+n and then by 2(n+1)(a/2)^h. It is a bound involving the
same original n for every h, not a comparison with changing sources.

Writing s=rho*exp(i*theta) and expanding U_q gives, for finite M,

$$
S_{\eta,M}(\rho)
=2\mathop{\rm Re}\sum_{h\geq1}\rho^h\widehat\eta(-h)
       \sum_{q=1}^{\min(M,v_h)}\rho^{2(q-1)}.     \tag{2}
$$

For fixed rho<1 the exchange with the time integral is justified by
geometric absolute convergence. The inner sum is at most v_h. Equation
(1) therefore gives the asserted bound, uniformly in M and rho. Smoothness
implies that the Fourier coefficients of eta decay faster than h^{-3};
the majorant in the statement is finite. Dominated convergence in (2)
allows M to tend to infinity and proves the same bound there. In
particular it is at most C_eta*(1+log(n+1)) for fixed a and eta.

## Where the term enters the quadratic transfer equation

This section records the exact identity to which the bound applies. It
also locates what the bound does not estimate. Put

$$
F(s,u)=\sum_{t\geq0}s^t u^{x_t},\qquad
f_{q,r}(s)=\sum_{t:x_t\equiv r\pmod{2^q}}s^t,
\qquad E_q(s)=\sum_{r=0}^{2^q-1}|f_{q,r}(s)|^2.
$$

For |s|<1 the series is absolutely convergent even at |u|=1. Finite
root orthogonality identifies E_q with the mean of |F(s,u)|^2 over
the 2^q-th roots of unity. Let L u^m=u^{T(m)} and set

$$
r_k=a^{-1}(2k-c)\pmod{2^{q+1}},\qquad
C_q(s)=\sum_{k=0}^{2^q-1}
     f_{q+1,2k}(s)\overline{f_{q+1,r_k}(s)}.
$$

The two residue preimages of k under T are 2k and the odd residue r_k.
Thus, with the same normalized root norm,

$$
\|LF\|_q^2=E_{q+1}+2\mathop{\rm Re}C_q.          \tag{3}
$$

This is also valid for any absolutely summable series of integer
monomials. The source equation F=u^n+sLF, with the forcing retained,
now gives

$$
E_q=1+\rho^2E_{q+1}+2\rho^2\mathop{\rm Re}C_q
                          +2\mathop{\rm Re}(sU_q). \tag{4}
$$

Iteration through M levels gives exactly

$$
E_1=\sum_{j=0}^{M-1}\rho^{2j}+\rho^{2M}E_{M+1}
 +\sum_{q=1}^{M}\rho^{2(q-1)}
       \bigl(2\rho^2\mathop{\rm Re}C_q
                    +2\mathop{\rm Re}(sU_q)\bigr). \tag{5}
$$

No finite endpoint energy has been dropped. Since E_q<=(1-rho)^{-2},
the terminal term tends to zero at fixed rho<1. Also
|C_q|<=E_{q+1}/2 and |U_q|<=(1-rho)^{-1}, which justify the convergent
level sum. Hence

$$
E_1=\frac1{1-\rho^2}+
 \sum_{q\geq1}\rho^{2(q-1)}
       \bigl(2\rho^2\mathop{\rm Re}C_q
                    +2\mathop{\rm Re}(sU_q)\bigr). \tag{6}
$$

Equations (3)-(6) hold without nonreturn, including on cycles. Only the
uniform bound for their localized source term uses (1).

## Scope and controls

For a periodic source some x_h-n vanish, so v_h is infinite and (1) is
inapplicable. The identity still permits the positive 3x-1 cycles and
the 3x+1 cycle 1,2. Repeated-source terms must then remain in (6).
The corresponding nonreturn estimate for 5x+1 replaces log_2(3/2) by
log_2(5/2). This general estimate alone cannot distinguish the ternary
target. Finite quinary checks establish no divergent quinary orbit.

The mixed term in (3) has no unrestricted favorable sign: T(1)=T(4)=2
for 3x+1, so u+u^4 and u-u^4 have input circle norm squared 2 and image
norm squared 4 and 0. Both input exponents have depth at most one. These
are tests of a general quadratic inequality, not hypothetical divergent
orbit resolvents. The original-source bound leaves the required signed
cancellation of C_q open.
