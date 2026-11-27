---
name: theory/g2_divergence/L4532_stable_height_minimum/_proof
title: "Keeping one source while changing the height exponent"
desc: "Odd-part minimization stabilizes the proper heights; an exact ratio pays every tenth-delay lift at exponent twenty-four."
tags: []
sources: []
created: 2026-10-27T12:35:00Z
updated: 2026-10-27T12:35:00Z
---

# Keeping one source while changing the height exponent

***

## One minimum for every sufficiently large exponent

For a nonempty set $S$ of ordinary positive integers, first minimize the
positive odd integer $u(n)$, and then minimize the nonnegative integer
$d(n)$ among sources with that odd part. Both minima exist. Since
$n=2^{d(n)}u(n)-1$, this gives a unique $n_*$.

Write $u_*=u(n_*)$ and $d_*=d(n_*)$. Choose an integer $p_0\ge9$
so large that

\[
(1+2/u_*)^{p_0}>2^{d_*}.
\]

If $u(n)>u_*$, oddness gives $u(n)\ge u_*+2$, whence for every
$p\ge p_0$,

\[
J_p(n)\ge(u_*+2)^p>2^{d_*}u_*^p=J_p(n_*).
\]

If $u(n)=u_*$ and $n\ne n_*$, then $d(n)>d_*$ and the same
strict comparison follows directly. Thus the original source $n_*$
is unchanged as $p$ increases. Applied to the divergent H2 set,
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523]]
makes this source pd, three modulo four, and not two modulo three.

A literal divergent H2 source with smaller odd part contradicts this
minimum directly. Equivalently, after that particular source has been
constructed, a sufficiently large fixed $p$ pays it. A source with the
same odd part and smaller depth also contradicts the minimum.

This does not permit finite-bank extraction over a changing exponent.
For example $95$ has odd part three and depth five, while every
$2^a-1$, $a\ge1$, precedes it lexicographically. This is an infinite
set, and $J_p(2^a-1)=2^a$ exceeds $J_p(95)$ for sufficiently large
$a$ at every fixed $p$. An infinite supplier must still fix a proper
height bank, or supply one complete divergent H2 source directly.

## The whole tenth-delay cylinder

The input word

\[
111110\,(110)^{10}\,1110\,110\,11
\]

has length $45$ and least nonnegative binary representative

\[
n_0=17948509257119.
\]

Thus every positive source in the cylinder is $n=n_0+2^{45}j$,
$j\ge0$, and $d(n)=5$. Put $x=T^{36}n$ and $y=B(x)$. Exact
branch composition gives

\[
x+5=\frac{3^{22}(27n+59)}{2^{36}},\qquad
y+1=\frac{17(x+5)}{32}-\frac{27}{8}.
\]

Here the phase $111011011$ gives $d(y)=3$. The two terms in the
last expression have 3-adic valuations $22$ and $3$, respectively,
so $v_3(y+1)=3$. Consequently

\[
m+1=\frac{8(y+1)}{27},\qquad
m=\frac{17\cdot3^{19}(27n+59)}{2^{38}}-2
\tag{1}
\]

is an integer of depth six and follows three literal odd steps to $y$.
It is positive already at $n_0$, and its coefficient of $n$ is positive.

Set

\[
\alpha=\frac{153}{256}\left(\frac98\right)^{10}
       =\frac{533478013353}{274877906944},\qquad
r(n)=\frac{u(m)}{u(n)}
     =\frac{\alpha(n+59/27)-1}{2(n+1)}.
\]

The constant $32\alpha/27-1$ is positive. Hence

\[
\frac\alpha2<r(n)\le r(n_0)
 =\frac{544283412929}{560890914285}<1,
\qquad
\frac{J_p(m)}{J_p(n)}=2r(n)^p.
\tag{2}
\]

The exact rational comparisons

\[
2r(n_0)^{24}<1,
\qquad
2(\alpha/2)^{23}>1
\]

prove both assertions about the exponent. They are checked with
integer arithmetic by the evidence. In particular the same source
with $j=2$ is

\[
n=88317253434783,\qquad m=171404509845823;
\]

this $n$ is divisible by three. No ternary guard was imposed on any
lift. The exponent choice pays at this original source, not at a later
large input state.

If the entire input future from $x$ consists of D23 returns,
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500]]
gives a literal divergent H2 orbit from $y$. The finite prefix (1)
gives the same property for $m$. This would contradict a minimum of
$J_{24}$ on the divergent H2 set, or the fixed lexicographic minimum.

At delay eleven the analogous leading odd-part ratio is
$(\alpha/2)(9/8)>1$. The constant correction is positive as well.
Thus that depth-six source has both larger odd part and larger depth
than the original input. No nonnegative exponent repairs that
particular formula. This is not an obstruction to other sources.

## Controls and integrality

The minimum-existence argument is an ordinary well-order argument and
also applies to the signed and quinary maps. Its use to obtain the
pd properties remains ternary: L4523 uses $27<32$, which fails for
$5x+1$. On the positive signed cycle $5,7,10$, the lexicographic
minimum is $7$, and B fixes every member of the cycle. Retuning the
height supplies no strict descent there. For the quinary map the
same phase polynomial B has leading coefficient $-563/32$ and gives
negative outputs on sufficiently large positive lifts.

The literal construction uses one ordinary input and exact valuations
of its integer endpoints. The auxiliary rational ratios do not supply
a changing family of real or 2-adic sources in place of that input.
