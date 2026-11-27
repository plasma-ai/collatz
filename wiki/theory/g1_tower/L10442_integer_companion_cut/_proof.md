---
name: theory/g1_tower/L10442_integer_companion_cut/_proof
title: Proof of the paid integer companion
desc: A rational negative trajectory becomes integral at an exact cut; distinct odd states bound its remaining multiplicative correction.
created: 2026-10-28T15:31:21Z
updated: 2026-10-28T15:31:21Z
---

# Proof of the paid integer companion

Use the negative-map coordinate with branches $3y/2$ and $(y-1)/2$.
Starting at $y_0=S/3^o$ sends it to zero after $w$. The prescribed
parities are valid in the ring of rationals with odd denominator. Indeed,
backward branches from zero are uniquely $2y/3$ at an odd letter and
$2y+1$ at an even letter. They give the required even/odd parity of
$y+1$ at each step. Every intermediate $y$ before the last letter is
positive: the last inverse even step gives $1$, and both inverse branches
preserve strict positivity. Thus no earlier state is zero.

Put $z=y+1$. Its branches become $(3z-1)/2$ and $z/2$.
If $e\geq o$, the starting $z=3^{e-o}C+1$ is an ordinary positive
integer. If $e<o$, put $r=o-e$ and cut just after its $r$-th odd
letter, at length $j$. The affine formula for the prefix gives

$$
y_j=(C-B)/2^j,\qquad B=\operatorname{Car}(w[0:j]).
$$

Every intermediate coordinate is 2-integral, and at this cut its only
possible denominator is a power of two. It is therefore an ordinary
integer. Positivity gives $C-B\geq2^j$. The suffix starts at
$z_j=1+(C-B)/2^j=H/2^j\geq2$ and contains exactly $e$ odd steps.
This proves all the cut and divisibility assertions.

Each resulting integer trajectory first reaches $1$ at its end. No state
before that hit repeats, since the map is deterministic and a repetition
would trap the orbit away from $1$. Its $\ell$ odd states are consequently
distinct odd integers at least $3$. In increasing order write them as
$z_a\geq2a+1$, $1\leq a\leq\ell$. Let

$$
P=\prod_{a=1}^{\ell}\left(1-\frac1{3z_a}\right),
\qquad \Lambda=-\log_2 P.
$$

Multiplication along the integer suffix gives

$$
2^G=3^o(3^{e-o}C+1)P\quad(e\geq o),\qquad
2^G=3^e H P\quad(e<o).                              \tag{1}
$$

Comparing with $S=3^eC$ proves $\log_2S-G=T+\Lambda$.
Using $-\ln(1-v)\leq v/(1-v)$ and a decreasing-integrand bound,

$$
0\leq\Lambda
\leq\frac1{\ln2}\sum_{a=1}^{\ell}\frac1{6a+2}
\leq\frac1{\ln2}\int_0^{\ell}\frac{dt}{6t+2}
=\frac16\log_2(3\ell+1).                           \tag{2}
$$

For $e\geq o$, $-1\leq T<0$, which proves the strict sixth-power
bound. For $e<o$, $H=C+2^j-B<2C$, so $T>-1$, and (1)--(2) prove
$(3^eH)^6\leq(3e+1)2^{6G}$. Equality is possible when $e=0$.

The prefix price cannot be dropped. For $w=0\,1^r\,0$,

$$
S=C=3^r+2^{r+1},\quad e=0,\quad j=r+1,\quad
B=3^r,\quad H=2^{r+2},\quad\Lambda=0.
$$

Thus $T=\log_2((3^r+2^{r+1})/2^{r+2})$ grows linearly in $r$.
This is an explicit counterexample to extending the integer-start upper
bound to all carries without the paid prefix.

For a primitive unit carry $C=1$, the cut case is impossible, since it
would require $C\geq B+2^j>1$. Hence every such complete carry has
$e\geq o$ and comes from the terminating integer companion
$3^{e-o}+1$. This does not force a short raw word: removing a large
ternary power can leave primitive coefficient one. In contrast, the two
raw lower bounds force an unnormalized carry $S=1$ to have $G=1,o=0$.

For the multiplier-five control, the identical construction gives
$z\mapsto(5z-3)/2$ at odd $z$. More generally an odd multiplier
$q\geq3$ yields $(qz-(q-2))/2$, with correction at most
$((q-2)/(2q))\log_2(q\ell+1)$, whenever the same power-of-$q$
factorization and cut are used. The bound follows by replacing the summand
in (2) by $(q-2)/(2qa+2)$. It does not identify this companion with the
native negative-offset map for multiplier five.
