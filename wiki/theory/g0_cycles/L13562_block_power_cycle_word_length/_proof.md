---
name: theory/g0_cycles/L13562_block_power_cycle_word_length/_proof
desc: |
  The proof of L13562. A block A repeated p times at the start of a
  cycle word forces 2^(|A| p) to divide a nonzero integer made of the
  cycle point and the block, and the denominator of the cycle to
  divide a second integer made of the rest of the word. For two
  blocks the second fact, with the measure of L328 for the
  denominator, bounds both exponents. For any number of blocks the
  first fact, carried round the cycle from its least element, bounds
  each exponent by the height of the point where its block begins.
  Complete on the page apart from L328.
tags: []
sources: []
created: 2026-12-03T10:17:45Z
updated: 2026-12-03T10:17:45Z
---

# theory/g0_cycles/L13562_block_power_cycle_word_length/_proof

[[theory/g0_cycles/L13562_block_power_cycle_word_length/_index|..]]

This page proves
[[theory/g0_cycles/L13562_block_power_cycle_word_length/_index|L13562]].
It is author-recorded. It uses
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
as stated; the rest is complete on the page.

$T$ is the shortcut map on the positive integers, $\alpha=\log_23$ and
$h(x)=\log_2(x+1)$. A **word** is a finite sequence of letters 1 and
0, and $|w|$ is its length.

## 1. Words as affine maps

For a word $w$ with $k$ letters 1 let $f_w$ be the composition, in the
order of the letters, of $x\mapsto(3x+1)/2$ at a letter 1 and
$x\mapsto x/2$ at a letter 0. Then

$$
f_w(x)=\frac{3^kx+\rho(w)}{2^{|w|}},                                    \tag{1.1}
$$

where $\rho$ of the empty word is 0, $\rho(u1)=3\rho(u)+2^{|u|}$ and
$\rho(u0)=\rho(u)$. For two words, with $k_v$ the number of letters 1
of $v$,

$$
\rho(uv)=3^{k_v}\rho(u)+2^{|u|}\rho(v),                                 \tag{1.2}
$$

by composing (1.1) for $u$ and for $v$. By induction on the length,

$$
0\le\rho(w)\le3^{|w|}-2^{|w|}.                                          \tag{1.3}
$$

Put $\Delta(w)=2^{|w|}-3^k$. It is not 0 for a nonempty word, and
$|\Delta(w)|<\max(2^{|w|},3^k)\le3^{|w|}$. The fixed point of $f_w$ is
$x_w=\rho(w)/\Delta(w)$, and for every $y$

$$
\Delta(w)\,f_w(y)-\rho(w)=\frac{3^k}{2^{|w|}}\,\bigl(\Delta(w)\,y-\rho(w)\bigr),   \tag{1.4}
$$

because the left side is
$\bigl(3^k\Delta(w)y+\rho(w)(\Delta(w)-2^{|w|})\bigr)/2^{|w|}$. The
maps $f_{w^q}$ and $f_w$ have the same fixed point, so

$$
\rho(w^q)=\rho(w)\,\frac{\Delta(w^q)}{\Delta(w)},\qquad
0\le\rho(w^q)\le\rho(w)\,\max\bigl(2^{|w|q},3^{kq}\bigr),               \tag{1.5}
$$

the bound because $|\Delta(w)|\ge1$ and $|\Delta(w^q)|$ is the
difference of two positive numbers.

## 2. A cycle and its word

A positive integer $x$ **has the cycle word** $W$, of length $n$, when
$T^n(x)=x$ and $W$ is the word of the parities of
$x,T(x),\dots,T^{n-1}(x)$, with 1 for odd. Then $T^i(x)=f_u(x)$ for
the prefix $u$ of length $i$, and $f_W(x)=x$:
$\Delta(W)\,x=\rho(W)$. $W$ has a letter 1, since otherwise
$x=x/2^n$; so $\rho(W)>0$ and $\Delta(W)>0$. $K\ge1$ is the number of
letters 1 of $W$, and $\lambda=n-\alpha K>0$.

**The denominator.** By L328, $|\alpha-n/K|>1/(360K^{14.3})$, so
$\lambda>\varepsilon$ with $\varepsilon=1/(360K^{13.3})\le1$. The
function $1-2^{-t}$ is concave, with the values 0 and $1/2$ at 0 and
1, so $1-2^{-\varepsilon}\ge\varepsilon/2$, and

$$
\Delta(W)=2^n\,(1-2^{-\lambda})>\frac{2^{n-1}}{360\,K^{13.3}} .       \tag{2.1}
$$

**The least element.** A step multiplies an odd term $y$ by
$(3+1/y)/2$ and an even term by $1/2$, and the product round the
cycle is 1. So $2^\lambda$ is the product of $1+1/(3y)$ over the odd
terms, and with $x_{\min}$ the least term

$$
\lambda\le K\log_2\Bigl(1+\frac1{3x_{\min}}\Bigr)<\frac K{3x_{\min}\ln2}.
$$

With $\lambda>1/(360K^{13.3})$ this gives
$x_{\min}<120K^{14.3}/\ln2<173.2\,K^{14.3}$, and

$$
h(x_{\min})<14.3\log_2K+7.5 .                                           \tag{2.2}
$$

**A block at the start.** Let $W=A^pF$ with $p\ge1$ and $A$ nonempty,
with $a=|A|$ and $k$ letters 1 in $A$. Put $u(y)=\Delta(A)\,y-\rho(A)$.
By (1.4), $u(f_{A^p}(x))=(3^k/2^a)^p\,u(x)$, and both $u(x)$ and
$u(f_{A^p}(x))$ are integers. So

$$
2^{ap}\ \text{divides}\ u(x)=\Delta(A)\,x-\rho(A).                      \tag{2.3}
$$

With $z=f_{A^p}(x)$, $x=f_F(z)$ and $k_F$ letters 1 in $F$,

$$
2^{|F|}u(x)=3^{k_F}u(z)+\Delta(A)\rho(F)-\rho(A)\Delta(F),
$$

and $u(z)=3^{kp}2^{-ap}u(x)$. As $n=ap+|F|$ and $K=kp+k_F$,

$$
\Delta(W)\,\bigl(\Delta(A)\,x-\rho(A)\bigr)=2^{ap}\,M,\qquad
M=\Delta(A)\rho(F)-\rho(A)\Delta(F).                                    \tag{2.4}
$$

If $x\ne x_A$, then $u(x)\ne0$, so $M\ne0$; $\Delta(W)$ is odd, so it
divides $M$, and

$$
\Delta(W)\le|M| .                                                       \tag{2.5}
$$

## 3. Two blocks: clause (a)

Let $W=A^pH_1B^qH_2$ as in the claim, with $a=|A|$, $b=|B|$, $k$ and
$l$ letters 1 in $A$ and $B$, $h_0=|H_1|+|H_2|$ and $S=a+b+h_0$. Here
$F=H_1B^qH_2$. Put $J=\max(2^{bq},3^{lq})$.

**The size of $M$.** By (1.2), with $k_2$ the number of letters 1 of
$H_2$,

$$
\rho(F)=3^{k_2}\bigl(3^{lq}\rho(H_1)+2^{|H_1|}\rho(B^q)\bigr)+2^{|H_1|+bq}\rho(H_2).
$$

By (1.3) and (1.5), $\rho(H_i)<3^{|H_i|}$ and $\rho(B^q)<3^bJ$. So
each of the three terms is at most $3^{h_0}J$, $3^{h_0}3^bJ$ and
$3^{h_0}J$, and $\rho(F)<(2+3^b)\,3^{h_0}J$. Also
$|\Delta(F)|<\max(2^{h_0+bq},3^{h_0+lq})\le3^{h_0}J$,
$|\Delta(A)|<3^a$ and $\rho(A)<3^a$. So

$$
|M|<3^{a+h_0}J\,(3+3^b)\le2\cdot3^S\,J .                                \tag{3.1}
$$

**The first exponent.** Suppose $x\ne x_A$. By (2.5), (2.1) and (3.1),

$$
n-1-\log_2360-13.3\log_2K<1+\alpha S+\max(bq,\alpha lq).
$$

As $n=ap+bq+h_0$, this is

$$
ap<X+[q\,(\alpha l-b)]_+,\qquad
X=13.3\log_2K+\log_2360+2+\alpha S-h_0 ,                                \tag{3.2}
$$

and $X>0$ because $h_0\le S$.

**The second exponent.** The integer $x'=T^{ap+|H_1|}(x)$ has the
cycle word $B^qH_2A^pH_1$, with the same $n$, $K$ and $S$. If
$x'\ne x_B$, the same argument gives

$$
bq<X+[p\,(\alpha k-a)]_+ .                                              \tag{3.3}
$$

**Three cases.** $\alpha k\ne a$ and $\alpha l\ne b$, since $\alpha$
is irrational and the blocks are not empty.

- *$\alpha k<a$ and $\alpha l<b$.* Then $ap<X$ and $bq<X$, so
  $n<2X+h_0$.
- *One of them, say $\alpha l>b$ and $\alpha k<a$.* Then $bq<X$, and
  as $l\le b$, $ap<X+(\alpha-1)\,bq<\alpha X$. So $n<(1+\alpha)X+h_0$.
  The other choice is the same with the blocks exchanged.
- *$\alpha k>a$ and $\alpha l>b$.* $\Delta(W)>0$ says
  $ap+bq+h_0>\alpha K\ge\alpha(kp+lq)$, so
  $p(\alpha k-a)+q(\alpha l-b)<h_0$. Adding (3.2) and (3.3),
  $ap+bq<2X+h_0$, so $n<2X+2h_0$.

In every case $n<(1+\alpha)X+2h_0$, that is

$$
n<(1+\alpha)\bigl(13.3\log_2K+\log_2360+2\bigr)+\alpha(1+\alpha)\,S+(1-\alpha)\,h_0 .
$$

Now $(1+\alpha)\cdot13.3<34.4$, $(1+\alpha)(\log_2360+2)<27.2$,
$\alpha(1+\alpha)<4.1$ and $(1-\alpha)h_0\le0$. So

$$
n<34.4\log_2K+4.1\,S+27.2 .                                             \tag{3.4}
$$

**The corollary.** Suppose $n>8S+500$. Then $S<(n-500)/8$ and $K<n$,
so (3.4) gives $0.4875\,n+229<34.4\log_2n$. But
$g(t)=0.4875\,t+229-34.4\log_2t$ has $g(500)>164$ and
$g'(t)\ge0.4875-34.4/(500\ln2)>0$ for $t\ge500$. So $n\le8S+500$. ∎

## 4. Any number of blocks: clause (b)

Let $W=A_1^{p_1}H_1\cdots A_r^{p_r}H_r$ as in the claim, with
$a_j=|A_j|$, $k_j$ letters 1 in $A_j$, $s_j=a_j+|H_j|$, $S=\sum s_j$,
$\theta_j=1+(\alpha-1)k_j/a_j$ and $\Theta=\prod\theta_j$. $x_j$ is
the term of the orbit of $x$ at the start of $A_j^{p_j}$, and
$x_{r+1}=x_1$; indices are read modulo $r$. Suppose $x_j\ne x_{A_j}$
for every $j$.

**Heights along the orbit.** In $z=y+1$ an odd step is $z\mapsto3z/2$
and an even step is $z\mapsto(z+1)/2\le z$. So $h$ rises by
$\alpha-1$ at an odd step and does not rise at an even step.

**(G1) A block from a point.** Let $y$ be a term of the orbit that is
followed by $c\ge0$ copies of $A_j$, with
$u_j(y)=\Delta(A_j)y-\rho(A_j)\ne0$. By (2.3) for the rotated cycle
word, $2^{a_jc}$ divides $u_j(y)$, and
$|u_j(y)|<3^{a_j}(y+1)$. So

$$
a_jc<h(y)+\alpha a_j .
$$

**(G2) One segment.** $x_{j+1}$ comes after $k_jp_j$ odd steps of the
blocks and at most $|H_j|$ odd steps of $H_j$. By (G1) at $y=x_j$,
$k_jp_j\le(k_j/a_j)(h(x_j)+\alpha a_j)$. So

$$
h(x_{j+1})\le\theta_jh(x_j)+(\alpha-1)\alpha k_j+(\alpha-1)|H_j|
\le\theta_jh(x_j)+s_j ,
$$

because $(\alpha-1)\alpha<0.93$.

**(G3) From the least element.** Let $x_{\min}$, the least term of
the cycle, be met in the segment $j_0$: at or after $x_{j_0}$ and
before $x_{j_0+1}$. If it is in the last copy of $A_{j_0}$ or in
$H_{j_0}$, then $x_{j_0+1}$ comes within $s_{j_0}$ steps, and
$h(x_{j_0+1})\le h(x_{\min})+(\alpha-1)s_{j_0}$. Otherwise let $y$ be
the start of the next copy of $A_{j_0}$, within $a_{j_0}$ steps:
$h(y)\le h(x_{\min})+(\alpha-1)a_{j_0}$. By (1.4), $u_{j_0}(y)$ is
$u_{j_0}(x_{j_0})$ times a power of $3^{k}/2^{a}$, so it is not 0, and
(G1) and the argument of (G2) from $y$ give

$$
h(x_{j_0+1})\le\theta_{j_0}h(y)+(\alpha-1)\alpha k_{j_0}+(\alpha-1)|H_{j_0}|
\le\theta_{j_0}h(x_{\min})+2s_{j_0},
$$

because $\theta_{j_0}(\alpha-1)a_{j_0}\le\alpha(\alpha-1)a_{j_0}$. In
both cases $h(x_{j_0+1})\le\theta_{j_0}\,(h(x_{\min})+2s_{j_0})$.

**Round the cycle.** By (G2) and induction on $i=1,\dots,r-1$, since
every $\theta_j\ge1$,

$$
h(x_{j_0+1+i})\le\theta_{j_0}\theta_{j_0+1}\cdots\theta_{j_0+i}\,
\bigl(h(x_{\min})+2s_{j_0}+s_{j_0+1}+\dots+s_{j_0+i}\bigr).
$$

The products are at most $\Theta$ and the sums at most $2S$. With the
case $i=0$ above, $j_0+1+i$ runs over all the indices modulo $r$, so

$$
h(x_j)\le\Theta\,\bigl(h(x_{\min})+2S\bigr)\qquad\text{for every }j.    \tag{4.1}
$$

**(G4) The length.** By (G1) at $y=x_j$ with $c=p_j$,

$$
n=\sum_ja_jp_j+\sum_j|H_j|<\sum_j\bigl(h(x_j)+\alpha a_j\bigr)+\sum_j|H_j|
\le r\,\Theta\,\bigl(h(x_{\min})+2S\bigr)+\alpha S .
$$

With (2.2) this is clause (b). ∎

## 5. The conditions: clause (c)

If $x_j=x_{A_j}$, then $f_{A_j}(x_j)=x_j$, that is
$T^{a_j}(x_j)=x_j$. So if $n$ is the least period of $x$ and
$a_j<n$, then $x_j\ne x_{A_j}$. In clause (a), $a<n$ and $b<n$ always,
because both blocks are present. And if $x_{A_j}$ is not a positive
integer, it is not $x_j$.

The integer 1 has $T(1)=2$ and $T(2)=1$, so for all $p,q\ge1$ it has
the cycle word $(10)^p(10)^q$, with $A=B=10$, $S=4$ and
$n=2(p+q)$, which is not bounded. Here $x_A=\rho(10)/\Delta(10)=1=x$.
So the conditions cannot be dropped. ∎
