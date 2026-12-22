---
name: theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times/_proof
desc: |
  Group whole runs between equal rows. Use weighted bases
  at two and three and descend through rational subspaces
  with explicit control of the coefficient heights.
tags: []
sources: []
created: 2026-12-16T07:11:45Z
updated: 2026-12-16T07:11:45Z
---

# theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times/_index|the statement]].
We first bound site
differences at equal rows. The arithmetic step bounds the
distance between two such rows by the log of the initial
difference and a charge for intervening unequal rows. Its
dimension depends on the number of intervening runs.

## 1. Differences at equal rows

For $0\le i\le j\le n$ write
$$
 P_u(i,j)=\prod_{i\le t<j}\left(1+\frac1{3u_t}\right),
 \qquad
 u_j=3^{j-i}2^{-G_{j-i}(u_i)}u_iP_u(i,j).
$$
Distinctness gives $P_u(i,j)\le n+1$ by comparison with
the telescoping product of $1+1/t$ through $n$. Likewise
$P_v(i,j)\ge1$ and $P_v(i,j)\le n+1$ if the second list
is also distinct before $n$. At any equal row $i$,
$$
      \frac{v_i}{u_i}=\frac{P_u(i,n)}{P_v(i,n)},\qquad
      \log |u_i-v_i|\le\log u_i+O(\log n).                     \tag{5}
$$
The last inequality also holds with $v_i$ on the right
when the second list is distinct.

Write $d_i=u_i-v_i$, $b_i=|d_i|$. Append $n$ to the list of
equal rows. For consecutive members $i<j$ let $s=j-i-1$ and
$H=G_{j-i}(u_i)=G_{j-i}(v_i)$. Iterating gives
$$
 S^{j-i}x=3^{j-i}2^{-H}x+
      \sum_{p=0}^{j-i-1}3^{j-i-1-p}2^{G_p(x)-H}
                     \qquad(x=u_i,v_i).
$$
The terms at $p=0$ agree. Each remaining sum is between
zero and $\sum_{q=1}^s3^{q-1}2^{-q}=(3/2)^s-1$, since
every gap is positive. Hence
$$
 \begin{split}
    |d_j-3^{j-i}2^{-H}d_i|&\le (3/2)^s-1,\\
    3^{j-i}2^{-H}b_i&\le\max(1,b_j)2^{e_{ij}},\\
    e_{ij}&=\log\left(1+\frac{(3/2)^s-1}{\max(1,b_j)}\right)
                                                    \le\alpha s.
 \end{split}                                                     \tag{6}
$$
In particular row $n-1$ must be unequal. Multiplying from
an equal row $i$ through $n$, using $b_j\ge2$ before $n$
and $b_n=0$, gives
$$
   \log b_i\le\log(u_i/y)+\log P_u(i,n)+\sum e_{pq}
                       \le R+\alpha m+O(\log n),               \tag{7}
$$
with the sum over consecutive pairs from $i$ onward.

In a run of $l+1$ equal rows the last difference is divisible
by $3^l$, by (6) with $s=0$ on each step. There are at
most $m+1$ such runs. Thus $n\ll(m+1)(1+D+\log n)$, which
implies $D\gg\sqrt n$. From (7) and $b_i\ge2$,
$$
                    |\log(u_i/y)|\ll D                         \tag{8}
$$
at every equal row.

## 2. A local bound for several runs

Fix $\delta>0$ and let $K=\lfloor f(n)/3\rfloor$.
Take any equal rows $i<j<n$ with at most $K$ runs of
unequal rows between them. Let $s$ count the intervening
unequal rows and put
$$
 l=j-i,\quad A_p=G_p(u_i),\quad B_p=G_p(v_i),\quad
 H=A_l=B_l,\qquad N=\max(n^\delta,H,\log b_i).
$$
We prove uniformly that
$$
                   l\le\log b_i+\theta s+o(N).                \tag{9}
$$

A local index $p$ is unequal precisely when $A_p\ne B_p$.
For each run of such indices write $a,b$ for the adjacent
equal indices, so $0\le a<b\le l$, $s'=b-a-1\ge1$. Put
$$
 X_{ab}=\sum_{a<p<b}3^{l-1-p}(2^{A_p}-2^{B_p}).
$$
Take the ordered list
$$
              3^l d_i,\qquad (X_{ab})_{a,b},\qquad -2^H d_j,   \tag{10}
$$
in chronological order, omitting zero terms. Its sum is
zero by the recursion. Every proper nonempty initial sum
is nonzero. Indeed at a cut just after an equal index $p$,
the first term plus all runs ending by $p$ equals
$3^{l-p}2^{A_p}d_{i+p}$. This covers all cuts in the
list, using $p=0$ for the first one.

Assign weights $0,A_a+1,H$ respectively. They are strictly
increasing and are lower bounds for the valuations at two.
At each nonzero run term,
$$
       \nu_3 X_{ab}\ge l-b,\qquad
       |X_{ab}|\le 3^{l-b}2^{A_b}\big((3/2)^{s'}-1\big).
$$
The latter bound is the same difference of offset sums as
in (6), after removing $3^{l-b}2^{A_b}$. Thus for
$U_{ab}=A_b-A_a$,
$$
       |X_{ab}|\,|X_{ab}|_3\,2^{-(A_a+1)}
                               \le 2^{U_{ab}-1+\alpha s'} .    \tag{11}
$$
Here $|p|_p=1/p$. All coordinates in (10) have absolute
value at most $\exp(CN)$ for an absolute $C$, using
$l\le H$ and the sum for the final term.

Restrict the coordinate forms to any rational linear
subspace containing the vector (10) inside the hyperplane
of zero sum. Take two bases of the dual by greedy selection
in increasing and in decreasing weight order. The weight
of the decreasing basis exceeds that of the increasing
basis by at least $H$. Indeed at a cut, let the two
sides span spaces of dimensions $r_1,r_2$ in the dual
of dimension $q$. Their intersection contains the
nonzero initial sum, also the negative of the final sum.
The excess number of forms above the cut in the decreasing
basis is $r_2-(q-r_1)\ge1$. Integrate over the full
weight interval from zero to $H$.

Use the increasing basis at infinity and three and the
decreasing one at two. The increasing basis keeps the
initial term and omits the final term by the zero sum.
By the weight gain and (11), the product of absolute
values of all the selected evaluations is at most
$$
                 2^{-H} b_i
                    \prod_{a,b}2^{U_{ab}-1+\alpha s'}.         \tag{12}
$$
The bound allows all runs since every factor in the
product is at least one. The intervals $[a,b)$ are
disjoint and every other gap costs at least one, so
$H-\sum U_{ab}\ge l-\sum(s'+1)$. Thus the binary log
of (12) is at most $\log b_i-l+\theta s$. A failure of
(9) by $\epsilon N$ would give a product at most
$2^{-\epsilon N}$ on every such subspace.

## 3. Dimension and height

We specify the conditional input. In the rational case
of [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
use $q\ge2$ variables, a list of $J$ rational linear
forms and at each of $\infty,2,3$ an independent frame
of $q$ forms from this list. Write $h(x)$ for the natural
log of the largest absolute coordinate of the primitive
integer representative. Let $h_*$ be the largest height
of a form, using the coefficient row with one appended.
For a nonnegative integer $a_0$ put
$$
 T_0=2^{(16(q+J+1))^{3q+70}\,128(a_0+1)^6
                      (\lfloor\log(2(a_0+1))\rfloor+1)^7}.
$$
If $x\ne0$ and, with local sup norms,
$$
 \prod_{v=\infty,2,3}\prod_{p=1}^q
       \frac{|L_{v,p}(x)|_v}{\|x\|_v}
          \le \exp(-(q+1/(a_0+1))h(x)),\qquad
 h(x)>T_0(1+h_*+\ln6),
$$
there is a nonzero rational row annihilating $x$ of
projective height at most $4^q(q+1)^2(1+h_*)$ in the
same logarithmic convention. The degree and absolute
discriminant are one and the finite logs sum to $\ln6$.

Suppose the saving following (12) holds for a fixed
$\epsilon>0$ along an unbounded sequence of $n$. Let
$J\le K+2$ be the length of (10). Start with the zero-sum
hyperplane and parametrize the current subspace by $q$
original coordinates. Express all $J$ coordinates as
rational linear forms in these variables. Use one positive
common denominator and let $P\ge1$ bound the natural
logs of that denominator and of all absolute nonzero
numerators. Initially $P=1$. In particular $h_*\le P$.

Use the two greedy bases on this subspace as in §2.
The parameter vector $x$ of retained coordinates is
integral and $h(x)\le CN$. The product of the three
local sup norms is at least $e^{h(x)}$, since at omitted
primes the norms are at most one. Hence the first
hypothesis holds for $a_0$ fixed with
$C/(a_0+1)<\epsilon\ln2$.

The successive bounds on $P$ can be kept below
$\exp(O(J^2))$. Indeed each use of the theorem gives a
primitive integer relation whose largest coefficient
in absolute value is at most
$\exp(4^q(q+1)^2(1+P))$. Eliminate any variable of nonzero
coefficient. The common denominator grows by at most this
factor and the numerators by at most twice this factor.
Thus one may replace $P$ by $P+\ln2+4^q(q+1)^2(1+P)$
at each of at most $J$ steps.

We check the height hypothesis at every step. Each form
used evaluates to a nonzero coordinate from (10).
On a primitive representative the absolute numerator
of this evaluation lies between one and $q e^{h(x)+P}$.
It follows that each normalized value at all three
places is at least $\exp(-h(x)-P-\ln q)$. At finite
places use the numerator upper bound and primitive
sup norm one. Hence
$$
                  3q(h(x)+P+\ln q)\ge\epsilon N\ln2 .
$$
For $A=\ln\ln n$, we have $3J\le A/\ln A+O(1)$, so
$$
 \begin{split}
 \ln\ln T_0
     &\le (3J+70)\ln(16(2J+1))+O_\epsilon(1)\\
     &\le (A/\ln A+O(1))(\ln A-\ln\ln A+O(1))
          \le A-\omega(1).
 \end{split}
$$
Thus $T_0=n^{o(1)}$ and $P=n^{o(1)}$. Since
$N\ge n^\delta$, the strict height hypothesis follows
for all large $n$. The theorem therefore reduces the
dimension whenever $q\ge2$. In dimension one $h(x)=0$,
contrary to the same lower bound from the normalized
values. This proves (9).

## 4. How many runs are needed

Number the $r$ internal runs in their order. At an equal
row $i<n$ let $q_i$ count the preceding internal runs.
For equal rows $i<j<n$ with $q_j-q_i\le K$ use (9).
The endpoint formula gives
$$
       H=\theta(j-i)+\log(u_i/u_j)+\log P_u(i,j).
$$
Thus by (7) and (8), $H\le\theta(j-i)+O(D)$ and
$\log b_i\le R+O(m+\log n)$. Alternatively,
$H\le\theta(j-i)+\log u_i+O(\log n)$, with (5)
for the difference. This alternative also works on
the second path when its departures are distinct.
Since $Sx+1\le(3/2)(x+1)$, we obtain together
$$
  H\le\theta(j-i)+\alpha i+O(L+m+\log n),\qquad
  \log b_i\le\alpha i+O(L+m+\log n).
$$
Use the estimate corresponding to the term attaining
the minimum $L$. Thus (9), with $s\le m$, gives uniformly
after absorbing $o(j-i)$
$$
                   j-i\le(\alpha+o(1))i+O(L+m+n^\delta).
$$

Group the equal rows by $\lfloor q_i/K\rfloor$. Write
$N_p$ for the number in the first $p$ groups, counting
empty groups. The first index of the next group, if
nonempty, is at most $N_p+m$. Apply the span bound to
its extremes, with span zero for a singleton. This gives
$$
        N_{p+1}\le(\theta+o(1))N_p+O(L+m+n^\delta).
$$
As $\theta>1$ and there are at most $1+r/K$ groups,
$$
          n-m\ll(\theta+o(1))^{1+r/K}(L+m+n^\delta).           \tag{13}
$$
In particular $K=o(r)$ if $m=o(n)$ and $L=o(n)$, by
taking $\delta=1/4$.

If $L,m\le n^{c+o(1)}$ with $c<1$, take any fixed
$0<\delta<1-c$. Taking natural logs of (13) gives
$$
       \liminf\frac{r}{K\ln n}\ge\frac{1-c-\delta}{\ln\theta}.
$$
Let $\delta$ decrease to zero. This proves (4) for $r$
in that case. For the bound on $m$ assuming just
$L\le n^{c+o(1)}$, any subsequence violating it would
have $m=O(f(n)\ln n)=n^{o(1)}$ and $r\le m$, which
is impossible.

## 5. Summing over runs

Assume $m=o(n)$ and $L=o(n)$. Take $\delta=1/4$.
For two equal rows $i<j<n$ with $q_j-q_i\le K$ we have
$$
                     j-i\le\log b_i+\theta s+o(D).             \tag{14}
$$
Indeed by (7), (8) and $D\gg\sqrt n$, the error in (9)
is $o(j-i+D)$. Since $s\le m\le D$, this first bounds
$j-i$ by $O(D)$, then gives (14).

We distinguish which unequal runs can contribute
substantially to the sum in (7). Fix $\eta>0$. Mark all
leading and trailing unequal rows. Mark an entire internal
run if its length exceeds $\eta D$ or if the equal row
$j$ immediately following it has $\log b_j\le\eta D$.
Let $P$ count all marked rows and let $t$ count unmarked
runs. Then $0\le t\le r$ and $P\le m-t$. For an unmarked
run the associated term in (6) satisfies
$$
                     e_{ij}\ll 2^{-(1-\alpha)\eta D}.
$$
Thus (7), using $e_{ij}\le\alpha s$ on marked runs, gives
at every equal row
$$
                     \log b_i\le R+\alpha P+o_\eta(D).         \tag{15}
$$

For each integer $1-K\le p\le r$ take the equal rows
with $p\le q_i<p+K$. Each equal row belongs to exactly
$K$ such windows. A nonempty window with first row $i$
contains at most
$$
                  1+\log b_i+\theta s+o(D)
$$
rows by (14), with $s$ counting unequal rows in its span.
This also holds for a singleton. Each internal run lies
in at most $K$ spans, since both adjacent equal rows must
belong to the window. Hence the sum of the $s$ terms is
at most $Km$.

For $1\le p\le r$ the first row of the window is the
equal row immediately following internal run number $p$.
If this run is marked due to the small difference, the
log cost is at most $\eta D$. There are at most
$m/(\eta D)\le1/\eta$ other marked internal runs. Their
windows and the $K$ additional windows starting at $p\le0$
cost $O((1/\eta+K)D)=o_\eta(rD)$ in log differences
by (7) and (13). Use (15) at the $t$ unmarked runs.
Adding yields
$$
    K(n-m)\le t(R+\alpha P)+\eta rD+o_\eta(rD)+\theta Km .
$$
Since $m=o(n)$, taking one fixed $\eta$ first gives
$Kn=O(rD)$. Therefore $Km=o(rD)$ and the rounding of
$K$ costs $O(n)=o(rD)$. Use $P\le m-t$ and then let
$\eta$ decrease to zero. This proves (3).

The maximum over real $0\le t\le m$ is
$mR+(\alpha m-R)_+^2/(4\alpha)$, giving (1) when $m=o(n)$.
On any subsequence with $m\gg n$ we have
$nf(n)=o(m^2)$ and this maximum is at least
$\alpha m^2/4$, so (1) holds in general by subsequences.
When $R=o(\sqrt{nf(n)})$, to prove (2) it suffices to
consider $m=O(\sqrt{nf(n)})$. Then $mR=o(nf(n))$,
and (1) gives the stated constant.

## 6. First entrance to an escaping ray

In the ray example, nonrepetition and first entrance
give distinct departures on both paths and no earlier
aligned agreement. At least one aligned start is the
original $a$ or $z$, giving the polynomial assertion.
Regardless of $z$, the first path starts at $S^{k-n}a$,
whose log is at most $\log(a+1)+\alpha(k-n)$. This proves
the assertion without a size bound.

To interpret unequal rows in terms of site sizes, the
sum of reciprocals over sites exceeding $V$ on any
escaping shortcut path is $O(V^{-.03})$. Indeed let
$d=\lceil\log V\rceil$ and take a site $x\le V$ on
the path. With $p$ odd steps among the next $d$, the
affine recursion gives $T^d x\le3^p(2^{-d}x+1)$.
For $p\le.61d$ the images are distinct and at most
$2\cdot3^{.61d}$. More odd steps allow at
most $2^{H_2(.61)d}$ parity words by the binomial
bound, with $H_2$ binary entropy. Each word fixes a
residue modulo $2^d$, since adding $2^j$ preserves
the first $j$ parities and changes the next one.
Thus the count through $V$ is $O(V^{.97})$, as
$.61\theta$ and $H_2(.61)$ are both below $.97$.
Sum over dyadic intervals.

The least odd site strictly before entrance on the
second path tends to infinity, since each fixed site
has at most one first entrance index. On the first
path discard enough initial rows, depending only on
$a$ and $\epsilon$, to make all later sites sufficiently
large. The reciprocal bound makes the two remaining
products uniformly as close to one as needed. Now use
$$
       v_j/u_j=2^{G_{n-j}(v_j)-G_{n-j}(u_j)}
                             P_u(j,n)/P_v(j,n)
$$
and the integrality of the exponent.
