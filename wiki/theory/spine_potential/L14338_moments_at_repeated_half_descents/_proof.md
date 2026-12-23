---
name: theory/spine_potential/L14338_moments_at_repeated_half_descents/_proof
desc: |
  Split original arrivals by time to control the complete
  incoming weights. For longer windows count starts that stay
  high on progressions by retaining the original difference
  together with the differences near future minima.
tags: []
sources: []
created: 2026-12-23T00:49:25Z
updated: 2026-12-23T00:49:25Z
---

# theory/spine_potential/L14338_moments_at_repeated_half_descents/_proof

***

Use the notation of [[theory/spine_potential/L14338_moments_at_repeated_half_descents/_index|L14338]].
We sum over original sources in
[[theory/spine_potential/L8953_half_descent_green_identity/_index|the half-descent measure of L8953]].
The product of the segment multipliers through a mark at $r$
is $\lambda_r(m)$ since odd counts add. For the elementary
range only Sections 1 and 3 are needed. The stronger result
uses the progression estimate stated in Section 2 and proved
in Sections 4 through 6.

## 1. Arrivals from an original source band

For nonnegative $f$ on $[N,2N)$, $N=2^k$, $k\ge1$, we prove
$$
 N^{1/4}\sum_{N\le n<2N} b(n)f(n)
 \ll k\left(\frac1N\sum_{N\le n<2N} f(n)^3\right)^{1/3}
                 +N^{-d}\max f.                                  \tag{1}
$$
First use $d=1/20$. Let $M=2^h$ and consider $M\le m<2M$.
Set $\phi(u)=(2^{-u}+(3/2)^u)/2$ and $\psi=\phi(1/2)$.
The mean of $\lambda_t^u$ on a complete period modulo $2^t$
is $\phi(u)^t$. Indeed each parity word occurs once, by
induction since adding $2^t$ preserves the first $t$ bits and
changes the next input by the odd integer $3^{J_t}$.

We need the estimates
$$
 \frac1M\sum_m w(m)^{3/2}\ll1,\qquad
 \frac1M\sum_m w(m)\sqrt{\lambda_h(m)}\ll\psi^h.                  \tag{2}
$$
For the first bound sum $2^{3j/2}$ over divisors $P=3^j$ of
$m+1$. There are $O(M/P)$ terms per class for $P\le2M$, and
$2^{3/2}<3$. For the second we give the constant-exponent
argument of L8963. Let $l=\lceil\log P\rceil$. For $l\le h$
the progression in the band has odd step and at most
$2^{h-l+1}$ terms. Each residue modulo $2^{h-l}$ occurs at
most twice. Use the complete parity mean through $h-l$ steps
and bound the last $l$ slopes by $3/2$. This gives
$$
 \frac1M\sum_{P\mid m+1}\sqrt{\lambda_h(m)}
 \le \frac2P\psi^h C^l,\qquad C=\frac{\sqrt{3/2}}\psi=3-\sqrt3.
$$
If $l=h+1$ the same bound follows from at most one term and
$P\le2M$. Sum with weights $2^j$, which dominate $w$ on adding
all divisibilities. The ratio $(2/3)C^{\log 3}$ is less than
one since $C<127/100$, $3^5<2^8$ and $(127/100)^8<(3/2)^5$.

Each source marks the band $[N,2N)$ at most once since successive
marks at least halve. If $n=T^r m$ is this mark, all sites through
$r$ are at least $n$. Between consecutive marks every earlier
site exceeds half the starting mark, which is at least the
ending mark. Nonnegative affine corrections give
$\lambda_r(m)\le n/m$. Thus $h\ge k$ and the contribution of
this source band to the left of (1) is at most a constant times
$$
           (N/M)^{1/2}\frac1M\sum_{m\ {\rm contributing}}
                           w(m)f(n(m)).                            \tag{3}
$$

For marks by any date $H\ge1$, fix $n,r,J_r$. The identity
$$
 n=m\lambda_r(m)\prod_{\substack{i<r\\T^i m\ {\rm odd}}}
                           (1+1/(3T^i m))
$$
bounds the ratio of largest to smallest such $m$ by
$\exp(H/(3N))$. Their diameter is at most
$2M(1-\exp(-H/(3N)))\le2MH/(3N)$, even for $H>N$.
Allowing $O(H^2)$ choices of the date and count, including
date zero, gives multiplicity $O(H^3 M/N)$ at each $n$.
Hölder with exponents $3/2,3$ and (2) bound (3) for these marks by
$$
       O\left(H(N/M)^{1/2}
         \left(N^{-1}\sum_{N\le n<2N} f(n)^3\right)^{1/3}\right).
$$
Take $H=h$ for $r<h$ and sum, using
$\sum_{h\ge k} h2^{(k-h)/2}\ll k$.

If $r\ge h$, then
$N\le T^h m\le 3^{J_h(m)}(m/2^h+1)\le 2m\lambda_h(m)$.
Indeed each odd additive term at $i<h$ contributes at most
$3^{J_h(m)}2^{i-h}$. Thus $(N/M)^{1/2}\le2\sqrt{\lambda_h(m)}$.
Using (2) in (3) and summing gives $O(\psi^k\max f)$.
Since $\psi^2=(2+\sqrt3)/4<37321/40000$ and
$2\cdot37321^{10}<40000^{10}$, this proves (1) for $d=1/20$.

## 2. A longer arrival cutoff

For $d=0.0917$ use the following progression estimate. There
is an integer $K_0\ge1$ such that for each integer $R\ge2$
and each progression of at most $R$ positive terms, step
$q=2^a3^j\le R^8$ and largest term at most $2qR$, the number
of its starts satisfying
$$
                 T^i x\ge R\quad(0\le i\le\lceil K_0\log R\rceil)
                                                                    \tag{4}
$$
is $O(R^{1-d})$ uniformly. The exponents $a,j$ are nonnegative
integers. We give the proof below using the finite-place rational
Subspace Theorem and the correlation estimate of L13799.

Use the short-arrival argument with $H=K_0k$ and sum (3) over
all $h\ge k$. For longer arrivals, bands $M>N^2$ together cost
$O(N^{-1/2}\max f)$ by (2) and (3). For $N\le M\le N^2$ we
bound the mean of $w(m)$ on contributing sources, still dividing
by $M$. For each $P=3^j\le\sqrt N$, split $m\equiv-1\bmod P$
into $2^a$ progressions with
$$
 a=\max(0,\lceil\log(M/(NP))\rceil),\qquad
 q=2^aP,\qquad R=\lceil M/q\rceil .
$$
Each has at most $R$ terms through $2qR$. We have
$N/(2P)\le R\le N$, and $q\le R^8$ for large $N$ since
$q\le2N$ and $R\ge\sqrt N/2$. All these contributing starts
satisfy (4) because the path remains at least $N$ through $H$.
Their number in the original class is
$$
              O(2^a R^{1-d})\ll (M/P)(N/P)^{-d}.
$$
With weights $2^j$ the cost after division by $M$ is at most
a constant times $N^{-d}\sum_{j\ge0}(2\cdot3^{d-1})^j$.
This converges since $\log_3 2<2/3$. For $\sqrt N<P\le2M$
the trivial count $O(M/P)$ gives
$O(N^{-(1-\log_3 2)/2})$. The resulting $O(N^{-d})$ bound,
inserted into (3) and summed with its geometric prefactor,
proves (1) for the second value of $d$.

## 3. The moment

After time $k$ each step multiplies $\lambda_t^{1/4}$ by
at most $2^\xi$. A geometric sum gives
$F(n)\ll_{A,p}N^{(A-1)p\xi}\lambda_k(n)^{p/4}$ in this band.
Thus $\max F\ll_{A,p}N^{Ap\xi}$, and the parity mean gives
$$
 \left(N^{-1}\sum_{N\le n<2N} F(n)^3\right)^{1/3}
 \ll_{A,p}N^{(A-1)p\xi}\phi(3p/4)^{k/3}
 \le N^{(Ap-\min(p,4/3))\xi}.
$$
Indeed $\phi(u)\le1$ for $0\le u\le1$ by concavity of
$t\mapsto t^u$ at the two slopes of mean one, and
$\phi(u)\le(3/2)^{u-1}\phi(1)$ for $u\ge1$.
Since $3^5>2^7$ and $3^{200}<2^{317}$, we have
$0.1<\xi<117/800$. In (1) the cube mean saves more than
$d$ in the exponent, absorbing $k$. Dividing by $N^{1/4}$
gives the claimed band estimate. The exponent is negative
through both stated endpoints since
$(41/20)(117/800)=4797/16000<1/4+1/20$ and
$(7/3)(117/800)=273/800<1/4+0.0917$.
Summing over $k$ proves the convergence statements.

## 4. Counting starts that stay high

We prove the estimate for (4). We use the following inputs
from [[theory/g2_divergence/L13799_occupation_at_future_minima/_proof|L13799, proof (1) and (2)]].
With $\theta=\log 3$, $z=41/25$, $\alpha=\log z/\theta$,
$f_0=\tfrac12\log(2307770049/625000000)$,
$\rho=13/24$, $\omega=11/24$, we have
$$
 \begin{gathered}
 \left(\sum_{v\bmod 2^B}
  \left(\sum_{u\bmod 2^B} z^{J_B(u)+J_B(u+v)}\right)^{12}
            \right)^{1/24}\le2^{f_0B+o(B)},\\
 \gamma=(f_0-\alpha)/\rho<0.9083,\qquad \omega\gamma<\alpha .
 \end{gathered}                                                   \tag{5}
$$
The interval image count alone would allow many starts sharing
one image. We retain a coordinate for the original start in the
argument near future minima.

Suppose the estimate fails. There are progressions with
$R\to\infty$ and more than $R^{0.9083}$ starts staying at
least $R$ for times whose ratio to $m=\log R$ tends to infinity.
Indeed one can let the constant in (4) tend to infinity, since
a bound for any one such constant suffices. The first
$a=v_2(q)\le8m$ parities on a progression are common.
After these steps the image progression has step
$q'=3^{J_a}q/2^a$ and largest value at most $2q'R+3^{J_a}$
by the affine expansion. The map on the progression is injective.
So we may work with an odd step $q$ that is a power of three
bounded by a fixed power of $R$, and starts at most $3qR$.

Pass to a subsequence with $\log q/m\to\tau$. Thin to at least
$2^{(0.9083-o(1))m}$ selected starts such that uniformly over
them on every fixed compact time interval,
$$
 m^{-1}\log T^{\lfloor tm\rfloor}x-1\longrightarrow P(t),
 \qquad P\ge0,\quad h=P(0)\le\tau .
$$
The interpolated profiles have bounded initial values and
slopes between $-1$ and $1$. On each fixed interval keep a
largest cell in a finite uniform cover. Let the interval grow
and the precision improve slowly enough to lose $o(m)$ bits,
then use compactness on bounded intervals. The floor $R$ implies
$P(t+u)\le P(t)+\beta u$ for $u\ge0$, $\beta=\theta-1$.
For $L_r=\lambda_r(x)$ and $W_r=T^r x/L_r$ we have
$$
 \frac{\log L_r}{m}=P(r/m)-h+o(1),\qquad
 W_{r+1}-W_r=\frac{\mathbf1_{T^r x\ {\rm odd}}}{3L_r}.            \tag{6}
$$
The real logarithmic correction on compact intervals is
$O(m/R)$ by the lower bound on all states.

Fix a large integer $K$. Set $b=K^{-2}$, $\epsilon=b^3$,
$J=24K$. Choose $s_1\ge0$ with $P(s_1)$ within $\epsilon$
of the global infimum. Recursively choose $s_{i+1}\ge s_i+b$
within $\epsilon$ in value of the infimum from $s_i+b$ onward.
Set $P_i=P(s_i)$, $g_i=\inf_{t\ge s_i}P(t)$,
$d_i=g_{i+1}-g_i$, $w_i=P(s_i+b)-P_i$. Then
$$
 \begin{gathered}
 0\le P_i-g_i\le\epsilon,\qquad
 0\le d_i\le\beta b+2\epsilon,\qquad w_i\ge d_i-2\epsilon,\\
 P(t)\ge g_{i+1}-\epsilon\quad(t\ge s_i+b),\qquad
 P(t)\ge g_1-\epsilon\quad(t\ge0).
 \end{gathered}
$$
Take the first positive multiple $n$ of $J$ for which
$$
 \rho nb\ge1+\omega D+K^{-1/2},\qquad D=\sum_{i=1}^n d_i .
$$
Since $\rho>\omega\beta$, we have $nb=O(1)$. The overshoot is
at most $\rho Jb$, so $\rho nb=1+\omega D+O(K^{-1/2})$.

Alternate the indices $1,\ldots,n$ between left and right
within blocks of length $J$, assigning the heavier part in
$d_i$ to the lighter side so far. The imbalance stays at most
the largest block weight $O(Jb)$. On each side sort by decreasing
$d_i$, batch into dozens and form twelve lists by rank in each
dozen. Each list has weight $D/24+O(Jb)$ since the sum of
the within-batch drops is at most the largest $d_i$.
A whole side and one list of the other thus contain $\rho n$
indices and omit at most $\omega D+O(Jb)$ weight.

Put $r_i=\lfloor ms_i\rfloor$, $B=\lfloor bm\rfloor$.
Fix the counts $a_i=J_{r_i}(x)$ for $1\le i\le n+1$ and
$k_i=J_{r_i+B}(x)-a_i$ for $1\le i\le n$ by taking a largest
subfamily. This costs $o(m)$ bits since all observation times
in scaled units are fixed. At $i\le n$ record the symbol
$$
 (T^{r_i}x\bmod 2^B,V_i),\qquad
 V_i=\left\lfloor2^{m(g_{i+1}-h)}(W_{r_i+B}-W_{r_i})\right\rfloor .
$$
At $n+1$ record only the residue. By (6) the residue determines
$V_i$, and
$$
 |V_i-2^{m(g_{i+1}-h)}(W_{r_{i+1}}-W_{r_i})|
                     \le 2^{(\epsilon+o(1))m}.                   \tag{7}
$$
Indeed after $s_i+b$ the remaining increments through the next
observation are bounded by $2^{(h-g_{i+1}+\epsilon+o(1))m}$
each, with only $O_{P,K}(m)$ such terms and negligible time
rounding. Fix the first symbol of each block, the last residue
and the index in the original odd-step progression modulo $2^B$
on a largest subfamily. This costs at most $(n/J+2)B=O(m/K)$ bits.

## 5. Separation with the original difference

Let $O$ include the fixed positions, a whole side and one list
of the other. Take either a difference of members or a difference
of two such differences, vanishing on the symbols in $O$.
Subtract residues modulo $2^B$ and second coordinates in
$\mathbb Z$. Let $U_i$ be the corresponding signed combination
of $T^{r_i}x$ and $X_i=2^{r_i}3^{-a_i}U_i$. Prepend $X_0$,
the combination of the starts, even if $s_1=0$. We have
$q2^B\mid X_0$ by the fixed index and $2^B\mid U_i$ for
$i\in O$. From (6), (7) and the future lower bounds,
$$
 \begin{aligned}
 |X_j|&\le2^{(1+\tau+o(1))m} &&(0\le j\le n+1),\\
 |X_j-X_0|&\le2^{(h-g_1+\epsilon+o(1))m} &&(j\ge1),\\
 |X_j-X_i|&\le2^{(h-g_{i+1}+\epsilon+o(1))m} &&(i\in O,\ j>i).
 \end{aligned}                                                   \tag{8}
$$
The last bound uses the vanishing combination of $V_i$ up to
the next observation and (6) thereafter. The index $j$ need
not be observed.

Suppose along a subsequence all coordinates with indices in
$\{0\}\cup O$ are nonzero. Take $O$ fixed. At two and three
use coordinate forms on this vector. At infinity use differences
of consecutive retained coordinates and the final coordinate.
The forms at each place are independent. The finite factors
at zero contribute at most $2^{-B}/q$, and at $i\in O$ at
most $2^{-r_i-B}3^{a_i}$. Thus the product over all forms and
places is at most two raised to $m$ times
$$
 \begin{aligned}
 &1+\tau-\tau-b+h-g_1+\epsilon
    +\sum_{i\in O}(P_i-h-b)
    +\sum_{i\in O,\ i\le n}(h-g_{i+1}+\epsilon)+o(1)\\
 &\quad\le 1-(|O|+1)b+\sum_{i\le n,\ i\notin O}d_i
                               +O(n\epsilon)+o(1)\\
 &\quad\le -K^{-1/2}-b+O(Jb+n\epsilon)+o(1).
 \end{aligned}                                                   \tag{9}
$$
The second line uses $P_{n+1}\le g_{n+1}+\epsilon$
and $g_{n+1}-g_1=D$. There is a strict negative margin even
after adding $b$, for large fixed $K$ and then large $m$.
Clear a common power of three. This preserves the product
and gives integers of sup norm at most $2^{O_{P,K}(m)}$.
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
therefore gives a fixed nontrivial integer relation on a
subsequence in dimension at least two.

Initially set $r_0=0$, $Q_0=1/q$ and $Q_i=3^{a_i}$ elsewhere.
Successive ratios of the $Q_i$ are nonnegative powers of three.
During elimination each surviving index $i$ ends a consecutive
group of the observed list including zero. It keeps its value
and its time, with $Q'_i$ inherited from the first index of
the group. Maintain
$$
              X_i=2^{r_i+B}(Q'_i)^{-1}v_i
$$
with $v_i$ integral up to bounded powers of three in its
denominator. Initially this follows from the divisibilities
above. Let $j$ be the last survivor with nonzero coefficient
in the relation and $i$ the immediately preceding survivor.
There must be such an $i$ since $X_j\ne0$. Earlier terms have
ternary valuation at least $-v_3(Q'_i)-O(1)$, so the relation
gives the same bound for $X_j$. Thus we may delete $i$,
merging its group into that of $j$ and replacing $Q'_j$ by
$Q'_i$. In particular the original factor $q$ passes to the
next coordinate when its group is absorbed.

The increase in the upper bound for the log product divided by
$m$ is at most
$$
            (r_i+B-\log Q'_j)/m-h+g_{i+1}+o(1),                  \tag{10}
$$
using $Q'_j$ before replacement. Indeed the finite terms change
by $(r_i+B-\log Q'_j)/m+o(1)$, while the outgoing difference
at $i$ is removed and (8) still bounds the preceding difference.
This compares bounds without dividing by a possibly zero form.
For $i>0$ the first index of the next group is at least $i+1$,
so
$$
 (\log Q'_j)/m\ge s_{i+1}+P_{i+1}-h+o(1)
             \ge s_i+b+g_{i+1}-h+o(1).
$$
Thus (10) is at most $o(1)$. For $i=0$, using $s_1\ge0$ gives
at most $b+o(1)$, a loss incurred only once. The strict margin
in (9) survives. Iterating in smaller dimensions takes only
finitely many steps at fixed $K$. In dimension one the product
for a nonzero integer at these three places is at least one,
a contradiction.

Some observed coordinate, possibly zero in the ordering, must
therefore vanish. If an ordinary one vanishes, (8) and
$h\le\tau$, $g_1\ge0$ give $|X_0|<q2^B$ for large $m$,
forcing $X_0=0$. Then $|U_1|\le2^{(2\epsilon+o(1))m}<2^B$.
Index one is fixed, so $U_1=0$. Consecutive ordinary
observations are at most two positions apart by alternation and
the fixed first positions. If $U_i=0$ at one, (8) at the next
$j$ gives $|U_j|\le2^{(\beta b+4\epsilon+o(1))m}<2^B$.
Divisibility propagates vanishing through $O$.

## 6. Counting pairs

Full symbols distinguish starts because equality gives $X_0=0$.
Also, a difference of two symbol vectors has at most
$2^{(3n\epsilon+o(1))m}$ completions from its restriction to $O$.
Compare any completion with one fixed completion. Section 5
applies to this combination of four members. Each omitted $i$
has $i-1,i+1\in O$. Since $U_{i-1}=0$, (8) gives
$|U_i|\le2^{(2\epsilon+o(1))m}$. Each such integer fixes the
combined residue. Given this value, (7) and $U_{i+1}=0$ leave
at most $2^{(\epsilon+o(1))m}$ choices for the combination of
the second coordinates. Multiply over the omitted positions.

Form the simple bipartite graph with left and right symbol
vectors as vertices and members as edges. Write $P_L,P_R$
for the numbers of ordered pairs on the respective sides
sharing a neighbor, including diagonal pairs. The square of
the edge count is at most $P_LP_R$. Indeed the number of
partners of each left vertex is at least the average degree
of its neighbors. Summing gives a lower bound for $P_L$ by
the sum over edges of right degree divided by left degree.
The reciprocal ratios bound $P_R$ from below, so the assertion
follows by Cauchy-Schwarz.

At slot $i$ let $c_i(v)$ count ordered pairs of possible
symbols with difference $v$. A left difference for a pair
sharing a neighbor extends by zeros on the right and on the
fixed positions. Its multiplicity as a pair of left vectors
is at most $\prod_{i\ {\rm left}}c_i(v_i)$. Sum over these
differences and apply Hölder to the twelve products grouped by
list. In each twelfth power sum, the projection onto that list
has at most the completion multiplicity just proved. Allowing
arbitrary differences on the list gives
$$
 P_L\le 2^{(3n\epsilon+o(1))m}
           \prod_{i\ {\rm left}}\left(\sum_v c_i(v)^{12}\right)^{1/12}.
$$
Grouping by residue difference can only increase each power
sum. Each residue determines its symbol and each permitted
residue $u$ has $J_B(u)=k_i$. Bound its indicator by
$z^{J_B(u)-k_i}$ and apply (5) to get
$$
           \left(\sum_v c_i(v)^{12}\right)^{1/24}
                      \le 2^{f_0B-k_i\log z+o(m)}.
$$
Use the same estimate on the right. By (6),
$\theta k_i/m=b+w_i+o(1)$. Taking logs in the graph bound,
restoring the fixed positions and passing to the limit in $m$
gives
$$
 \begin{aligned}
  0.9083&\le nb(f_0-\alpha)-\alpha D+O(K^{-1}+n\epsilon)\\
        &\le\gamma+(\omega\gamma-\alpha)D+O(K^{-1/2}).
 \end{aligned}
$$
Here we used $\sum w_i\ge D-2n\epsilon$ and the stopping
inequality with its overshoot. The right side is at most
$\gamma+O(K^{-1/2})$ by (5) and $D\ge0$. Sending $K$ to
infinity contradicts (5). This proves the progression estimate
for (4), with no requirement that different starts have distinct
final images.
