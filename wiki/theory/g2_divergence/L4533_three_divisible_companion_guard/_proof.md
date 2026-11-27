---
name: theory/g2_divergence/L4533_three_divisible_companion_guard/_proof
title: "A paid depth-eight source with a three-divisible original guard"
desc: "Exact word composition proves the affine source, original ternary condition and height gain."
tags: []
sources: []
created: 2026-10-27T12:35:00Z
updated: 2026-10-27T12:35:00Z
---

# A paid depth-eight source with a three-divisible original guard

***

The binary class $n=15775\pmod{2^{14}}$ has literal prefix
$11111011011011$. It gives $d(n)=5$ and

\[
y=B(T^9n)=\frac{37179n-677}{16384}.
\tag{1}
\]

For $w=1111111100001001110010$, exact branch composition gives

\[
T_w(z)=\frac{3^{13}z+4780243}{2^{22}}.
\]

Solving $T_w(m)=y$ gives

\[
m=\frac{4352n-2265}{729},\qquad
m+1=\frac{256(17n-6)}{729}.
\tag{2}
\]

The ternary guard in (2) is exactly

\[
17n-6=0\pmod{729},\qquad n=129\pmod{729}.
\]

The inverse of $17$ modulo $729$ is $386$. The Chinese remainder
theorem gives the full original family

\[
n=10321311+11943936j,\qquad
m=61616383+71303168j,\qquad j\ge0.
\tag{3}
\]

In particular $m$ is positive. The first member replays $w$ literally,
as checked by the exact evidence. The source increment in (3) is
$17\cdot2^{22}$, so every member has the same first 22 parities.
Equation (1) and the affine identity then prove the endpoint for the
entire family. Alternatively, since the numerator multiplier $3^{13}$
is odd, integrality of the displayed endpoint forces the unique
binary cylinder of $w$.

Since $n$ is odd, $(17n-6)/729$ is an odd integer. Thus $d(m)=8$,
and

\[
\frac{u(m)}{u(n)}
=\frac{32(17n-6)}{729(n+1)}<\frac{544}{729}<1.
\]

Consequently

\[
\frac{J(m)}{J(n)}
<8\left(\frac{544}{729}\right)^9<\frac{23}{40}.
\tag{4}
\]

The same inequality remains strict if the exponent nine is increased.
The source's first eight odd steps reach $153n-55$. This is an
expensive intermediate state; no bound on intermediate height was
used to obtain the final original-source price.

If the entire input future from $T^9n$ is D23, the literal B output
is divergent with bounded depth by
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500]].
The finite word $w$ then transfers divergence and H2 to $m$.
The ordinary finite representative in (3) is not asserted to have
that entire future or to be a minimum of any counterexample set.

For the signed control, changing $+1$ to $-1$ changes the word's
affine carry from $4780243$ to $-4780243$. The first positive
representative therefore no longer has the stated integral endpoint
under that word; its signed trajectory is not the claimed literal
word. Independently B fixes the positive signed cycle $5,7,10$.
For $5x+1$, B's leading coefficient on the relevant phases is
negative, so it supplies no positive divergent companion. The
shared evidence checks these controls and the literal ordinary
integer construction directly.
