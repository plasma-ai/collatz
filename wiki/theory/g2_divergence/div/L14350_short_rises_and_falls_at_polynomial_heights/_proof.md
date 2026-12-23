---
name: theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/_proof
desc: |
  Reset the rotation phase at each cut. Four vanishing offset
  differences force all six to vanish. Count pairs with a common
  neighbor by cubic sums and recover the reverse direction by
  clipping the log heights.
tags: []
sources: []
created: 2026-12-23T00:41:46Z
updated: 2026-12-23T00:41:46Z
---

# theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/_proof

***

For [[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/_index|L14350]]
we use the integer gap estimate of L13851. Write $\log=\log_2$,
$\theta=\log 3$, $\alpha=\log_3 2$ and $\gamma=1-\alpha$.
The $i$th departure bit of $y$ is one if $x_i=T^iy$ is odd
and zero otherwise. Write $J_i$ for the number of ones before $i$.

## 1. Encoding the cuts

First count the starts in (1) for any given allowance $s=o(h)$
of pieces. Discard at most $\sqrt N$ starts $y<\sqrt N$.
Every ratio between two sites in the window lies between
$(2R)^{-s}$ and $(2R)^s$, since consecutive values differ by
at most a factor two. Thus the sum of the log corrections
$\log(1+1/(3x_i))$ at odd departures is $O(h)(2R)^s/y$.
In particular it is exponentially small in $h$. Multiplying the
step factors and also summing the resulting scaled increments gives
$$
 \left|i-\theta J_i\right|=o(h),\qquad
 2^i3^{-J_i}x_i
     =y+\sum_{\substack{t<i\\x_t\ {\rm odd}}}2^t3^{-J_t-1}
     =y+O(2^{o(h)}) .                                      \tag{1}
$$
These bounds are uniform for $0\le i<L$.

There are $2^{o(h)}$ choices of cuts, by summing binomial
coefficients up to $s$. Within a piece of $d$ sites restart $i$
and $J_i$ at zero and write $Y$ for its minimum. Put
$$
 w=\log_3(x_0/Y),\qquad b_i=\lceil i\alpha-w\rceil,\qquad
 r_i=w-i\alpha+b_i\in[0,1).
$$
Use $\delta=2-3\gamma$ for $R=8$ and $\delta=43/100$ for
$R=24/5$, so $R\le3^{1+\delta}$ in both cases. Then
$$
 0\le\log_3(x_i/Y)=r_i+J_i-b_i+e_i\le 1+\delta ,
 \qquad 0\le e_i<1/h
$$
for large $h$, by the correction bound. Flag dates within circular
distance $1/h$ of $0$ or $\delta$ in phase. Away from flags the
integer $J_i-b_i$ is zero or one, and is forced to zero when
$r_i>\delta$.

Each date gives a bounded number of cuts in $0\le w\le1+\delta$
to fix $b_i$, the side of the threshold and the flags, including
equality cases. Thus $O(d+1)$ phase cells suffice per piece.
By concavity their total log cost is $O(s\log(1+L/s))=o(h)$.
The phases advance by $\gamma$ modulo one. For any fixed interval,
the discrepancy in a segment of $d$ phases is $o(d)$ uniformly
in the initial phase, by irrational rotation. Indeed the averages
of each nonconstant Fourier mode tend uniformly to zero by the
geometric sum, and continuous upper and lower bounds for the
interval indicator can have arbitrarily small integral gap.
For each fixed length bound the shorter pieces total $o(h)$.
Applying the discrepancy estimate on longer pieces and shrinking
fixed neighborhoods of the two thresholds shows that there are
$o(h)$ flags in total. These arguments also apply after a bounded
number of extra cuts.

## 2. Blocks of departures

Between successive phases in $(\delta,1)$ take the departure
word starting at the first date and ending just before the second.
A bounded number of initial and final letters per piece suffices
outside complete blocks, by the uniform rotation estimate for this
fixed open interval. For the same reason the gaps between such
phases are bounded, including at a threshold equality. Fix the
actual bits on the incomplete ends, at joins and on every block
touching a flag, including either endpoint. This costs $o(h)$
further bits. Treat these fixed departures as single-letter blocks.

On a remaining block the baseline bits are $b_{i+1}-b_i$, equal
to one except when the phase wraps. Relative to their prefix sums,
the actual prefix sums have excess in $\{0,1\}$, zero at both
ends. In particular all choices in that block have the same
number of ones.

At spread eight the two possible baselines are
$$
                       01011011,\qquad 01011011011 .
$$
To check this, the boundaries for wrap and return through step
eleven are translates of $0$ and $2-3\gamma$ by $-j\gamma$
for $0\le j\le11$. Their circular order can change only at
rationals of denominator at most fourteen. The interval
$(4/11,3/8)$ contains $\gamma$ and has no such rational since
the endpoints are Farey neighbors with denominator sum nineteen.
At $7/19$ the forced interval is $(17/19,1)$. Its two cells split
at $18/19$. Adding $7/19$ from $37/38$ and $35/38$ gives the
two words respectively. All intermediate threshold equalities
in the true rotation were covered by flags.

At spread $24/5$ one has $\gamma<\delta<1-\gamma$ and
$\delta<2\gamma$. Consecutive phases below $\delta$ occur singly
or in pairs. Entry is a wrap, followed by one or two nonwraps.
The baselines are $01$ and $011$ respectively. Other complete
blocks are fixed. With $p=\delta-\gamma$, the frequency per step
of a pair is $p$, since its first phase is in $[0,\delta-\gamma)$.
The frequency of singles is $\delta-2p$. Endpoints do not affect
the counts up to $o(h)$ by Section 1.

Return to global dates. After fixing these data, each class
has common block boundaries and common **global** odd counts at
all of them. In particular a change of phase between pieces
does not change the accumulated count inside the class.

## 3. Four groups suffice for separation

Choose $0<\epsilon<1/4$, to be made small. From date zero choose
six successive groups, each ending at the first block boundary
at least $(1+\epsilon)h/4$ steps after its start. Their lengths
are $(1+\epsilon)h/4+O(1)$, so they fit in $L-1$ steps for large
$h$. Ignore the unused suffix. For a block or group of length
$\ell$ and odd count $a$ write its map as
$$
         2^\ell x_{\rm end}=3^a x_{\rm start}+B .
$$
The offset $B$ determines the word at fixed $\ell,a$. Indeed
$3^a$ is odd, so $B$ fixes $x_{\rm start}\bmod 2^\ell$.
Equal residues force equal bits inductively, since one step
divides the difference by two and may multiply it by three.

For two paths, or for two ordered pairs of paths in the class,
write $U_i$ for the difference of sites or the difference of
their two differences. Use the same signs on offsets. At each
of the seven boundaries, (1) gives
$$
                 2^i3^{-J_i}U_i=U_0+O(2^{o(h)}) .
$$
If any boundary sum vanishes, every $|U_i|$ at a boundary is at
most $2^{o(h)}$ by (1). Refine the classes by the residues of
the seven sites modulo a common power of two larger than this
uniform bound, still $2^{o(h)}$. This costs $o(h)$ bits. Now
vanishing at one boundary implies vanishing at every boundary.

Suppose the signed offsets vanish on four groups. Then for each
of them, with starting date $i$ and length $\ell_i$,
$2^{\ell_i}\mid U_i$ by the group formula. If all boundary sums
are nonzero, take the distinct integers among the four values
$$
                   E_i=2^i3^{L-J_i}U_i .
$$
There are $m\le4$ of them, each of size at most $3^L2^{h+o(h)}$.
Each difference has size at most $3^L2^{o(h)}$. For each distinct
value $E$ let $i$ and $j$ be its first and last occurrences.
Its binary and ternary valuations satisfy
$$
 v_2(E)+\theta v_3(E)
    \ge j+\ell_j+\theta(L-J_i)
    = L\theta+(j+\ell_j-i)+o(h).
$$
The span includes every group giving this value, and their step
intervals are disjoint. Summing over distinct values gives at
least $mL\theta+(1+\epsilon)h-o(h)$.

By [[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851, Integer gaps]],
the same sum is at most the sum of the binary logs of edge
lengths on any spanning tree of these integers and zero, plus
$o(h)$. Here the height parameter is $\lceil h\rceil$, the
prime set is $\{2,3\}$ and the list length is bounded. Join zero
to one value and join the others to that value. This gives at
most $mL\theta+h+o(h)$, a contradiction. Thus all boundary
sums vanish. By the group formula, so do all six signed offsets.

## 4. Counting pairs that share a neighbor

Build a bipartite graph by joining the triple of offsets on the
first three groups to the triple on the last three, once per
start. The graph is simple by Section 3 applied to two paths,
since equality at the first boundary means equality of starts.

Let $P_L,P_R$ count ordered vertex pairs on the respective sides
with at least one common neighbor, counting each pair once and
including diagonals. If $E$ denotes the edge set and $d$ degree,
$$
 P_L\ge\sum_{uv\in E} d(v)/d(u),\qquad
 P_R\ge\sum_{uv\in E} d(u)/d(v),\qquad
 |E|\le\sqrt{P_LP_R}.
$$
Indeed each left vertex $u$ has at least as many partners as
the mean degree of its neighbors $v$. Reverse sides and apply
Cauchy-Schwarz.

For group $i$ let $Q_i(t)$ count ordered pairs of possible group
offsets with exact difference $t$. We can allow all concatenations
of the permitted block words. If two left vertices share a
neighbor, extend their triple of differences by three zeros on
the right. Any one left coordinate determines this whole
difference vector. To see this, compare two pairs with the same
coordinate using two paths through a common neighbor for each
pair. The difference of those differences vanishes on four
groups. Apply Section 3.

For the resulting set $\mathcal D$ of left difference triples,
Hölder and injectivity of each projection give
$$
 P_L\le\sum_{t\in\mathcal D}\prod_{i=1}^3 Q_i(t_i)
       \le\prod_{i=1}^3\left(\sum_u Q_i(u)^3\right)^{1/3}.
$$
The same reasoning on the right proves
$$
                  |E|\le\prod_{i=1}^6
                         \left(\sum_u Q_i(u)^3\right)^{1/6}.   \tag{2}
$$

## 5. The two moduli

At spread eight, let $n(r)$ count ordered pairs of allowed
offsets on a first block of length $\ell$ with difference
$r\bmod 2^\ell$. If the suffix has $v$ ones, the group offset is
$3^v B_{\rm first}+2^\ell B_{\rm suffix}$. In residue $3^v r$
modulo $2^\ell$, the exact difference counts, after subtracting
the residue and dividing by $2^\ell$, are sums of $n(r)$
translates of the suffix counts. Multiplication by $3^v$ permutes
the residues. Thus the triangle inequality in the cubic norm
gives
$$
          \sum_u Q(u)^3
          \le \left(\sum_r n(r)^3\right)\sum_u Q_{\rm suffix}(u)^3 .
$$
Fixed words contribute a factor one. The finite counts are

| Baseline | Words | Binary cubic sum |
| --- | ---: | ---: |
| $01011011$ | 30 | 64962 |
| $01011011011$ | 112 | 4122796 |

For each binary word keep it if its excess over the baseline
stays in $\{0,1\}$ and ends at zero. If the ones have zero-based
positions $i_1<\cdots<i_a$, its offset is
$\sum_{j=1}^a 2^{i_j}3^{a-j}$. The
[[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence/_index|integer enumeration]]
uses this formula. For either row of length $\ell$ the cubic
sum is less than $2^{4D\ell}$ with $D=0.4997$, checked by
raising to power 2500.

At spread $24/5$ the two lists are
$$
 \begin{array}{c|c|c}
 \text{baseline}&\text{words}&\text{offsets}\\ \hline
 01&01,10&2,1\\
 011&011,101,110&10,7,5 .
 \end{array}
$$
For $011$, the differences $3$ and $-5$ coincide modulo eight.
This gives a binary cubic sum of $45$. To obtain $33$ we must
separate all six nonzero differences $\pm2,\pm3,\pm5$ and zero.
They are distinct modulo **nine**. Likewise for $01$ the
differences $0,\pm1$ are distinct modulo three.

Read from the right. If the last block has $a$ ones and the
prefix length is $d$, the exact group difference is
$3^a\Delta B_{\rm prefix}+2^d\Delta B_{\rm last}$. Reduction
modulo $3^a$ recovers the last difference, which can then be
subtracted before division by $3^a$. A fixed last word has
difference zero and divides out directly. Hence an exact group
difference determines all block differences. Their ordered
multiplicities have cubic sums $2^3+2=10$ and $3^3+6=33$.
Choosing pairs separately in each block bounds a group's cubic
sum by the product of these factors.

By the frequencies in Section 2, on each group of length $\ell$
the resulting log bound is at most $4D\ell+o(h)$ for
$D=0.332752$, since
$$
        \tfrac14\big((\delta-2p)\log 10+p\log 33\big)<D .
$$
For an integer check use $0.369070<\gamma<0.369071$,
$\log 10<3.3220$ and $\log 33<5.0445$ by raising to the
corresponding denominator powers. The upper substitution is
increasing in $\gamma$ since $2(3.3220)>5.0445$.

In both cases (2) gives at most $2^{(1+\epsilon)Dh+o(h)}$
starts, including the class choices but excluding the discarded
small starts. Choose $\epsilon$ small enough that
$(1+\epsilon)AD<1$ and fix
$$
                  \max(1/2,(1+\epsilon)AD)<\nu<1 .
$$
If the bound in part (1) of the statement failed for every
fixed $\eta>0$, we could find $N\to\infty$ and $\eta\to0$ with
more than $N^\nu$ starts admitting at most $\eta L$ pieces.
The estimate just proved for $o(h)$ pieces contradicts this,
even after restoring the $\sqrt N$ small starts.

## 6. Both directions

Of the $\rho N$ or more small sites, discard at most $L$ terminal
dates and the $O(N^\nu)$ exceptions in (1) of the statement,
using distinctness. One residue class of dates modulo $L$ gives
$\gg N/L$ disjoint windows starting at small sites. Within each
window cut greedily just before the first site that makes the
current spread exceed $R$, then resume there. This gives at
least $\eta L-1$ violations. Each completed piece together with
its violating site contains an interval giving a rise or fall
by a factor strictly above $R$. Taking alternate pieces makes
the intervals disjoint even at endpoints. Their total lengths
are at most $L$, so a sufficiently large fixed length cap $B_0$
still leaves $\gg L$ intervals in each window.

At least one direction occurs $\gg N$ times. Set $r=\log R$.
At lag $d\le B_0$ from a site $x$, the ratio of final to initial
value is $3^a/2^d+O_{B_0}(1/x)$ with nonnegative error.
No leading ratio equals $R$ for either choice of $R$.
A leading ratio equal to $1/R$ cannot yield a strict fall.
The finitely many remaining ratios therefore give a uniform
margin after discarding starts below a fixed constant. There
are only boundedly many discarded sites by distinctness.
We retain $m\ge cN$ changes exceeding $r+e$ in signed binary
log height in that direction, for fixed $c,e>0$.

Clip the log heights from above at $h+L$. This preserves all
the selected intervals since each window starts at height at
most $h$ and no step gains more than one bit. The net change
of clipped height is $O(\log N)$ and each step changes it by
at most one. Divide the gaps between these intervals and at
both ends into at most $m+1+N/M$ pieces of at most $M$ steps.
If $q$ pieces give changes in the opposite direction exceeding
$r+e/2$, telescoping yields
$$
        m(r+e)\le(m+1+N/M)(r+e/2)+Mq+O(\log N).
$$
Take $M$ fixed with $(r+e/2)/M<ce/4$. This forces $q\gg N$.
Removing the clipping preserves or increases each of these
reverse changes. Keep alternate such pieces to avoid shared
endpoints. Now $B=\max(B_0,M)$ and
$\epsilon_{\rm swing}=2^{r+e/2}-R>0$ give the required lengths
and margin, decreasing the common count constant if needed.
