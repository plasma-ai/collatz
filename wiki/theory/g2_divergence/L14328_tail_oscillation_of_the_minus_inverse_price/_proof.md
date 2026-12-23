---
name: theory/g2_divergence/L14328_tail_oscillation_of_the_minus_inverse_price/_proof
desc: |
  Decode each depth separately. Cut one step before the binary
  length of the source and bound runs of odd steps through first
  arrival at one. Use the nested representatives for the limits.
tags: []
sources: []
created: 2026-12-23T00:38:53Z
updated: 2026-12-23T00:38:53Z
---

# theory/g2_divergence/L14328_tail_oscillation_of_the_minus_inverse_price/_proof

***

We prove the [[theory/g2_divergence/L14328_tail_oscillation_of_the_minus_inverse_price/_index|remainder moment and the two tail limits]]
by elementary estimates. The source decoded from a prefix can
change with its depth. Only the final step of the proof needs
the joint law across depths.

Use binary logarithms. Since $2^3<3^2$ and $3^5<2^8$ we have
$3/2<s<8/5$, so $1<C=2^{s^2-1}<3$. We will use
$$
 \lambda C^\delta=1,\qquad
 \lambda C^\alpha=(3/2)^\alpha>1 .                            \tag{1}
$$

## 1. First arrivals at one

On positive integers put $T(u)=u/2$ for even $u$ and
$T(u)=(3u-1)/2$ for odd $u$. For odd $x$ write $U(x)$ for the
odd part of $3x-1$. Let $E_n(x)$ count even departures from $x$
through $n$ odd returns, so $U^n x=T^{n+E_n(x)}x$. Let
$\tau(x)$ be the least $n\ge0$ with $U^n x=1$, or infinity if
there is no such $n$.

At depth zero take the empty word with $G_0=0$ and source one.
At depth $n\ge1$, start at $a=A_n$ and apply
$u\mapsto(2^g u+1)/3$ for $g=g_1,\ldots,g_n$ in that order.
Multiplying the congruence for $a$ by $2^{g_1}$ and adding one
gives a multiple of three. Dividing gives the congruence for
the remaining gaps modulo $3^{n-1}$. Each quotient is positive
and odd. The final quotient $x$ therefore has exactly these
gaps in reverse order on its forward path to $a$.

Conversely each positive odd $x$ with $U^n x<2\cdot3^n$ supplies
one word. Reversing its forward gaps gives the required
congruence and the size bound selects its representative.
The probability of this word is
$$
 2^n3^{-G_n}=\lambda^n3^{-E_n(x)} .
$$
At one every further forward gap is one. Thus
$$
 K_m=\sum_{\substack{x\text{ positive odd}\\\tau(x)\le m}}
                 3^{-E_{\tau(x)}(x)} .                       \tag{2}
$$
In particular $K_0=1$ and $K_m$ is nondecreasing.

At each depth retain only words whose decoded source satisfies
$n\le\tau(x)$. Write $B_n$ for the sum over retained words of
their probabilities times $(C^n/A_n)^\alpha$. With $K_{-1}=0$,
$$
 B_n=\mathbb E\left[(C^n/A_n)^\alpha\mathbf1_{\{A_n>1\}}\right]
       +(\lambda C^\alpha)^n(K_n-K_{n-1}).                   \tag{3}
$$
Indeed the fixed point at one makes the first term exactly the
contribution before arrival. The second counts first arrivals
at this depth, including $x=1$ at depth zero.

## 2. A cut in shortcut time

Take a retained source $x>1$ and put $r=\lfloor\log x\rfloor$.
For positive integers $t,b$ and $\varepsilon=u\bmod2$,
$$
 u\ge 2^t b \quad\Longleftrightarrow\quad
 T(u)\ge 2^{t-1}3^\varepsilon b .
$$
An odd input differs from the even threshold by at least one.
Propagating the threshold $2^{G_n+1}$ to the endpoint gives
$2\cdot3^n$, so inclusion is equivalent to $r\le G_n$.
Cut after $r$ steps. If $j$ of the first $r$ departures are odd
and $v=T^r x$, propagation of $2^r$ and $2^{r+1}$ gives
$$
                      3^j<v<2\cdot3^j .
$$
The lower inequality is strict since $j\ge1$ and the first odd
step gives a unit modulo three, preserved by all further steps.
Thus for $d(u)=\max(1,u-1)$ we have $3^j\le d(v)<2\cdot3^j$
even if the cut is inside a gap.

At fixed $n,j$ the weights $w=2^j3^{-r}$ sum to at most one over
the sources, even allowing all $r$. Indeed the first $r$ parities
start with one. The distances from each one to the next, ending
at the cut, give a composition of $r$ into $j$ positive parts.
It determines the parity word. Two starts with that word have
difference divisible by $2^r$, since their final difference is
$3^j/2^r$ times their initial difference. Only one can lie in
$[2^r,2^{r+1})$. Summing the weights over all compositions gives
$(\sum_{k\ge1}2/3^k)^j=1$.

## 3. The retained moment is summable

After the cut there are $h=n-j$ odd and $e=G_n-r-h$ even
departures. The latter include any initial halvings of $v$.
Before arrival at one, each odd step multiplies
$d(u)$ by $3/2$. On even inputs $u\ge6$ the ratio
is $(u-2)/(2u-2)\ge2/5$, and at two it is one. At four it is
$1/3$, but the path then reaches one in two steps, so this
exception occurs at most once. Since $d(v)\ge3^j$, the endpoint
satisfies
$$
 a\ge d(a)\ge \frac56\,3^j(3/2)^h(2/5)^e .
$$
The word has probability $w\lambda^h3^{-e}$. By (1) its
contribution to $B_n$ is at most
$$
 (6/5)^\alpha w(C/3)^{\alpha j}\rho^e,\qquad
                 \rho=(5/2)^\alpha/3.                       \tag{4}
$$

A run of $q$ odd departures starting from $u>1$ multiplies
$u-1$ by $(3/2)^q$. Integrality requires $2^q\mid u-1$, so
$q\le\log d(u)$. Across the run this logarithm grows by a factor
at most $1+\log(3/2)=s$. Even steps never increase it. Starting
at $v$, the $e+1$ possible runs therefore give
$$
 h\le(1+sj)\sum_{k=0}^e s^k,\qquad
 1+n\ll(1+j)s^e .
$$
We have $s\rho<1$ since $s<8/5$, $\alpha<2/3$ and
$(5/2)^{2/3}<15/8$ by cubing. With $\beta=\log_s(1/\rho)>1$
this gives $\rho^e\ll((1+j)/(1+n))^\beta$. Apply the prefix
weight bound at each $j$ in (4). For $n\ge1$ we obtain
$$
 B_n\ll (1+n)^{-\beta}
         \sum_{j=1}^n (1+j)^\beta(C/3)^{\alpha j}
       \ll(1+n)^{-\beta}.
$$
Both implied constants are absolute.

Now $\sum_n B_n<\infty$. The first term in (3) bounds
$\mathbb E R^\alpha$ after summation, by subadditivity for
$0<\alpha<1$ and monotone convergence. The second gives a finite
limit $K$ in (2), with
$$
 0\le K-K_m\le(\lambda C^\alpha)^{-m}\sum_{n>m}B_n .
$$

## 4. Strict exceedance across the geometric levels

Return to the original sequence with gaps appended on the right.
The next representative agrees with $A_n$ modulo $3^n$ and has
the same parity. It therefore equals $A_n$ plus a nonnegative
multiple of $2\cdot3^n$. Hence the last depth $M$ at one has
$$
 \Pr(M\ge m)=\Pr(A_m=1)=\lambda^m K_m .
$$
This tends to zero. Almost surely $M$ is finite and $R>0$,
since all terms after $M$ enter $R$. Write
$$
 S_m=1+C+\cdots+C^m=D C^m-1/(C-1),\qquad W=S_M+R .
$$
For $S_{m-1}<z\le S_m$ and $m\ge1$,
$$
 0\le\Pr(W>z)-\lambda^m K_m\le\Pr(R>z-S_{m-1}).              \tag{5}
$$
In particular $M=m$ still counts at $z=S_m$. No independence
of $M$ and $R$ is needed.

The lower bound in (5) gives a lower limit at least
$\lambda K D^\delta$, since $S_{m-1}^\delta\lambda^m$
tends to $\lambda D^\delta$. Take $z=S_{m-1}+C^{\theta m}$
with $\delta/\alpha<\theta<1$. The error in (5) is at most
$C^{-\alpha\theta m}\mathbb E R^\alpha=o(\lambda^m)$ by (1).
As $z/S_{m-1}\to1$, this attains the lower limit.

At $z=S_m$ the error is at most
$C^{-\alpha m}\mathbb E R^\alpha=o(\lambda^m)$, giving
$K D^\delta$ along these levels. For the global upper bound,
fix $0<\epsilon<1$ and put $y=(1-\epsilon)z$. Then
$$
 \Pr(W>z)\le\Pr(S_M>y)+\Pr(R>\epsilon z).
$$
For $S_{m-1}\le y<S_m$ the first term equals $\lambda^m K_m$.
Multiplying by $z^\delta$ gives at most
$(1-\epsilon)^{-\delta} S_m^\delta\lambda^m K_m$, which tends
to $(1-\epsilon)^{-\delta} K D^\delta$. The scaled second term
tends to zero since $\alpha>\delta$. Letting $\epsilon$ decrease
to zero proves the upper limit.
