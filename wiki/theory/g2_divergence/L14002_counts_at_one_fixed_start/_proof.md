---
name: theory/g2_divergence/L14002_counts_at_one_fixed_start/_proof
desc: |
  Count inverse lists at first contact.
  At a later date cut each list at one intermediate value.
tags: []
sources: []
created: 2026-12-16T13:46:19Z
updated: 2026-12-16T13:46:19Z
---

# theory/g2_divergence/L14002_counts_at_one_fixed_start/_proof

[[theory/g2_divergence/L14002_counts_at_one_fixed_start/_index|..]]

***

Use the notation of the statement. The second count uses the
exceptional set of L13822 and the single duration bound in
L13805. We first prove the assertions independent of these inputs.

## 1. Equal odd depths

For odd $u$ let $h_n(u)$ be the time to $S^n u$ after $n$
odd returns, $h_0=0$. The successive gaps are the valuations
at two of $3S^i u+1$. Write
$$
 P_n(u)=\prod_{0\le i<n}(1+1/(3S^i u)),\qquad
 A_n(u)=uP_n(u)=2^{h_n(u)}3^{-n}S^n u.
$$

On any segment of distinct odd departures $P_n$ is bounded
by an absolute constant. The product restricted to odd sites
above $R$ tends uniformly to one as $R\to\infty$. To see
this, keep all shortcut sites from the first through the
last odd departure inclusive. They are distinct, since a
repeated even site would repeat the next odd site. For each
integer $l\ge1$ delete the last $l$ sites, or all if fewer.
On the remaining list $T^l$ is injective.

Among positive inputs through $2^l$ with $j\le.6l$ odd
departures in $l$ steps, the images are at most $2\cdot3^{.6l}$.
Indeed the homogeneous term is at most $3^j$ and the added
terms divided by $3^j$ sum to at most $\sum_{a\ge1}3^{-a}$.
The other inputs number at most $2^{lH_2(.6)}$ by the
binomial tail bound, with $H_2$ binary entropy. Each parity
word occurs once, since adding $2^i$ preserves the first
$i$ parities and changes the input at step $i$ by an odd
integer. Both $.6\log 3$ and $H_2(.6)$ are strictly below
one. Hence the segment has $O(l+2^{\rho l})$ sites through
$2^l$ for some absolute $\rho<1$. Sum reciprocals over dyadic
intervals and use $\ln(1+w)\le w$ to obtain both product
assertions. In particular $A_n(x)\uparrow A<\infty$ on escape.

Suppose $y=2^e u$ with $u$ odd matches $2^k x$. Extend
the match to an odd site, continuing through at least one
odd departure if needed. At this site the odd depths agree.
For the first depth $n$ with $S^n u=S^n x$, cancel the
identical lists of gaps after $n$ to get
$$
 e+h_n(u)=k+h_n(x),\qquad 2^{-k}y=A_n(x)/P_n(u).              \tag{4}
$$
If the match is at $2k$, then $n\le J_k(x)$, since $x$ starts
odd and completing the last halvings adds no odd departure.
One must allow $h_n(x)>k$ in this upper bound.

Conversely take any $n$ with $h_n(x)\le k$ and any list
of $n$ positive gaps leading from an odd unit $u$ into
$S^n x$, with $h_n(u)\le k+h_n(x)$. Choose $e$ by (4).
Both paths have met after $k+h_n(x)$ steps with the same
odd count. If $A_n(x)\le k$ then $y\le k2^k$ as well.
At a fixed depth the lists give distinct $y$, since $y$
determines its odd part and hence the forward gaps.
This construction does not require first contact at $n$.

## 2. Count at twice the delay

On an eventual cycle the product per lap is $2^H/3^p>1$.
Thus $A_n(x)\asymp_x\exp(\ell n)$ and $h_n(x)=Hn/p+O_x(1)$.
Let $\tau$ be the first depth at which $S^\tau x$ is cyclic.
If the first meeting depth $n$ in (4) exceeds $\tau$, then
$u$ enters this odd cycle at exactly $n$. Earlier entry would
give a meeting one depth earlier by invertibility there.
The $n$ odd departures of $u$ before entry are distinct.
The product bound and $2^{-k}y\le k$ therefore give
$$
              n\le(\ln k)/\ell+O_x(1),
$$
also covering $n\le\tau$.

Put $B=\ln k$ and let $m=B/\ell+O_x(1)$ be an integer upper
cutoff. At depth $n$, a list of $n$ positive gaps with sum
at most $k+h_n(x)$ determines at most one start by reversal
and (4). There are $\binom{k+h_n(x)}n$ such lists by taking
partial sums, including the empty list at depth zero. For
large $k$, replacing the top index by $k+O_x(B)$ and bounding
the sum by $m+1$ times its largest term gives
$$
            \ln N_k\le m(B-\ln m)+O_x(B).
$$

For a lower bound use $n=\lfloor B/\ell\rfloor-C_x$ with
$C_x$ a sufficiently large fixed integer. Then $A_n(x)\le k$
and $h_n(x)\le k$ for large $k$. From an odd unit $v$ take
any $1\le g\le\lfloor k/n\rfloor$ with $2^g v$ congruent to
$4$ or $7$ modulo nine. The predecessor $(2^g v-1)/3$ is
a positive odd unit with the required gap. There are two
choices per six consecutive gaps since two generates the
units modulo nine. For large $k$ this gives at least $k/(6n)$
choices per step and total duration at most $k$. Hence
$\ln N_k\ge n\ln(k/(6n))$. Both bounds give (1).

On escape $A_n(x)$ is bounded for fixed $x$ and
$2^{h_n(x)}\le4^n x$ since $3u+1\le4u$. Take $n=\lfloor k/6\rfloor$
and gaps through six. The same construction gives
$N_k\ge2^n$ for large $k$. The size cutoff gives the upper
bound. Every positive orbit either escapes or eventually
cycles, since a repeated state implies periodicity and any
bounded set is finite. On another cycle every odd departure
is at least seven by the paths of one, three and five. Thus
$0<\ell\le\ln(22/21)$ there, whereas $\ell=\ln(4/3)$ on the
ordinary cycle. Their reciprocals straddle ten. Every positive
start has an odd unit downstream, proving the criterion.

## 3. Smaller starts on escape

For fixed escaping $x$, a given odd site $w$ can occur before
the first equal odd depth in (4) for at most one value of $n$.
Indeed suppose $w=S^i u$ with $i<n$. Let $d$ be the earliest
depth at which $S^d w=S^l x$ for some $l$. Then $d\le n-i$,
and $S^{l+n-i-d}x=S^n x$. There are no repeats, so $l=i+d$.
First contact forces $l=n$. Both $d$ and $l$ depend only
on $w$ and $x$.

Consequently for fixed $R$ only finitely many first depths
can have a preceding odd site through $R$. All the paths
escape. The uniform product tail gives $P_n(u)\to1$ as
first depth tends to infinity. By (4), $2^{-k}y$ then tends
uniformly to $A>x$. Choose $n_x$ so that at greater depths
$2^{-k}y>(x+A)/2$. All other matches have already matched by
$k+h_{n_x}(x)$. This proves the early deadline.

## 4. A lower bound at one duration

For every odd unit $z$, sufficiently large $j$ and integer
$h$ with $|h-2j|\le\delta j$ for small absolute $\delta>0$,
the number of odd units reaching $z$ in $j$ odd returns of
total duration $h$ is at least
$$
             c\,2^{h-\theta j}j^{-1/2}
                        \exp(-C(h-2j)^2/j).                    \tag{5}
$$
Constants here and below can change between estimates.
Take $l=\lfloor\lambda j\rfloor$, $n=j-l$, with fixed
$\lambda>0$ small enough that $l+1\le c_1 n$ in
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/counts|L13805, counts (1)]].
The threshold there is uniform in $z$. The two auxiliary
lengths in its proof are absolutely bounded, and the remaining
duration and residue inequalities hold uniformly for large $n$.
Use all integers $H'$ with $.002\sqrt n\le H'-2n\le.01\sqrt n$.
For $G=h-H'$ choose a list of $l$ positive gaps totaling $G$.
Here $G=2l+(h-2j)+O(\sqrt j)$, so $G/l$ stays close to two
on reducing $\delta$.

Reversing the list from $Y$ gives $(2^G Y-D)/3^l$ for
an integer $D$ fixed by the gaps. Choose the residue
$2^G Y\equiv D+3^l\bmod 3^{l+1}$. This makes the result
an integer congruent to one modulo three. A nonintegral
intermediate value would have denominator a power of three
that strictly increases at each further reverse step. Thus
each step is integral, and from an odd positive $Y$ each
predecessor is odd and positive. These are exact gaps.

The cited count supplies $\gg 2^{H'}3^{-n-l-1}/\sqrt n$
positive odd $Y$ in this class reaching $z$ in $n$ odd
returns of duration $H'$. The resulting starts for different
lists and durations are disjoint, since their first $l$
gaps recover the list and $G$. By Stirling's formula,
$$
 \binom{G-1}{l-1}\gg 2^G j^{-1/2}\exp(-C(h-2j)^2/j).
$$
Indeed the binary entropy at $l/G$ differs from one by
$O((l/G-1/2)^2)$ and $(G-2l)^2/G=O(1+(h-2j)^2/j)$.
Sum over the $\asymp\sqrt j$ durations to obtain (5).

## 5. Cutting a match at date t

For any positive integer $w$ put
$B_a(w)=2^a T^a w/(3^{J_a(w)}w)$. This is the product over
its odd departures before $a$. Any match extends indefinitely
and gives $y\le2^k A$. For any $v$ admissible in the minimum
take $a=r$ if finite, or a finite witnessing time otherwise.
Since $T^a v=T^{s+a}x$, both paths escape. With
$q=J_{s+a}(x)-J_a(v)$ we have
$$
 2^s v B_a(v)=3^q x B_{s+a}(x),\qquad
 \theta(q-t/2)=\log v+O_x(1).                                  \tag{6}
$$
Indeed $s-\theta t/2$ is bounded and both products lie
between one and an absolute constant. Increasing a witnessing
time does not change $q$. For a match take $v=T^t y$, extending
an earlier match to $t$ if necessary. Then $J_t(y)=q$, so
$$
             J_t(y)-t/2\ge L/\theta-O_x(1).                    \tag{7}
$$
There is no sum over possible witnessing times.

Since $V\le b$ and $Tw\le2w$, $L\le5k$ for large $k$ depending
on $x$. Set $u=\gamma L$ for a small absolute $\gamma\le1/20$.
If $u<2\sqrt k$ the size bound $2^k A$ gives (2). Otherwise
discard starts below $2^{k-u}$, costing at most
$2^k\exp(-(\ln 2)\gamma L^2/(5k))$.

On each octave $[2^m,2^{m+1})$ meeting the remaining range
through $2^k A$, use
[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822 (3)]]
on odd starts with $X=2^{m+2}$, $d=1$, $e=0$ and $Y=\sqrt X$.
The octave lies in $(X/5,X)$, $k/2\le\log X\le2k$ and
$\sqrt{\log X}\le u\le\log X$. Sum the absolute exceptional
counts geometrically to get $O_x(2^k\exp(-c u^2/k))$.
Off this set, at the first minimizer $p$ of $2^{i/128}T^i y$
we have $p\ge1$, $\log T^p y\le C_1u$ and
$|J_i(y)-i/2|\le C_2u$ for $1\le i\le p$. Thus
$$
 C_1u\ge\log T^p y\ge\log y+\theta J_p(y)-p
       \ge k-(1+\theta C_2)u-(1-\theta/2)p .
$$
It follows that $(t-p)_+=O(u)$ and
$J_t(y)-t/2\le C_2u+(t-p)_+/2\le C_3u$ with absolute $C_3$.
Choose $\gamma$ with $C_3\gamma<1/(2\theta)$. Then (7)
excludes every such start for large $k$. This proves (2).

## 6. Prescribing the intermediate value

Take $v=V$ in (6). For odd $v$ use (5) with $(h,j,z)=(t,q,v)$.
For even $v$ choose $1\le d\le6$ with $2^d v\equiv4\bmod9$.
Then $z=(2^d v-1)/3$ is an odd unit. Apply (5) with
$(h,j)=(t-d,q-1)$ and append the $d$ steps from $z$ to $v$,
which contain just one odd departure. In both cases
$$
 j\asymp k,\qquad h-2j=-2L/\theta+O_x(1),\qquad
 h-\theta j=k-L+O_x(1).
$$
For $L\le\eta k$ take $\eta$ sufficiently small absolutely
so (5) applies. Each resulting $y$ satisfies $T^t y=v$ and
$J_t(y)=q$, hence matches at $t+a$. This proves the count
in (3). Extending the match indefinitely gives $y$ times
its infinite product equal to $2^k A$. The product includes
the odd part of $v$ as a departure, even if after the match,
so it is at least $1+1/(3v)$. This proves the separation.

For unlimited time retain $v=V$ if $V\ne b$. Otherwise
write $b=2^e u$ with $u$ odd and use $v=2^e(3u+1)$.
This different unit meets $b$ after $e+1$ steps. In either
case $v\ne b$, $v\le4V$ and $\log v=L+O(1)$, so the same
construction gives (3) with separation $A/(12V+1)$.
Let $a$ be the first equal time for $v,b$. All constructed
starts meet $2^k x$ for the first time at $t+a$, since
$v\ne b$. The counts also agree there. Completing the
halvings gives common odd depth $J_{s+a}(x)$. An earlier
equal odd depth would align the times by (4) before this
first meeting. Thus the depth is first for every one of
these starts. Since $t-k\to\infty$, Section 3 places them
above the indicated midpoint for large $k$.

Finally (2) forces $L=o(k)$ whenever $\log(1+M)/k\to1$.
If $L=o(k)$, (3) gives exponent one even with the indicated
restriction for each fixed $\epsilon>0$, since
$A/(3V+1)=2^{-o(k)}$. The size bound gives the reverse
inequality on the exponent. A restricted count is at most
$M$, completing the equivalences.
