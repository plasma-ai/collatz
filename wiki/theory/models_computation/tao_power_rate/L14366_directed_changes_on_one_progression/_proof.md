---
name: theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression/_proof
desc: |
  Reduce binary and ternary comparisons to changes on one
  progression using a weighted sum. Average a rotation over
  a convergent denominator to force unsigned mass. Compare
  two residue classes and two cutoffs to separate the signs.
tags: []
sources: []
created: 2026-12-23T00:40:53Z
updated: 2026-12-23T00:46:05Z
---

# theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression/_proof

***

Use $N,X,q,f$ from
[[theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression/_index|L14366]].
We first bound a sum of absolute differences using only the
progression in the statement. L13744 (b1) and L13795 give
a lower bound on that sum if a miss exists. L13897 (2)
then bounds the difference between the two directions.

## 1. Reduction to the progression

The identity $f(a)=f(Ta)$ holds on every edge with both
ends inside the ceiling. In particular a visit to one leaves
the trajectory on the cycle $1,2$. With permanent labels
there is no size restriction.

Write
$$
 g(a)=f(2a-1),\qquad h(a)=g(2a),\qquad
 d(a)=h(a)-g(a),\qquad D(a)=h(a)-f(a),
$$
$$
 C(a)={\bf1}_{a\equiv1\bmod3}|D(a)|.
$$
Since $f(4a)=f(a)$, the last expression detects the required
disagreement at $n=4a-1$. Fix $L\ge1$ and use
$$
 w(a)=\frac{\min\{1,(a/L)^{1/4}\}}a,\qquad
 \|u\|_Y=\sum_{1\le a\le Y}w(a)|u(a)|.
$$
For $n\ge v$ we have $w(n)/w(v)\le(v/n)^{3/4}$. For $n<v$
the ratio is at most $v/n$. We show uniformly in $L$ that
$$
                        \|d\|_Y\ll\|C\|_{2Y}.                    \tag{3}
$$
Here and in Section 2 take $Y\ge1$. With finite labels take
$Y$ at most a fixed multiple of $X$ and $N$ sufficiently large.

Direct substitution gives
$$
 g(2a)=g(3a),\qquad g(4a-1)=g(a),\qquad g(4a+1)=g(3a+1).
$$
Indeed $T(4a-1)=6a-1$, and $T^2(4b+1)=3b+1$ for $b\ge0$.
For odd $b$ this last value is $2Tb$, so $f(4b+1)=f(b)$.
Use $b=2a-1$ and $b=2a$ for the last two identities.
Consequently
$$
 d(2a)=d(3a),\qquad d(4a+1)=0,\qquad D(2a)-D(a)=d(2a).
$$
For the middle equality use
$g(8a+2)=g(12a+3)=g(3a+1)$, also valid at $a=0$.

For odd $v$ define $\chi(2^jv)=(-1)^{j+(v-1)/2}$.
Replacing $2^jv$ by $3^jv$ in $d$ shows that $d$ vanishes
when $\chi=1$, since then $3^jv\equiv1\bmod4$.
This operation can enlarge an argument. Put $\theta=\log_2 3$.
Every intermediate index is at most
$3^jv\le(2^jv)^\theta$. All other substitutions below start
these replacements at indices $O(Y)$ and use only bounded
multipliers on either side. In particular the sites on which
we use edge invariance in Sections 1 and 2 are $O(Y^\theta)$.
This is below $X^2$ eventually, even for $Y$ a fixed multiple
of $X$.

For $a$ prime to three, $|D(a)|=C(a)$ when $a\equiv1\bmod3$.
Now take $a\equiv2\bmod3$. If $\chi(a)=-1$, then $d(2a)=0$
and $D(a)=D(2a)$. If $\chi(a)=1$ and $a$ is even, then $d(a)=0$
and $D(a)=D(a/2)$. In both cases the new index is one modulo
three. Otherwise $a=12k+5$. Put $v=(3a+1)/4=9k+4$. Then
$g(a)=g(v)$ by the identity at $4(3k+1)+1$, and $f(a)=f(v)$
by two steps. As $d(a)=0$,
$$
                         D(a)=D(v)-d(v).                         \tag{4}
$$

Write $n=2^j3^\ell u$ with $\gcd(u,6)=1$ and $e=j+\ell$.
When $e>0$, replace threes by twos to obtain
$$
           d(n)=D(2^e u)-D(2^{e-1}u).
$$
Apply the preceding rules to both terms. The only remainder
from (4) occurs at $e=1$ and $u=12k+5$, from $n=2u$ or $3u$.
When $e=0$, only $n=4v-1$ can have $d(n)\ne0$. Then
$f(n)=h(v)$ and $g(n)=g(v)$ give
$$
                         d(n)=D(n)+d(v).
$$
This $n$ cannot be $5\bmod12$, so reducing $D(n)$ adds no
further remainder.

For fixed $\ell$ the indices of $C$ come from a bounded list
of injective affine substitutions on their domains. Indeed the
two starting indices for $e>0$ are $(2/3)^\ell n$ and half
that number. Each rule keeps the index, doubles it, halves
it or replaces it by $(3a+1)/4$. Thus each output index is
comparable to $(2/3)^\ell n$ and at most $2n$. The ratio of
the weight at $n$ to that at the output is
$O((2/3)^{3\ell/4})$, summable in $\ell$.

The remaining $d(v)$ terms have $v<n$. For $n=4v-1$ with
$e=0$ they require $v\not\equiv1\bmod3$ and cost at most
$3^{-3/4}w(v)$. For (4) they require $v\equiv4\bmod9$ and
the two possible sources $2u,3u$ have $u=(4v-1)/3\ge5$.
Here $v/u\le4/5$, so their combined weight is at most
$$
 \big((2/5)^{3/4}+(4/15)^{3/4}\big)w(v)<\tfrac{22}{25}w(v).
$$
The two summands in parentheses are less than $63/125$ and
$3/8$ respectively, by taking fourth powers. The two sets
of remainder indices are disjoint. Moving their contribution
to the left proves (3).

## 2. Comparisons at two and three

Set
$$
 B(a)=|f(a)-f(2a+1)|,\qquad H(a)=|f(a)-f(3a)|,\qquad
 E(a)=|f(a)-f(3a+1)|.
$$
For an absolute constant $K$ we claim
$$
                    \|B+H+E\|_Y\ll\|C\|_{KY}.                    \tag{5}
$$
At odd $a$, $B(a)=|d((a+1)/2)|$ and $B(a)=B(Ta)$, since
$T(2a+1)=2Ta+1$. If $a\equiv2\bmod3$, the odd integer
$(8a-1)/3$ maps to $4a$. Thus $B(4a)=|d((4a+1)/3)|$.

For odd $a\equiv2\bmod3$,
$H(a)\le B(4a)+B(3a)$ since $f(8a+1)=f(6a+1)$.
For any odd $a$, replacing $a$ by $4a+1$ preserves $f(a)$
and changes its tripled label by at most $B(3a)+B(6a+1)$.
At most two replacements reach residue two, and the added
$B$ terms have odd arguments. Thus $H$ on the odd indices
is bounded in norm by a constant times $\|d\|_{K_1Y}$ for
some absolute $K_1$. All substitutions are injective on
their classes with comparable indices. Since $H(2a)=H(a)$,
the even part costs at most $2^{-3/4}\|H\|_Y$.

For odd $a$, $E(a)=0$ and $E(2a)\le H(a)+B(3a)$. For every
$a$, $T^2(12a+1)=9a+1$ gives $E(4a)\le H(a)+E(3a)$.
The latter $E$ terms contribute at most $(3/4)^{3/4}\|E\|_Y$
and can be absorbed. Finally $B(2a)=E(a)$. These inequalities
and (3) prove (5).

## 3. A rotation forces unsigned mass

Put $m=\lfloor\log_2 q\rfloor$, $L=2^m$, $Y=2^{9N/10}$ and
$W=\|B+H+E\|_Y$. For a complete octave $[2^j,2^{j+1})$
in this sum let $W_j$ denote its contribution. On the unit
circle with uniform measure write
$$
 G_j(t)=f(\lfloor 2^{j+t}\rfloor)\quad(0\le t<1),\qquad
 Rt=t+\log_2 3\bmod1 .
$$
For $j\ge m$ and the required complete octaves,
$$
 \|G_{j+1}-G_j\|_1\ll W_j,\qquad
 \|G_j\circ R-G_j\|_1\ll W_j+W_{j+1}.                            \tag{6}
$$
The cell of an integer $a$ has length $\log_2(1+1/a)\ll1/a$.
Its children are $2a,2a+1$, giving the first estimate.
Tripling the real argument gives $3a,3a+1$ or $3a+2$, the
last with label $f(2a+1)$. The corresponding difference
from $G_j$ is bounded by $H(a)+E(a)+B(a)$. The resulting
function is $G_{j+1}(Rt)$ or $G_{j+2}(Rt)$ according to
which octave contains that argument. Apply the first estimate
at most twice, using preservation of measure by $R$.

Choose $N/2\le j\le3N/4$ with $W_j+W_{j+1}\ll W/N$.
Averaging $G_j\circ R^i$ for $0\le i<q$ changes $G_j$ in
mean absolute value by $O(qW/N)$, by telescoping (6).
Replacing $G_j$ by $G_m$ in the average and in the original
function costs $O(W)$ by (6). Here $q\le N$ and $m\le j$
for large $N$.

On an octave $[2^l,2^{l+1})$ with $1\le l\le N$,
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds the number of neighbors failing to meet with the
same odd count at a common time through step $l$ by
$O(2^l/\sqrt l)$. This uses one complete period at gap one.
Their initial paths remain inside any allowed ceiling since
$T(a)+1\le(3/2)(a+1)$ gives an upper bound $O(3^N)$.
Consequently every change of $f$ between neighbors is among
these failures. In particular $G_m$ is constant on
$O(2^m/\sqrt m)$ intervals.

For the convergent $p/q$ each $R^i t$ with $i<q$ is within
$1/q$ of $t+ip/q$ modulo one. These comparison points form
a translated grid. The discrepancy on any one interval is
$O(1/q)$, including perturbations at both endpoints. Hence
the average of $G_m\circ R^i$ differs uniformly from
$\mu=\int_0^1 G_m(t)\,dt$ by $O(1/\sqrt m)$. We obtain
$$
                        \|G_m-\mu\|_1\ll W+m^{-1/2}.             \tag{7}
$$

Suppose $x$ never reaches one. Take its odd part $v$ and
then the odd part $z$ of $3v+1$. This is an odd integer
prime to three with $z\le2x$, also missing one. Apply
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
with upper limit $2^{m+1}$ and modulus one to each target
$z$ and $1$. For fixed $x$ and sufficiently large $m$ the
logarithmic size requirement holds for both. Among odd
integers in $(2^{m-1},2^{m+1})$ the numbers reaching the
two targets in $O(m)$ steps are respectively $\gg 2^m/z$
and $\gg 2^m$, with absolute constants. The ordinary step
bound also bounds the shortcut time to each odd target.
These paths have height $2^{O(m)}<X^2$ eventually since
$m\le\log_2 N$.

Double the starts below $2^m$. Their images are even and
cannot coincide with the retained odd starts. Each resulting
cell in octave $m$ has length $\gg2^{-m}$. The two sets
have labels zero and one, respectively, for either choice
of $f$. Thus $\|G_m-\mu\|_1=2\mu(1-\mu)\gg1/x$. By (7)
and then (5),
$$
                         \|C\|_{KY}\gg 1/x                      \tag{8}
$$
for all sufficiently large $N$ depending on $x$.

We have $4KY<X$ eventually. The same neighbor bound on
octaves gives
$$
             \sum_{2^l\le a<2^{l+1}}\frac{C(a)}a
                       \ll(1+l)^{-1/2}
$$
for the needed $l$, by covering the indices $4a-1$ with
the surrounding octaves. The terms with $4a-1<q$ in (8)
therefore cost at most
$$
            O\left(\sum_{l=0}^m
                  \frac{2^{(l+1-m)/4}}{\sqrt{1+l}}\right)
                        =O(m^{-1/2}).
$$
Split at $m/2$ to see the last bound. Since
$w(a)\le1/a\le4/(4a-1)$, this gives
$$
                  S_{01}([q,X])+S_{10}([q,X])\gg1/x.            \tag{9}
$$

## 4. Balancing the signs

For this part no miss is assumed. Use natural logarithms and put
$$
 A(t)=e^{-t}\sum_{a\le e^t} f(a),\qquad
 P(t)=\sum_{a\le e^t}\frac{f(a)}a .
$$
For $d=3,27$ and any residue $c$, uniformly for large
$U\le X^{11/10}$,
$$
 \sum_{\substack{a\le U\\a\equiv c\bmod d}} f(a)
       =\frac1d\sum_{a\le U} f(a)+O(U/(\ln U)^3).                \tag{10}
$$
Indeed use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
on $1,\ldots,\lfloor U\rfloor$ with step one, exponent three,
time $\lceil\log_2 U\rceil$ and time coefficient one. The
moduli are fixed. Up to that time the paths have maximum
$O(U^{\log_2 3})$, below $X^2$ for large $N$ since
$(11/10)\log_2 3<2$. The label is a function
of the endpoint since it agrees along each internal edge.
Thus the joint law estimate applies even when $M$ varies
between tests.

Two steps send $12k+3$ to $27k+8$ and $12k+4$ to $3k+1$.
For the two resulting progressions with $(d,c)=(27,8),(3,1)$,
replace $12/(12k+3)$ by $d/(dk+c)$ at total cost $O(1/q)$,
since the difference is $O(1/k^2)$. The new limits are
$dq/12,dX/12$ up to bounded shifts. Rounding costs $O(1/q)$.
Partial summation of (10) on these intervals costs
$O((\ln q)^{-2})$ since the integral of $1/(u(\ln u)^3)$
from a constant multiple of $q$ to infinity has that order.
Consequently, with $s=\ln3$,
$$
 12\big(S_{10}([q,X])-S_{01}([q,X])\big)
   =[P(t+2s)-P(t)]_{\ln(q/4)}^{\ln(X/4)}
     +O((\ln q)^{-2}).                                          \tag{11}
$$

Put $\ell=\ln2$ and $r=\ln(3/2)$, so $s=\ell+r$.
Even inputs contribute the count through $e^t/2$, and odd
inputs map bijectively to class two modulo three through
$(3e^t+1)/2$. Using (10) and absorbing rounding gives
$$
          2A(t)=A(t-\ell)+A(t+r)+O(t^{-3}).                      \tag{12}
$$
This holds for large $t$ with $t+r+1\le(11/10)\ln X$.
For $t\le\ln X+O(1)$ iterate (12) at $t$ and $t+s$ for
$p=\lfloor t/10\rfloor$ steps. Every argument lies above
$t/2$ and the upper margin holds since $1+r/10<11/10$.
The total error is $O(t^{-2})$. The average at $t$ uses
the points $t-p\ell+hs$ with weights $2^{-p}\binom ph$.
The average at $t+s$ shifts these weights by one. Their
total absolute change, extending by zeros, is twice the
largest weight by unimodality, hence $O(t^{-1/2})$ by
the central binomial bound. As $0\le A\le1$ this gives
$$
                        A(t+s)-A(t)=O(t^{-1/2}).                 \tag{13}
$$

Define the locally absolutely continuous function
$$
 Q(t)=\int_{t-\ell}^{t} A(v)\,dv-\int_t^{t+r} A(v)\,dv .
$$
By (12), $Q'(t)=O(t^{-3})$ almost everywhere. Thus
$Q(t)=Q_*+O(t^{-2})$ with $Q_*=Q(\ln X)$ throughout the
range needed in (11), including bounded shifts. For
$-\ell\le v\le r$,
$$
 \int_{t+v}^{t+s+v}A(u)\,du-\int_t^{t+s}A(u)\,du
     =\int_t^{t+v}(A(u+s)-A(u))\,du=O(t^{-1/2})
$$
by (13). Integrate $Q$ over $[t,t+s]$ and interchange the
two integrals to obtain
$$
              (\ell-r)\int_t^{t+s}A(u)\,du=sQ_*+O(t^{-1/2}).
$$
Here $\ell-r=\ln(4/3)>0$. Partial summation gives
$$
 P(t+s)-P(t)=A(t+s)-A(t)+\int_t^{t+s} A(u)\,du
             =\frac{sQ_*}{\ell-r}+O(t^{-1/2}).
$$
Two increments at each end of (11) cancel the same $Q_*$.
This proves (1) uniformly, without taking a limit of $Q_*$
as the ceiling varies.

## 5. Removing the ends

Under a fixed miss, (1) and (9) bound each direction below
by an absolute positive multiple of $1/x$ eventually. From
the octave estimate in Section 3, either direction has mass
$O(1/\sqrt l)$ on octave $l\ge1$ through $N$. At the lower
end the cut in (2) removes at most
$b\sqrt{\log_2 q}/x+2$ octaves beginning at $m$. At the
upper end it removes at most $b\sqrt N/x+2$ octaves, all
of index at least $N/2$ eventually. The total loss is
$O(b/x+m^{-1/2})$. Choose an absolute $b>0$ sufficiently
small, then $N$ sufficiently large depending on $x$.
This proves (2), and the series and finite criteria follow
as stated on the card.
