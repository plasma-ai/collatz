---
name: theory/g2_divergence/L13809_interruptions_of_periodic_parity/_proof
desc: |
  Subtract rational periodic orbits, locate interruptions
  near grid points and propagate equal sums. A common
  terminal date separates all the sums. Counting them
  at their starting dates gives the contradiction.
tags: []
sources: []
created: 2026-12-12T22:07:48Z
updated: 2026-12-12T22:07:48Z
---

# theory/g2_divergence/L13809_interruptions_of_periodic_parity/_proof

[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|..]]

***

Use the notation of the statement. Write $\theta=\log 3$
and $u(j)$ for the number of odd inputs before time $j$.

## 1. Comparing with a periodic word

Discarding incomplete periods and interruptions gives
$$
 |u(j)-\sigma j|\le (k+1)p+kb\le F,\qquad F=(k+1)H .
$$
Each interval $[i,j)$ therefore has affine multiplier at
most $2^{g(j-i)+2\theta F}$. Keep the positive initial
term for the lower bound and sum the at most $N$ injections
of $1/2$ for the upper bound to get, with $g_+=\max(g,0)$,
$$
         2^{gj-\theta F}\le x_j
               \le 2^{g_+ j+O(F+\log(2N))}.                   \tag{4}
$$

For a word of period $d$ with $a$ ones, a full period acts
by $v\mapsto(3^a v+P)/2^d$ with $0\le P\le d\,3^d$.
Here the branches are prescribed even when the argument
is rational. The fixed point $P/(2^d-3^a)$ and all its
successive images have a common denominator $|2^d-3^a|$
and magnitude at most $d\,3^d$. Indeed the images are the
fixed points of the rotated words. The denominator is
nonzero. For $g>0$ all these points are negative.

On a stretch of length $\ell$ beginning at $i$, let $r_i$
be this fixed point in the corresponding phase. If
$x_i\ne r_i$, then the difference after $\ell$ steps
gives
$$
        2^\ell\mid |2^d-3^a|(x_i-r_i)
$$
since the multiplier numerator is odd. Thus
$\ell\le g_+N+O(F+\log(2N))$ by (4). If $x_i=r_i$, then
$g\le0$, and distinctness forces $\ell\le d$. Summing
lengths including interruptions gives
$$
 N\ll (k+1)\big(g_+ N+(k+1)H+\log(2N)\big).
$$
Since $\log(2N)\ll\sqrt{NH}$ as $K\to\infty$, either
$k+1\gg \sqrt{N/H}$ or $(k+1)g_+\gg1$. This proves (2)
and the square root bound of (3).

For $g\le0$ and distinct inputs the product identity gives
$$
 0\le\log x_N
 =\log x+\theta u(N)-N+
  \sum_{j<N,\ x_j\ {\rm odd}}\log(1+1/(3x_j))
 \le gN+O(F+\log(2N)).
$$
The sum is bounded by a constant times the first $N$ terms
of the harmonic series. Use $\log(2N)\ll\sqrt{NH}\ll F$
to finish (3).

## 2. Integer errors at interruptions

It remains to prove (1). Assume $k\le K^2/g$ since a larger
$k$ suffices. In fact $\log(1+8g)\ge g$ for $0<g\le\theta-1$
and $\log(96/g)>1$. Put
$$
 A=F+\log(2N)\ll HK^2/g .
$$
On each nonempty stretch use the periodic rational sequence
of Section 1. At dates in an interruption put $r_j=0$.
Take the continuation of the last nonempty part at $N$,
using zero for a final interruption. Let $D$ be the product
of the denominators in Section 1, one per nonempty stretch,
so $\log D\ll F$. Then the integers $Y_j=D(x_j-r_j)$ obey
$$
 2Y_{j+1}=3^{u(j+1)-u(j)}Y_j+\delta_{j+1},
 \qquad |\delta_{j+1}|\le 2^{O(F)}.                            \tag{5}
$$
An interruption $[a,b')$ can contribute errors at integer
dates in $[a,b']$, including both ends. All errors are in
the union of these closed intervals. This also covers a
change of word at an empty interruption.

For integers $s,t\ge0$ with $s+t\le N$ use
$$
 Z(s,t)=3^{\lceil F\rceil+3+\lfloor\sigma s\rfloor+
                    \lfloor\sigma t\rfloor-u(s+t)}Y_{s+t}.
$$
The exponent lies between zero and $O(F)$. Advancing one
step in $t$ multiplies $Z$ by
$3^{\lfloor\sigma(t+1)\rfloor-\lfloor\sigma t\rfloor}/2$
and adds an error. Twice the error is integral, of size
$2^{O(F)}$, and zero off the dates in (5). The same rule
holds with $s,t$ exchanged.

## 3. Locating the interruptions

Use consecutive disjoint windows $[m,(1+8g)m)$ with real
endpoints starting at $m_0=Hg^{-4}K^{12}$. Keep only full
windows ending at or before $N$. In each window omit a
margin of $2b+2$ from both ends for counting interruptions.
Let $k_m$ count the closed intervals of Section 2 meeting
the remaining interior in an integer date. No interval
is counted twice since it has length at most $b$.

We prove
$$
 k_m\log(96/g)\ \ge\ \log(g^4m/H)-O(\log K).                  \tag{6}
$$
Set $Q=\lceil K^2/g\rceil$. Suppose
$$
                Q(96/g)^{k_m}\le g^3m/(HK^5).
$$
Take one of the specified dates $j$ per counted interval.
Use the vector of fractional parts of $Q(j-m)/(8gm)$
and its integer multiples from zero through
$\lceil48/g\rceil^{k_m}$. Partition each circle into
$\lceil48/g\rceil$ equal intervals. Subtracting two
multiples in the same box and multiplying their index
difference by $Q$ gives
$$
 Q\le q\le g^3m/(HK^5),\qquad M=8gm/q,\qquad
                  \|(j-m)/M\|\le g/48 ,
$$
where the norm denotes distance to an integer. With no
specified dates take $q=Q$. Uniformly we have
$$
                  A=o(gM),\qquad M=o(g^2m).
$$
Indeed $gM\ge 8HK^5/g$ and $M\le8g^2m/K^2$.

Set $h=\lfloor gM/24\rfloor$ and
$$
 \begin{aligned}
 n&=\lfloor(1+4g)gm/M\rfloor,\qquad l_*=q-n-1,\\
 s_i&=\lfloor m+(i+1)M\rfloor-h &&(0\le i<n),\\
 t_l&=\lfloor lM\rfloor &&(0\le l\le l_*).
 \end{aligned}
$$
Both $n$ and $l_*$ grow since $n=\lfloor(1+4g)q/8\rfloor$.
The dates $s_i+t_l$ range from at least $m+M-h-2$ to
at most $(1+8g)m-M-h$. Thus every date used lies in
the trimmed interior. In each interval
$(s_i+t_l,s_i+t_{l+1}]$ all errors in (5) are within
the first $r=\lceil gM/12\rceil$ steps. Indeed its left
endpoint precedes $m+(i+l+1)M$ by between $h$ and $h+2$.
Each error date is within $gM/48+b$ of a grid point.
This is less than $h$ and its sum with $h+2$ is less than
$r$ for large $K$. The right endpoint precedes the next
grid point by at least $h$.

## 4. Propagating an equality

For $d=t_{l+1}-t_l=M+O(1)$ write
$c_j=\lfloor\sigma(t_l+j)\rfloor-\lfloor\sigma t_l\rfloor$.
Then
$$
 2^d Z(s_i,t_{l+1})=3^{c_d} Z(s_i,t_l)+3^{c_d-c_r}e_{il},
 \qquad |e_{il}|\le 2^{(1+g)r+O(A)} .                        \tag{7}
$$
The $e_{il}$ are integers. After extracting the odd factor
the multiplier for an error at step $j\le r$ is
$2^{j-1}3^{c_r-c_j}$. Its logarithm is at most
$(1+g)r+O(1)$.

Take digit lists $0\le v_i<B=\lfloor2^{(1-g/6)M}\rfloor$,
with integer entries. Two equal sums
$X_l(v)=\sum_{i<n}v_i Z(s_i,t_l)$ give equal sums of
the $e_{il}$ modulo $2^d$ by (7). The difference in the
error sums has magnitude at most
$$
 2nB\,2^{(1+g)r+O(A)}
 \le 2^{(1-g/6+(1+g)g/12)M+O(A)}<2^d
$$
since $g\le\theta-1<0.585$ and $A=o(gM)$.
Thus these error sums agree as integers, giving equality
at the next shift. Equality at $l=0$ persists to $l_*$.

## 5. Separating the final sums

Put $t=t_{l_*}$ and $S=s_{n-1}-s_0=(1+4g)gm+O(M)$.
The number
$$
 P(v)=\sum_i v_i\lambda_i,\qquad
 \lambda_i=3^{\lfloor\sigma s_i\rfloor-\lfloor\sigma s_0\rfloor}
                                    2^{s_0-s_i}
$$
has denominator dividing $2^S$ and determines all digits.
In $2^SP(v)$ reduce modulo $2^{s_{n-1}-s_{n-2}}>B$ to
recover the last digit by its odd coefficient. Subtract,
divide by this power of two and repeat.

Expand about the common terminal date. With
$W=Z(s_{n-1},t)/\lambda_{n-1}$, we have
$$
 |Z(s_i,t)-\lambda_i W|\le2^{O(A)},\qquad
 \log W\ge g(s_0+t)-O(A).
$$
Indeed in solving backwards in $s$ an error at distance
$j$ has multiplier $O(2^{-gj})$. Even summing $N$ errors
costs only $2^{O(A)}$. The lower bound uses (4), $r_j\le0$
and $\log\lambda_{n-1}=gS+O(1)$. Now
$s_0+t=(1+8g)m-S+O(M)$ and
$$
 g(1+8g)m-(1+g)S=(3-4g)g^2m+O(M).
$$
This exceeds any fixed multiple of $M+A$ for large $K$.
An equality of final sums therefore implies
$|P(v)-P(v')|\le 2nB\,2^{O(A)}/W<2^{-S}$, forcing the
lists to agree.

By (4) the initial sums have log range at most
$g(m+S)+O(M+A)$. But the logarithm of the number of
lists is $(1-g/6)S+O(M+A)$. The excess equals
$$
 (1-7g/6)(1+4g)gm-gm+O(M+A)
       =(17/6-14g/3)g^2m+O(M+A)>0
$$
for large $K$ since $g<0.585$. This contradicts injectivity.
It proves (6) by taking logarithms of the failed inequality
for $Q$.

## 6. Summing the windows

Write $\tau=\log(1/g)$, $a=\log(1+8g)$ and $U=K-4\tau$.
There are $\lfloor(U-12\log K)/a\rfloor$ full windows.
The right side in (6) at index $j$ starting with zero
is at least $ja-O(\log K)$. Since $U\ge K/5$ and
$a$ is bounded above, the sum is at least
$(1-o(1))U^2/(2a)$ uniformly. The inequality
$\sum_m k_m\le k$ now gives (1).
