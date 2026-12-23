---
name: theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/_proof
desc: |
  Count overlaps of ternary progressions after 16 steps.
  Apply the bound to cumulative counts of endpoints by
  deficit from the tested height. A separate argument
  gives uniform decay assuming a hitting time bound.
tags: []
sources: []
created: 2026-12-23T04:47:24Z
updated: 2026-12-23T04:47:24Z
---

# theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/_proof

***

Use the [card's notation](_index.md). Sections 1 to 3 use
the [finite checks](evidence/_index.md). Only the last
application in Section 4 uses an asymptotic input.

## 1. Distinct images from an initial interval

Put $P=2^{16}$. For each $0\le k\le16$ form the set
$$
 Y_k=\{T^{16}(m):1\le m\le P,\ o_{16}(m)=k\}.
$$
For $m$ in this block, adding $uP$ for an integer $u\ge0$
leaves the sixteen parities unchanged. Indeed the difference
after $i$ steps is $u2^{16-i}3^{o_i(m)}$ by induction.
Thus for the first $B$ blocks of $P$ starts the image is
the union of the progressions
$$
 y+u3^k,\qquad y\in Y_k,\quad 0\le u<B.
$$
The finite check gives $\sum_k |Y_k|=19275$ and
$1\le y\le3^k$ on each level.

Add the progressions in order of increasing $k$. For each
$(k,y)$ take the largest $i<k$ for which the positive
representative of $y$ modulo $3^i$ belongs to $Y_i$, if
one exists. Set $d(k,y)=3^{i-k}$ in that case and zero
otherwise. At least $\lfloor B d(k,y)\rfloor$ terms are
already covered. Indeed, the first $\lfloor B3^{i-k}\rfloor$
terms are at most $B3^i$ and lie in the earlier progression
of that residue. This uses only one earlier progression,
so intersections with others require no correction.

The coefficient of $B$ in the resulting upper bound is
$$
 C=\sum_{k,y}(1-d(k,y))=38551/3.
$$
Taking $B=\lceil X/P\rceil$ bounds the image size by
$CB+19275\le(197/1000)X+33000$. Further steps cannot
increase a finite image size.

## 2. Costs outside the finite source interval

Each endpoint has at least the source $2^n x$. Choose one
maximizing source $m$ for each $1\le x\le R$. The choices
are distinct. Write $d=h-h_n(x)$ for its deficit.
The affine constant is nonnegative, so
$$
 m3^{h_n(x)}\le2^nx<j3^h,\qquad m<j3^d.                 \tag{1}
$$
In particular for $j\le29$ a source above
$M=29\cdot3^9-1=570806$ has $d\ge10$.

The normalized contribution of endpoints with chosen
source above $M$ is at most $R4^{-10}$. For $n\ge16$
there is a second bound. Let $A_r$ count these endpoints
with $d\le r$. By (1) and Section 1,
$$
 A_r\le (197/1000)j3^r+33000.
$$
Since $4^{-d}=(3/4)\sum_{r\ge d}4^{-r}$, their total
normalized weight is at most
$$
 \frac34\sum_{r\ge10}4^{-r}A_r
 \le 3(197/1000)j(3/4)^{10}+33000\,4^{-10}=:E(j).
 \tag{2}
$$
In particular $E(29)+2\cdot4^{-8}<1$.

## 3. Finite sources and all later dates

Start with count zero at each integer from one through
$M$. Advance each retained site once by $T$, adding its
parity to the count. At a collision keep only the maximum.
The discarded arrivals have the same future and cannot
overtake it. Thus at date $n$ the resulting table $H_n$
gives the largest count from these sources at each endpoint
they reach. Its contribution
$$
 4^{-h}\sum_{x\in\operatorname{dom}H_n,\ x\le R}4^{H_n(x)}
$$
covers every chosen source at most $M$, and may include
additional terms, which is harmless.

For $1\le n<300$, enumerate all $1\le h\le n$ with
$3^h>2^n$. Compute $j$ as the binary length of $3^h$
minus $n$ and use $R=\lfloor(j3^h-1)/2^n\rfloor$.
For the 5051 windows with $j\le29$, add $R4^{-10}$ to
the displayed contribution, replacing this extra term by
its minimum with $E(j)$ when $n\ge16$. The largest upper
bound occurs at $(n,h)=(48,48)$ and is strictly below one.

At dates 300 and 301 the entire table has two sites.
The counts at $(1,2)$ are respectively $(175,177)$ and
$(177,176)$. For $b=300,301$ we have
$3^{\max H_b+8}\le2^b$. Every two more steps preserve the
sites and increase the counts by one. Since $3<4$,
$3^{\max H_n+8}\le2^n<3^h$ holds thereafter for eligible
$h$. Thus the finite sources contribute at most $2\cdot4^{-8}$,
which suffices by (2). Finally $j$ is at most
$\lceil n\log_2(3/2)\rceil$, equal to 29 at date 49.

## 4. Sufficient hitting time bounds

In this section $j$ is unrestricted. Put $a=\log_3 4>1$.
By (1) every chosen source has weight $4^{-d}<(j/m)^a$.
Since $j\le n$, summing over distinct integers $m>Y$
costs $O(n^aY^{1-a})$ for $Y\ge1$.

First take $Y=A n^{a/(a-1)}$ with $A\ge1$ fixed.
If $t(m)=o(m^{1-1/a})$, all starts hit one. A fixed
exception would give arbitrarily large exceptions by
doubling. Splitting off any fixed initial interval of
starts gives $\max_{m\le Y}t(m)=o(n)$. At date $n$ these
sources occupy at most two sites and have odd counts
at most $n/2+o(n)$ by alternation after hitting one.
Since $h>n/\log_2 3$, their normalized contribution tends
to zero uniformly. The limsup for all sources is therefore
$O(A^{1-a})$ with an absolute constant. Let $A$ grow.

Now set $s=906311/1000000$ and suppose
$t(m)=O(m^{1-s/a})$. By the strict infimum bound of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
there are a fixed integer $K\ge1$ and $0<\sigma<s$ such
that for all large integers $\ell$, the first $2^\ell$
positive integers have at most $2^{\sigma\ell}$ images
after $K\ell$ steps. Use the common zero schedule and
choose $\sigma$ strictly above its limiting upper exponent.
The bound persists at all later dates.

Choose $a/(a-\sigma)<p<a/(a-s)$ and take $Y=n^p$.
The starts up to $Y$ again hit by $o(n)$, since
$p(1-s/a)<1$. For $Y<m\le 2^{\lfloor n/K\rfloor}$
group chosen sources by $2^{\ell-1}<m\le2^\ell$.
Each group has at most $2^{\sigma\ell}$ members since
the chosen endpoints are distinct. Its contribution is
at most $2^{\sigma\ell}(n2^{1-\ell})^a$. The sum is
$O(n^aY^{\sigma-a})=o(1)$. Above $2^{\lfloor n/K\rfloor}$
the elementary bound from the start of this section
tends to zero. This proves the second limit.
