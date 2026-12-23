---
name: theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_proof
desc: |
  Follow the ordinary path even through wrapped residues.
  Improvement forces the path into the range where each
  unused child attains its cap. Raising a prefix gives sharp
  dual bounds and the exact formula compares different moduli.
tags: []
sources: []
created: 2026-12-23T03:07:07Z
updated: 2026-12-23T03:07:07Z
---

# theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_proof

[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|..]]

***

Use the notation of the statement. The proof uses only the
displayed inequalities and the two branches of $T$. In
particular, inversion of three modulo $q$ is unnecessary.

## 1. The greatest vector

Put $B=q+1$ for any odd $q\ge1$. The constant vector $1/B$
is feasible. The feasible set is compact and closed under
coordinatewise maximum. Indeed, in each row one input vector
gives the left side, and taking the maximum can only increase
the right side. A maximizer of the sum of all entries therefore
dominates every feasible vector, and is unique. It satisfies
$$
 W_q(x)=\min\left(a_x,\frac{W_q(D_0x)}2+2W_q(D_1x)\right).
 \tag{7}
$$
An entry below both bounds could be increased without hurting
any row. In particular $W_q(1)=1/B$. For $q\ge81$ any label
$z\ge B/2$ has cap $1/z\le2/B$, strictly below the transition
right side, which is at least $5/(2B)$. Thus for every odd
numerator $1\le a\le q$ its modular half satisfies
$$
                 W_q((q+a)/2)=\frac2{q+a}.                     \tag{8}
$$

## 2. The path through the residues

Take $2\le d\le q$ and let $[x]$ denote the representative
of $x$ in $1,\ldots,q$. The coefficient $c_i$ equals two on
odd $x_i$ and a half on even $x_i$. At $[x_i]$ the branch with
this coefficient leads to $[x_{i+1}]$, even when the parity
of the representative differs from that of $x_i$. Indeed
the modular operations agree with the ordinary one after
reduction using the actual parity.

For $i<H$ the cap at $[x_i]$ is at least $1/x_i$. Even if
$[x_i]=1$, the true value then satisfies $x_i\ge B$. Moreover
$dC_i/x_i$ starts at one, stays constant at even steps and
is multiplied by $4x_i/(3x_i+1)\ge1$ at odd steps. Hence
$dC_i\ge x_i$ through the hit of one, or at every date on a miss.

Expand (7) along these branches through any finite $N\le H$,
including the possibility of choosing a cap at any earlier date.
A cap taken at $i<N$ costs at least $C_i/x_i\ge1/d$ even
before the other contributions. On the branch continued to $N$,
use the floor $1/B$ both at the terminal site and at the other
child of each transition. This gives
$$
 W_q(d)\ge\min\left\{\frac1d,\frac{C_N+\sum_{i<N}e_i C_i}B\right\}
 =\min\left\{\frac1d,\frac{1+\tfrac32\sum_{i<N}C_i}B\right\}.
 \tag{9}
$$
The equality follows from $e_i C_i=(5/2)C_i-C_{i+1}$.
This finite substitution needs no distinctness of the residues.

For $H=\infty$, each $C_i\ge1/d$, so (9) forces $W_q(d)=1/d$.
This conclusion holds even for odd moduli below $81$. For
finite $H$ it gives the same equality whenever $B\le L$, using
the expression for $L$ also at $d=2$.

## 3. Unwrapped labels and the threshold

Take $q\ge81$, $H<\infty$ and first suppose $d\ge3$. The last
two sites before one must be four and two. Indeed the only
positive predecessor of one is two, and the odd predecessor
of two would be one itself. Thus a maximum of $C_i$ occurs by
$H-2$. If it occurs at zero, then $\sum_{i<H} C_i\ge1+1/2$.
At any maximizing index from one through $H-2$, both neighbors
contribute at least half that maximum. In both cases
$$
 L\ge3d\max_{i\le H}C_i\ge3\max_{i\le H} x_i.
$$

If $B>L$, every true site is below $B/3$. The true child is
the integer $x_{i+1}$. The other child is
$$
 z_i=\begin{cases}
  (q+x_i)/2      & x_i\text{ odd},\\
  (q+3x_i+1)/2   & x_i\text{ even}
 \end{cases}
 =\frac{B+b_i}{2}.
$$
In the even case $3x_i<B$ and both numbers are even, so
$3x_i+1\le q$. Thus both formulas give labels in $[B/2,q]$,
with weights $1/z_i$ by (8). Expanding (7) to one gives
$F_d(B)$ if every transition is used. Every earlier cap costs
at least $1/d$, and the initial cap realizes that cost.
This proves (1) in this range.

For $B\le L$, each $b_i\le L$, so
$$
 F_d(B)\ge F_d(L)\ge\frac{C_H+\sum_{i<H}e_i C_i}{L}=\frac1d .
$$
This proves (1) also in the range already settled by (9).
For positive real arguments $F_d$ decreases continuously from
infinity to zero. As $U=d(C_H+2\sum_{i<H}e_i C_i)$ and
all $b_i>0$, we have $F_d(U)<1/d$. Thus the root lies in
$[L,U)$, and $U<2L$. The successive numbers $3^p+1$ for
$p\ge1$ grow by a factor greater than two.

For $d=2$, the true child is one and the other label is
$(B+6)/2$. This gives
$F_2(B)=1/(2B)+4/(B+6)$ and (1) directly. The positive root
of $B^2-3B-6=0$ is below $L=5$, explaining the separate case.

## 4. Required transition multipliers

Assume $\Delta=1/d-W_q(d)>0$. Then $H$ is finite, $B>L$ and
all true sites lie below $B/3$, also when $d=2$. They are
distinct through one, since a repetition before the first hit
would prevent it. Every transition before one binds. Otherwise
the first site taking its cap would cost at least $1/d$ in the
expansion of (7). The same argument excludes a tied cap. Thus
$$
 W_q(d)=C_j W_q(x_j)+\sum_{l<j}e_l C_l/z_l
 \qquad(0\le j\le H).
$$
In particular for $j<H$ we have
$$
 C_j(1/x_j-W_q(x_j))\ge1/d-W_q(d)=\Delta .
$$

Fix $i<H$. Starting with $W_q$, raise the entries at $x_j$ for
$0\le j\le i$ by $\Delta/C_j$. All caps hold. Before $i$ the
increase in the true child term exactly matches the increase
on the left since $C_{j+1}=c_j C_j$. None of the unused children
is raised. Outside the prefix only right sides can increase.
At $i$ the true child is unchanged too, so the sole violation
is exactly $\Delta/C_i$ there. The new vector is nonnegative
and has entry $1/d$ at $d$. Multiplying its inequalities by
any certificate gives
$$
                  1/d\le v+t_{x_i}\Delta/C_i,
$$
which proves (2).

Conversely, add the transition rows at $x_i$ multiplied by $C_i$,
the caps at $z_i$ multiplied by $e_i C_i$, and the cap at one
multiplied by $C_H$. The internal terms cancel, giving a certificate
of value $F_d(B)=W_q(d)$. Give this certificate weight
$(1/d-v)/\Delta$ and the single cap at $d$ the remaining weight.
This attains (2) simultaneously at every $i<H$.

To see uniqueness at the optimum, evaluate any optimal certificate
on $W_q$. All entries are positive, so every coefficient inequality
in the certificate is an equality. Every strict transition has
multiplier zero. In particular $t_1=t_{z_i}=0$ by the floor
in Section 1. By (2), $t_{x_i}\ge C_i$. Balance at one and at
each unused label therefore forces
$$
 u_1\ge C_H,\qquad u_z\ge\sum_{i<H:\ z_i=z}e_i C_i
               \quad(z\ge B/2).
$$
Those charges already exhaust the optimal value. All cap prices
are positive, so all cap multipliers are determined. Summing the
coefficient equalities gives $\sum_x u_x=1+\tfrac32\sum_x t_x$.
The total transition charge is thus the same as for the displayed
optimum. The lower bounds on $t_{x_i}$ exhaust it as well.

## 5. Quantitative cost of improvement

Let $s=J_H$ and $\alpha=\log_2(6/5)$. Each odd departure before
one is from a site at least three. Section 2 gives
$$
 dC_H=d\,2^{2s-H}=
 \prod_{i<H,\ x_i\ {\rm odd}}\frac{4x_i}{3x_i+1}\ge(6/5)^s .
$$
On improvement $dC_H\le L<B$, so $s<\log_2 B/\alpha$.
Since $d<B$,
$$
 H\le\log_2 d+(2-\alpha)s<2\log_2 B/\alpha .
$$
Now $(6/5)^4>2$, proving (3).

For the converse size bound extend $U(d)=d(C_H+2\sum_{i<H}e_i C_i)$
to all starts with a finite hit, including $U(1)=1$. Factoring
out the first transition gives
$$
 U(d)=\begin{cases}
  4d+U(Td) & d\text{ even},\\
  d+\dfrac{4d}{3d+1}U(Td) & d>1\text{ odd}.
 \end{cases}
$$
Since $T$ decreases by at most a factor two, $d\le2^H$.
Induct on $H$. The even case gives $U(d)<(4+4)2^H$, while
the odd case gives $U(d)<(1+16/3)2^H$. This proves the bound
from the base case $U(1)=1$.

If every initial range through $M$ admits an improving modulus
bounded by a fixed polynomial in $M$, apply (3) with $M=d$ to
obtain $H(d)=O(\log d)$.
Conversely, under that hitting bound take the least odd $q$ at
least $\max(81,M,\max_{2\le d\le M}U(d))$. It grows at most
polynomially in $M$, and $B>\rho(d)$ at each of those labels,
including $d=2$.

## 6. Comparison across moduli and fixed inputs

For each shared label with a finite hit, (1) decreases weakly
as $B$ increases. Multiplying by $B$ makes it increase weakly,
since each $B/(B+b_i)$ increases. The same two comparisons
hold for the unchanged cap at a miss and for $W_q(1)=1/B$.
This gives both inequalities in (4).

For each fixed visitor $n$ we have $W_q(n)=O_n(1/B)$ by (1)
or the cap at one. If $m$ is the least miss, this makes every
one of the finitely many smaller weights at most $1/(m+1)$
for large enough $q$. The caps control every larger label.
Eventually $m$ uniquely maximizes and $R_q\le m/(m+1)$.
Also $m$ is odd and at least three, since otherwise $m/2$
would be a smaller miss or $m=1$. The distinct miss $Tm>m$
therefore gives
$$
                   R_q\ge\frac m{Tm}=\frac{2m}{3m+1}\ge\frac35
$$
for all sufficiently large odd $q$.

For each fixed $h\ge1$, the first $h$ departures from
$2^{h+1}-1$ are odd. The states are $3^j2^{h+1-j}-1$ for
$0\le j\le h$. For large enough $q$ these states are in range
and their caps all exceed $2^h/B$. Starting from the floor $1/B$
at the last state and using (7) backwards gives
$$
                    W_q(2^{h+1}-1)\ge2^h/B .
$$
For each fixed $n$ reaching one, take $2^h$ larger than the
constant in the bound for $W_q(n)$. Then $n$ eventually ceases
to maximize. This proves the criterion about fixed labels on
powers of three.

## 7. The two largest entries

For $81\le q\le r\le3q$ the two odd steps $7\to11\to17$
already give $W_r(7)\ge4/(r+1)$ by (7), since the caps at
$7,11$ allow $4/(r+1),2/(r+1)$ respectively. This exceeds
$1/(q+1)$, so any maximizing label $y$ at $r$ satisfies
$y\le q$. If $x\ne y$ maximizes at $q$, (4) gives
$$
 R_q\ge\frac{W_q(y)}{W_q(x)}\ge\frac{W_r(y)}{W_q(x)},\qquad
 R_r\ge\frac{W_r(x)}{W_r(y)}
       \ge\frac{q+1}{r+1}\frac{W_q(x)}{W_r(y)} .
$$
Multiply to get (5), including ties at either modulus.

If every positive integer reaches one, choose a maximizing label
at each odd modulus. By Section 6 it must change arbitrarily
late, both along all odd moduli and along powers of three.
At $r=q+2$ the identity
$$
 \frac{q+1}{q+3}-\frac q{q+1}\frac{q+2}{q+3}
                         =\frac1{(q+1)(q+3)}>0
$$
forces one of the two ratios at a change to beat its threshold.
This implies the limsup is one. Conversely a least miss would
bound the limsup away from one, even on a subsequence.

At $r=3q$ the bound in (5) exceeds $1/3$, so a change gives
a ratio above $1/\sqrt3$ at one of the two powers. If there is
a miss, the eventual bound $3/5>1/\sqrt3$ applies instead.

### An exchange of leading labels

For $q=203,205$ put $P_a=1/(q+a)$ and abbreviate $W_q$ to $W$.
By (7) and (8), along $3\to5\to8\to4\to2\to1$,
$$
 \begin{aligned}
 W(2)&=P_1/2+4P_7,& W(4)&=W(2)/2+4P_{13},\\
 W(8)&=W(4)/2+4P_{25},& W(5)&=2W(8)+P_5,\\
 W(3)&=2W(5)+P_3 .
 \end{aligned}
$$
Each right side is below its cap, as one sees by bounding each
$P_a$ by $1/204$. The same bound gives $W(i)<1/8$ for
$i=1,2,4,5,6$, using $W(6)\le W(3)/2+4P_{19}$.
Also $W(5)\ge(61/4)/230>1/16$. Applying (7) and (8) backwards on
$7\to11\to17\to26\to13\to20\to10\to5$ gives
$$
 W(10)\ge1/24,\quad W(20)\ge1/32,\quad W(13)\ge1/16,\quad
 W(26)\ge1/32 .
$$
Here the first two row sums are at least $1/32+4/236$ and
$1/48+4/266$. Thus $17,11,7$ attain their caps. Every label
above seven has weight at most $1/8$. The two leading labels
are $3,7$, since direct substitution gives
$$
 7W(3)=
 \begin{cases}
 117038777/116774190 & (q=203),\\
 42410073253/42699424560 & (q=205).
 \end{cases}
$$
The reciprocal of the first fraction exceeds $203/204$ and
the second fraction is below $205/206$.

## 8. A deadline from strict improvement

Fix odd $q\ge81$. Call a label slack if $xW_q(x)<1$.
For slack $x>1$ Section 4 gives the unwrapped path and a binding
transition. For $s(x)=B W_q(x)\ge1$ we obtain
$$
 s(x)\ge
 \begin{cases}
 s(Tx)/2+2 & (x\ {\rm even}),\\
 2s(Tx)    & (x\ {\rm odd}).
 \end{cases}
$$
In particular $(Tx)s(Tx)\le x s(x)$ since $Tx\le2x$ for
odd $x$. Thus slack persists until one.

Set $V(x)=x^5s(x)^4$. For slack $x\ge33$,
$$
                          2V(Tx)\le V(x).
$$
For even $x$ the factor is at most $2\cdot2^{-5}2^4=1$.
For odd $x$ it is at most $(50/33)^5/8<1$, since
$8\cdot33^5-50^5=583144$. As $V\ge1$, the orbit reaches
a label below $33$.

For this last range we show directly that slack implies a
hitting time $k$ with $2^k\le V(x)$. The following table gives
the next odd site $u$, the shortcut time $a$ to it, and the
time $k$ to one. Read each arrow by $3x+1=2^a u$.
$$
 \begin{array}{c|rrrrrrrrrrrrr}
 x&3&5&7&9&11&13&15&17&19&21&23&25&29\\ \hline
 u&5&1&11&7&17&5&23&13&29&1&35&19&11\\
 a&1&4&1&2&1&3&1&2&1&6&1&2&3\\
 k&5&4&11&13&10&7&12&9&14&6&11&16&13
 \end{array}
$$
The extra arrows $35\to53\to5$ take one and five steps.
Each displayed $2^k$ is at most $x^5$. At one take $k=0$.
Doubling adds one step and multiplies the fifth power by
$32$, covering all even inputs through $32$.

The remaining two starts share the following list of odd sites.
$$
 \begin{gathered}
 27,41,31,47,71,107,161,121,91,137,103,155,233,\\
 175,263,395,593,445,167,251,377,283,425,319,479,\\
 719,1079,1619,2429,911,1367,2051,3077,577,433,325,61,23 .
 \end{gathered}
$$
The same arrow rule gives $59$ steps to $23$ from $27$ and
$56$ from $31$. Including the path from $23$, the pairs
$(k,J)$ of time and number of odd departures are $(70,41)$
and $(67,39)$. The inequalities for $s$ along a slack path
give $s(x)\ge2^{2J-k}s(1)=2^{2J-k}$. Thus $2^k\le V(x)$
in both cases, using $27^5>2^{22}$ and $31^5>2^{23}$.

Combining the initial decrease with the small range gives
an actual hitting time from each slack $n$ with
$$
           2^k\le V(n)=nB^4(nW_q(n))^4<nB^4 .
$$
Finally if $x$ maximizes, $n<x$ implies $W_q(n)\le1/x<1/n$.
For $n<y$ under the stated comparison,
$$
 W_q(n)\le W_q(x)<\frac{B}{q} W_q(y)
             \le\frac{B}{qy}\le\frac1n ,
$$
since $Bn\le(q+1)(y-1)\le qy$. These two ranges cover all
positive $n<\max(x,y)$.
