---
name: theory/g2_divergence/L14340_ternary_precision_and_the_matching_past/_proof
desc: |
  Lift the periodic rational point backwards through the available
  odd steps. Identify first entry at the matching suffix, then
  count distinct signed sites to bound the multiplier before entry.
tags: []
sources: []
created: 2026-12-23T00:40:24Z
updated: 2026-12-23T00:40:24Z
---

# theory/g2_divergence/L14340_ternary_precision_and_the_matching_past/_proof

***

We prove [[theory/g2_divergence/L14340_ternary_precision_and_the_matching_past/_index|the return bounds of L14340]]
by elementary counting. Use the notation of the statement and
binary logarithms. The positive shortcut is $T=T_1$, where for
each positive odd $q$ we use the map on signed integers
$$
 T_q(u)=(3^b u+qb)/2,\qquad b=u\bmod 2\in\{0,1\}.
$$
Two inputs have the same next $k$ bits exactly when they agree
modulo $2^k$. Indeed each common step divides their difference
by two and multiplies it by an odd factor. Thus the $2^k$
residue classes give distinct words and exhaust all words.

## 1. First entry into a signed cycle

On the common past $[t,i)$ subtraction gives
$$
 2^{i-t}d=3^m(x_{t+p}-x_t).
$$
Hence $r\ge m$ and $a\le t$. Since each step adds zero or one
to $J$, the definition of $a$ gives $J_i-J_a=\min(r,J_i)$.
This proves (1).

The bits on $[t,i+p)$ repeat the lag word on $[i,i+p)$ backwards,
possibly ending with a partial copy at the left. If $j=0$, this
gives $m=0$ and $d=(1-2^p)x_i/2^p$. We treat this case separately
below. Suppose $j>0$. Write
$$
 2^p x_{i+p}=3^j x_i+c,\qquad
 e=\operatorname{sgn}(2^p-3^j),\qquad q=|2^p-3^j| .
$$
The coefficient $c$ is positive. In general the additive term
for a word of length $k$ with $s$ ones at positions
$0\le h_1<\cdots<h_s<k$ is
$$
 c_w=\sum_{\ell=1}^s 2^{h_\ell}3^{s-\ell}
$$
for $T$ after clearing $2^k$, and $q c_w$ for $T_q$.
Replacing zeros by ones only increases the sum, so
$c_w\le 3^k-2^k$.

The number $q$ is prime to six. Set $u_i=ec$. Then
$$
 qx_i-u_i=-e2^p d .
$$
Since $T_q(qx)=qT(x)$, the congruence modulo $2^p$ gives
the lag word at $u_i$ under $T_q$. The equation
$(2^p-3^j)u_i=qc$ gives $T_q^p(u_i)=u_i$.
Rotating the word shows that every site of this cycle has
magnitude at most $3^p-2^p$.

For $h=i-1,\ldots,a$ follow the true bits backwards by
$$
 3^{b_h}u_h=2u_{h+1}-qb_h,\qquad
 qx_h-u_h=\frac{2^{i-h}}{3^{J_i-J_h}}(qx_i-u_i).            \tag{6}
$$
The second identity follows by subtraction and gives integrality,
since $J_i-J_h\le r$. The first gives $u_h\bmod2=b_h$. Thus
these numerators form an actual signed path.

At a cycle site there is exactly one predecessor on the cycle,
even if its least period properly divides $p$. For a specified
bit the inverse equation has only one solution. Starting at $i$
and proceeding backwards, the bit of the cycle predecessor at
$h$ is $b_{h+p}$ so long as all later steps have followed the
cycle. This follows by using the known word for $h+p\ge i$
and the already matched bits otherwise. Thus (6) stays on the
cycle down to $t$. If $a<t$ the step at $t-1$ disagrees, and no
earlier site can lie on the cycle by determinism. In particular
$u_a,\ldots,u_t$ are distinct, since a repetition would already
give a cycle at its first occurrence. They are nonzero because
zero is fixed and $u_i\ne0$.

## 2. Counting small magnitudes

Take any interval of distinct nonzero $T_q$ sites of one sign.
For each $k\ge0$ count the sites with magnitude in
$[2^k,2^{k+1})$, setting aside at most $k$ final sites of the
interval so the next $k$ steps remain in it. Set
$\alpha=609/1000$. There are at most $2^{k H_2(\alpha)}$
sites with more than $\alpha k$ ones in those steps, where
$H_2(\alpha)=-\alpha\log\alpha-(1-\alpha)\log(1-\alpha)$.
Indeed the shell of one sign contains one representative
per residue modulo $2^k$. Each such word has probability at
least $2^{-k H_2(\alpha)}$ under independent bits with
$\Pr(1)=\alpha>1/2$.

The other sites have distinct images after $k$ steps. With
$s\le\alpha k$ ones, $c_w/2^k\le 3^s$ by the sum above.
Thus the images have magnitude at most $(2+q)3^{\alpha k}$.
On the negative interval the added term reduces the magnitude
since the image is still negative, giving $2\cdot3^{\alpha k}$
independently of $q$. The two strict exponent bounds
$H_2(\alpha)<\sigma$ and $\alpha\log 3<\sigma$ are the integer
comparisons
$$
 1000^{1000}<2^{966}\cdot609^{609}\cdot391^{391},\qquad
 3^{609}<2^{966}.
$$
Summing the shells, the number of sites of magnitude at most
$Y\ge1$ is $O_q(Y^\sigma)$, with an absolute constant on the
negative interval. The sum of reciprocal magnitudes is $O_q(1)$
by geometric summation since $\sigma<1$. In particular the
positive orbit at $q=1$ has an absolute reciprocal bound on
every distinct segment.

## 3. Uniform dependence on the denominator

For $a\le h\le t$ write $P=3^{J_t-J_h}2^{h-t}$. Multiplication
on the positive path gives
$$
 \frac{x_t}{x_h}
   =P\prod_{\substack{h\le s<t\\ b_s=1}}
           \left(1+\frac1{3x_s}\right)\le C P
$$
for an absolute $C$ by Section 2. Along the signed path the
same multiplier satisfies
$$
 P=\frac{|u_t|}{|u_h|}
   \prod_{\substack{h\le s<t\\ b_s=1}}
          \left|1+\frac q{3u_s}\right|^{-1}.
$$
Positive sites give factors at most one. Negative sites form a
single interval since a positive input stays positive. For a
negative odd input $-v$ the factor is $3v/|3v-q|$.
Above $2q$ its log is $O(q/v)$. Section 2 on the shells
$2^{k+1}q<v\le2^{k+2}q$ for $k\ge0$ bounds the total there by
$$
 O\left(\sum_{k\ge0}2^{-k}(2^k q)^\sigma\right)=O(q^\sigma)
$$
with an absolute constant.

There are $O(q^\sigma)$ remaining negative sites. For $v\le2q$
the factor is at most nine if the next magnitude is at least
$q/3$, since $|3v-q|=2|u_{s+1}|$. There is at most one odd step
from a negative site into $(-q/3,0)$. Once there, halvings keep
the path there until the next odd input crosses to positive.
There is at most one such crossing in all. Each of these two
possible exceptions costs at most a factor $6q$ by integrality.
This proves the bound $\exp(O(q^\sigma))$ for the whole product.
Using the cycle bound on $|u_t|$ gives, with an absolute $C_1$,
$$
 \frac{x_t}{x_h}\le
 \frac{\exp(C_1(p+q^\sigma))}{|u_h|}.                       \tag{7}
$$

Since $|u_h|\ge1$, (7) implies (2). For fixed $p$ we have
$q\le3^p$. Summing (7) over the two possible sign intervals
gives the reciprocal assertion of (3). Also (7) bounds every
$|u_h|$ by a constant depending only on $p$ times
$\max_{a\le s\le t}x_s/x_t$. Counting these sites by Section 2
proves the length assertion of (3).

## 4. One fixed escape

All its sites are distinct. The positive product estimate gives
$$
 \log x_n=\log x_0+\theta J_n-n+O(1)
$$
and thus $J_i\ge i/\theta-O_{x_0}(1)$. Each odd step at most
doubles the state, so $3^r\le |d|\le 2^{J_i+p}x_0$.
Since $\theta>1$, this gives $r<J_i$ eventually for
$p=O(\log i)$. In particular (1) then bounds $r-m$ by $t-a$.
After the first odd departure all sites are prime to three.
Thus when $j=0$ we have $r=v_3(2^p-1)=O(p)$ eventually and
$m=0$.

Suppose $\log x_n=\gamma n+o(n)$ with $\gamma>0$. For any
$\xi>0$ the errors $|\log x_n-\gamma n|$ through $i$ are at
most $\xi i$ except on a fixed initial interval where they are
bounded. Their maximum is thus $o(i)$. For $j>0$, (2) gives
$$
 \gamma(t-a)\le C_0(p+q^\sigma)+o(i).
$$
In the range of (4), $q^\sigma\le 3^{p\sigma}\le i^{1-\epsilon}$.
This proves (4) including the all-even case above. Only (2)
needs a constant independent of the lag.

Now fix $p$. If $r\ge\delta i$, (4) gives $i-t\ge\delta i-o(i)$.
On the periodic interval $m=(i-t)j/p+O(p)$. The product formula
gives $J_n=\alpha_* n+o(n)$ with $\alpha_*=(1+\gamma)/\theta$,
so $m=\alpha_*(i-t)+o(i)$. Thus $j/p=\alpha_*+o(1)$ at these
dates. If instead $f=v_2(d)\ge\delta i$, the two futures match
for exactly $f$ bits by the parity criterion. Hence
$$
 J_{i+f}-J_i=fj/p+O(p)=\alpha_* f+o(i+f).
$$
Again $j/p=\alpha_*+o(1)$. The finite set of possible fractions
at this lag gives eventual equality in (5).

If the limiting odd frequency exists, the product formula
gives a nonnegative limiting growth rate. When the frequency
is irrational and the rate positive, (5) excludes both linear
valuations. At rate zero,
$$
 v_2(d)+v_3(d)\le\log |d|\le\log(x_i+x_{i+p})=o(i)
$$
for fixed $p$.

Finally fix $\ell$ and suppose every block of length $\ell$
has strict multiplier expansion.
Each complete block in $[a,t)$ has multiplier at least
$1+2^{-\ell}$ by integrality. The remainder contributes at
least $2^{-\ell}$. Thus
$$
 2^{-\ell}(1+2^{-\ell})^{\lfloor(t-a)/\ell\rfloor}
 \le x_t/x_a .
$$
For $j>0$ the upper bound (2) gives $t-a=O_{p,\ell}(1)$.
For $j=0$ use the direct bound on $r$.

## 5. Changing the start

For $r\ge1$ congruent to one modulo $1705$, put
$$
 D=\frac{2^{26}3^r-4769305}{7153}.
$$
This is an integer. At $r=1$ it equals $27479$. For the period
use $7153=23\cdot311$, $3^{11}\equiv1\bmod23$ and
$3^{155}\equiv1\bmod311$. The successive squares of $3$ modulo
$311$ through exponent $128$ are
$3,9,81,30,278,156,78,175$, and $155=128+16+8+2+1$.
Since $7153$ is odd, all these $D$ agree modulo $2^{19}$.
They are odd and prime to three.

The first $19$ bits at $27479$ are $1110001011100101111$,
with twelve ones. Applying the word sum in Section 1 gives
$c_w=4769305$ and $3^{12}-2^{19}=7153$. Thus
$$
 T^{19}D-D=128\cdot3^r .
$$
Construct the past of $x_i=D$ by taking $r+1$ inverse odd
returns. Replace the current odd unit $y$ by $(2^g y-1)/3$,
choosing $g$ from $21,\ldots,24$ at the first replacement and
from $2,\ldots,5$ thereafter. In each range the two exponents
giving divisibility by three differ by two. Their powers differ
by a factor four, so at most one gives divisibility by nine.
Choose a gap for which the predecessor is prime to three. These
are genuine gaps because $y$ is odd. With $i$ the sum of the gaps, $i\asymp r$
and $J_i=r+1$. The site $2D$ immediately before $D$ is even
while the last bit of the lag word is one. Thus $t=i$ and $m=0$.

The earlier odd sites increase strictly in reverse and the
first exceeds $2^{19}D$. Each intervening even site is a power
of two times its next odd site. Uniqueness of the odd part
gives distinctness through $i$. Among earlier sites only powers
of two times $D$ can be at most $2^{19}D$. The next $19$ sites
all obey that bound. Their affine slopes in $D$ are distinct
by the powers of two in the reduced denominators. Each has a
factor three in its numerator because the first bit is odd.
Thus none is a power of two, and only finitely many $D$ can
give an equality between two different affine functions on
this finite list, including the powers of two times $D$.
This proves the asserted distinctness for large $r$.
