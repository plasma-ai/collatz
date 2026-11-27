---
name: theory/g2_divergence/L4530_guarded_tenth_delay_source/_proof
title: "An extra-odd original-source construction"
desc: "An exact 39-step word and a strict rational slope bound prove the guarded source family."
tags: []
sources: []
created: 2026-10-27T11:45:00Z
updated: 2026-10-27T11:45:00Z
---

# An extra-odd original-source construction

***

The binary condition is exactly the literal prefix
$111110(110)^3 11$. It gives $d(n)=5$ and

\[
y=B(T^9n)=\frac{37179n-677}{16384}>0.
\]

Let $w=111111111011111000100011010001011110010$.
It has length 39, odd count 24, and begins with nine ones followed
by zero. Compose its affine branches and solve $T_w(m)=y$.
The resulting identity is

\[
m=an+b,
\qquad a=\frac{570425344}{129140163},
\qquad b=-\frac{490489795}{129140163}.
\tag{1}
\]

The denominator is $3^{17}$. Its coprime numerator gives exactly
the ternary guard in the statement. Together with the binary
condition it describes

\[
n=2352903011743+16926659444736j,\qquad j\ge0.
\]

In particular $m$ is positive. Integrality of $m$ and $y$ in
$3^{24}m+C(w)=2^{39}y$ fixes $m$ modulo $2^{39}$ to the
unique parity residue of $w$. Thus all 39 branches are literal;
they stay positive, and $d(m)=9$.

Since $b+1<a$, for every permitted $n$,

\[
0<\frac{m+1}{n+1}<a,\qquad
\frac{J(m)}{J(n)}
 =2^{-32}\left(\frac{m+1}{n+1}\right)^9
 <2^{-32}a^9<\frac1{6000}.
\]

The last inequality is the exact integer comparison
$6000\cdot570425344^9<2^{32}\cdot129140163^9$.
The evidence independently composes $w$, checks the joint residue,
and replays several positive lifts.

At the displayed tenth-delay input, after this 39-step word append
eight copies of $110$ and then $011$. These are the B-output
words along the remaining depth-two returns and their transition to
depth three. The resulting 66-step literal word reaches
$B(T^{36}n)$. Its odd count is 42, exceeding the original
allowance 25 by 17. The source is the same ordinary $m$ at
both endpoints; no later price is charged to a different original
minimum.

Under the stated entire D23 future,
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_proof|L4500's companion theorem]]
makes the orbit from $y$ divergent with bounded depth. Adjoining
the literal finite prefix gives the same divergence and H2 properties
for $m$. A finite replay alone does not establish that premise.

On the signed control B fixes $5,7,10$; on the quinary control
its relevant slope is negative. No source construction for either
control is asserted. The integer ternary guard and literal positive
orbit, rather than the real slope alone, are indispensable here.
