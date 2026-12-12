---
name: theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes/_proof
desc: |
  Summing over higher frequency digits and counting binary
  transitions bound a product of Fourier sums. Character
  orthogonality gives a strictly decreasing path in each class.
tags: []
sources: []
created: 2026-12-12T04:32:37Z
updated: 2026-12-12T04:32:37Z
---

# theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes/_proof

[[theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes/_index|..]]

***

Let $S$ take a positive odd $x$ to the odd part of $3x+1$.
The gap at $x$ is $v_2(3x+1)$. We use no external estimates.

Let $q\ge2^{40}$ be an integer.
Given any class $y\bmod3^q$ and any positive odd $z$ coprime to 3, put
$$
 r=\lceil q^{5/2}\rceil,\qquad h=\lceil\log_3(10000r)\rceil,\qquad L=2\cdot3^h.
$$
There exists a nonperiodic positive odd $M\equiv y\bmod3^q$ with
$S^{r+1}(M)=z$. All gaps in this path for the odd Syracuse map $S$
are at least 4. We have
$$
 r(L+1)<\log_2(M/z)<(r+1)(L+3)+9<4rL<250000q^5. \tag{1}
$$
In particular $M>2^{16}$ and $r+1<0.1\log_2(M/z)$.

The construction uses a separate interval for each cumulative
gap on the path. Section 4 translates the problem into an estimate
for a product of Fourier sums at consecutive powers of three.
Section 1 controls the cost of summing over the higher digits of
a frequency. Section 2 bounds high moments at one level by counting
changes of bit in binary words. Section 3 combines these bounds.

## 1. Summing over higher digits

For arbitrary fixed intervals $I_t$ of $L$ consecutive nonnegative
integers define
$$
 f_t(a)=\left|L^{-1}\sum_{X\in I_t} e(a2^X/3^t)\right|,
 \qquad e(x)=\exp(2\pi i x).
$$
Throughout, $20000r\le L<60000r$, and $64\le h<q$.
For every positive integer $m$, $v_3(4^m-1)=1+v_3(m)$
by binomial expansion at each cubing and for the remaining exponent
prime to 3. Thus 2 runs through the units modulo $3^j$
with period $2\cdot3^{j-1}$. The additive character sum of its
powers at any unit frequency over this period is zero when $j\ge2$,
by subtracting the multiples of 3 from the full sum. The period
divides $L$ whenever $j\le h+1$.

Fix $k\ge1$ and a residue $a_0\bmod3^k$. We call a residue
modulo $3^{k+n}$ agreeing with it an extension. Put $b=32$
and $s=2/b=1/16$. For all $n\ge2$ we claim
$$
 F_n(a_0)=\sum_{\substack{a\bmod3^{k+n}\\a\equiv a_0\bmod3^k}}
      f_{k+n-1}(a)f_{k+n}(a)
      \prod_{i=1}^{n-2}f_{k+i}(a)^s
       \le C=\frac{3\sqrt3}{2}.                                  \tag{2}
$$
For $1\le i\le2b+1$, the sum of $f_{k+i}^2$ over all
$3^i$ extensions is at most $3/2$. On expanding the square,
orthogonality keeps only pairs of exponents with
$2^X\equiv2^{X'}\bmod3^i$, so the bound is
$3^i L^{-2} L^2/(2\cdot3^{i-1})$.
When $2\le n\le2b+1$, use Cauchy–Schwarz on the last two factors.
The squared sums are at most $3(3/2)$ and $3/2$, since the last
digit is free in the first sum. This gives (2).

For each extension $A$ by $b$ digits write
$W(A)=\prod_{i=1}^b f_{k+i}(A)^s$, and write $U(a_0)$
for the maximum of these weights. Define $U(A)$ in turn by
starting from $A$, on the next $b$ levels. We have
$$
                         \sum_A U(A)\le1.
$$
Indeed for each $A$ select a single further extension $a_A$
attaining the maximum for the whole next block. At each level
$t=k+b+j,\ 1\le j\le b$, the unit vectors
$(e(a_A2^X/3^t)/\sqrt L)_{X\in I_t}$ are pairwise orthogonal.
The difference of two frequencies has valuation between $k$
and $k+b-1$, so its reduced denominator is $3^i$ with
$2\le i\le2b$. Complete periods give the orthogonality.
Bessel's inequality against the constant unit vector and
Hölder's inequality give
$$
 \sum_A U(A)=\sum_A\prod_{j=1}^b(f_{k+b+j}(a_A)^2)^{1/b}
 \le\prod_{j=1}^b\left(\sum_A f_{k+b+j}(a_A)^2\right)^{1/b}\le1.
$$
For $b+2\le n\le2b+1$ the first $b$ factors are disjoint from
the last two. Keeping their maximum gives $F_n(a_0)\le C U(a_0)$.
Induct on $n$ from this range. For $n\ge2b+2$,
$$
 F_n(a_0)=\sum_A W(A) F_{n-b}(A)
      \le C U(a_0)\sum_A U(A)\le C U(a_0).
$$
This proves (2) for every length.

## 2. The binary word estimate

For every $t\in[q+2,r-1]\cap\mathbb Z$ we prove
$$
 \sum_{\substack{a\bmod3^t\\3\nmid a}} f_t(a)^{0.88\,t\ln t}
 \ \le\ 14q^{-1.19}. \tag{3}
$$
In this proof $\ln$ denotes the natural logarithm. Let
$B=\lceil t\log_2 3\rceil$, so $B+1\le1.586t$.
For a word of $B$ bits let $m$ be its number of transitions between
consecutive bits. A transition at index $i$ means that bits $i$
and $i+1$ differ, with indices starting at 1. Divide the ordered
transition indices into clusters by starting a new cluster whenever
the gap exceeds 2. Mark the last index of each cluster if that index
is at most $B-3$. Write $j$ for the number of marks, and put
$$
 \sigma=0.19m+2.75j.
$$
**Counting.** Over all words,
$$
 \sum_{\rm words} t^{-0.35\sigma}<12. \tag{4}
$$
Indeed $T=t^{-0.0665}<0.159$. Given the last index, a cluster of
$d\ge1$ transitions has at most $2^{d-1}$ choices, so the sum of
its transition weights is at most $T/(1-2T)$. There is at most one
unmarked cluster, with last index $B-2$ or $B-1$. Including the
possibility of no such cluster costs at most $1/(1-2T)$. For marked
clusters choose their $j$ endpoints in at most $B^j/j!$ ways,
each costing a further $t^{-0.35(2.75)}$. Allowing both initial bits
and ignoring overlap restrictions gives the upper bound
$$
 \frac{2}{1-2T}\exp\left(\frac{B t^{-1.029}}{1-2T}\right)<12,
$$
since $1.586t^{-0.029}<0.711$.

**Cost in the average.** Fix a unit $a$. Write
$u_X=\{a2^X/3^t\},\ z_X=e(u_X)$, and
$E_X=1-\Re z_X$. For $X$ such that
$[X-2,X+B-2]\subseteq I_t$, take the word consisting of the first
$B$ binary digits of $u_X$. It satisfies
$$
 \sigma_X\ \le\ \sum_{v=X-2}^{X+B-2} E_v. \tag{5}
$$
Each transition at $i$ has $u_{X+i-1}\in[1/4,3/4)$, costing
at least 1, for a total of at least $m$. At a mark the four digits
starting at $i$ are 0111 or 1000. Thus the distance of
$u_{X+i-1}$ from the nearest integer is at least $7/16$. The two
previous distances are at least $7/32$ and $7/64$, by doubling.
The three costs sum to at least
$$
 (1-\cos(7\pi/8))+(1-\cos(7\pi/16))+(1-\cos(7\pi/32))>2.94 .
$$
These triples are disjoint for distinct marks, whose indices differ
by at least 3. Each transition other than a mark costs at least another
$0.19$ above this accounting. Outside the triples it costs at least 1.
Inside a triple it must be one of the two preceding indices, whose
charged lower bounds are both below $0.81$, so the cost of at least
1 improves the charge by more than $0.19$. This proves (5) since
$2.94j+0.19(m-j)=\sigma$.

At fixed $X$ the words for distinct $a$ are distinct since
$2^{-B}<3^{-t}$. At fixed unit $a$ they are also distinct as $X$
varies in $I_t$, since $h<t-1$ and the full period exceeds $L$.
Let $G_a$ consist of all $X$ satisfying the interval condition for
(5) and $\sigma_X\ge U=7\ln q/\ln t$. By (4) there are at most
$12t^{0.35 U}=12q^{2.45}$ words with $\sigma<U$. Thus
$|G_a|\ge L-B-1-12q^{2.45}>0.999L$, since
$L\ge20000r$, $t\le r$ and $q^{2.45}<r$.

Write $\mu=L^{-1}\sum_{X\in I_t} z_X,\ f=|\mu|$, and
$p=1-\Re\mu$. Summing (5) gives
$U|G_a|\le\sum_{X\in G_a}\sigma_X\le(B+1)Lp$,
in particular $1/L<p/10^4$.
For $f\ge e^{-0.05}$ put $d=-\ln f$. From $z_{X+1}=z_X^2$,
$$
 |\mu-\mu^2|\le 1-f^2+2/L.
$$
Indeed the mean of $z_X^2$ differs from $\mu$ by at most $2/L$,
and the mean of $(z_X-\mu)^2$ is bounded in absolute value by
the mean square $1-f^2$. It follows that
$$
 p=\tfrac12(1-f^2+|1-\mu|^2)
 \le \frac{1-f^2}{2f^2}+\frac{3}{L}
 =\frac{e^{2d}-1}{2}+\frac{3}{L}
 \le 1.052d+\frac{3}{L}\le1.053d .
$$
For the first inequality square $|1-\mu|\le (1-f^2+2/L)/f$.
For the last two use convexity through $d=0.05$ and move
$3/L<0.0003p$ to the left. Hence the average of $\sigma_X$ over
$G_a$ is at most $1.586(1.053)td/0.999<1.68td$.
Since $0.52(1.68)<0.88$,
convexity yields
$$
 f^{0.88\,t\ln t}
 \le |G_a|^{-1}\sum_{X\in G_a}t^{-0.52\sigma_X}
 \le \frac{q^{-1.19}}{0.999L}\sum_{X\in G_a}t^{-0.35\sigma_X}.
$$
Sum first over such units. At each $X$ the distinct words and (4)
bound the last sum over units by 12. All other units together cost
at most $3^t e^{-0.05(0.88)t\ln t}\le e^{-0.12t}<q^{-1.19}$.
This proves (3).

## 3. The product bound

For $1\le u\le q$ put $m=u+r$.
All ranges $u+2,\ldots,m$ include $J=[q+2,r-1]\cap\mathbb Z$.
Set $A_t=0.88t\ln t$. Starting with $P_{q+1}=0$, define
weights in increasing order by the recursion
$$
 \lambda_t=\min\{1-P_{t-1},(1-sP_{t-1})/A_t\},
 \qquad P_t=P_{t-1}+\lambda_t.
$$
They sum to 1. Otherwise
$1-sP_{r-1}=\prod_{t\in J}(1-s/A_t)
\le\exp(-s\sum_{t\in J}1/A_t)<1-s$, a contradiction.
For the last step use
$$
 \sum_{t\in J}\frac1{t\ln t}
 \ge\ln\frac{\ln r}{\ln(q+2)}>0.91>0.88\cdot16\ln(16/15).
$$
The weighted arithmetic-geometric mean inequality gives
$$
 \prod_{j=u+2}^m f_j(a)
 \le \sum_{t\in J}\lambda_t f_t(a)^{A_t} f_{m-1}(a) f_m(a)
            \prod_{j=t+1}^{m-2} f_j(a)^s .
$$
Indeed the power at $t\in J$ in the weighted geometric mean
is $\lambda_t A_t+sP_{t-1}\le1$. The last two levels are
above $J$ and have power 1. All other powers are between
0 and 1. Every factor is at most 1. Omit terms of zero weight.
Sum over units, first summing the extensions from each prefix
modulo $3^t$ by (2), then using (3). Thus
$$
 \sum_{\substack{a\bmod 3^m\\3\nmid a}}\prod_{j=u+2}^m f_j(a)
        \le C\cdot14 q^{-1.19}.                                  \tag{6}
$$
Even summed over all $u$ this costs less than 1 since $q\ge2^{40}$.

## 4. Applying the product estimate

The order of 2 modulo 9 is six. Choose one of the two integers $4\le d\le9$ giving
$2^dz\equiv4$ or $7\pmod9$ so that the positive odd unit
$z'=(2^dz-1)/3$ is nonperiodic. At most one is on a cycle since both
map to $z$, which has only one cycle predecessor if periodic.
If $z$ is off cycles neither predecessor can be periodic.

Take $X_0=0$ and independent uniform $X_m$ in the length-$L$
intervals starting at $m(L+3)$, $1\le m\le r$. The gaps $X_{m+1}-X_m$ are at least 4. Define
$$
 N_k=z'2^{X_r}-\sum_{m=k}^{r-1}3^{r-1-m}2^{X_m}.
$$
If $3^r\mid N_0$, then $3^{r-k}2^{X_k}\mid N_k$ by deleting
terms and using coprimality. The quotients
$y_k=N_k/(3^{r-k}2^{X_k})$ satisfy
$y_r=z'$ and $3y_k+1=2^{X_{k+1}-X_k}y_{k+1}$.
They are odd and positive by downward induction. Conversely an
integral inverse path gives $3^r\mid N_0$ by substitution.
For fixed $X_r$, $L/3$ choices at each $X_m,\ m=r-1,\ldots,2$,
permit an integral unit inverse step by reduction modulo 9. At $X_1$
the two admissible classes modulo 6 have the same parity and give
opposite nonzero outputs modulo 3. Exactly $L/6$ choices therefore
also permit the final step to $y_0$ to be integral. This gives
$3^r\Pr(3^r\mid N_0)=3/2$.

Expand $3^{q+r}\Pr(N_0\equiv3^r y\bmod3^{q+r})$ by character
orthogonality. The frequencies divisible by $3^q$ contribute
$3^r\Pr(3^r\mid N_0)=3/2$, since $3^r y$ vanishes
modulo $3^r$. For every other character write the frequency
as $3^{q-u}a$ with $1\le u\le q$, $a\bmod3^{r+u}$ a unit.
The factors from $X_1,\ldots,X_{r-1}$ in absolute value are
$f_{u+1+m}(a)$, with that level's interval the one chosen for $X_m$.
Bound the last factor by 1. Equation (6) bounds the entire error by
less than 1. A tuple therefore exists with $M=y_0\equiv y\bmod3^q$.
It is off cycles because it reaches $z'$. Telescoping
$y_k<3y_k+1\le4y_k$ gives
$2^{X_r-2r}z'\le M<2^{X_r}z'$. This proves (1) from
$z<z'<2^9z$ and $r(L+3)\le X_r<(r+1)(L+3)$.

Finally $4rL<240000r^2<250000q^5$, as $r<1.001q^{5/2}$.
The last gap $d$ is at least 4 as well. Each step decreases
strictly since $3x+1\le4x$.
