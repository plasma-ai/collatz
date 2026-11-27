---
name: theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction/_proof
title: "Paid closed excursions have unbounded local depth debt \u2014 argument"
desc: "Exact proof, controls and limitations of L4605."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:36:42Z
---

# Paid closed excursions have unbounded local depth debt — argument

***

Use the carry states and controlled return of
[[theory/g2_divergence/pole_excursions/L4604_controlled_carry_return/_index|L4604, which closes every integral carry at slope 17/32]].
For $r\ge2$ the initial word pair

$$
A_r=1(111100)^r,\qquad B_r=0\,1^{6r}
$$

starts at $P$ and ends at

$$
(d,B)=(2r-1,\ 65\cdot3^{2r-1}-32).                \tag{1}
$$

This follows directly by the carry recurrence. Equivalently, one odd input
step sends the rational center $-49/17$ to $-65/17$, whose numerator cycle
is $-65,-89,-125,-179,-260,-130,-65$ with word `111100`. Its pole output
starts at $-2$ and then stays at the odd fixed point $-1$.

Starting from (1), choose output zero until $d$ first reaches zero. This
procedure terminates: while $d>0$, $B$ is a unit modulo three. It starts
congruent to $-32$, and every step leaving $d>0$ preserves nondivisibility
by three. Consequently $B\ne0$. Consecutive even input steps halve this
nonzero integer until an odd input occurs; an odd input reduces $d$ by one.
There are exactly $2r-1$ odd input steps before $d=0$. Now apply L4604's
contraction policy and escape. This closes a pair $U_r,Z_r$ at $P$ for
every $r$. Equal endpoint slopes give equal weights. The output ends in zero.
The intermediate slope already reaches $(17/32)3^{2r-1}$, so a uniform
bound on the internal state list is not implicit in this construction.

Here and below a finite word envelope is
$E(W)=\max_{0\le s<|W|}(3d_W(s)-2s)$, with a trailing zero completing
every output run. Before time $6r+1$, the input has initial depth five and
subsequent runs of four. The normalization tail contains only $2r-1$ odd
inputs in total. A run crossing into the first policy block has length at
most $2r+5$; inside the policy part, two neighboring blocks give at most
twelve consecutive ones. The escape begins with input zero, and its final
one can join the five-one terminal guard to form a run of six. For
$s\ge6r+1$ the score is at most

$$
3\max(2r+5,12)-2(6r+1)\le15.
$$

The initial run attains 15. Thus $E(U_r111110)=15$. The output begins
with zero and exactly $6r$ ones; normalization contributes only zeros,
and all later runs have length at most twelve. Their scores cannot exceed
the initial peak, so

$$
E(Z_r)=18r-2.                                      \tag{2}
$$

Let $p_r>0$ be the minimum homogeneous input multiplier over $U_r$. Choose
$R$ with $(3/2)^R p_r\ge1$ and prepend $R$ common odd steps, which fix
the pole relation. Every input prefix through the return now has multiplier
at least one. Its positive injections therefore keep the actual input at
least its original source $n$.

For an ordinary completion put $w=1^R U_r1^5$, with length $L$, weight $O$
and carry $C$. Its final bit is one, so $3\nmid C$. Choose $J\ge1$ with

$$
2^{L+J}\equiv C\pmod{3^O},\qquad
n=\frac{2^{L+J}-C}{3^O}.                           \tag{3}
$$

Such $J$ exist. The identity $4=1+3$ and induction under cubing give
$v_3(4^{3^s}-1)=s+1$; hence 2 has order $2\cdot3^{O-1}$ modulo $3^O$
and generates its unit group. Adding multiples of this order makes $n$
positive and arbitrarily large. The unique input word residue proves the
literal word $w$ and endpoint $2^J$, followed by $J$ even steps and the
$1,2$ cycle. The initial $R+5$ odd steps and terminal pole guard imply that
$m=P(n)$ is an ordinary positive integer less than $n$ and has the full
literal output word. There is only one original companion.

The guarded input estimate and the power-of-two tail prove the global
assertion $D_x(R)=15$, $d_x(R)=5$. The literal output gives
$d_y(R+1)=6r$, and thus $D_y(R)\ge18r-2$. Increasing $J$ by its order
changes $n$ modulo three by a nonzero residue: the quotient
$(2^{2\cdot3^{O-1}}-1)/3^O$ is a unit modulo three. Three consecutive
such lifts therefore cover all residue classes. Taking further triples
keeps $n\equiv1\pmod3$ and makes it arbitrarily large.

The seven retained ordinary finite witnesses use smaller explicit binary
lifts instead of evaluating the potentially enormous exponents in (3).
Their global input envelopes are certified through the ordinary finite cutoff;
their literal histories and original prefix payments are checked directly.
The all-$r$ theorem rests on (1)–(3) and L4604's finite certificate, not an
extrapolation from those seven witnesses.

For $3x-1$, the same closed words and the same pole have offset residual
$2(3^O-2^L)(-15/32)/2^L\ne0$. For $5x+1$, `111100` acts by
$(625x+203)/64$, with a different rational center, so (1) fails. Sign
conjugacy moves the pole and the ordinary positive domain; it does not
preserve the displayed paid positive contraction.

These examples refute the uniform local-envelope implication just stated.
They do not refute H2 transfer from a cofinal selected family of cuts, nor
a statement restricted to infinite divergent ordinary pairs. The original
source changes with $r$ in the counterfamily.
