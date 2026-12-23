---
name: theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape/_proof
desc: |
  A product at two, three and infinity bounds the spacing
  of changes on an odd tail. Disjoint swaps attain the
  bound. Strict arrivals at a convergent site give the
  density after removing earlier visits to its partners.
tags: []
sources: []
created: 2026-12-23T03:02:48Z
updated: 2026-12-23T03:06:25Z
---

# theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape/_index|L14416]].
The lower bound uses the finite-place rational Subspace
Theorem in fixed dimension. The example uses only elementary
arithmetic until the density calculation, which uses L13814
and L13817.

## 1. The changes along one tail

Take an escaping orbit of $G$ with only odd sites from some
date onward. Its successive ratios tend to $3/2$ by the
displacement bound. Discard a further prefix to have strictly
increasing labels and ratios below two. Write
$\theta=\log_2 3$ and $h=\theta-1$.

For an ordinary odd step, $T(y)+1=(3/2)(y+1)$.
At every sufficiently late label $y$ we have
$$
 v_2(y+1)\ge\alpha\log_2 y-O(1),\qquad
 v_3(y+1)\ge\beta\log_3 y-O(1).                              \tag{1}
$$
Indeed the forward test supplies consecutive ordinary odd
departures. The inverse test supplies an ordinary all-odd
path ending at $y$ since the corresponding $G$ path is
available. There is enough past for this test. After $n$
steps from the retained initial label we have
$\log_3 y\le n\log_3 2+O(1)$ and $\beta\log_3 2<1$. Iterating the shifted
identity in each direction proves (1). The tail needs
infinitely many changes, since an ordinary odd step consumes
one factor of two from the shifted label.

Fix $m\ge1$ and take $m+1$ consecutive changed inputs
$u_0,\ldots,u_m$ along the tail. Write $S_i$ for their dates
relative to $u_0$, $L_i=S_{i+1}-S_i$ for $i<m$, and put
$$
 x_i=u_i+1,\qquad t_i=\log_2 x_i,\qquad
 X_i=(2/3)^{S_i}x_i,\qquad \Delta_i=G(u_i)-T(u_i).
$$
There are $L_i-1$ ordinary odd steps after the changed edge.
Thus $2^{L_i-1}$ divides $G(u_i)+1$, so $L_i\le t_i+O(1)$.
Also
$$
 x_{i+1}=(3/2)^{L_i}(x_i+2\Delta_i/3),\qquad
 X_{i+1}-X_i=(2/3)^{S_i+1}\Delta_i .
$$
Since $|\Delta_i|\ll 2^{\delta t_i}$ and the $t_i$ increase,
$S_i,t_i=O_m(t_0)$ and
$$
 \begin{aligned}
 t_i&=t_0+hS_i+O_m(2^{-(1-\delta)t_0}),\\
 |X_j-X_i|&\ll_m 2^{t_0-(1-\delta)t_i}\qquad(i<j).
 \end{aligned}                                                \tag{2}
$$
The second estimate sums the intervening differences, using
the first estimate at each left endpoint.

## 2. A product over a fixed number of changes

Set
$$
 A_i=S_i+\alpha t_i,\quad C_i=\theta S_i-\beta t_i,\quad
 B_0=C_0,\quad B_{i+1}=C_i\quad(i<m).
$$
For sufficiently late blocks the $C_i$ increase, since
$\theta-\beta h>0$ in (2). In binary logarithms the absolute
values of $X_i$ at two and three have respective upper bounds
$-A_i+O(1)$ and $B_i+O(1)$. At two use (1) at $u_i$, and at
three use (1) at $u_0$ for the first coordinate. For the next
coordinate after each change use (1) at $G(u_i)$ itself.
Indeed
$$
 v_3(x_{i+1})=L_i-1+v_3(G(u_i)+1)
                   \ge L_i-1+(\beta/\theta)t_i-O(1).
$$
This gives $-\theta v_3(X_{i+1})\le C_i+O(1)$.

At two and three take the coordinate forms. At infinity
take successive differences and the last coordinate.
Each system is independent. By (2) the product of the
absolute values is at most $2^{P+O_m(1)}$, where
$$
 \begin{aligned}
 P&=\sum_{i=0}^m(B_i-A_i)+t_0+
                      \sum_{i<m}(t_0-(1-\delta)t_i)\\
  &=(1-\alpha-\beta)t_0+
    \sum_{i<m}\big((\delta-\alpha-\beta)t_i
                   -(1+h\alpha)L_i\big)+o_m(1).
 \end{aligned}                                                \tag{3}
$$
For the second line, pair $B_{i+1}$ with $-S_i$ to obtain
$hS_i-\beta t_i$. The remaining $-S_m-\alpha t_m$ contributes
$-\alpha t_0-(1+h\alpha)\sum_{i<m} L_i+o_m(1)$.
Multiplying the vector by $3^{S_m}$ gives integer entries and
preserves the product, since the real and ternary factors
cancel. The maximum absolute entry is at most $2^{O_m(t_0)}$.

We claim $P\ge-o_m(t_0)$ as the block moves out on the orbit.
Otherwise for some fixed $\epsilon>0$ we have $P\le-\epsilon t_0$
along a sequence. At dimension at least two the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
puts the integer vectors in finitely many proper rational
subspaces. We use the version for independent rational forms
at $\infty,2,3$ with product at most a fixed negative power of
the maximum absolute entry, which follows from the two bounds
above. No primitivity condition is needed. On a subsequence
the unscaled coordinates therefore satisfy a fixed nonzero
rational linear relation.

We give the elimination, adapting the grouping in
[[theory/g2_divergence/L13799_occupation_at_future_minima/_proof|L13799 §5]].
Partition the indices into consecutive groups, initially
singletons. Keep only the last coordinate of each group.
It retains its own $A$ and takes the $B$ of the first member
of the group. Denote this inherited bound by $\widetilde B$.
Use the first line of (3) on this shorter list with
$\widetilde B$ in place of $B$, retaining the original $t_0$
even if index zero has gone. The last coordinate remains
$X_m$. The difference estimate in (2) works across every gap.

Let $j$ be the last surviving index with nonzero coefficient
in the relation, and $i$ the immediately preceding survivor.
There is such an $i$ since $X_j\ne0$. The coefficient of $i$
may vanish. Solving for $X_j$ and using the ultrametric
inequality at three gives
$$
 -\theta v_3(X_j)\le\widetilde B_i+O(1)
$$
by monotonicity of the inherited bounds. Merge the groups,
deleting $i$ and passing $\widetilde B_i$ to $j$. The old
$\widetilde B_j$ was exactly $B_{i+1}=C_i$, since the group
ending at $j$ started at $i+1$. Thus the exponent in the
upper estimate changes by
$$
 A_i-\widetilde B_j-t_0+(1-\delta)t_i
     =(\alpha+\beta-\delta)t_i+o_m(1).
$$
Here the difference starting at $i$ disappears. Any preceding
difference keeps its own left endpoint. This compares bounds
without dividing by a possibly zero difference.

The change preserves the linear saving, including the bounded
cost of the fixed relation. Repeat on a subsequence in each
smaller dimension with the same denominator clearing. There
are at most $m$ eliminations. In dimension one the product
for a nonzero integer $a$ is
$|a|2^{-v_2(a)}3^{-v_3(a)}\ge1$, a contradiction.

## 3. Counting inputs

Apply (3) to the first $r$ gaps for each $1\le r\le m$.
Since $t_r-t_0=h\sum_{i<r}L_i+o_m(1)$, for sufficiently late
blocks
$$
 t_r\le C_* t_0+(\Lambda-1)\sum_{i<r}t_i,\qquad
 \Lambda-1=\frac{h(\delta-\alpha-\beta)}{1+h\alpha}.
$$
We may use $C_*=2+h(1-\alpha-\beta)/(1+h\alpha)$ for every
fixed $m$, absorbing the errors into $t_0$ after a threshold
depending on $m$. Induction gives $t_r\le C_*\Lambda^r t_0$.
Index the whole list of changes along the tail by $j$ and
iterate this bound every $m$ gaps. Monotonicity between
these indices gives
$$
 \limsup_{j\to\infty}\frac{\ln t_j}{j}
       \le\ln\Lambda+\frac{\ln C_*}{m}.
$$
Now let $m$ tend to infinity. Taking the first index past
$X/2$ gives at least $(1/\ln\Lambda-o(1))\ln\ln X$ changed
orbit inputs through $X/2$.

For each such $u$ the odd integer $v=(2G(u)-1)/3$ satisfies
$T(v)=G(u)$ and $v\ne u$. Injectivity on odds forces
$G(v)\ne T(v)$ and makes the partners distinct. Since
$v=u+O(u^\delta)$, late partners are at most $X$ and lie
off the orbit. Indeed consecutive late labels have ratio
tending to $3/2$, and the discarded prefix is finite. This
doubles the lower coefficient even for permutations with
cycles longer than two.

## 4. Disjoint transpositions

Fix the cutoff $V$, the modulus $Q$ and the required forward
and inverse lengths $F,D$. Choose an integer
$A>\max(F+3,v_2(Q)+2)$. There are arbitrarily large integers
$k$ with $4^k\equiv-2\bmod 3^{A+2}$. Indeed
$v_3(4^{3^j}-1)=j+1$ by successive cubing, so powers of four
fill the classes congruent to one modulo three. Put
$$
 z=2^A(4^k+2)/3^{A+1}-1 .
$$
This is odd, congruent to two modulo three, and can be taken
arbitrarily large above $V$. The first $A$ ordinary odd steps
take it to $(4^k-1)/3$. The next step gives $2^{2k-1}$, so
$z$ reaches one under $T$.

Start at $u_0=z$. At $u=u_i$ now use $t=\log_2 u$ and put
$$
 a=\lfloor(\delta-\beta)t\rfloor,\qquad
 b=\lfloor\beta\log_3 u\rfloor,\qquad
 L=\left\lfloor\frac{a-\alpha t-3}{1+h\alpha}\right\rfloor .
$$
Choose the least $v=v_i>u$ satisfying
$$
 v\equiv-1\bmod 2^a,\qquad
 v\equiv u\bmod Q_{\rm odd}3^b
$$
with $Q_{\rm odd}$ the odd part of $Q$. The moduli are
coprime, so $0<v-u\le2^a Q_{\rm odd}3^b\ll_Q u^\delta$.
Exchange the outputs of $T$ at $u,v$ and set $u_{i+1}=T^L v$.
For large enough $z$ we have $a>L\ge1$ and
$$
 u<v<3u/2<T(v)\le u_{i+1},\qquad
 u_{i+1}+1=(3/2)^L(v+1).
$$
All sites from $v$ through $T^L v$ are odd. The pairs are
disjoint. The $G$ path from $u$ jumps to $T(v)$ and reaches
$u_{i+1}$ along ordinary edges thereafter. It stays odd and
grows by a factor at least $3/2$ at every step.

The choices give
$$
 \begin{aligned}
 \log_2 u_{i+1}&=t+hL+O_Q(u^{\delta-1})=\Lambda t+O_Q(1),\\
 v_2(u_{i+1}+1)&\ge a-L\ge\alpha(t+hL)+3 .
 \end{aligned}                                                \tag{4}
$$
In particular for some fixed $\rho>0$ we have
$u_{i+1}\ge u_i^{1+\rho}$ for all $i$ once $z$ is large.
Also $\Lambda^{-i}\log_2 u_i$ stays between positive
constants by summing the bounded errors in (4) with geometric
weights and choosing $z$ large enough. There are exactly two
changes per pair, with at most one pair split at any cutoff.
This yields $M(X)=(2/\ln\Lambda)\ln\ln X+O(1)$.

## 5. Agreement at every root

The displacements are $\pm3(v-u)/2$. At both inputs
$w\in\{u_i,v_i\}$ we have
$$
 v_2(G(w)-T(w))\ge\alpha\log_2 w-O(1).
$$
Indeed $u_i+1$ has the divisibility from (4) when $i\ge1$,
$2^a\mid v_i+1$, and $v_i/u_i\to1$. Taking $z$ large
ensures $2^A\mid v_i-u_i$ for all $i$, using $2^A\mid z+1$
at the first pair. The initial $u_0$ costs only a fixed
additive constant. Thus the displacement is divisible
by $2^{A-1}$, with $A-1\ge\max(F+1,v_2(Q))$.
The congruence modulo $Q_{\rm odd}$ gives
$G(w)\equiv T(w)\bmod Q$ everywhere.

At a modified target $w=T(u_i)$ or $T(v_i)$, the odd inverse
changes by $\pm(v_i-u_i)$, divisible by $3^b$, with
$b\ge\beta\log_3 w-O(1)$. Take $z$ large enough that $b\ge D+1$
throughout. Each inverse has the even branch $w\mapsto2w$
and an odd branch exactly when $w\equiv2\bmod3$.

Here are the precision estimates when several changes
intervene. Each map sends $w$ into $[w/2,2w]$ by the spacing
bound for large $z$. Thus at depth $j$ from a root $y$ every
label is at least $y/2^j$ in either direction. If the forward
labels agree to $p\ge1$ binary digits, applying $T$ loses at
most one. At the label on the $G$ path the extra displacement
has valuation at two at least $\alpha\log_2 y-\alpha j-O(1)$.
Since $\alpha<1$, through $f$ forward bits we retain at least
$f-j$ common digits at every date $j<f$ when
$f\le\lfloor\alpha\log_2 y\rfloor-C$ for a large fixed $C$.
The same induction works for $f=F$ using the fixed minimum.

For the inverse comparison start with identical roots.
With at least one common trit the available branches agree.
Using the ordinary inverse on both labels loses at most one
trit since the odd inverse is $(2w-1)/3$. A further change
at the target on the $G$ tree retains at least
$$
                   \beta\log_3 y-\beta j\log_3 2-O(1)
$$
trits of divisibility at depth $j$ before that step.
As $\beta\log_3 2<1$, for
$d\le\lfloor\beta\log_3 y\rfloor-C$ this is at least $d-j$
for $j<d$ after enlarging $C$. Inductively the labels have
at least $d-j+1$ common trits at depth $j\le d$, along each
matched word. This also works for $d=D$. Thus even the final
labels agree modulo three at the asserted depths.

## 6. Strict arrivals that visit a partner

For odd $z$ let $\mathcal A_z$ be the set of positive odd $x$
with $T^r x=z$ and
$$
              T^i x>2^{(r-i)/128}z\qquad(0\le i<r).
$$
This includes $z$. The date $r$ is unique because an earlier
visit would violate the strict inequality. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) and (2)]],
uniformly in odd $y$ and $X\ge1$,
$$
            \#(\mathcal A_y\cap[1,X])\ll X/y .                 \tag{5}
$$
Use the asymptotic for $X/y$ large and the reciprocal estimate
for $X/y$ bounded and at least one. For $3\nmid z$ the density
of $\mathcal A_z$ among all positive integers is at least $c/z$
for an absolute $c>0$.

We need a bound relative to this density. Fix odd $v>z$ and
put $R=v/z$. For some absolute $\xi>0$, uniformly in $X$,
$$
 \#\{x\le X:x\in\mathcal A_z,\ T^i x=v
                    \text{ for some }i<r\}\ll (X/z)R^{-\xi}.  \tag{6}
$$
Take the earliest minimum of $2^{j/128}T^j x$ from date zero
through a visit to $v$ before $r$. Its site $y$ is odd since
an even step decreases the tilted value and $v$ is odd.
The earliest minimum gives $x\in\mathcal A_y$. The remaining
strict path gives $y\in\mathcal A_z$. From $y$ to $v$, say
$L$ steps, the tilted value never drops below its initial
value. By (5) it suffices to sum $1/y$ over possible $y$.

For $L\le(\log_2 R)/4$ the number of possible $y$ is
$O(R^{1/4})$ by summing the indegree bound $2^L$. Each
$y\ge v/2^L\ge zR^{3/4}$, costing $O(R^{-1/2}/z)$ in all.
Otherwise comparison of the tilted values, strict arrival
and $v\le2^L y$ give
$$
 \log_2(y/z)\le\log_2 R+L/128<5L,\qquad
 L\le128\log_2(y/z),\qquad y/z\ge R^{1/129}.
$$
Take dyadic bands $M\le y/z<2M$, $M\ge1$, and let
$$
 j=\left\lfloor\min(\eta/2,1/6)\log_2 M\right\rfloor
$$
with $\eta>0$ from L13814 (1). Then $j\le L$ and
$2^j\le y$. If $J$ of the first $j$ departures from $y$
are odd, the affine formula gives
$$
             2^{-j/128}y\le T^j y\le 3^J(y/2^j+1).
$$
Indeed the additive terms after division by $3^J$ sum to
at most $\sum_{i<j}2^{i-j}<1$. Hence
$J\ge127j/(128\theta)-1$. Since $127/(128\theta)>1/2$,
the binomial bound leaves $O(2^{(1-c_1)j})$ words for some
$c_1>0$. For example, weight each word by $s^J$ for fixed
$s>1$ close enough to one that $(1+s)s^{-127/(128\theta)}<2$.

Each such word starting with an odd bit fixes one odd
residue modulo $2^j$ for $j\ge1$. Indeed adding $2^i$
to a start keeps the first $i$ bits and adds $3^{J_i}$
to its site at date $i$, where $J_i$ counts odd
departures in those $i$ bits. This increment
is odd, so the two lifts give opposite next bits.
L13814 (1) at cutoff $2Mz$, with $d=j-1$ and $e=0$, bounds
the count in $\mathcal A_z$ for that residue by $O(M/2^j)$
uniformly for large $M$. Use (5) for bounded $M$. The band
costs $O(M^{-c_2}/z)$ for some $c_2>0$ after division by
$Mz$. Summing over $M\ge R^{1/129}/2$ proves (6).

## 7. Positive density of diversion

Use the convergent $z$ of §4. For large $z$ we have
$v_0/z<2^{1/128}$. Thus $v_0$ cannot occur before a strict
arrival at $z$. Applying (6) to the other partners, the
fraction through any $X$ of strict starts lost to earlier
visits to partners is at most
$$
 \frac{C'}{z}\sum_{i\ge1}(v_i/z)^{-\xi}
     \ll z^{-1}\sum_{i\ge1}z^{-i\rho\xi}=o(1/z)
$$
as $z$ grows. Here $v_i>u_i\ge z^{(1+\rho)^i}$ by (4).
Fix $z$ large enough that the loss is below $c/(2z)$.
Every remaining strict start reaches one under $T$.
Its first changed input under $G$ is some $u_i$, at the
latest $u_0=z$. It then follows the increasing odd path.
This gives lower density at least $c/(2z)$ among all
positive integers, using odd starts only.

Finally take $S=\{x:G(x)\ne T(x)\}$. Its count through $X$
is $O(\sqrt X)$ by §4. Adjoin the set
$$
            D_0=\{w:2^{j/128}T^j w\ge w\ \text{for all }j\ge0\}.
$$
By [[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
the first label of the $T$ path in $S\cup D_0$ has a limiting
law in total variation for uniform positive starts through
$X$. Both paths agree through arrival there. Whether the
$T$ path hits one and the $G$ path tends to infinity is a
function of that label, since $1\in D_0$. Thus this joint
event has a natural density. It is invariant under doubling
because both maps halve even inputs. The even starts in the
event contribute half its density, leaving the other half
for the odd starts. The lower bound above proves positivity.
