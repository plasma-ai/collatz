---
name: theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_proof
desc: |
  Use the repeated summands estimate above a height cutoff.
  Compare two departures one period apart near a low value
  to bound the discarded length and the next starting height.
tags: []
sources: []
created: 2026-12-22T23:03:21Z
updated: 2026-12-22T23:05:02Z
---

# theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_proof

***

Use the notation of
[[theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_index|L14201]].
Put $h_i=\log_2 x_i$, $a=\theta-1$ and $C=3\theta/(1+\theta)$.
First we bound the length of a stretch of high departures by
counting each different word in a partition once. A low departure
can interrupt this estimate. The cost of starting again depends
on how many ones occur in the part we discard.

## 1. Heights and repeated words

On any interval $[i,i+n)$ in the segment with $v$ odd departures,
$$
 h_{i+n}-h_i=\theta v-n+R,\qquad
 0\le R=\sum_{\substack{i\le j<i+n\\x_j\ {\rm odd}}}
        \log_2\left(1+\frac1{3x_j}\right)
 \le\frac{1+\ln L}{3\ln 2}.                                  \tag{2}
$$
Indeed the departures are distinct positive integers, so the
reciprocal sum is at most the first $L$ terms of the harmonic
series. There is no term for time $i+n$.

Suppose $i<j$ start identical $b$-letter words with $v$ ones,
$b\ge1$ and $j+b\le L$. Subtract the two affine compositions to get
$2^b(x_{i+b}-x_{j+b})=3^v(x_i-x_j)$. Thus $2^b$ divides the
nonzero difference $x_i-x_j$ and
$$
                         b\le\max(h_i,h_j).                    \tag{3}
$$
The two words may overlap.

For a single piece of period $p<L$, compare $0,p$ with $b=L-p$.
Since $x_p+1\le(3/2)^p(x+1)$, (3) gives
$L\le h_0+\theta p+1$. This also holds when $p=L$ without
comparing any states. For sharpness of the initial height term
take $x=2^L-1$. Then $x_i=3^i2^{L-i}-1$ for $0\le i\le L$.
The departures strictly increase and are all odd. Hence $P_r=1$
for every $r$, while $h_0/L\to1$.

For the rest of the proof fix $r\ge2$ and any partition as in
the statement. We can take $h_0\le L$, since otherwise (1)
already holds. Then $0\le h_i\le2L$ throughout by $Ty\le2y$.
Fix $0<\eta<1/2$ and set
$$
                       H=\eta L,\qquad E=H+\log_2(2L).
$$
Call a departure low if $h_i<H$ and high otherwise.

## 2. Counting a word once at high departures

We use `prop_repeated_summands` in
`paper/parts/p07_machinery/separation_lemmas.tex`.
Its proof uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
at $\infty,2,3$. Here is the specialization needed. Along a
sequence $L\to\infty$ suppose
$$
          2^t3^{-u}y=z+\sum_i D_i c_{j_i}
$$
for positive integers $y,z$, nonnegative integers $t,u$,
products $D_i$ of integer powers of two and three, and nonzero
rationals $c_j$ with denominators supported on two and three.
Fix the numbers of terms and generators and the indices $j_i$.
Suppose $z,D_i,c_j$ have logarithmic height $O(L)$, meaning
the binary log of the larger of the absolute reduced numerator
and the denominator. If $|D_i c_{j_i}|\le z2^{-\delta L}$ for
some fixed $\delta>0$ at every term, then
$$
 t\le \log_2 z+\sum_j\omega(c_j)+o(L),\qquad
 \omega(c)=\log_2\max(1,|c|\,|c|_2\,|c|_3).                   \tag{4}
$$
Here $|p|_p=p^{-1}$. The common denominator has part prime
to six equal to one. In the several-prime estimate behind (4),
$2^t3^{-u}y$ supplies valuation at least $t$ at two and $z$
supplies nonnegative valuation at three.

Take a group of $t$ consecutive high departures starting at $s$.
Write $J_i$ for the number of ones in the first $i$ letters
of this group and $B_i=2^i3^{-J_i}$. Uniformly for $0\le i\le t$,
$$
 B_i x_{s+i}
 =x_s\prod_{\substack{0\le j<i\\x_{s+j}\ {\rm odd}}}
                \left(1+\frac1{3x_{s+j}}\right)
 =x_s\big(1+O(L2^{-H})\big).
$$
This product is nondecreasing. The end state may be low,
though $h_{s+t}\ge H-1$ since a step loses at most one bit.

Partition the group into a bounded number of words, called
tiles. For a tile $U$ of length $d$ beginning at local date $b$
with ones at positions $0\le i_1<\cdots<i_v<d$ within the tile,
$$
 B_{b+d}x_{s+b+d}-B_b x_{s+b}=B_b c(U),\qquad
 c(U)=\frac{A(U)}{3^v},\qquad
 A(U)=\sum_{j=1}^v 2^{i_j}3^{v-j}.
$$
Omit zero increments. Since $i_j\le d-v+j-1$,
$$
 A(U)\le 2^{d-v}(3^v-2^v),\qquad
 \omega(c(U))\le\log_2 A(U)\le d+a v                         \tag{5}
$$
for the remaining tiles. The middle bound removes the powers
of two and three. Both $B_b$ and $c(U)$ have height $O(L)$.
Each nonzero increment is at most the total increase, so
it is at most $x_s2^{-\eta L/2}$ for large $L$.

Sum the increments and apply (4) with $y=x_{s+t}$, $z=x_s$,
$u=J_t$, $\delta=\eta/2$. Use one generator for all copies
of each tile word. We obtain
$$
         t\le h_s+\sum_{\text{distinct }U}(d(U)+a v(U))+o(L). \tag{6}
$$
The error is uniform for fixed $\eta$ and a fixed bound on
the number of tiles. Otherwise a sequence with linear excess
has a subsequence fixing the number of nonzero terms, their
generator indices and the number of generators. The height
bounds are uniform, so (4) with scale $L$ contradicts this
excess. This also covers groups short compared with $L$.

## 3. Accounting for all starts

From each original piece retain at most one high fragment,
possibly the whole piece. Join adjacent retained fragments
into groups before using (6). For a piece of period $p$ let
$k$ count the ones in the first $p$ letters. Every full period
has that count, even when the retained fragment starts partway
through the period.

Set $q=p\lceil H/p\rceil$ and split the fragment into full
$q$-letter words and one remainder of length $b<q$. Split
each full word after $b$ letters, omitting empty parts. The
full words agree and the remainder repeats their prefix.
If there is no full word, take just the fragment. The distinct
tiles in the fragment have total length at most $q$ and
total odd count at most $k+q-p$, by extending to a full
$q$ letters in the periodic word. Thus their cost in (6)
is at most
$$
       q+a(k+q-p)\le p+a k+\theta H.                          \tag{7}
$$
Each full word accounts for at most two tiles and has length
at least $H$. Each fragment supplies at most one remainder.
Thus there are at most $2L/H+r$ tiles over all groups.
Repeated tiles in different fragments can be counted in both
for an upper bound.

Charge each retained fragment $p+a k$ and each discarded
interval $[i,j)$ the amount $j-i+h_j$. Every group starting
at $s>0$ follows a discarded interval ending at $s$, so its
initial height in (6) has been paid. Extra end heights from
consecutive discards or a final discard are nonnegative. A
group starting at zero uses the original $h_0$. Consequently
$$
 L\le h_0+\sum_{\text{pieces}}\text{charge}
             +r\theta H+o_{r,\eta}(L).                         \tag{8}
$$
There are at most $r$ groups. We show how to keep each piece's
charge at most $Cp+O(E)$ with an absolute implied constant.

## 4. A first low departure

Use local indices $0,\ldots,\ell$ in the piece, writing $h_i$
for the local heights. Put
$$
                     d=\ell-p,\qquad \Delta=\theta k-p.
$$
If there is no low departure, retain the whole piece at cost
$p+a k\le\theta p<Cp$. Otherwise, when $\Delta\le H$, take
the **first** low departure $c$, so $0\le c<\ell$.

**If $c\ge p$**, retain $[0,c)$ and discard $[c,\ell)$.
The starts $c-p,c$ share $\ell-c$ letters, and $h_{c-p}>h_c$
by the choice of $c$. By (3) and (2),
$$
                  \ell-c\le h_{c-p}\le H+p-\theta k.
$$
At most $H$ letters extend beyond one period in the suffix.
Its odd count is therefore at most $\min(k,p-\theta k)+H$.
By (2) its length plus end height equals $h_c$ plus $\theta$
times that count up to $O(\log_2(2L))$. The combined charge
is at most
$$
       p+a k+\theta\min(k,p-\theta k)+O(E)\le Cp+O(E).
$$
The expression before the error increases up to $k=p/(1+\theta)$
and decreases thereafter. Its value there is $Cp$.

**If $c<p$**, discard the whole piece. If $d>c$, the departures
$c,c+p$ share $d-c$ letters. Both heights are $O(E)$ since
$h_{c+p}=h_c+\Delta+O(\log_2(2L))$. Thus $d\le c+O(E)$,
also true if $d\le c$. If $d>0$, the starts $0,p$ share $d$
letters and $h_p\le h_0+O(E)$, so $d\le h_0+O(E)$ as well.

The last $d$ letters copy the first $d$, even if they overlap.
By (2) at most $(c-h_0+H)/\theta$ ones precede $c$.
Since $(d-c)_+=O(E)$, at most $O(E)$ places of the first $d$
lie beyond this count. Using also $d\le h_0+O(E)$, the last
$d$ letters contain at most
$$
         \min\left(h_0,\frac{c-h_0}{\theta}\right)+O(E)
                      \le\frac{c}{1+\theta}+O(E)
$$
ones. Count at most $p-c$ further ones in $[c,p)$. Applying
(2) from $c$ to $\ell$ bounds the charge by
$$
 \ell+h_\ell\le c+\theta\left(p-c+\frac{c}{1+\theta}\right)+O(E)
           \le\left(1+\frac{\theta}{1+\theta}\right)p+O(E).
$$
The coefficient of $c$ in the middle expression is positive
since $\theta^2<1+\theta$. The final coefficient is less than $C$.

## 5. A last low departure

For a piece with a low departure and $\Delta>H$, take the
**last** low departure $c$.
Necessarily $c<p$, since otherwise the preceding $p$ steps
give $h_c\ge h_{c-p}+\Delta>H$. As above the count before
$c$ is at most $c/\theta+O(E)$. Thus
$$
            k\le p-\frac a\theta c+O(E).
$$

Put $\lambda=161/500$. If $c\le\lambda p$, discard $[0,c+1)$
and retain the remaining fragment if nonempty. Since
$h_{c+1}\le H+1$, the charge is at most
$$
 c+p+a k+O(E)\le
    \left(\theta+(1-a^2/\theta)\lambda\right)p+O(E).           \tag{9}
$$

If $c>\lambda p$, discard the entire piece. From (2) on
$[c,p)$ we have $h_p\le a(p-c)+O(E)$. Also $h_p>h_0$.
For $d>0$ comparison of $0,p$ gives $d\le h_p$.
For $d=0$ this bound needs no comparison. Write $v$ for
the number of ones in the last $d$ letters, equal to the
count in the first $d$. Then
$$
                  \ell+h_\ell=p+h_p+\theta v+O(E).
$$
For $d\le c$ use $v\le d\le h_p$ and $v\le c/\theta+O(E)$.
The charge is at most
$$
 \begin{aligned}
   p+a(p-c)+\min(\theta a(p-c),c)+O(E)
       &\le \left(1+\frac{a(1+\theta)}{1+\theta a}\right)p+O(E).
 \end{aligned}                                                 \tag{10}
$$
The maximum occurs where $c=\theta a(p-c)$. For $d>c$ use
$v\le c/\theta+d-c+O(E)$, giving the bound
$$
 \begin{aligned}
    p+(1+\theta)h_p-a c+O(E)
       &\le \theta^2p-a(\theta+2)c+O(E)\\
       &\le \left(\theta^2-a(\theta+2)\lambda\right)p+O(E).
 \end{aligned}                                                 \tag{11}
$$

For the constants, $2^{1981}<3^{1250}$ and $3^{200}<2^{317}$
give $l=1981/1250<\theta<u=317/200$. Upper bounds for the
three coefficients in (9), (10) and (11) are respectively
$$
 u+\left(1-\frac{(l-1)^2}{u}\right)\lambda,\qquad
 1+\frac{(u-1)(1+u)}{1+l(l-1)},\qquad
 u^2-(l-1)(l+2)\lambda .
$$
Each is less than $1838/1000$, while $3l/(1+l)>1839/1000$.
This proves the required charge bound.

## 6. Uniformity

Return to global indices. Every use of (3) involved a positive
number of shared letters and hence two distinct departures,
even if $x_L$ repeats. Summing in (8) for a minimizing partition
gives
$$
              L\le h_0+C P_r(W)+O_r(E)+o_{r,\eta}(L).
$$
The constant in $O_r(E)$ is independent of $\eta$. Divide by
$L$ and take the upper limit of the excess over all eligible
starts as $L\to\infty$ at fixed $r,\eta$. The result is at most
a constant depending only on $r$ times $\eta$. Let $\eta$
decrease to zero to obtain (1).
