---
name: theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/_proof
desc: |
  Compare each short direct word with two inverse choices per
  step. The resulting weights leave room for all the switches.
  Stop at a prescribed net gain and count how often the resulting
  intervals can charge one switch.
tags: []
sources: []
created: 2026-12-22T23:04:56Z
updated: 2026-12-22T23:07:43Z
---

# theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/_proof

***

For [[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/_index|L14205]]
use the notation of the statement. Sections 1 to 3 prove the
finite bound from the local rules alone. Section 4 derives these
rules for the projected minima from the level and lift results
of L13828, L13829 and L13850. Section 5 applies the bound to
overlapping portions of a single list.

## 1. Comparing direct words

For an incoming step of cost $d\ge1$ ending at $y\in K$ put
$$
 x=\frac{2^d y-L_d}{3},\qquad
 c_d=3L_d+3-2^d=
 \begin{cases}
   2 & d\text{ even},\\
   2-2^{d-1} & d\text{ odd}.
 \end{cases}
$$
Every integral $x$ here belongs to $K$. It is positive since
$L_d<2^d$. For $d=1$, division by three interchanges the two
odd parts modulo four and multiplication by two changes the
parity of the valuation, preserving the defining sign. For
$d\ge2$, $L_d\equiv1\bmod4$ gives $x\equiv1\bmod4$. The test
modulo three repeats every six costs, since
$L_{d+6}=64L_d+21$. For the first six costs it gives
$$
\begin{array}{c|ccc}
 y\bmod3&0&1&2\\ \hline
 \text{integral costs}&1,6&2,5&3,4\\
 \text{best cost at length one}&1&2&4
\end{array}                                                     \tag{3}
$$

Indeed $2^dR(y)=3R(x)+c_d$. For a path of $k$ steps of total
cost $h$ from $x$ to $Y$, minimizing $2^{-h}R(x)$ at fixed $k,Y$
is equivalent to maximizing the offset
$$
                 R(Y)-3^k2^{-h}R(x).
$$
The offset starts at zero and appending $d$ takes it from $B$
to $(3B+c_d)/2^d$. Thus (3) follows by comparing $c_d/2^d$.
These three best costs are unique even among all $d\ge1$.
Odd costs from three onward give negative offsets and even
offsets decrease strictly with cost.

Restrict the competing paths to costs one through six. Their
greatest offset $P_k(Y)$ depends only on $Y\bmod3^k$. With
$P_0=0$, use the two costs in the appropriate column of (3) to get
$$
 P_k(Y)=\max_d
 \frac{3P_{k-1}((2^dY-L_d)/3)+c_d}{2^d}.                       \tag{4}
$$
Each inverse step uses one ternary digit. Changing $Y$ by a
multiple of $3^k$ changes the parent by a multiple of $3^{k-1}$.
Thus the recurrence may use residue representatives. At any
actual $Y\in K$ all the indicated parents are legal, recursively.

For a direct word of length $k$ write $2^h Y=3^k x+C$. Start
with $(2^h,C)=(1,0)$ and on reading $d$ replace the pair by
$(2^{h+d},3C+2^h L_d)$. Its terminal class and offset are
$$
 Y\equiv 2^{-h}C\pmod{3^k},\qquad
 B=\frac{3C+3^k-2^h}{2^h}.                                    \tag{5}
$$
A strict loss $B<P_k(Y)$ excludes the word wherever it occurs
in a direct stretch. For instance, $1,4,4$ takes $998$ to $53$
and gives $85/512$. The competing $2,1,3$ takes $125$ to $53$
and gives $7/32$. The same comparison applies at every terminal
in $K$ congruent to $53\bmod27$.

## 2. The finite calculation

Here and in section 3 the
[[theory/models_computation/tao_power_rate/L14205_weighted_count_with_switches_between_minima/evidence/_index|integer certificate]]
uses (4) and (5) with offsets multiplied by $2^{66}$. All
divisions are exact because $k\le11$ and $d\le6$. At each
length compute (4) for $0\le Y<3^k$ and (5) for all $3^k$
direct words. Start with the empty word accepted. Test for a
new exclusion only when the prefix and suffix of length $k-1$
are accepted. Together they contain every proper factor.
In that case accept equality in the comparison and add a strict
loss to the forbidden set. Words failing an earlier test are
never accepted. The numbers of new exclusions in order are
$$
                 0,0,2,2,2,8,16,30,69,142,302 .
$$

Use as states all proper prefixes of the 573 forbidden words,
including the empty word $\varnothing$. From $u$ on $d\in\{1,2,4\}$
omit the edge if $ud$ ends in a forbidden word. Otherwise go to
the longest suffix $v$ of $ud$ that is a state. Starting at
$\varnothing$, the state remembers the longest such suffix of
the entire word read so far. Indeed deleting the new letter
from a newly completed forbidden word or a nonempty state suffix
leaves a state suffix of the previous word, hence a suffix of
$u$. This proves the update and the rejection test.

There are $1030$ states and $2422$ labeled edges. Starting with
$W_0(u)=2^{64}$, compute for $0\le j<20$
$$
 W_{j+1}(u)=\left\lceil
   \frac{\sum_{u\xrightarrow{d}v}11487^d\,20000^{4-d}W_j(v)}
        {20000^4}\right\rceil .
$$
For $w_u=W_{19}(u)$ the exact results are
$$
\begin{aligned}
 \min_u w_u &=8872596776398608201,\\
 \max_u w_u &=19223421907760836963,\\
 \min_u(w_u-W_{20}(u))&=119822100708035 .
\end{aligned}
$$
Thus $\max w/\min w<5/2$ and the least decrease exceeds
$\max w/200000$. Rounding upwards gives at every state
$$
              \sum_{u\xrightarrow{d}v}a^d\frac{w_v}{w_u}
                       <1-\frac1{200000}.                     \tag{6}
$$
Also $16\cdot11487^5>20000^5$, giving $\gamma<4/5$.

## 3. Counting the first crossings

Give direct edges the weights in (6). Every switch $(-s,b)$
takes the state back to $\varnothing$ with weight
$a^{-s}2^{-20s}w_{\varnothing}/w_u$. Allow all $2^s-1$ offsets
even if some would leave $K$. Writing $t=2^{-20}/a<2^{-19}$,
the sum of the switch weights is at most
$$
       \frac52\sum_{s\ge1}(2^s-1)t^s
          =\frac{5t}{2(1-t)(1-2t)}<\frac1{200000}.
$$
Thus the outgoing weights sum to at most one.

The signed word specifies every $d$ and every pair $(-s,b)$.
At length $k$ and net gain $h$ the slope of its affine map is
$3^k/2^h$, including when some partial gains were negative.
Two starts $z,z'$ realizing the same word at the first crossing
therefore have integral endpoint difference $3^k(z-z')/2^h$.
Since $h\ge H$, they agree modulo $2^H$, hence coincide in
$[1,2^H]$.

The chosen words are prefix free since the first crossing
depends only on the letters. Their finite prefix tree starts
with mass one and distributes at most the available mass at
each vertex. The final step adds at most four, so $H\le h\le H+3$.
The product of weights on a word ending at state $v$ is
$$
       a^h2^{-20A(z)}\frac{w_v}{w_{\varnothing}}
                \ge \frac25 a^{H+3}2^{-20A(z)}.
$$
Summing over the distinct leaves proves (1).

## 4. From unit minima to signed lists

Give the odd sites the labels of the statement. An odd site
$w$ has the labels of its unit successor less $(1,g(w))$,
even if $w$ is divisible by three. The phase of a unit $u$
with labels $(j,h)$ is $Q(u)=2^hu/3^j$. The
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|label and attainment arguments of L13828]]
give unique unit minima at all levels and strict increase
of their phases. We transfer these facts to the coordinates
in $K$.

By [[theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_index|L13850 (1),(2)]],
each positive odd site is uniquely
$$
                 D^b(2^{e+1}z-1),\qquad
       D(w)=4w+1,\quad b\in\mathbb Z_{\ge0},\quad e=0,1,\quad z\in K .
$$
Indeed the retention test for $2z-1$ with $z=2^j v$, $v$ odd,
is $3^{j+1}v\equiv3\bmod4$, precisely the defining sign.
The displayed lift meets $2z-1$ at equal odd depth with
$2b+e$ extra shortcuts. For even lift indices this follows
also from $SD=S$ and $g(Dw)=g(w)+2$. Hence replacing a lift
by its representative preserves its level and adds $2b+e$
to its shortcut label. These relations hold at each periodic lift.

Write $e_z=v_2(R(z))$, equal to zero at even $z\in K$ and one
at odd $z\in K$, which are $1\bmod4$. For $z$ with labels $(i,h)$
the unit $P(z)=S(2z-1)=2^{-e_z}R(z)$ has labels
$(i+1,h+1+e_z)$, and its phase is $2/3$ times $2^hR(z)/3^i$.

Every minimizing unit $u$ has a unique such representation.
For $u\equiv1\bmod3$ the only possibility $z=(2u+1)/3$ is
$1\bmod4$ and works. For $u\equiv2\bmod3$ the only possibility
$z=(u+1)/3$ is even. If $z\notin K$, then $z/2\in K$.
Now $2z-1$ is the index-one lift of $z-1$. If $2z-1$ has labels
$(i,h)$, then $z-1$ has labels $(i,h+1)$. At level $i+1$ the
phase of $S(z-1)$ is strictly below that of $u=S(2z-1)$,
since after canceling $2^{h+1}/3^{i+1}$ the comparison is
$2R(z/2)=3z-2<3z-1$. This contradicts minimality.

Consequently the projected minima exist uniquely and their phases
increase strictly. If $u_j$ and $\widehat h_j$ are the unit minima
and their labels, then
$$
        P(z_i)=u_{i+1},\qquad
        \widehat h_{i+1}=h_i+1+e_{z_i}.                        \tag{7}
$$
The [[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_index|unbounded forward records of L13829]]
therefore give the required crossing from every fixed level for
each $H$. Formula (7) changes net gain by an endpoint difference.
For total negative movement we use the projected labels throughout.

Define $Gx=y$ when $2y-1$ represents $P(x)$. If $x$ is even,
$y=3x/2\in K$ and the label increases by $d=1$. If $x$ is odd,
$P(x)=D^b(2^{e+1}y-1)$, so the increase is $d=2+2b+e$.
Substitution of $D^b(w)=4^bw+(4^b-1)/3$ in $3x-1=2P(x)$
gives $2^d y=3x+L_d$. Conversely every integral parent of
section 1 gives this actual step. At $d=1$ it is even, and at
$d\ge2$ it is $1\bmod4$ and the substitution reverses with
$2b+e=d-2$. In either direction one can therefore transport
labels along an actual edge by $(1,d)$.

Two comparisons now apply.

**At a fixed endpoint.** Every actual path from a chosen $x=z_i$
minimizes $2^{-h}R(x)$ among paths of the same length to that
endpoint, using each path's own cost $h$. Indeed one can subtract
the rival's length and cost from the endpoint labels to obtain
a rival at level $i$. A smaller score would give a smaller phase
there. In particular the cost $d$ out of $x$ belongs to
$\{1,2,4\}$ by (3). Every consecutive stretch of actual edges
between choices passes all the required subword tests, since
each subword starts at a choice.

**At the next level.** Write $y=z_{i+1}$ and
$\ell=h_{i+1}-h_i$. Strict phase increase and comparison
with $Gx$ give
$$
               0<2^\ell R(y)-3R(x)\le c_d\le2.
$$
Equality at $c_d$ holds exactly for the actual step by uniqueness.
In this case $\ell=d$. In a strict comparison, $\ell\ge0$ would
force the integer difference to be one and $c_d=2$, so $x$ is
odd. Reduction modulo three forces $\ell$ odd and hence positive.
But $R(x)$ is even, making the difference even. Thus $\ell=-s<0$.
Putting $b=3\cdot2^s x-y$ gives $0<3-(3b+1)/2^s<2$,
so $1\le b<2^s$. This is exactly the required switch restriction.

## 5. Charging the internal switches

Write $\log=\log_2$. Consider an interval in (2), take
$0<\epsilon<1-\gamma c$ and put $H=\lceil c\log N\rceil$.
By distinctness at most $N^{1-\epsilon}$ starting coordinates
are below $N^{1-\epsilon}$. From any other start $i$, while
$i+t$ is still in the interval, strict increase gives for $t>0$
$$
 h_{i+t}-h_i>\theta t+\log\frac{R(z_i)}{R(z_{i+t})}
        \ge\theta t+(1-\epsilon-c)\log N+\log(2/3),
$$
using $2z\le R(z)\le3z$. Thus except for the last
$$
       m=\left\lceil
            \frac{(2c-1+\epsilon)\log N+2}{\theta}
         \right\rceil
$$
sites there is a first crossing within $m$ steps from each
of these starts. All the resulting lists lie in the interval.

Use (1) on these distinct starts. The number whose lists have
$A(z_i)<(1-\gamma c-\epsilon)\log N/20$ is at most
$$
        \frac52 a^{-H-3}N^{1-\gamma c-\epsilon}
                    =O(N^{1-\epsilon}).
$$
An internal switch at $j$ is charged only by starts in $[j-m+1,j]$.
Including its full size each time therefore gives
$$
              m A_N\ge
       (N-o(N))\frac{1-\gamma c-\epsilon}{20}\log N .
$$
Divide by $mN$, take the lower limit and let $\epsilon$ decrease
to zero. This proves (2). If $A_N=o(N)$ and the maximum were
$O(N^{5/4})$ along a subsequence, any fixed $5/4<c<1/\gamma$
would satisfy the size hypothesis eventually there, contradicting
the positive lower bound.
