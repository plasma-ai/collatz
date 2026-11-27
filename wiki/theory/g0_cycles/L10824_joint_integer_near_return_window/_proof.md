---
name: theory/g0_cycles/L10824_joint_integer_near_return_window/_proof
desc: "Exact prefix cylinders, positivity half-lines and terminal lattice spacing."
tags: []
sources: []
created: 2026-10-29T11:00:00Z
updated: 2026-10-29T11:15:22Z
---

# theory/g0_cycles/L10824_joint_integer_near_return_window/_proof

Use the statement's notation. Formal composition along a prefix gives

\[
 y_j=\frac{3^jz+c\rho_j}{2^{a_j}},\qquad
 2^a(y_k-z)=c\rho-Dz.                               \tag{1}
\]

The whole word is followed with every exponent exact if and only if

\[
 3^kz+c\rho\equiv2^a\pmod{2^{a+1}},
 \quad\text{equivalently } z\equiv cr\pmod M.        \tag{2}
\]

For necessity, the terminal state is odd. For sufficiency, reducing the
terminal numerator modulo 2^(a_j) shows that each prefix numerator is
divisible by 2^(a_j): all later forcing terms have that power of two,
and the remaining factor of three is a unit. The next prefix's
integrality and f_j>=1 force y_j odd from
3y_j+c=2^(f_j)y_(j+1); (2) makes the last state odd too. Thus each
valuation is exactly the declared exponent. This also proves the
criterion for any odd starting integer before imposing positivity.

On z=alpha+beta*t, (2) is one linear congruence. It has no solution
unless g divides cr-alpha; otherwise it is exactly t=tau+L*n with
the L and tau in the statement. Equation (1) gives

\[
 |y_k-z|<2c\quad\Longleftrightarrow\quad
 \frac{c\rho-D\alpha-cM}{D\beta}<t<
 \frac{c\rho-D\alpha+cM}{D\beta}.                   \tag{3}
\]

Each y_j>c gives precisely its stated lower bound on t. Intersecting
these open intervals proves the set description. The possible n are
strictly greater than (lo-tau)/L and strictly less than (hi-tau)/L;
the floor/ceiling count follows, including integral endpoints and the
empty-interval case.

At c=1 the two endpoints are odd integers, so their difference is even.
Absolute difference below two is therefore zero. The literal positive
path closes, and every state exceeds one by hypothesis. This uses one
actual integer path, not a rational word or a density statement.

Two equivalent forms expose the remaining selection obligation. Put
s=(3^k r+rho)/2^a and h=(s-r)/2, both integers. Every prefix-admitted
seed is z=cr+Mq, with endpoint error

\[
 y_k-z=2(ch-Dq),\qquad |ch-Dq|<c.                    \tag{4}
\]

Alternatively prescribe the half-error v=(y_k-z)/2. Then

\[
 Dz=c\rho-Mv,\quad
 v\equiv c\rho M^{-1}\pmod D,\quad |v|<c.           \tag{5}
\]

At c=1, (5) requires v=0, hence the full D|rho. It does not produce
this divisibility. More generally every actual endpoint error belongs
to 2 gcd(c,D) times the integers, since (1) supplies gcd(c,D) and
odd endpoints supply the factor two.

For the retained c=14303 example, the literal word
(2,1,1,2,2,2,2,2,3,1,2,1,1,1,1) begins at 1010135 and ends at
1013911. It has D=2428309, rho=175926077, M=33554432,
r=2944265, h=−213069, q=−1255 and ch-Dq=1888. All states exceed c,
but the endpoints differ by 3776. Its ordinary window is empty:
the two integers nearest h/D both fail |h-Dq|<1. Native near returns
are therefore not ordinary closed targets. The signed and multiplier-five
controls remain outside the positive unit-three consumer's hypotheses.
