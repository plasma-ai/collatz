---
name: theory/models_computation/tao_power_rate/L13908_scales_of_first_meetings/_proof
desc: |
  Bound the variation of the local weights and exclude the
  distinguished subspace at every cut. Count disjoint
  intervals at different scales or at one common scale.
tags: []
sources: []
created: 2026-12-16T07:13:33Z
updated: 2026-12-16T07:13:33Z
---

# theory/models_computation/tao_power_rate/L13908_scales_of_first_meetings/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L13908_scales_of_first_meetings/_index|the statement]].

## 1. Equal rows

Put $d_i=u_i-v_i$, $b_i=|d_i|$. The factor correcting the
affine multiplier from $u_i$ to $u_j$ is
$P_u(i,j)=\prod_{i\le t<j}(1+1/(3u_t))\le n+1$ by
distinctness and the telescoping product over the first
$n$ positive integers. The second path has $P_v(i,j)\ge1$
and the same upper bound if its departures are distinct.
Thus on equal rows $i<n$,
$$
        v_i/u_i=P_u(i,n)/P_v(i,n),\qquad
        \log b_i\le\log u_i+O(\log n).                          \tag{4}
$$
The same bound with $v_i$ holds under second distinctness.

For any two equal rows $i<j\le n$ put $l=j-i$ and let
$A_p,B_p$ be the elapsed times in $p$ returns from these
two sites at row $i$, with $A_l=B_l=H$. Iterating gives
$$
  2^H d_j=3^l d_i+\sum_{0<p<l}3^{l-1-p}(2^{A_p}-2^{B_p}),
  \qquad H=\theta l+\log(u_i/u_j)+\log P_u(i,j).                \tag{5}
$$
For consecutive equal rows both offset sums after division
by $2^H$ lie in $[0,(3/2)^{l-1}-1]$, by $H-A_p,H-B_p\ge l-p$.
Consequently $3^l2^{-H}b_i\le(3/2)^{l-1}\max(1,b_j)$.
Multiplying along successive equal rows to $n$, the internal
differences cancel and the powers of $3/2$ have total
exponent at most $m$. This yields
$$
  1\le b_i\le (u_i/y)(n+1)(3/2)^m,\qquad
  -\alpha m-\log(n+1)\le\log(u_i/y)\le R .                     \tag{6}
$$
Hence $R+m\gg\sqrt n$. Indeed each run of $h+1$ equal
rows before $n$ has last difference divisible by $3^h$
by (5), so $n\le m+O((m+1)(1+R+m+\log n))$.

When $j<n$, group the correction terms of (5) by maximal
intervening unequal runs. Each such run has bounding equal
indices $a,b$ relative to $i$, with $s'=b-a-1$. Put
$$
 X_{ab}=\sum_{a<p<b}3^{l-1-p}(2^{A_p}-2^{B_p}).
$$
This is divisible by $3^{l-b}2^{A_a+1}$ and satisfies
$$
                 |X_{ab}|\le3^{l-b}2^{A_b}2^{\alpha s'}.      \tag{7}
$$
This follows from the same offset bounds between the
bounding rows. The valuations at two of the individual
summands are strictly increasing, so $X_{ab}\ne0$.
The ordered list
$$
               3^l d_i,\quad (X_{ab})_{a,b},\quad -2^H d_j    \tag{8}
$$
has sum zero, with every proper nonempty initial sum
nonzero. Indeed a cut at relative equal index $p$ before
the terminal term gives $3^{l-p}2^{A_p}d_{i+p}$.
Write $s$ for the sum of the lengths $s'$.

## 2. A simultaneous restriction on the exceptional scales

Take a real scale $M\ge1$, an integer $k\ge2$ and $0<\epsilon\le1$.
Consider any of the local lists (8), over all choices of paths,
endpoints and $n$, satisfying
$$
 \begin{split}
 q&=1+\#\{\text{intervening unequal runs}\}\le k,\\
 H,\log b_i&\le4M,\qquad l-\log b_i-\theta s\ge\epsilon M .
 \end{split}                                                     \tag{9}
$$
Then $\ln M$ is in a union of at most
$$
    O_\epsilon\left(k^{14}
            \left[4(10^4/\epsilon)^3\right]^k\right)             \tag{10}
$$
intervals of length $O_\epsilon(\ln(2k))$. The intervals work
simultaneously for all the lists. There is no bound on their locations.

Use Evertse and Ferretti, *A further improvement of the Quantitative
Subspace Theorem*, Ann. of Math. 177 (2013),
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_3|Theorem 2.3]]
with the [[../library/evertse_ferretti_2013_quantitative_subspace/definitions|twisted-height definitions]].
Use only the count and width of the covering intervals.

If $q=1$, the equation $3^l d_i=2^H d_j$ gives $\log b_i\ge H\ge l$.
Suppose $q\ge2$. Take the zero-sum hyperplane of the $q+1$ list
coordinates in (8), parametrized by all but the last coordinate.
Write $x$ for the resulting nonzero integral point. Over $\mathbb Q$
the tuple at infinity and at three is the first $q$ forms, the tuple
at two is the last $q$ forms. Elsewhere take the first $q$ with zero
weights. The total number of distinct forms is $q+1$. All maximal
minors are $\pm1$, so $\Delta_{\mathcal L}=H_{\mathcal L}=1$.

Use the following three rows of upper bounds on the binary logarithms
of the absolute values of the evaluations, **divided by $M$**.
The table entries below are before division. Here $s'=b-a-1$ for
each run.
$$
\begin{array}{c|ccc}
 &\text{initial}&\text{run }[a,b]&\text{terminal}\\ \hline
 \infty&\theta l+\log b_i&\theta(l-b)+A_b+\alpha s'&-\\
 3&-\theta l&-\theta(l-b)&-\\
 2&-&-A_a-1&-H
\end{array}
$$
These bounds follow directly from (7) and the indicated divisibility.
Their full sum after division is at most $-\epsilon$
since before division the total is
at most $\log b_i-H+\sum_{a,b}(A_b-A_a-1+\alpha s')$.
The intervals $[a,b)$ use disjoint gaps. Every unused gap
costs at least one, so this is at most $\log b_i-l+\theta s$.
Round each divided bound **up** to a
multiple of $\tau=\epsilon/(6q)$, obtaining $\beta_{hv}$.
The total $B=\sum_{h,v}\beta_{hv}$ is at most $-\epsilon/2$.

At each of the three places put
$$
 c_{hv}=(\beta_{hv}-\overline\beta_v)/100,\qquad
 \overline\beta_v=q^{-1}\sum_h\beta_{hv},\qquad
 Q=2^{100M},\qquad \delta_*=\frac{\epsilon}{200q}.
$$
The weights sum to zero locally. The absolute values of the rounded
entries are at most 16 by $l\le H\le4M$ and $\log b_i\le4M$, so
$\sum_v\max_h c_{hv}\le96/100<1$. Also $0<\delta_*\le1$.
Each local maximum in the twisted height at the selected places
is at most $2^{M\overline\beta_v}$. All other factors are at most
one by integrality. Consequently
$$
       H_{\mathcal L,c,Q}(x)\le2^{MB/q}\le Q^{-\delta_*}.
$$

**Avoidance of the distinguished space.** On any proper algebraic
subspace $U$ of dimension $d>0$ containing $x$, select bases greedily
in increasing column order at infinity and three, and in
decreasing order at two. The bases are available inside the specified local tuples, since the increasing basis omits
the terminal form and the decreasing one omits the initial form.
Give the ordered list weights zero, then $-\beta_{h2}$ on the
run and terminal forms. These are nondecreasing despite rounding.
At every chronological cut the prefix sum remains nonzero on $U$,
so the decreasing basis exceeds the increasing one in total weight
by at least the terminal weight. Indeed at a cut the spaces spanned by
the columns on the two sides intersect in at least the
line of that initial sum. If the ranks on the two sides
are $r_1,r_2$, the decreasing basis has $r_2-(d-r_1)\ge1$
more columns above the cut. Sum against the successive
nonnegative weight increments.
Thus the sum of rounded entries on the three chosen bases is at most
$$
 \beta_{\mathrm{initial},\infty}
 +\beta_{\mathrm{initial},3}+\beta_{\mathrm{terminal},2}
 +\sum_{\text{runs in increasing basis}}
       (\beta_{h\infty}+\beta_{h3}+\beta_{h2})\le B .
$$
Each omitted summand was nonnegative even before rounding, since
$A_b-A_a-1+\alpha s'\ge0$. Therefore the sum $w(U)$ of the
minimum local restricted basis weights satisfies
$$
       w(U)\le (B-dB/q)/100<0 .
$$
The distinguished proper space maximizes $w(U)/(q-\dim U)$, a
maximum at least zero by taking the zero space. It cannot contain
$x$. In particular there is no dependence on a reduction in
dimension through unknown subspaces.

**Counting weight choices.** The divided rows in the table have
bounded variation along the list.
For infinity, starting at the initial column, $\theta(l-b)/M$
decreases by at most $4\theta$, $A_b/M$ increases by at most 4,
the initial $\log b_i/M$ costs at most 4 and the nonnegative
$\alpha s'/M$ have sum at most $4\alpha$. Their variation
is at most twice this sum. The total variation is below 20. The finite rows are monotone with variation
at most $4\theta$. For each rounded row in mesh units, the
sum of the absolute initial entry and the absolute successive
differences is at most $300q/\epsilon$, including the rounding
errors. Record these $q$ signed integers. By stars and bars
there are at most
$$
      2^q\binom{\lfloor300q/\epsilon\rfloor+q}{q}
                      \le(10^4/\epsilon)^q
$$
choices per row. This step avoids a factor $q^{3q}$.

For each system Theorem 2.3 with form bound $q+1$ gives either
$Q<q^{1/\delta_*}$ or at most
$$
 \left\lfloor10^5\,4^q q^{10}\delta_*^{-2}
               \ln(3\delta_*^{-1}(q+1))\right\rfloor
$$
intervals $[Q_j,Q_j^{\omega})$, $\omega=\delta_*^{-1}\ln(3(q+1))$.
Under $Q=2^{100M}$ and $M\ge1$ the initial range and each
interval cost $O_\epsilon(\ln(2q))$ in $\ln M$. Summing the
counts over weight choices and dimensions gives (10).

## 3. Small starts or small drops

Suppose $L,m\le n^{c+o(1)}$. Fix $0<\nu<1-c$. Take all dyadic
$M$ with $n^{c+\nu}\le M$ and $2M\le n$, and the disjoint row
intervals $[M,2M)$. The first and last equal rows $i,j$ in each
exist for large $n$, with $i\le M+m$ and $l=j-i\ge M-2m-1$.
When $L=R$ use (5) and (6).
When $L=\log u_0$ use $Sx+1\le(3/2)(x+1)$ in (4) and
(5) and drop the denominator $u_j$. Use the second path
similarly when it realizes $L$. Uniformly these give
$$
 \log b_i\le(\alpha+o(1))M,\qquad
 H\le(\theta+\alpha+o(1))M,\qquad s\le m=o(M).
$$
So $H,\log b_i\le4M$ and $l-\log b_i-\theta s\ge M/4$.
Apply §2 with $\epsilon=1/4$ and $k=\lfloor\ln\ln n/34\rfloor$.
The natural log of the exponential base in (10) is
$\ln4+3\ln(4\cdot10^4)<34$. The exceptional intervals can
therefore contain only $o(\ln n)$ of the points $\ln M$ on this
grid of spacing $\ln2$. Every other interval of rows contains
at least $k$ **whole internal runs**, as witnessed between its
first and last equal rows. Runs in different intervals are distinct.
It follows that
$$
    r\ge k\left(\frac{1-c-\nu}{\ln2}\ln n-o(\ln n)\right).
$$
Send $\nu$ to zero. For the claim on $m$ assuming just the bound
on $L$, a violating subsequence would have $m=n^{o(1)}$ and
$r\le m$, already ruled out. This proves (1).

## 4. A simultaneous set of exceptional lengths

Use $\epsilon=1/5$. For each sufficiently large positive
integer $a$ and $2^{a-1}\le\ln n\le 2^a$ put
$K=\lfloor a\ln2/34\rfloor$. Exclude $n$ in this band
whenever
$$
             |(\ln n)/2-\ln M|\le a^2
$$
for any exceptional scale $M$ of §2 with $k=K$.
By (10) and $\ln(4(5\cdot10^4)^3)<34$, the excluded log
lengths lie in $O(2^{\lambda a})$ intervals of length
$O(a^2)$ for some fixed $\lambda<1$. An interval of length
$w$ on this log axis has harmonic mass at most $1+w$.
Summing over $a$ gives logarithmic density zero for the
union $E$.

Fix $C>0$, let $n$ tend to infinity outside $E$ and suppose
$D=R+m\le\sqrt n(\ln n)^C$. From §1, $D\gg\sqrt n$ and
each stretch of equal rows before $n$ has length $O(D)$.
There are $r+1$ such stretches for large $n$ since $m=o(n)$.
Thus $r\gg n/D$ and $K=o(r)$.

Number the internal unequal runs from one to $r$.
Let $q_i$ be the number of them before an equal row $i<n$.
For each integer $1-K\le p\le r$ take all equal rows $i<n$
with $p\le q_i<p+K$. Each equal row is in exactly $K$
windows. Every gap between successive rows is covered by
at most $K$ spans of windows, since a covered gap must lie
between two successive equal rows of that window.

For a window with first and last equal rows $i<j$ use the
notation of §1. There are at most $K-1$ intervening runs.
The span $l$ is $O(KD)$ by the equal stretch bound and
$m\le D$. From (5) and (6), $H\le\theta l+D+O(\log n)$.
Consequently the scale
$$
               M=\max(H/4,\sqrt n/\ln n)
$$
has $|(\ln n)/2-\ln M|\le a^2$ for large $n$ and is good.
If $\log b_i<l$, then $\log b_i\le H\le4M$ and (9)
is impossible. If $\log b_i\ge l$ the resulting bound
holds directly. Thus
$$
            l\le\log b_i+\theta s+H/20+\sqrt n/\ln n .         \tag{11}
$$
This also holds with $l=s=H=0$ for a singleton.
Sum (11) and allow one more row per window. The sum of
$s$ is at most $Km$, and the sum of $H$ is at most
$K(\theta n+R+\log(n+1))$ by (5) from the first equal
row to the meeting. Hence with $i(p)$ the first row
of each window,
$$
 (1-\theta/20)Kn\le
       \sum_{p=1-K}^r\log b_{i(p)}+o(rD).                      \tag{12}
$$
Here $KD=o(rD)$ and $(r+K)\sqrt n/\ln n=o(rD)$.

## 5. Charging only the large differences

For a fixed $\eta>0$, mark all leading and trailing unequal
rows. Mark a whole internal run if its length exceeds
$\eta D$ or the immediately following equal row $j$ has
$\log b_j\le\eta D$. Let $P$ count marked rows and $t$
count unmarked runs. Thus $P\le m-t$.

For consecutive equal rows $i<j<n$ separated by an
unmarked run, the bound on $3^l2^{-H}b_i/b_j$ in §1
can be replaced by
$$
     1+\frac{(3/2)^{l-1}-1}{b_j}
                       \le 1+2^{-(1-\alpha)\eta D}.
$$
If $l=1$ the ratio is one. Multiplying as for (6), using
the original bound on marked runs, gives at every equal
row before the meeting
$$
                       \log b_i\le R+\alpha P+o_\eta(D).
$$
There are at most $n$ factors and $D\gg\sqrt n$.

For $1\le p\le r$ the row $i(p)$ immediately follows
internal run $p$. Hence all marked runs except at most
$m/(\eta D)\le1/\eta$ contribute at most $\eta D$ each
to (12). The exceptions and the $K$ windows with $p\le0$
cost $O((1/\eta+K)D)=o_\eta(rD)$ by (6). We get
$$
 (1-\theta/20)Kn\le
     t(R+\alpha(m-t))+\eta rD+o_\eta(rD).
$$
Take the maximum over $t$, let $\eta$ decrease to zero
and use $K=(1/34+o(1))\ln\ln n$ to get (2).
For (3) it suffices to consider a subsequence with
$m=O(\sqrt{n\ln\ln n})$. Then (2) applies, $rD=O(n\ln\ln n)$,
$mR=o(n\ln\ln n)$ and $t(m-t)\le m^2/4$, as needed.
