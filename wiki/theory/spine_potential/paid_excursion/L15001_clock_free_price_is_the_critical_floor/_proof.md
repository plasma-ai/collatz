---
name: theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_proof
desc: |
  Reduce a time past the first repeat to one before it by the
  lap factor of the cycle, split at the last minimum of the coefficient,
  bound the term there by L3924, and read the floor and the excursion
  bound off the logarithm of the coefficient and the shifted orbit.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_proof

***

This is the author-recorded proof of [the claim](_index.md), in its
notation. It uses one claim,
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924, for the size of a term at the end of a segment of distinct terms]],
in Section 2 and in the step from (ii) to (iv). Everything else is
proved here.

## 1. Three facts about one orbit

Fix $n\ge1$ and write $x_t=T^t(n)$, $O_t=O_t(n)$,
$\lambda_t=\lambda_t(n)$.

**(F1) The coefficients multiply.** For $s,v\ge0$ the first $v$
terms of the orbit of $x_s$ are $x_s,\dots,x_{s+v-1}$, so
$O_{s+v}(n)=O_s(n)+O_v(x_s)$ and

$$
\lambda_{s+v}(n)=\lambda_s(n)\,\lambda_v(x_s).\tag{1}
$$

**(F2) The shifted orbit.** Put $y_j=x_j+1$. At an odd $x_j$,
$y_{j+1}=\tfrac{3x_j+1}2+1=\tfrac32y_j$; at an even $x_j$,
$y_{j+1}=\tfrac{x_j}2+1=\tfrac{y_j+1}2\ge\tfrac12y_j$. By induction
on $t$,

$$
(n+1)\,\lambda_t(n)\le T^t(n)+1\qquad(t\ge0).\tag{2}
$$

**(F3) The first repeat and the lap factor.** Let $\rho$ be the least
$j\ge1$ with $x_j\in\{x_0,\dots,x_{j-1}\}$, or $\rho=\infty$ if there
is none. Then $x_0,\dots,x_{\rho-1}$ are distinct. If $\rho<\infty$,
let $\mu<\rho$ be the index with $x_\rho=x_\mu$ and put $p=\rho-\mu$.
Since $x_{j+1}=T(x_j)$, the orbit is periodic from $\mu$ on with
period $p$: $x_{j+p}=x_j$ for $j\ge\mu$. Let $h$ be the number of odd
terms among $x_\mu,\dots,x_{\rho-1}$. Then

$$
3^h<2^p.\tag{3}
$$

Indeed $x_{j+1}/x_j$ is $\tfrac12$ at an even $x_j$ and
$\tfrac32\bigl(1+\tfrac1{3x_j}\bigr)$ at an odd one, and the product
of these ratios over $\mu\le j<\rho$ is $x_\rho/x_\mu=1$. So
$2^p/3^h$ is the product of $1+\tfrac1{3x_j}$ over the odd $x_j$ with
$\mu\le j<\rho$. If $h=0$ every step of the lap halves, and
$x_\rho=x_\mu/2^p<x_\mu$, which is false. So $h\ge1$, the product
exceeds 1, and (3) follows.

## 2. Proof of (a)

Fix $n\ge1$ and $t\ge0$.

**Step 1: a time before the first repeat.** If $t<\rho$, put $t'=t$.
Otherwise $\rho<\infty$ and $t\ge\rho=\mu+p$; put
$t'=\mu+r$ with $r$ the remainder of $t-\mu$ modulo $p$, and
$j=(t-t')/p$. Then $\mu\le t'<\rho\le t$, so $j\ge1$. The $jp$ terms
$x_{t'},\dots,x_{t-1}$ lie in the periodic part and form $j$ blocks
of $p$ consecutive terms; each block runs once around the cycle, so it
holds $h$ odd terms. Hence $O_t=O_{t'}+jh$ and, by (3),

$$
\lambda_t=\lambda_{t'}\Bigl(\frac{3^h}{2^p}\Bigr)^j\le\lambda_{t'} .
$$

In both cases $t'\le t$, $t'<\rho$, $\lambda_t\le\lambda_{t'}$, and
$x_t=x_{t'}$ (in the second case because $t-t'$ is a multiple of $p$
and $t'\ge\mu$).

**Step 2: the last minimum.** Let $s$ be the largest index in
$[0,t']$ at which $\lambda_v$, for $0\le v\le t'$, takes its least
value. Then $\lambda_s\le\lambda_0=1$, and $\lambda_v>\lambda_s$ for
$s<v\le t'$, since $s$ is the last index of the least value. By (1),
$\lambda_v(x_s)=\lambda_{s+v}/\lambda_s>1$ for $1\le v\le t'-s$.
So no $u$ with $1\le u\le t'-s$ has $\lambda_u(x_s)<1$, that is
$\sigma(x_s)>t'-s$, and $t'-s$ is a live time of $x_s$. By (1) again,
$\lambda_{t'}=\lambda_s\,\lambda_{t'-s}(x_s)$.

**Step 3: the size of $x_s$.** If $s=0$, then $x_s=n\le C_1n$ and
$\lambda_0=1$, since $C_1>1$. Let $s\ge1$.
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924]]
states: for shortcut $T$, let $x_0=u,\dots,x_L=v$ be distinct
positive integers with $x_{i+1}=T(x_i)$ and every $x_i\ge M\ge1$; let
$S$ be the number of odd inputs, $P=2^L/3^S$,
$K=8/(1-2^{-1/40})$ and $C_M=\exp((K/3)M^{-1/40})$; then
$u/v\le P\le C_M\,u/v$. Its hypotheses hold for the segment
$x_0,\dots,x_s$ with $L=s$ and $M=1$: the terms are positive
integers, they follow $T$, and they are distinct because
$s\le t'<\rho$. The odd inputs of the segment are the odd terms among
$x_0,\dots,x_{s-1}$, so $S=O_s$ and $P=1/\lambda_s$, and
$C_M=C_1$. The right-hand inequality gives
$1/\lambda_s\le C_1n/x_s$, that is

$$
x_s\le C_1\,n\,\lambda_s .\tag{4}
$$

Steps 1 to 3 give the integers $s\le t'\le t$ of (a).

**The consequence for $F$.** Let $F$ be as in (a). By Step 2,
$t'-s$ is a live time of $x_s$, so
$\lambda_{t'-s}(x_s)\le F(x_s)$. By (4) and $\lambda_s\le1$,
$1\le x_s\le C_1n$, so $F(x_s)\le F(C_1n)$, as $F$ is
nondecreasing. Since $F>0$ and $\lambda_s\le1$,

$$
\lambda_t\le\lambda_{t'}=\lambda_s\,\lambda_{t'-s}(x_s)
\le\lambda_sF(x_s)\le F(x_s)\le F(C_1n).
$$

## 3. Proof of (b)

**The logarithm of the coefficient.** Since $\alpha c_0=\alpha-1$,

$$
\log_2\lambda_t(n)=\alpha\,O_t(n)-t=\alpha\,(t-E_t(n))-t
=\alpha\,\bigl(c_0t-E_t(n)\bigr).\tag{5}
$$

**The bit length.** $2^{b(n)-1}\le n<2^{b(n)}$, so

$$
n+1\le2^{b(n)}\le2n .\tag{6}
$$

**(i) to (ii).** Apply (a) with $F(x)=C(x+1)^A$, which is positive
and nondecreasing on $[1,\infty)$; (i) says that
$\lambda_u(m)\le F(m)$ at every live time. So, as $C_1\ge1$,

$$
\lambda_t(n)\le C(C_1n+1)^A\le C\bigl(C_1(n+1)\bigr)^A
=C\,C_1^A\,(n+1)^A .
$$

This is (ii) with $C'=C\,C_1^A\ge1$ and $A'=A\ge1$.

**(ii) to (i).** The live times of $m$ are among all $t\ge0$, so (ii)
with $(C',A')$ is (i) with the same constants.

**(ii) to (iii).** By (5), (ii) and (6),

$$
\alpha\,(c_0t-E_t(n))\le\log_2C'+A'\log_2(n+1)
\le\log_2C'+A'\,b(n)\le M\,(1+b(n)),
$$

with $M=\max(\log_2C',A')\ge0$, as $\log_2C'\ge0$. Dividing by
$\alpha$ gives (iii) with $B=M/\alpha\ge0$.

**(iii) to (ii).** By (5) and (iii),
$\log_2\lambda_t(n)\le\alpha B(1+b(n))$. By (6),
$2^{1+b(n)}\le4n<4(n+1)$, so

$$
\lambda_t(n)\le\bigl(2^{1+b(n)}\bigr)^{\alpha B}
\le\bigl(4(n+1)\bigr)^{\alpha B}=9^B\,(n+1)^{\alpha B},
$$

since $4^{\alpha B}=(2^\alpha)^{2B}=9^B$. As $n+1\ge2$,
$(n+1)^{\alpha B}\le(n+1)^{\max(\alpha B,1)}$. This is (ii) with
$C'=9^B\ge1$ and $A'=\max(\alpha B,1)\ge1$.

**(ii) to (iv).** Fix $n$ and $t$, and take $t'$ as in Step 1 of
Section 2, so that $t'<\rho$ and $x_t=x_{t'}$. If $t'=0$, then
$x_t=n$. If $t'\ge1$, L3924 applied to the distinct segment
$x_0,\dots,x_{t'}$, exactly as in Step 3, gives
$x_{t'}\le C_1n\lambda_{t'}(n)$. In both cases, by (ii),

$$
x_t+1\le C_1\,C'\,n\,(n+1)^{A'}+1\le(C_1C'+1)\,(n+1)^{A'+1}.
$$

This is (iv) with $C''=C_1C'+1$ and $\gamma=A'+1$.

**(iv) to (ii).** By (2) and (iv),

$$
\lambda_t(n)\le\frac{T^t(n)+1}{n+1}\le C''\,(n+1)^{\gamma-1}
\le\max(C'',1)\,(n+1)^{\max(\gamma-1,1)},
$$

the last step because $n+1>1$. This is (ii) with
$C'=\max(C'',1)$ and $A'=\max(\gamma-1,1)$.

The six arrows connect all four statements, so they are equivalent.

**The exponent $\gamma\ge2$.** Let $\gamma\ge2$. If EXC$(\gamma)$
holds with $C''$, then (ii) holds with $A'=\max(\gamma-1,1)=\gamma-1$,
and so (i) holds with $A=\gamma-1$. If (i) holds with $(C,A)$ and
$A=\gamma-1$, then (ii) holds with $A'=A$ and (iv) with
$\gamma=A+1$. $\qquad\blacksquare$

## 4. Proof of (c)

By (b), each of (i) to (iii) gives (iv). Under (iv), every term of the
orbit of $n$ is at most $C''(n+1)^\gamma$, so the orbit is bounded
and does not tend to infinity. $\qquad\blacksquare$

## 5. The size of the constant

This section bounds the constant and is used in no clause. It shows

$$
465<K<466,\qquad 10^{67}<C_1<10^{68}.
$$

It uses $\tfrac{693}{1000}<\ln2<\tfrac{694}{1000}$ and
$\tfrac{23}{10}<\ln10<\tfrac{231}{100}$, and, for $0<z<1$,

$$
2z<\ln\frac{1+z}{1-z}=2\Bigl(z+\frac{z^3}3+\frac{z^5}5+\cdots\Bigr)
<\frac{2z}{1-z^2}.\tag{7}
$$

For $a>8$, $K>a$ says $1-2^{-1/40}<8/a$, that is
$40\ln\frac a{a-8}>\ln2$; and $K<a$ says the reverse. Here
$\frac a{a-8}=\frac{1+z}{1-z}$ with $z=\frac4{a-4}$.

- At $a=465$, $z=\tfrac4{461}$, and by (7)
  $40\ln\tfrac{465}{457}>\tfrac{320}{461}>\tfrac{694}{1000}>\ln2$.
  So $K>465$.

- At $a=466$, $z=\tfrac2{231}$, and by (7)
  $40\ln\tfrac{466}{458}<\tfrac{40\cdot924}{231^2-4}
  =\tfrac{36960}{53357}<\tfrac{693}{1000}<\ln2$. So $K<466$.

Hence $155<K/3<\tfrac{466}3$. Since
$67\ln10<67\cdot\tfrac{231}{100}<155$ and
$\tfrac{466}3<68\cdot\tfrac{23}{10}<68\ln10$, the bounds for
$C_1=e^{K/3}$ follow.

## 6. What the proof uses

- L3924 at $M=1$, its right-hand inequality only, in Step 3 and in
  the step from (ii) to (iv). L3924 rests on the reciprocal bound
  L6000; nothing of L6000 is used here directly.
- The facts (F1) to (F3), (5) and (6), proved above. Clause (c) under
  (iv) uses no claim; under (i), (ii) or (iii) it goes through (iv)
  and so uses L3924.
- No property of L9002 beyond its statement: it is the hypothesis (i).
