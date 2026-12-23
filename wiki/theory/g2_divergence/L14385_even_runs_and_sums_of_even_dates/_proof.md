---
name: theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates/_proof
desc: |
  Pack translates of a dense cluster to bound a Fourier integral.
  Then use two rounded grids to separate pair sums in many bands
  and nested intervals to choose a level with few collisions.
tags: []
sources: []
created: 2026-12-23T00:40:39Z
updated: 2026-12-23T00:40:39Z
---

# theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates/_proof

***

Use the notation of [[theory/g2_divergence/L14385_even_runs_and_sums_of_even_dates/_index|L14385]].
All logarithms are binary except $\ln$. We give both the Fourier
argument on the odd clock and the grid argument on the shortcut
clock directly.

## 1. Scales on the odd clock

Let $l=N-e$ be the number of odd departures. On an odd step from
$v$, $v+1$ is multiplied by $3/2$. On an even step it decreases.
A run of $r$ odd steps from $v$ requires $2^r\mid v+1$. Thus
consecutive distinct entries $a<a'$ of $C\cup\{l\}$ satisfy
$$
 a'-a\le H+a.
$$
Indeed the intervening odd run starts after $a$ odd steps, so
$\log(v+1)\le H+a$ there. This applies also to an initial or
terminal odd run. Tracking $\log v$ itself, each even step costs
one and each odd step adds at most one. Thus $N\le2l+H$.
When $l<3H$ this proves (1), since $m/h\ge1$ and $K\ge1$.
Henceforth in Sections 1 to 3 take $l\ge3H$.

For $H\le y\le l/3$ the first entry at least $y$ is strictly below
$H+2y\le3y\le l$, by using its predecessor. It belongs to $C$.
Taking $y=1/(16|\theta|)$ gives, with $\|\cdot\|$ denoting distance
to the nearest integer,
$$
 \frac3{16l}\le|\theta|\le\frac1{16H}
 \quad\Longrightarrow\quad
 \max_{a\in C}\|a\theta\|\ge\frac1{16}.                           \tag{6}
$$

## 2. Repeated sums and phases

Write $jC$ for the sums of $j$ elements, with $0C=\{0\}$. We first
prove
$$
                  |jC|\le mK^2 j^{K^4}\qquad(j\ge1).               \tag{7}
$$
Choose a nonempty $U\subseteq C$ minimizing $\rho=|U+C|/|U|\le K$.
For finite $V$, expose the translates $U+v$ one at a time. If
$U'+v$ is the part already covered, then $U'+C+v$ is covered
on the sum side. That side gains at most
$|U+C|-|U'+C|\le\rho(|U|-|U'|)$, also when $U'$ is empty.
Hence $|U+C+V|\le\rho|U+V|$ and $|U+jC|\le K^j|U|$.
Choose one representation $w=s-t$ per element of $iC-jC$.
The pairs $(s+u,t+u)$ for $u\in U$ determine $w$ and then $u$.
Consequently $|iC-jC|\le K^{i+j}|U|$.

Let $P=C-C$. Choose a maximal $X\subseteq C+P$ with disjoint
translates $z+C$, $z\in X$. They lie in $3C-C$, so $|X|\le K^4$.
Maximality gives $C+P\subseteq X+P$. Since $C\subseteq P$,
iteration gives $jC\subseteq(j-1)X+P$. Each multiplicity in
$(j-1)X$ has at most $j$ choices and $|P|\le mK^2$, proving (7).

Take a maximal $S\subseteq C$ containing zero such that different
translates $s+C$ intersect in fewer than $m/(2K)$ points per pair.
For $r=|S|$, Cauchy-Schwarz on multiplicities in $C+C$ gives
$$
 r^2m/K\le rm+r(r-1)m/(2K),\qquad r\le2K.
$$
For each $a\in C$ some $s\in S$ has at least $m/(2K)$ matches
$a+u=s+v$ with $u,v\in C$, taking $s=a$ when possible.

Put $z_a=\exp(2\pi i a\theta)$, $f=m^{-1}\sum_{a\in C}z_a$
and $\delta=2^{-16}/K$. When $|f|^2\ge1-\delta$ we have
$\sum_{a\in C}|z_a-f|^2\le m\delta$. Each $u$ and each $v$
occurs at most once on its own side of the matches for $a,s$.
Thus $\sum |z_u-z_v|^2\le4m\delta$ over the matches. Every
summand equals $|z_a-z_s|^2$, so
$$
 \|(a-s)\theta\|\le |z_a-z_s|/4\le\sqrt{8K\delta}/4<1/256.
$$
In particular if also $\|s\theta\|\le1/128$ for every $s\in S$,
all phases in (6) have distance less than $1/16$.

## 3. The integral and the constants

On $[-1/2,1/2)$ with normalized Lebesgue measure put
$T_b(u)=(1-\|u\|/b)_+$ for $0<b<1/2$. Convolving the indicator
of the centered interval of width $b$ with itself and dividing by
$b$ gives this function, with Fourier coefficients
$b(\sin(\pi b n)/(\pi b n))^2$ at integers $n$, interpreted as
$b$ at zero. Take $b=1/(16H)$ and for positive integral $t$ put
$$
 I_t=\int T_b(\theta)|f(\theta)|^{2t}
             \prod_{s\in S}T_{1/128}(s\theta)\,d\theta.
$$
All factors have nonnegative, absolutely summable Fourier
coefficients. For $|f|^{2t}$ these are the probabilities of
differences of two independent sums of $t$ uniform choices from $C$.
Keeping just the constant terms of the $S$ factors in the integral
therefore gives a lower bound. The zero center contributes one
and each other center contributes $1/128$.

Take a maximal subset of $tC$ with distances at least $H$ and
size $q$. Its translates of an $h$-point cluster in $C$ are
disjoint in $(t+1)C$, since the cluster has diameter less than
$H$. Assign each sum to a nearest selected point with fixed tie
breaking. By Cauchy-Schwarz the two independent sums receive the
same assignment with probability at least $1/q\ge h/|(t+1)C|$.
Their distance is then less than $2H$, and the squared sine ratio
in the Fourier coefficient exceeds $1/2$. Thus
$$
 I_t\ge\frac{128^{-2K}bh}{2|(t+1)C|}
 \ge F_t\,\frac{h}{Hm},\qquad
 F_t=\frac{128^{-2K}}{32K^2(t+1)^{K^4}}.                          \tag{8}
$$

The central interval $|\theta|<3/(16l)$ contributes at most its
length. Elsewhere on the support, (6) and Section 2 force
$|f|^2<1-\delta$. To bound $\int T_b|f|^2$, fix one summand in
$C$ and group the others by distance in $[jH,(j+1)H)$ on each
side. Each bin has at most $h$ points per side. The squared sine
ratios have bounds $1$ for $0\le j\le6$ and $(16/(\pi j))^2$
thereafter. These bounds sum to at most $7+(16/\pi)^2/6<12$.
Consequently
$$
 I_t\le\frac3{8l}+(1-\delta)^{t-1}\frac{3h}{Hm}.
$$
Take $t=\lceil2^{24}K^6\rceil$. Then $\delta(t-1)\ge255K^5$,
whereas
$$
 \ln(6/F_t)\le\ln192+2\ln K+14K\ln2+
              K^4(25\ln2+6\ln K)<50K^5.
$$
Here $t+1\le2^{25}K^6$ and $\ln K\le K$ for $K\ge1$.
The last term in the upper bound is at most half of (8)'s
lower bound. Hence $l\le 3Hm/(4F_t h)$. Also
$\log(1/F_t)\le(44+8\log K)K^4$. Using $N\le2l+H$ and
$F_t\le1/2$ gives (1). Along prefixes of a fixed start, bounded
$K$ now gives $\liminf B/N>0$ since $m\le B+1$.
Conversely $K\le(2N+1)/m$ and $m\ge B$.

## 4. Separated pair sums on a band

Return to the shortcut dates. Let $A$ cover $F$ within $b$ and
put $h_0=\max(H,b)$. In this section $h$ is a length.
For integers $S\ge h\ge h_0$ with $101S\le N$, set $K'=\log(S/h)$.
For all sufficiently large $K'$ we claim there is a set
$$
 D_0\subseteq A\cap[S-h,101S+h],\qquad |D_0|\ge K'/40,             \tag{9}
$$
whose different unordered pairs, including repetitions, have
sums at distance greater than $8h$.

Take a maximal such set for the spacing condition. Suppose its
size $d$ is less than $K'/40$. If another center $v$ is added,
a new collision within $8h$ must involve $v$. Two pairs each
using $v$ once would give old centers within $8h$, impossible
by adding the same old center to both. In the other cases,
cancel any common $v$. The new center lies within $8h$ of
$a_1+a_2-a_3$ or $(a_1+a_2)/2$ for $a_i\in D_0$, allowing the
case of one old center. These descriptions also include old
centers. Thus every even date in $[S,101S)$ is within $9h$ of
one of the displayed combinations. The count of even dates is
$f=O(h(d+1)^3)$.

Set $P=100S$ and $Q=\lceil(K')^2\rceil$. Partition the unit cube
into boxes of side $1/512$ and place in it the first $512^d+1$
multiples, starting with zero, of the vector
$(Q(v-S)/(2P))_{v\in D_0}$ modulo one. Subtraction gives
$Q\le q\le Q512^d$ with $\|q(v-S)/(2P)\|\le1/512$ for each
selected center. If $d=0$ take $q=Q$. For $M=P/q$ we have
$M/h\ge100\cdot 2^{(1-9/40)K'}/Q$. Thus
$$
 h+f+\log q=o(M),\qquad
 \|(p-S)/M\|\le6/512+9h/M<1/64\quad(p\in F\cap[S,101S)).         \tag{10}
$$
Using $2P$ in the approximation handles the midpoints. Both
combinations commute with translation by $-S$.

## 5. Two rounded grids rule out (10)

Put $\lambda=3/2$, $g=\log\lambda$, $y_j=T^{S+j}x$,
$f_j=|F\cap[S,S+j)|$ and $w_j=3^{f_j}(y_j+1)$. Directly,
$$
 2w_{j+1}=3w_j+3^{f_{j+1}}\mathbf1_{\{y_j\ {\rm even}\}},\qquad
 \log(y_0+1)\le H+gS\le(1+g)P/100.
$$
We have $\lambda^j\le w_j\le3^f\lambda^j(y_0+1)$ for $0\le j\le P$.

Take $n=\lfloor q/4\rfloor$, $k=\lfloor 7q/10\rfloor$ and use
$$
 s_i=\lfloor(i+1)M\rfloor-\lfloor M/32\rfloor\quad(0\le i<n),
 \qquad t_l=\lfloor lM\rfloor\quad(0\le l\le k).
$$
All $s_i+t_l$ are in $[0,P)$. Each transition of length
$u=t_{l+1}-t_l=M+O(1)$ starts $M/32+O(1)$ before a multiple of
$M$ and ends that far before the next. By (10) the last possible
even departure is at offset at most $3M/64+O(1)$, in the first
$r=\lceil M/16\rceil$ steps. Hence
$$
 2^u w_{s_i+t_{l+1}}=3^u w_{s_i+t_l}+3^{u-r}z_{il},
 \qquad 0\le z_{il}\le3^{r+f},\quad z_{il}\in\mathbb Z.
$$
The bound follows from $\sum_{j<r}2^j3^{r-1-j}=3^r-2^r$.

Use integer digits $0\le v_i<V=2^{\lfloor4M/5\rfloor}$.
If two lists give equal sums $\sum_i v_i w_{s_i+t_l}$,
their corresponding sums of $v_i z_{il}$ agree modulo $2^u$,
since $3^{u-r}$ is odd. Both lie in $[0,nV3^{r+f})$ and
$4/5+(\log 3)/16<1$, so this interval is shorter than $2^u$
by (10). Equality propagates to the next shift.

At shift zero the number of possible sums has logarithm at most
$$
 \big((1+g)/100+g/4+o(1)\big)P<17P/100.
$$
Indeed each sum is at most $nV3^f\lambda^{P/4}(y_0+1)$ and
$M=o(P)$. The log count of lists is $(1/5+o(1))P$. Thus some
pair of distinct lists agrees through the last shift.

Set $Z=\lambda^{-P}w_P\ge1$. Summing the recurrence backwards
gives $|w_j-\lambda^j Z|\le3^f$, using
$\frac12\sum_{a\ge1}\lambda^{-a}=1$. The numbers
$\sum_i v_i\lambda^{s_i-s_0}$ for different lists are separated
by at least $2^{-(s_{n-1}-s_0)}$. Indeed clear this denominator
by multiplying by $2^{s_{n-1}-s_0}$ and reduce first modulo
$2^{s_{n-1}-s_{n-2}}>V$. The last digit is recovered from its
odd multiplier. Subtract its term and divide by this power
of two, then repeat down to the first digit. At the last shift
the main terms therefore differ by at least
$$
 Z\lambda^{s_0+t_k}2^{-(s_{n-1}-s_0)}
 \ge 2^{(7g/10-1/4+o(1))P}.
$$
This exceeds the total error $2nV3^f=2^{o(P)}$ since
$1/2<g<3/5$ by squaring and taking fifth powers of $3/2$.
The contradiction proves (9) uniformly in the indicated parameters.

## 6. Choosing the translations

Let $R=1024$. For large integer $r$ and $J\ge1$ with $30rJ\le L$
put $h_j=h_0R^{3rj}$ for $0\le j\le J$. Thus $h_J\le N$.
At each $j<J$ use $h=h_j$ and the $r$ bands
$S=hR^\ell$ for $r\le\ell<2r$. In (9), $\log(S/h)\ge10r$
and $101S\le h_{j+1}$. Choose $\lfloor r/5\rfloor$ centers from
each band. Their union $V_j$ has $r\lfloor r/5\rfloor$ points
in $[0,R^{-r}h_{j+1}]$, at mutual distances greater than $8h_j$.

For any interval $I$ of length $h_j$,
$$
 \#\{(v,w)\in V_j^2\mid v\ne w,\ v-w\in I\}\le2r.                 \tag{11}
$$
Within each band there is at most one such ordered pair. Two
different pairs would give distinct unordered pairs with sums
within $h_j$ by moving terms across. For pairs across bands the
sign is fixed. If $S$ is the larger scale, the absolute difference
lies in $[4S/5,102S]$ since the smaller point is at most $102S/R$.
These ranges for successive scales are separated by more than
$h_j$. There are at most $\lfloor r/5\rfloor$ choices of the
larger point and spacing fixes the smaller one.

Partition the integers into half-open intervals of lengths $h_j$
using one integer origin, making the partitions nested. In each
parent of length $h_{j+1}$ keep the $M_*=\lfloor\sqrt r\rfloor$
children of length $h_j$ with most points of $U$, breaking ties
arbitrarily. Each time a point's child is omitted, population
decreases from its parent to that child by a factor of at least
$M_*+1$. All populations are measured in the original $U$.
Each point thus loses at most $\log|U|/\log(M_*+1)$ levels.

Also discard at level $j$ points within $R^{-r}h_{j+1}$ of the
right end of their parent, so every remaining translate stays in
its parent. For an origin uniform modulo $h_J$, the expected
fraction discarded by this boundary rule at each level is at most
$R^{-r}+1/h_{j+1}$. Averaging both losses gives an origin and
level $j$ retaining $U'\subseteq U$ with omitted fraction at most
$$
              \frac{\log |U|}{J\log(M_*+1)}+R^{-r}+1/h_1.          \tag{12}
$$
In a coincidence $u+v=u'+w$ with $u,u'\in U'$, $u\ne u'$,
$v,w\in V_j$, both original points have the same parent. Fix $u$.
For each of at most $M_*$ possible children containing $u'$,
$v-w=u'-u$ lies in an interval of length $h_j$.
By (11) at most $2rM_*$ choices of
$v$ can collide. All remaining sums for $u$ are unique on
$U'\times V_j$. Thus
$$
 |U+V_j|\ge |U'|\big(r\lfloor r/5\rfloor-2rM_*\big).               \tag{13}
$$

For (3) take fixed $J>4a/\epsilon+2$ and $r=\lfloor L/(30J)\rfloor$.
Then (12) is at most $2a/J+o(1)<\epsilon/2$ and (13) proves (3).
For (2), $F$ is nonempty for large $L$ by the initial odd run bound,
so $D\ge1$. Take $r=\lceil C_*\sqrt D\rceil$ with a sufficiently
large absolute $C_*$ and $J=\lfloor L/(30r)\rfloor$.
If $J\ge1$ and $J\ge8\log|U|/\log r$, (12) retains at least
half the points and (13) gives $D\ge r^2/20$, impossible for
$C_*^2>20$. Otherwise $L<30r(1+8\log|U|/\log r)$, giving (2).

## 7. The two choices of positions

For $A=F$ or $C$, $|A|\le e+1$ and $b=e$ works. Indeed for an
even date $t$ in the run starting at $p$ its distance to the
compressed start is $t-p+|F\cap[0,p)|=|F\cap[0,t)|$.
For (4) it suffices to consider $e\le L_0^{2/\eta}$. Then
$L\ge L_0-O_\eta(\log L_0)$, so (3) with $U=A$,
$a=1+2/\eta$ and $\epsilon=1/2$ gives
$c|A|^\eta\gg_\eta L_0^2$. This proves (4).

For (5) suppose $\log(e+1)<L_0/2$, since otherwise it follows
directly. Then $L\ge L_0/2$. In (2) with $U=A$, $1\le D\le L_0$.
Splitting at $D=\sqrt{L_0}$ gives
$\sqrt D/\log(2D)\ll\sqrt{L_0}/\log L_0$. The first term in (2)
is $O(\sqrt{L_0})$, proving (5).

To see the limitation of (9), consider artificial dates
$2^i+2^j<N$ with $0\le i<j$. There are only
$(1/2+o(1))(\log N)^2$ of them. Choose $2^j\in[2S,4S)$ and
all $i<j$ with $2^i>32h$. This gives $\log(S/h)+O(1)$ dates
in $[S,101S)$. Their distinct unordered pair sums differ by
more than $32h$ since sums of two powers of two determine the
unordered exponents even with repetitions. Moving each date by
at most $h$ still gives (9). Thus the translation argument alone
allows squared logarithm growth. This example makes no assertion
that these dates occur on a positive integer orbit.
