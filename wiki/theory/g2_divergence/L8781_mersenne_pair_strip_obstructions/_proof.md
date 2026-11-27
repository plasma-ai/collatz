---
name: theory/g2_divergence/L8781_mersenne_pair_strip_obstructions/_proof
title: "Unbounded residuals in literal Mersenne exponent comparisons: argument"
desc: "Author-recorded argument with literal integer scope, dependency roles and controls."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:07:56Z
---

# Unbounded residuals in literal Mersenne exponent comparisons: argument

***

For the actual same-clock comparison write
$X_t+1=A_t(Y_t+1)+C_t$, $A_t=3^{k_t}$. For parity pairs $11,00,10,01$
respectively, the updates are

$$
(A,C)\mapsto(A,3C/2),\quad(A,(C+1-A)/2),\quad
(3A,3(C-A)/2),\quad(A/3,(C+1)/2).
$$

These identities determine $(A,C)$ from the finite paired parity word and
its initial value $(9,0)$.

The negative integer pair $X=-118,Y=-14$ has $X+1=9(Y+1)$.
The first coordinate reaches the fixed point $-1$ after ten steps;
the second reaches the cycle $-7,-10,-5$. Thereafter $k$ increases
unboundedly, with asymptotic increment $1/3$ per step, and
$C=-3^k(Y+1)$ is unbounded. At time 120,

$$X=-1,\quad Y=-5,\quad k=35,\quad C=4\cdot3^{35}=200126180395998828.$$

For $L\geq3$, the order of three modulo $2^L$ is $2^{L-2}$, and its
odd powers are exactly the classes $3\pmod8$. The identity
$v_2(3^{2^j}-1)=j+2$ for $j\geq1$, proved by factoring successive
differences of squares, establishes this. Since $Y+1=-13\equiv3\pmod8$,
there is a positive odd exponent $e$ with $3^e\equiv Y+1\pmod{2^L}$.
Then the positive ordinary endpoints $3^e-1$ and $3^{e+2}-1$ reproduce
the first $L$ parities of $Y$ and $X$. Their residual starts at the same
$(9,0)$, so all residuals through that horizon are identical. Unbounded
negative-pair residuals therefore give finite positive witnesses for every
proposed bound. For $L=120$, one exact exponent is
$287532951336997808024402350661134917$; for $L=12$, the exponent 581
can be expanded and replayed directly.

For the bounded-envelope control take $X=-406,Y=-46$. The coordinates
enter the negative five and seventeen cycles, with odd densities $2/3$
and $7/11$. Thus $k$ increases by one every 33 synchronized steps after
their transients. Both cycles have bounded depths, hence bounded complete
envelopes, while the residual is unbounded. At time 660,

$$X=-7,\quad Y=-136,\quad k=17,\quad C=17433921999.$$

The same lifting argument gives positive realizers of each finite paired
prefix; the twelve-step exponent is 269. It does not give one positive
realizer of their infinite future or certify complete envelopes for the
changing positive lifts.

**Scope and controls.** The positive conclusion quantifies over different
ordinary exponents and finite horizons, not one divergent orbit. Reflection
identifies the negative cycles with native signed-three cycles and explains
why an H2-only strip argument is insufficient. The positive-five map has
different recurrences; nothing here excludes its orbits. No external
theorem or unproved control divergence is consumed.
