---
name: theory/g2_divergence/L14049_renyi_entropy_at_all_dates/_proof
desc: |
  Count inverse paths at fixed density and average power sums over translations.
tags: []
sources: []
created: 2026-12-17T11:05:19Z
updated: 2026-12-17T11:05:19Z
---

# theory/g2_divergence/L14049_renyi_entropy_at_all_dates/_proof

[[theory/g2_divergence/L14049_renyi_entropy_at_all_dates/_index|..]]

***

## The rate and the sampling law

Use binary logarithms. Put $\theta=\log3$, $g=1-\theta/2$ and
let $h$ be binary entropy. As integers $m\to\infty$, fix a budget
of $q=q(m)=o(m)$ additions.
For $U$ uniform on $[0,1)$ take
$$
 y_0=x=\lfloor b+vU\rfloor,\quad |v|\le2^m,\quad
 e_i=y_i\bmod2,\quad J_i=\sum_{k<i}e_k,\quad
 y_{i+1}=(3^{e_i}y_i+e_i)/2+c_i .
$$
The schedule of integer additions has at most $q$ nonzero entries
over all dates. It is fixed before sampling and common to all starts.
Allow signed inputs and paths. Write $P_n$ for the law of
$(J_n,y_n)$. For $1<p\le\infty$ put $a=1-1/p$, with $1/\infty=0$.
Use the counting norm, so $aH_p(P)=-\log\|P\|_p$, and use Shannon
entropy at $p=1$. Write $p(a)=1/(1-a)$ for $0\le a<1$ and
$p(1)=\infty$.

Write
$$
 R_p(m,n)=\min_{0\le t\le1/2}
 \left[(m-n+\theta nt)_++\frac n a(1-h(t))\right],
 \qquad R_1(m,n)=(m-gn)_+ .
$$
We prove the upper bound $H_p(P_n)\le R_p(m,n)+o(m)$ uniformly
over all admissible choices, dates $n\ge0$ and orders $1\le p\le\infty$.
For attainment fix the schedule, the fractional part of $b$ and
any slope $2^{m-1}\le |v|\le2^m$. Put $N=\lceil m/g\rceil$.
Choose the integer part of $b$ uniformly over any $2^N$ consecutive
integers. For each fixed $\epsilon>0$
we prove
$$
 \Pr_b\left(\sup_{n\ge0,\ 1\le p\le\infty}
 |H_p(P_n)-R_p(m,n)|>\epsilon m\right)
 \le 2^{-\Omega_\epsilon(m)} .                                  \tag{1}
$$
Here $P_n$ is computed at the chosen translation. The schedule
stays fixed throughout this average. This gives the matching
supremum $R_p(m,n)+o(m)$.

First one may require positivity. Shift $b$ by $M2^N$ with $M$ a
large positive integer. For each $n\le N$ all departure bits through
step $n-1$ are preserved and the pairs are relabeled bijectively by
$$
 (J_n,y_n)\mapsto(J_n,y_n+M2^{N-n}3^{J_n}).
$$
This follows by induction. One common $M$ makes all paths from the
whole translation block positive through the last addition, since
the set of starts and the schedule are finite. Positivity then
persists. The same shift works for the single translation in the
upper bound. Thus it suffices to prove the estimates through $N$
under positivity.

Every later pair is a function of the pair at $N$. Its entropy at
any order is at most $H_1(P_N)=o(m)$ by [[theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs/_index|L14045]] on the shifted input.
All rates vanish for $n\ge N$ by taking $t=1/2$. Hence it suffices
to treat $0\le n\le N$.

## Optimizing the order

For $0\le s\le1$ define
$$
 G(s)=s(m-n)+n[1-\log(1+3^{-s})],\qquad t_s=(1+3^s)^{-1}.
$$
Minimizing $s(m-n+\theta nt)+n(1-h(t))$ over $0\le t\le1/2$
gives $G(s)$ at $t_s$. Consequently
$$
                   aR_p(m,n)=\max_{0\le s\le a}G(s).            \tag{2}
$$
Indeed each $G(s)$ in the maximum is at most the left side.
The derivative $G'(s)=m-n+\theta nt_s$ is nonincreasing.
If $G'(a)\ge0$, use $s=a,t=t_a$ for equality. If $G'(0)\le0$,
use $s=0,t=1/2$. Otherwise take the zero of $G'$ and its $t_s$.

## Inverse paths in either source class

For the restricted duration ratios $2<s<4$, the
strict-arrival estimate has a direct proof using
[[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_index|L14048]].
In [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof|the proof of L13848, Sections 1 and 4 to 6]]
choose a fixed auxiliary mean $2<u<s$. The geometric law
of mean $u$ on gaps induces a measure equivalent to Haar on
ternary units by L14048. Thus a sequence of sets of unit
cylinders with Haar mass bounded below has probability bounded
below for this one law. Section 4 converts concentration of
duration and word probability into large lists on almost all
classes. Section 5 transfers these lists to every target by
[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_index|L13847]].
The positive slack $s-u$ pays for the first gap and the
two final gaps of Section 6. The strictness inequality follows
from $(127/128)u>\log_2 3$. Take the tolerance to zero before
letting $u$ increase to $s$. No uniformity in $u$ is needed.

Only duration ratios in $(2,4)$ are needed. These are above the
threshold since $2h(1/2)=2>\theta$. In the form needed here, if
$l\to\infty$ and $j/l\to t$ with $1/4<t<1/2$, every positive odd
target prime to three has at least
$$
                  2^{l(h(t)-\theta t)-o(l)}                    \tag{3}
$$
odd sources prime to three arriving in $j$ odd returns and $l$
shortcut steps. The error is uniform in the target. This is the
exponent per return $(1/t)h(t)-\theta$ converted to steps.
We may discard the strictness requirement.

For ordinary shortcut steps the same lower bound holds at any
signed integer target $z$ prime to three, prescribing either
source residue $1,2\bmod3$. To see this, choose $1\le e\le6$ with
$2^e z\equiv4\bmod9$ since two has order six modulo nine.
Then $z'=(2^e z-1)/3$ is odd and prime to three and reaches
$z$ in $e$ steps with one odd departure.

Take a positive odd $z''\equiv z'\bmod3^{j-1}$. Apply (3) at
$z''$ with $j-2$ odd returns and $d=l-6-e$ steps. The ratio
still tends to $1/t$. Shift each source by
$2^d(z'-z'')/3^{j-2}$. This is divisible by $3\cdot2^d$, so
it preserves the source residue modulo three and all $d$ departure
bits. The endpoint moves by exactly $z'-z''$. Append the $e$
steps. We have obtained distinct unit sources $w$ reaching $z$
in $l-6$ steps with $j-1$ odd departures.

Prepend six steps from $2^{6-k}(2^k w-1)/3$ to $w$, using
$1\le k\le6$ with $2^k w\equiv4$ or $7\bmod9$. The two choices
have the same parity of $k$, so the two sources have opposite
nonzero residues modulo three. Each adds one odd departure.
Distinct $w$ give distinct sources.

## Upper bound for a fixed order

Fix $1<p\le\infty$. For the moment suppose $M=\log|v|$ and $n$
are both comparable to $m$. Choose a fixed $1/4<t<1/2$ with
$$
                  n(1-\theta t)\le M-\delta m                  \tag{4}
$$
for some fixed $\delta>0$. Put $j=\lfloor tn\rfloor$ and
$l=\lfloor\sqrt{m/(q+1)}\rfloor$. Cut each stretch free of additions
into full blocks of length $l$ and a remainder. Prescribe even
departures on every remainder and every step with an addition.
These steps together number $O((q+1)l)=o(m)$. Spread the $j$
odd departures as evenly as possible over the full blocks.
Both possible block fractions tend to $t$. Since $l\to\infty$
and there are $O(m/l)$ blocks, $J_i=ti+o(m)$ uniformly for
$0\le i\le n$.

Read backwards. Each prescribed even step inverts by
$z\mapsto2(z-c_i)$, a permutation modulo three. Choose an integer
endpoint whose final stretch of prescribed even steps inverts to
a unit modulo three. This excludes one class, even for an empty
stretch. On each full block use (3) in its signed form. Choose
the starting unit class so the preceding stretch of prescribed
even steps inverts to a unit again. At most one of the two
choices is forbidden. The product of the block bounds gives
at least $2^{n(h(t)-\theta t)-o(m)}$ distinct starts per endpoint.
The errors sum to $o(m)$ by uniformity in the targets. Different
paths cannot give the same start under the fixed schedule.

To locate these starts put $D_i=i-\theta J_i$. Iteration gives
$$
 x=2^{D_n}y_n-C-E,\qquad C=\sum_{i<n}2^{D_{i+1}}c_i,\qquad
 E=\tfrac13\sum_{i<n}e_i2^{D_i}.
$$
The prescribed counts fix $C$ exactly since every addition lies
outside the full blocks. Since $D_i=(1-\theta t)i+o(m)$ uniformly,
$0\le E\le 2^{D_n+o(m)}=o(2^M)$ by (4). Take $2^{D_n}y_n-C$ in
the middle half of the real sampling interval of length $2^M$.
After the residue exclusion there are $\gg2^{M-D_n}$ integer
endpoints. Each reconstructed start has its whole unit cell in
the sampling interval and hence mass $2^{-M}$ for either slope
sign. Signed inversion allowed us to choose the interval before
imposing positivity. All these paths are positive by admissibility.

Each selected pair has mass at least $2^{n(h(t)-\theta t)-M-o(m)}$.
Using their number in the counting norm gives
$$
 aH_p(P_n)\le a(M-n+\theta nt)+n(1-h(t))+o(m).                 \tag{5}
$$
At infinity only one pair is needed.

Pass to subsequences with limiting $M/m,n/m$. If $\lim M/n>g$,
the minimizing fraction for $R_p(M,n)$ tends to
$\max\{t_a,(1-\lim M/n)/\theta\}$ by (2). Approach this value
from above by fixed $t<1/2$. Each such $t$ satisfies (4) for large
$m$, and $t_a\ge1/4$. Taking limits in (5) gives the bound
$R_p(M,n)+o(m)$. If $\lim M/n\le g$, first use the earlier
date $\lfloor(1-\eta)M/g\rfloor$ for fixed $0<\eta<1$.
Its pair determines the later pair, and its rate is at most
$\eta M+O(1)$ by $t=1/2$. Let $\eta$ decrease to zero.
In both cases $R_p(M,n)\le R_p(m,n)$ by the defining minimum.

For $\log\max(1,|v|)=o(m)$ the input support gives entropy $o(m)$.
For $n=o(m)$ the same support gives at most $m+o(m)$ while
$R_p(m,n)\ge m-n$. This proves the upper estimate uniformly in
the data at fixed order. L14045 gives it at order one.

## Averaging translations

Fix $0<s<1$, write $r=1/(1-s)$ and use the translation law in (1).
At any given $U$, the initial residue modulo $2^n$ is uniform for
$n\le N$. The departure words permute these residues. Indeed two
starts differing by $2^k$ times an odd number first differ in
parity at step $k$, since shared steps halve the difference after
multiplication by an odd integer. Fixed additions cancel.

For a length $n$ word with $j$ ones, let $L_1<\cdots<L_j$ be their
distances from the end, counting the last position as one. Put
$Z=\sum_{i=1}^j3^{i-1}2^{-L_i}$ and let $N_{j,u}$ count the words
with $Z\equiv u\bmod3^j$, including $N_{0,0}=1$. Directly,
$$
 y_n=3^j2^{-n}x+Z+\sum_{i<n}2^{i+1-n}3^{j-J_{i+1}}c_i .
$$
At fixed $j$ the last sum is fixed by the nondecreasing list of
$J_{i+1}$ where $c_i\ne0$ before $n$. There are at most
$F=\binom{n+q}q=2^{o(m)}$ lists. Within one list and at one pair,
the residue $u$ is fixed, and each word determines at most one
start. Thus the mass there from that list is at most
$2^{1-m}N_{j,u}$ by the slope bound.

Bound the $r$-th power of each list mass by its mass times this
cap to power $r-1$. Recombining lists costs at most $F^{r-1}$
by convexity. Averaging the mass factor over translations gives
$$
 \mathbb E_b\|P_n\|_r^r
 \le F^{r-1}2^{(1-m)(r-1)-n}\sum_{j,u}N_{j,u}^r .             \tag{6}
$$
Indeed at each $U$ the word is uniform under this average.

Put $d=3^{-s}$ and $z=(1+d)^{-1}$. Independent positive gaps
with law $\pi(k)=dz^k$ satisfy
$$
 3^{r-1}\sum_{k\ge1}\pi(k)^r=z^r/(1-z^r)<1
$$
since $1+d\ge2\sqrt d>2^{1/r}$. Let $\mu_j$ be the law of
$Z\bmod3^j$ with the $L_i$ now the partial sums of these gaps.
The geometric case of [[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]] gives
$3^{(r-1)j}\sum_u\mu_j(u)^r=2^{o(j)}$. Every word gives a distinct
gap list at fixed $n,j$, of probability at least $d^jz^n$.
Hence
$$
 \sum_u N_{j,u}^r\le z^{-rn}3^{(r-1)j}\sum_u\mu_j(u)^r,\qquad
 \mathbb E_b\|P_n\|_r^r\le2^{-rG(s)+o(m)} .
$$
The second inequality follows from (6) since the largest log error
for $j\le N$ is $o(m)$ at fixed $s$. By Markov's inequality,
for fixed $\eta>0$ outside probability $2^{-r\eta m+o(m)}$,
$$
                    -\log\|P_n\|_r\ge G(s)-\eta m .           \tag{7}
$$

## Simultaneous orders and dates

For $0\le a\le1$ put $K(a)=-\log\|P_n\|_{p(a)}$ and
$B(a)=\max_{0\le s\le a}G(s)$. Both vanish at zero.
The support has size at most $2^m+2$. The norm inequalities give
$$
 0\le K(a')-K(a)\le(a'-a)\log(2^m+2)\qquad(a\le a').
$$
Also $B$ is nondecreasing and $m$-Lipschitz since $G'\le m$.
Fix $0<\delta<1$. Use a fixed finite grid in $[0,1]$ containing
zero and one. The upper estimate at each grid point bounds
$K(a)\le B(a)+o(m)$ there. For the lower estimate use (7) at
every interior grid point and all $0\le n\le N$. The union of
the exceptions still has probability $2^{-\Omega_\eta(m)}$.
At zero use $K(0)=G(0)=0$. For any $a$, round a maximizer of
$G$ on $[0,a]$ down to a grid point strictly below one.
Since $G'\le m$ and $K$ is nondecreasing, the loss in the lower
bound is at most $\eta m$ plus $m$ times the mesh. The norm
inequalities likewise extend the upper estimate over the grid
gaps. On $a\ge\delta$, division by $a$ therefore gives any fixed
linear tolerance by choosing $\eta$ and the mesh small enough.

Finally $R_p(m,n)\le R_1(m,n)$ by $t=1/2$. Since $G'(0)=m-gn$
and $|G''|=O(n)$, taking $s=a$ or $s=0$ in (2) gives
$R_p(m,n)\ge R_1(m,n)-O(am)$ uniformly for $n\le N$.
For $0\le a\le\delta$, entropy lies between $H_1(P_n)$ and
$H_{1/(1-\delta)}(P_n)$ by monotonicity of Rényi entropy.
Use the Shannon upper bound and the lower estimate at $\delta$.
Choosing $\delta$ small first gives (1) and the uniform upper
bound on the entire range.
