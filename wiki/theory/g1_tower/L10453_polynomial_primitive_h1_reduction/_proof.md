---
name: theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_proof
title: Growing ternary content with full positional H1
desc: Exact cube factorization, anchor comparisons and coefficient estimates prove the formal counterword and its persistent polynomial reduction.
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# Growing ternary content with full positional H1

Use the word in [[theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_index|L10453]].
The depth of an odd position is the number of consecutive odd letters
beginning there; the depth of an even position is zero. A time is pd if
its score $3d(t)-2t$ is at least every later score.

Put $a_i=\lfloor\log_3(i+1)\rfloor$. Factoring a cube gives

$$
v_3(4^{3^a}-1)=a+1\quad(a\geq0).
$$

Indeed the base is $4-1=3$. If $X\equiv1\pmod3$, then
$X^2+X+1=3(1+3b+3b^2)$ for $X=1+3b$, of exact valuation one.
The induction follows from $X^3-1=(X-1)(X^2+X+1)$.
Binary factors are ternary units, so
$v_3(c_{S_i})=a_i+1$. Only $i=0,1$ have $a_i=0$.
Their coefficients are $3$ and $12$, and $S_1=25$; hence
$(F/3)\bmod3=1+z^{25}$.

More generally these valuations tend to infinity. After any finite exit
cut, all later coefficients only have their binary exponents shifted by
a constant, which does not change their ternary valuations. Their minimum
valuation occurs at finitely many coefficients. Dividing by that common
power of three therefore leaves a nonzero polynomial modulo three.

For positional H1 let $t_i$ be the start of odd run $i$ and
$B_i=3d_i-2t_i$. Directly,

$$
B_{i+1}-B_i=3(2i+9)-2(d_i+r_i)<0,
\qquad 3d_{i+1}>2r_i.
$$

For the first inequality it suffices to use $d_i=(i+4)^2$ and
$r_i\geq2$; for the second use $r_i\leq2(i+1)$.
Every even point is covered strictly by the next anchor. At an odd
position $s$ steps into run $i$ the score is $B_i-5s$, and all later
anchor scores decrease. It is pd exactly when

$$
0\leq s<d_i,\qquad
5s\leq2(d_i+r_i)-3(d_{i+1}-d_i).
$$

Such a position has depth at least
$(3d_i-2r_i+3(d_{i+1}-d_i))/5$, which tends to infinity.
Also $t_i=\Theta(i^3)$ while $d_i=O(i^2)$, so $B_i\to-\infty$;
all future maxima are attained. Thus no interior pd positions are omitted.

Finally $r_i=O(i)$, $E_i=O(i^2)$ and $S_i=\Theta(i^3)$ give
$v_2(c_{S_i})=E_i=o(S_i)$ and
$\log_2 c_{S_i}\leq E_i+r_i=o(S_i)$. This is $W_0$ and it implies
real convergence at $2/3$. The logarithm of the multiplier product is
$(\log_2 3-1)O-E$. At block boundaries its positive term has order
$i^3$ and its loss has order $i^2$; an individual even block costs
only $O(i)$. The product tends to infinity at every time. These are
properties of a formal word, not an infinite ordinary integer orbit.
