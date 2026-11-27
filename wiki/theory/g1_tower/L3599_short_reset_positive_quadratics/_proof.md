---
name: theory/g1_tower/L3599_short_reset_positive_quadratics/_proof
desc: Primitive parity, the determinant-two content budget, exact convex root-class minima, and their composition with the short good reset selector.
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g1_tower/L3599_short_reset_positive_quadratics/_proof

The notation is that of [[theory/g1_tower/L3599_short_reset_positive_quadratics/_index|the
statement]]. Content is the positive gcd of the integer coefficients,
and the coefficient norm is their sum of absolute values. All affine
forms and original clocks refer to the same fixed bank M.

## Original affine forms and binary content

The prefix identity follows by induction from the complete reset
recurrence. Each g_i is a power of three. For i>=1, B_i is positive
and odd: B_1=A_0, and the recurrence adds an even term to an odd one.
Thus all four coefficients of U_i=aX+b and U_(i+1)=cX+d are positive
and odd, and both affine forms are primitive. Their determinant is

\[
\Delta_i=ad-bc
=\frac{2^{N_i}3^{S_i}A_i}{g_i g_{i+1}}>0.                 \tag{1}
\]

It is an integer and v2(Delta_i)=N_i. The two forms have no common
real root, so

\[
P_{i,B}=(B U_i+U_{i+1})^2+2U_i^2
\]

is strictly positive on the real line. Its leading coefficient is
positive, so its primitive part is a quadratic.

For even B, the leading coefficient (Ba+c)^2+2a^2 is odd. For odd B,
the leading and constant coefficients are two modulo four and the
linear coefficient is divisible by four. Hence the binary order of
the content is zero or one, respectively.

At the actual source, g_i divides m_i because g_i divides the prefix
identity and is odd. Set n_i=m_i/g_i, a positive odd integer. Then

\[
P_{i,B}(M)=2^{2N_i}
\left((B n_i+2^{K_i}n_{i+1})^2+2n_i^2\right).            \tag{2}
\]

Since K_i>=1, the bracket is odd for odd B and is two modulo four for
even B. After division by the full content this proves

\[
v_2(G_{i,B}(M))=
\begin{cases}2N_i+1,&B\text{ even},\\2N_i-1,&B\text{ odd}.
\end{cases}                                             \tag{3}
\]

In particular no selection of B conceals an actual integer root.

## Good-reset coordinates and the odd content

Suppose nu_i=v3(A_i)<D_i. In the recurrence for B_(i+1), the first
summand has ternary order at least D_i and the second has order nu_i.
Thus v3(B_(i+1))=nu_i and g_(i+1)=3^nu_i. With the definitions in
the statement, direct division gives

\[
U_{i+1}=R_i U_i+2^{N_i}C_i,\qquad
\Delta_i=2^{N_i}3^{\sigma_i}C_i.                         \tag{4}
\]

Here C_i is positive odd and prime to three. The cancellation

\[
P_{i,B}=((B+R_i)U_i+2^{N_i}C_i)^2+2U_i^2                \tag{5}
\]

is an identity of original-source polynomials, with no change of bank.

For a quadratic q=q_2 X^2+q_1 X+q_0 define its positive discriminant
quantity by delta(q)=4q_2 q_0-q_1^2. The displayed sum of squares gives

\[
\delta(P_{i,B})=8\Delta_i^2,
\qquad T_{i,B}^2\delta(G_{i,B})=8\Delta_i^2.              \tag{6}
\]

For every odd prime ell, integrality of delta(G) implies
v_ell(T)<=v_ell(Delta). Consequently the odd part of T has the form

\[
\operatorname{out}_2(T_{i,B})=3^{L_B}c_B,
\qquad 0\le L_B\le\sigma_i,\quad c_B\mid C_i.            \tag{7}
\]

No factorization of C_i, coprimality between its divisors and the chosen
root class, or boundedness of C_i is assumed.

## Exactly the ternary root classes

For L>0 with L<=sigma_i, primitivity of U_i and a=3^sigma_i imply
that b is a ternary unit. Both leading coefficients a,c are divisible
by 3^sigma_i. The leading and linear coefficients of P are therefore
divisible by 3^L. Its constant coefficient is

\[
(Bb+d)^2+2b^2.
\]

Thus 3^L divides its full polynomial content exactly when

\[
(B+d/b)^2\equiv-2\pmod {3^L}.                           \tag{8}
\]

There are two roots at L=1. At each further power of three, the digit
of a lift is uniquely determined because the derivative 2rho is a
ternary unit. Hence there are exactly two roots for each L>0. The L=0
condition is empty. Each root class intersects each parity class in
one progression modulo 2*3^L.

The constant and leading coefficients of P are positive. Therefore its
full coefficient norm is exactly

\[
\begin{aligned}
\|P_{i,B}\|_1
&=\max\{P_{i,B}(1),P_{i,B}(-1)\}\\
&=\max\{((a+b)B+c+d)^2+2(a+b)^2,\\
&\hspace{38mm}((a-b)B+c-d)^2+2(a-b)^2\}=H_i(B).          \tag{9}
\end{aligned}
\]

This is a convex function of B and tends to infinity as |B| does,
because a+b>0. Its restriction to any progression has a minimum.
It is exactly computable: expand a finite integer bracket until its
successive differences bracket zero, then binary-search the monotone
successive differences. This also covers a=b, when the second
quadratic in (9) is constant. Only integer comparisons are needed.

## The optimal primitive ratio

Write p for the parity of B. Binary content cancels between the source
valuation and the coefficient norm. Equations (3) and (7) give

\[
\frac{2^{v_2(G_{i,B}(M))}}{\|G_{i,B}\|_1}
=\frac{2^{2N_i+1-p}3^{L_B}c_B}{H_i(B)}.                 \tag{10}
\]

The actual B lies in one of the root/parity classes with L=L_B. Its
denominator is at least that class's minimum, and c_B<=C_i, so (10)
is at most C_i J_i. Conversely choose a class attaining J_i and an
integer minimizer in it. Its full ternary content is at least 3^L;
additional content only improves (10). This proves

\[
J_i\le E_i\le C_iJ_i.                                  \tag{11}
\]

The maximum defining E_i exists. Equation (3) gives only two possible
source valuations, (6) and the binary-content formula bound all content
by a fixed integer, and H_i(B) tends to infinity. Hence the positive
ratio tends to zero as |B| tends to infinity. In particular C_i=1
gives equality in (11), and the finite set of class minimizers includes
a global optimum over every integer B, even if a minimizer has more
content than the modulus used to locate it.

Ordinary integer evaluation and positivity finally give

\[
2^{v_2(G_{i,B}(M))}\le G_{i,B}(M)
\le M^2\|G_{i,B}\|_1,\qquad E_i\le M^2.                \tag{12}
\]

This uses the same positive integer M at every cutoff.

## Composition with the H1 selector

Use [[theory/g1_tower/L3598_short_reset_phase_mass/_index|L3598's
cofinal short good resets]] with epsilon=1/2. Their depths satisfy

\[
d_i+K_i<\tfrac12N_{i+1},\qquad N_{i+1}=N_i+K_i.
\]

Thus 2d_i+K_i<N_i. All quantities are integers, so (3) implies,
simultaneously for every B,

\[
v_2(G_{i,B}(M))-N_{i+1}
\ge N_i-K_i-1\ge2d_i.                                  \tag{13}
\]

H1 says that d_i tends to infinity along the enumerated pd anchors.
The excess in (13) therefore tends to infinity on these cutoffs.
Goodness also implies nu_i<D_i, so (4)-(11) apply there.

The diagonal cofinal sequence of L3598 has
K_i,D_i,log2(A_i)=o(N_(i+1)). Since
N_i/N_(i+1)=1-K_i/N_(i+1) tends to one, these are also o(N_i).
Moreover 1<=C_i<=A_i, giving log2(C_i)=o(N_i). Discarding a finite
initial portion ensures the same sequence satisfies the half-clock
condition used in (13). All uses of arithmetic concentration remain
within L3598's fixed-dimensional premise; no dimension-dependent
constant is made uniform.

## Scope of the remaining contradiction

An estimate making J_i unbounded on an H1 cofinal subsequence would
contradict (12). So would an unbounded E_i estimate retaining the full
extra content c_B. Neither estimate is proved here. In particular
growing excess source precision does not bound the coefficient norm.
The missing arithmetic estimate concerns how close the ternary root
classes in (8) come to the ordinary minimizing interval in (9).

Restricted universally to hypothetical positive integer H1 orbits, that
supplier is equivalent to L527: it gives a contradiction by (12), and
is vacuous if L527 holds. No strictness assertion is made. A reciprocal
representation requires its own full-pole clearing and image payment;
equations (11)-(12) instead use the direct polynomial norm as stated.

The negative-offset and multiplier-five controls do not inherit the H1
selector: its positive-bank/toll input and its positive concentration
margin, respectively, are absent. Local algebra alone does not exclude
their orbits. The source-seven guard 9(u-7)/4096 still vanishes at its
actual source u=7; these distinct positive polynomials do not change
that prescribed guard.
