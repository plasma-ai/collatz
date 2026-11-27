---
name: theory/g2_divergence/L4932_binary_2187_original_minimum_exclusion/_proof
title: "Proof of L4932"
desc: "A literal slope-one-thirty-second graph supplies a cheaper divergent H2 original on the entire two-block language, excluding a global J9 minimum there but not all ordinary realizations."
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# Proof of L4932

***

## Literal graph and its complete guards

Put $Z=n+1$, $F_1(Z)=3Z/2$, $F_0(Z)=(Z+1)/2$. Here a one means a
native odd step. For a word $w$ of length $L$ and odd count $O$, write
$F_w(Z)=(3^OZ+c(w))/2^L$. The chronological deposit recurrence is
$c(w1)=3c(w)$ and $c(w0)=c(w)+2^{|w|}$.
The two input and output pairs are

| Input $u_i$ | $c(u_i)$ | Output $v_i$ | $c(v_i)$ |
| --- | --- | --- | --- |
| 11110111000 | 2224 | 11101110001 | 3336 |
| 11110110100 | 2352 | 11011101010 | 3340 |

Every block has $L=11$, $O=7$. Set

$$
H(Z)=\frac{Z-752}{32}=aZ+b,\qquad a=\frac1{32},\quad b=-\frac{47}{2}.
$$

The displayed integers give

$$
a c(u_i)+(2048-2187)b=c(v_i),\qquad
H F_{u_i}=F_{v_i}H. \tag{1}
$$

Every input block begins with 11110, so each actual input block cut has
$Z\equiv16\pmod{32}$ and $H(Z)$ is integral. The full block cylinders are
$Z\equiv2032$ and $Z\equiv1648\pmod{2048}$ respectively. A positive
ordinary input has $Z\ge1648$, so $H(Z)>1$.

For an integer initial $Y$, integrality of $F_w(Y)$ forces all the literal
bits of $w$: the intermediate numerator congruences follow by reducing the
final numerator modulo each power of two, since every remaining multiplier
is odd. Conversely literal bits give these congruences. At a block cut
$Y=H(Z)$, the next input block makes $H(F_{u_i}(Z))$ integral. Equation (1)
therefore forces the entire literal output $v_i$. All branch images are
positive. Induction uses the same original $m=H(n+1)-1=(n-783)/32$
through every block. The whole-future hypothesis supplies each next guard;
finite endpoint identities alone would not do so.

## Original payment, divergence and complete depth

The input's original depth is four. Its first full-block residue shows
that $H(Z)$ has depth three on $u_0$, and depth two on $u_1$:
$H(2032)=40$, $H(1648)=28$, and adding 2048 to $Z$ adds 64 to $H(Z)$.
As $0<H(Z)/Z<1/32$,

$$
\frac{J_9(m)}{J_9(n)}
 =\left(\frac{H(Z)}Z\right)^9 2^{8(4-d(m))}<2^{-29}. \tag{2}
$$

Input block endpoints grow by more than $2187/2048>1$, since both
input deposits are positive. Their $H$ images therefore tend to infinity.
A positive integer trajectory with an unbounded subsequence cannot repeat
a state; a nonrepeating integer trajectory visits every bounded set only
finitely often. Thus the whole fixed source diverges.

Each output block has internal odd runs of length at most three. At seams,
only $v_0$ ends in one, and the next block begins with at most three ones.
All output depths are at most four, so at every source time

$$
D(T^s m)=\sup_{r\ge0}\bigl(3d(T^{s+r}m)-2r\bigr)\le12.
$$

The source is H2. If the input were the global minimum supplied by
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523's proper minimum]],
(2) contradicts that minimum. This is the only role of L4523; the literal
graph and price do not require minimality.

## Controls and scope

In native coordinates the cleared graph is $32m=n-783$. Replacing the
native map by $3x-1$ gives the two cleared constant residuals 217674;
replacing it by $5x+1$ gives 58682306 and 58608578. The residuals vanish
for $3x+1$. Thus the actual ternary plus arithmetic, including positivity,
is being used; the native control cycles are not excluded.

The evidence reconstructs 100 positive three-divisible inputs, both initial
blocks and sixteen emitted blocks each. A seventeenth input block retains
the last guard. The universal argument is (1), not this finite sample.
The output language differs from the input language. Iterating $H$ on its
own output is unjustified, so unrestricted positive-realization exclusion
remains open even though the global-minimum case is closed.
