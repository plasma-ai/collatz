---
name: theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_proof
desc: |
  Cancel a residue bias on the surviving binary classes.
  Keep the two exit dates in the reciprocal and logarithmic
  balances. The limiting law of the tilted minimum then
  identifies the common correction at all heights.
tags: []
sources: []
created: 2026-12-22T22:25:46Z
updated: 2026-12-22T22:25:46Z
---

# theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192]].
We first prove (3) from the four estimates indicated below.
The comparison of cutoffs then uses only summation of masses
and the error bounds in (3).

For $x\le Y$, $F_Y(Tx)=F_Y(x)$, including when $Tx>Y$.
Indeed the first landing persists on dropping the initial
site, and a path staying in the box keeps its eventual cycle.
In particular $P\Pi_K=\Pi_B$ by following the path as far as
the old stopping event. This also holds for $x>K$ since then
$F_K(x)=x$. Both label maps on masses contract the sum of
absolute values by the triangle inequality.

Put $\sigma=1/128$, $\theta=\log 3$, $m=m_Y$ and
$g(x)=\Delta_{v(x)}$. Let $h(x)$ be the first minimizing date
for $2^{\sigma j}T^j x$. It exists and satisfies $h(x)\le128\log x$
by comparison at zero. Since $Tx\le2x$, the peak through $h(x)$
is at most $x^{129}$. Halving decreases the tilted value, so
$v(2x)=v(x)$ and $v(x)$ is odd. Comparing on the suffix gives
$v(v(x))=v(x)$. Call $z$ a head if $v(z)=z$, and fertile if
also $3\nmid z$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
the averages of $g(x)$ over $1\le x\le X$ converge in $\ell^1$
to the probability $\pi$ supported exactly on the fertile heads.

## 1. A residue test on the surviving intervals

Write $b_j(x)$ for the number of odd departures before date $j$.
On a fixed word of $j$ departure bits all the iterates through
date $j$ are increasing affine functions of the input. In fact
$$
 T^j x=\frac{3^{b_j(x)}}{2^j}
 \left(x+\sum_{\substack{0\le i<j\\T^i x\ {\rm odd}}}
                 \frac{2^i}{3^{b_{i+1}(x)}}\right)
 \le 3^{b_j(x)}(x/2^j+1).
$$
Each word specifies one residue modulo $2^j$. Indeed adding
$2^j$ preserves the first $j$ bits and increases the endpoint
by the odd number $3^{b_j(x)}$, separating the next two lifts.
In a full period the fraction with at least $\alpha j$ ones
for fixed $\alpha>1/2$ is $O(e^{-cj})$ for some $c>0$.
Weighting words by $u$ per one bounds this fraction by
$((1+u)/(2u^\alpha))^j$ for $u>1$, and the base is below one
for $u$ close enough to one. The count in $[U,2U]$ is therefore
$O(Ue^{-cj})$ when $2^j\le U$, by covering with full periods.

For every fixed $a>0$, every interval $I\subset[U,2U]$ and
either $w=f_Y$ or $w=g$, uniformly in $Y$ as $U\to\infty$,
$$
 \left\|\sum_{x\in I}([x\equiv2\bmod3]-1/3)w(x)\right\|_1
                         \ll_a U(\ln U)^{-a}.                    \tag{4}
$$
Take $t=\lfloor(\log U)/8\rfloor$. For $g$ replace $v(x)$ by
$v(T^t x)$. A change requires $h(x)<t$. At $j=\lfloor\log U\rfloor$
this implies
$$
 2^{\sigma j} T^j x\ge 2^{\sigma h(x)} T^{h(x)}x\ge x/2^t,
 \qquad b_j(x)\ge\frac{(1-\sigma)j-t-1}{\theta},
$$
using $x\ge2^j$ in the affine bound. Since
$(1-\sigma-1/8)/\theta>1/2$, the count of such starts is
$O(U^{1-\eta})$ for some $\eta>0$. In particular every head
has minimizing date zero, so summing on successive octaves gives
$$
                  \sum_{\substack{x>V\\v(x)=x}}\frac1x
                         \ll V^{-\eta}.
$$

For $f_Y$ intersect $I$ with $[1,Y]$. If the result is nonempty
then $t\le m$. Take $k=\lfloor\beta\log U\rfloor$ for a small
fixed $0<\beta<1/8$. Replace $f_Y(x)$ by
$[\tau_Y(x)>k]\Delta_{F_Y(T^t x)}$. On $\tau_Y(x)>m$ the
label is unchanged through $t$, so an error needs
$k<\tau_Y(x)\le m$. At any exit $j=\tau_Y(x)\le m+1$ we have
$$
          Y<T^j x\le2^j x\le4UY^{1/4},
          \qquad 2^j\le2Y^{1/4}\ll U^{1/3}.
$$
Thus for large $U$ we have $x\ge2^j$. Since $T^j x>Y\ge x$,
the affine bound gives $b_j(x)\ge(j-1)/\theta$. As $1/\theta>1/2$,
at most $O(Ue^{-cj})$ starts in the interval can exit at $j$,
enlarging the constant for bounded $j$. Summing from $k+1$
through $m$ saves a fixed power of $U$.

For each initial $k$-bit word the test $\tau_Y(x)>k$ retains
an interval in a progression of step $2^k$, by the increasing
affine formulas. For $g$ we use the whole interval with step one.
Pieces with fewer than $\sqrt U$ terms cost $O(2^k\sqrt U)$
in total. For a longer piece write $x=dn+b$ for $1\le n\le D$,
with $d=2^k$ or $1$. The residue test fixes one class of $n$
modulo three. Apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with modulus three, exponent $a$ and time $t\ge(\log D)/16$.
Indeed $D\le U+1$ and choosing $\beta<\delta(a,1/16)/2$
ensures $3d\le D^\delta$ for large $U$ since $D\ge\sqrt U$.

The conditional law of $(T^t x,b_t(x))$ on this index class
differs from the unconditional law by $O_a((\ln D)^{-a})$
in $\ell^1$. Mapping the endpoint to its label or its head
contracts the error. Multiplying by the class size $D/3+O(1)$
and accounting for the rounding gives a contribution
$O_a(D(\ln D)^{-a}+1)$ to (4). Sum over the pieces, whose sizes
add to at most $U+1$. This proves (4) with the labels allowed
to vary with $Y$.

## 2. Signed sums in increasing site order

The difference of incoming and outgoing reciprocal weights is
$$
 d(y)=\sum_{Tx=y}\frac1x-\frac1y
     =\frac{3[y\equiv2\bmod3]}{2y-1}-\frac1{2y}.
$$
For either $w$ define
$$
 D(w)=\sum_{y\ge1}d(y)w(y),\qquad
 J(w)=\sum_{y\ge1}d(y)\ln y\,w(y),\qquad
 R(w)=\sum_{x\ {\rm odd}}\ln\!\left(1+\frac1{3x}\right)\frac{w(x)}x .
$$
Use increasing site order. We have
$$
 d(y)=\frac{3}{2y}([y\equiv2\bmod3]-1/3)+O(y^{-2}).
$$
Partial summation on any part of $[U,2U]$ using (4) at exponent
$a+3$ costs $O_a((\ln U)^{-a-2})$ in $\ell^1$ even with the
factor $\ln y$. Summing these bounds on successive octaves
gives tails above $V$ of norm $O_a((\ln V)^{-a})$ for $D,J$.
The cancellation is taken before the norm. The tail of $R$
costs $O(1/V)$ absolutely.

For $x\le Y^{1/130}$ the path through $h(x)$ stays in the
box and $2^m x\le Y$. Thus $f_Y(x)=\Pi_Y g(x)$ there.
The tail bounds and contraction give
$$
       \|Q(f_Y)-\Pi_Y Q(g)\|_1\ll_a(\ln Y)^{-a}
                \qquad(Q=D,J,R).                               \tag{5}
$$

To evaluate $D(g)$, sum through $V$ and change variables in
the incoming term. Since $v(Tx)=v(x)$ unless $v(x)=x$, we get
$$
 \sum_{y\le V}d(y)g(y)
   =\sum_x\frac{[Tx\le V]-[x\le V]}x\,g(x)
      +\sum_{\substack{Tx\le V\\v(x)=x}}\frac{g(Tx)-g(x)}x .
$$
The first sum takes the evens in $(V,2V]$ and subtracts the
odds in $((2V-1)/3,V]$. By $g(2x)=g(x)$ and L13778 (a),
$$
         \sum_{\substack{x\le X\\x\ {\rm even}}} g(x)
                       =\tfrac12 X\pi+o_{\ell^1}(X).
$$
The same holds for odds by subtraction. Partial summation
therefore gives the first sum the limit
$(\ln2-\ln(3/2))\pi/2=\rho\pi/2$ in $\ell^1$.

The second sum converges absolutely by the reciprocal head
bound of Section 1. Apply $\Pi_Y$ to its limit. For all large
$Y$, each difference at $x\le Y^{1/130}$ projects to zero,
since $(2x)^{129}\le Y$ bounds the peaks through both minimizing
dates from $x$ and $Tx$. Both heads thus have the same label.
The remaining terms have norm $O(Y^{-\eta/130})$. Together
with (5) this proves
$$
              D(f_Y)=\tfrac12\rho\Pi_Y\pi+
                       O_{a,\ell^1}((\ln Y)^{-a}).              \tag{6}
$$
The qualitative limit of the first sum identified a fixed
vector before projection, so it needs no rate of convergence.

## 3. Two exit layers

Let $X_j$ sum $\Delta_{F_Y(x)}/x$ over $x\le Y$ with
$\tau_Y(x)=j$ and $X_j^-$ restrict this sum to $x\le Y/2$. Put
$$
 L_Y=\sum_{Y/2<x\le Y}\ln(x/Y)\frac{f_Y(x)}x,\qquad
 Z_{m+1}=\sum_{\substack{x\le Y\\\tau_Y(x)=m+1}}
                \ln(Tx)\frac{\Delta_{F_Y(x)}}x.
$$
We claim the exact identities
$$
 \begin{aligned}
 D(f_Y)&=H_Y/2-X_{m+1},\\
 \rho A_Y&=\ln(3Y)H_Y+L_Y+2R(f_Y)-2J(f_Y)
                   -(\ln3)X_m^- -2Z_{m+1}.
 \end{aligned}                                                   \tag{7}
$$

For $D(f_Y)$ sum $(f_Y(Tx)-f_Y(x))/x$ over all parents.
Outside the box only evens $x=2y$ with $Y/2<y\le Y$
contribute, giving $H_Y/2$. Inside, the successor loses the
weight precisely when $\tau_Y(x)=m+1$, proving the first line.
For $J(f_Y)$ the parent difference instead gives
$$
 J(f_Y)=\tfrac12((\ln Y)H_Y+L_Y)-Z_{m+1}
       +\sum_{x\le Y}\ln(Tx/x)\frac{f_Y(x)}x .
$$
The retained even mass is $E=(A_Y-H_Y+X_m^-)/2$.
Indeed $2y\le Y$ is retained exactly when $\tau_Y(y)\ge m$,
so halving adds the lower-half terms with exit date $m$.
This includes $m=0$, when $X_0^-=0$.
The last sum is
$$
 -(\ln2)E+\ln(3/2)(A_Y-E)+R(f_Y)
       =-\tfrac12\rho A_Y+\tfrac12(\ln3)(H_Y-X_m^-)+R(f_Y).
$$
Rearranging proves the second line of (7).

For the two layers all starts exceed $Y/2^{m+1}$. The exit
count in Section 1 on each of the $O(1+m)$ intervening
octaves bounds the reciprocal mass by $O((1+m)e^{-cm})$.
The additional factor in $Z_{m+1}$ is at most $\ln(2Y)$.
Thus all three layer terms have norm $O(Y^{-c'})$ for some
$c'>0$. Equations (6) and (7) give the first line of (3).

## 4. The logarithmic weight on the top half

Take independent fair factors equal to $1/2$ or $3/2$. Let
$M_r$ be the largest product of the first $j$ factors over
$0\le j\le r$, including the empty product, and $M=\sup_r M_r$.
We prove
$$
 L_Y=\kappa\Pi_Y\pi+o_{\ell^1}(1),\qquad
 \kappa=\int_{1/2}^1\ln u\,\Pr(uM\le1)\,\frac{du}{u}.            \tag{8}
$$

On the retained top half replace $\Delta_{F_Y(x)}$ by
$\Pi_Yg(x)$. A discrepancy requires $m<\tau_Y(x)\le h(x)$.
By [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|L14115, proof (2)]],
for $k\ge1$ the number of starts through $Y$ with
$T^j x>Y2^{-j/8}$ at some $k\le j\le h(x)$ is $O(Ye^{-ck})$.
Apply this with $k=m+1$. The weight on the top half is at
most $2\ln(2)/Y$ in absolute value. Next replace the test
$\tau_Y(x)>m$ by $\tau_Y(x)>r$ for a fixed $r<m$.
The cost is $O(e^{-c'r})$ by the exit count of Section 1.

Fix one length-$r$ word and a subinterval $I\subset(1/2,1]$
of positive length. Over starts with this word and $x/Y\in I$,
the sum of $g(x)/Y$ tends in $\ell^1$ to $2^{-r}|I|\pi$.
For the all-zero word strip $r$ halvings and apply L13778 (a)
at the two scaled endpoints. Otherwise strip the $l<r$ initial
zeros. The odd input $u=x/2^l$ then lies in one prescribed
odd class modulo $2^{r-l}$, with $v(u)=v(x)$.

For a fixed fertile head $z$, the condition $v(u)=z$ is equivalent
to strict arrival, meaning $T^s u=z$ for some $s\ge0$ with
$T^i u>2^{\sigma(s-i)}z$ for every $0\le i<s$. Indeed the
inequalities place the earlier scores strictly above the score
at $s$, and $v(z)=z$ handles the whole suffix. Apply
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with binary parameter $d=r-l-1$ and ternary parameter zero.
At each scaled endpoint $X$, the count through $X$ is
$2^{-d}(X/z)(b_z+o(1))$ with $2b_z=z\pi(z)$. The parameters
are fixed and $X/z\to\infty$. Subtracting and dividing by $Y$
gives the limit
$$
        |I|\,2^{-l-d}b_z/z=|I|\,2^{-r}\pi(z).
$$
These positive coordinate limits exhaust the total mass
$2^{-r}|I|+o(1)$ given by the parity count. Taking a finite set
of fertile heads with $\pi$ mass arbitrarily close to one
therefore proves convergence in $\ell^1$.

On the chosen word, for $0\le j\le r$,
$$
 T^j x/Y=2^{-j}3^{b_j(x)}x/Y+O_r(1/Y).
$$
Thus survival through $r$ clips the interval $1/2<x/Y\le1$
at $1/M_r$ for that word, up to $O_r(1)$ starts. Approximate
the continuous function $\ln u/u$ on $[1/2,1]$ by step functions.
The $\ell^1$ limit just proved applies before projection, so
the varying $\Pi_Y$ cannot enlarge the error. Summing over
all words with their weights $2^{-r}$ gives the coefficient
in (8) with $M_r$ in place of $M$, up to $o_{\ell^1}(1)$
for fixed $r$ and the truncation cost $O(e^{-c'r})$.
Let $Y$ tend to infinity and then $r$ tend to infinity.
Bounded convergence gives (8).

## 5. The common correction and continuation

In the second line of (7), use the first line of (3) with
$a>1$ to absorb multiplication by $\ln(3Y)$. Apply (5) to
$R,J$ and (8) to $L_Y$. Dividing by $\rho$ gives the second
line of (3) with the fixed finite signed measure
$$
        \xi=\left(\ln3+\frac{\kappa}{\rho}\right)\pi
                +\frac2\rho\big(R(g)-J(g)\big).                \tag{9}
$$

For the first line of (1), apply $P$ at $K$ and use
$P\Pi_K=\Pi_B$ in (3). For the second let
$e_Y=A_Y-\Pi_Y((\ln Y)\pi+\xi)$. Then
$$
 A_B-PA_K-\frac{\ln(B/K)}{\rho}H_B
    =e_B-Pe_K+\ln(B/K)(\Pi_B\pi-H_B/\rho).
$$
The projected signed measures cancel exactly. The norm of
this difference is bounded by
$2\sup_{Y\ge K}\|e_Y\|_1+O_a((\ln K)^{1-a})$ for $a>1$.
This proves uniformity in (1). Using $PH_K$ instead of $H_B$
costs $O_a(\ln(B/K)(\ln K)^{-a})$. For (2) take $a>1/\epsilon$.

One can also deduce the two comparisons before evaluating
$D(g)$. Subtract the first balances of (7) after applying $P$
at $K$. The $D(g)$ terms in (5) cancel, proving the first line
of (1). Subtracting the second balances cancels the fixed
terms from (5) and (8). Besides $\ln(B/K)H_B$, the top halves
contribute $\ln(3K)(H_B-PH_K)$, of norm $o(1)$ by the first
line. This gives the second line directly.

## 6. Maximum and limitations

At one landing there are at most $2^j$ starts exiting at date
$j$, since each site has at most two parents. Each such start
exceeds $B/2^j$. Restoring exits through $m_B$ therefore adds
at most $O(4^{m_B}/B)=O(B^{-1/2})$ per landing and adds nothing
at internal cycles. The error in (2) bounds the largest absolute
coordinate error. Taking the maximum outside $*$ proves the
claimed comparison with the unfiltered maximum.

The total error behaves differently. For $B=K^2$ the odds in
$(2B/3,B]$ give $B/6+O(1)$ distinct immediate landings.
At most $K$ can receive any label from starts through $K$.
The others have total reciprocal weight at least $1/6-o(1)$,
missed by any vector supported on those continued labels.
Keeping the filter only at $B$ also fails in (2). The old
unfiltered top half has total mass $\ln2+o(1)$, while $H_K$
has mass $\rho+o(1)$ by (3). For $B=K^2$ the excess from
this term alone grows proportionally to $\ln K$.

Finally, suppose one start never reaches one. Follow it through
an odd departure. Its image and all later sites are prime to
three, so the tilted minimum from that image is a fertile head
$z$ also missing one. For every $B$ the label $F_B(z)$ differs
from $*$. By (3) its mass in $A_B$ is at least
$(\ln B)\pi(z)-\|\xi\|_1-o(1)$ with $\pi(z)>0$.
The estimates allow this for either an escaping orbit or an
additional cycle.
