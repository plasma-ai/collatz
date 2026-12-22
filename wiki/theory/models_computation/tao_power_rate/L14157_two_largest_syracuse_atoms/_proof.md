---
name: theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof
desc: |
  First visits to 1 for the odd part of three times the input minus
  one give a displaced sum for every competing class. Three vertices
  reduce the comparison to one family. Two finite calculations bound
  the omitted subtrees and separate the leading classes.
tags: []
sources: []
created: 2026-12-21T20:55:46Z
updated: 2026-12-21T20:55:46Z
---

# theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|two location and limit assertions]]
directly. The two [[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence/_index|calculations]] use
different cutoffs and arithmetic. Either suffices. All decimals
in inequalities are exact rationals.

## 1. Transfer and the tree

Set $D_0=1$. Splitting according to the first gap gives
$$
 D_n(v)=\sum_{\substack{g\ge1\\2^gv\equiv1\bmod3}}
  2^{1-g}D_{n-1}\left(\frac{2^gv-1}{3}\right).                 \tag{1}
$$
The argument on the right is well defined modulo $3^{n-1}$.
In particular $D_n(v)=0$ for $3\mid v$ and $n>0$. Removing
the first power of two from all gaps except $g=1$ gives
$$
 D_n(v)=\tfrac12D_n(2v)+
 \mathbf1_{v\equiv2\bmod3}\,D_{n-1}((2v-1)/3),                \tag{2}
$$
where the second term is evaluated only on its indicated class.

On every unit the reading is positive. Indeed the admissible gaps
have one parity. Increasing a gap by two cycles $2^g v$ through
all three lifts of 1 modulo 9, so a unit argument can always be
chosen. This proves positivity by induction, even if a particular
gap is forbidden. In particular
$D_{n+1}((3v+1)/2)>D_n(v)$ by keeping the first gap 1 and one
other positive term. The map $v\mapsto(3v+1)/2$ preserves both
equality to $-1$ and inequality to it as the depth increases by
one. Consequently $C_n$ and $N_n$ increase strictly, without
knowing their order.

At $-1$ all arguments in (1) are negative odd integers.
Use their magnitudes. Start with 1 and take every integral child
$(2^g y+1)/3$, $g\ge1$, except the loop at 1. This is a tree.
Each child is positive and odd, and the odd part of three times
the child minus one is precisely its parent, with exact gap $g$.
Thus its first visit to 1 determines its whole path. Write $k(y)$
for the depth and $e(y)$ for the sum of $g-1$ on the path.
Initial loops supply the unique padding to any fixed depth.
It follows that
$$
 C_n=\sum_{k(y)\le n}2^{-e(y)}.                              \tag{3}
$$

For $1\le r<n$ put $h=n-r$ and write
$v=-1+3^r b/2^r$. Exactly the same first $r$ gaps are legal
as at $-1$. A path ending at $-y$ multiplies a displacement
by $2^{r+e(y)}/3^r$. Thus
$$
 D_n(v)=\sum_{k(y)\le r}2^{-e(y)}
            D_h\big(2^{e(y)}b-y\big).                       \tag{4}
$$
All regroupings involve nonnegative terms.

## 2. Bounding the tree without assuming the maximum

Use $U=1.463$. In proving the depth-$n$ bound, assume that all
entries at strictly smaller depths are at most $U$, true at
depth zero. We first bound $C_n$ alone. Section 3 then closes
the induction. Sections 5 and 6 supply the numerical checks
for this argument.

Retain the vertices with $k\le K$ and $e\le E$. Let $S(r)$ be
their total weight through depth $r$, constant for $r\ge K$.
We will use $(K,E,L)=(60,33,9)$ or $(64,34,10)$.

### Depth above K

A first visit from $y>1$ at depth $k$ has duration $t=k+e$.
The $k$ departing magnitudes $y_i$ are distinct odd numbers at
least three. Multiplying the forward steps gives
$$
 1=\frac{3^k y}{2^t}\prod_{i=1}^k(1-1/(3y_i)),\qquad
 y\le(k+1)2^t3^{-k}.
$$
Indeed the $i$th smallest magnitude is at least $i$, and
$1-1/(3i)\ge i/(i+1)$. The non-loop edge at the root has
$g\ge3$, so $t>k$. For fixed $k,t$ the number of possible
odd $y\ge3$ is at most half the displayed upper bound.
Each has weight $2^{k-t}$. Summing for $t\le6k$ costs at most
$(5/2)k(k+1)(2/3)^k$. The ratio of consecutive bounds is
$(2/3)(k+2)/k<7/10$ for $k\ge61$.

For $t>6k$ multiply by $(5/3)^{t-6k}>1$ and drop all
integrality restrictions. The sum over one gap of
$2^{1-g}(5/3)^g$ is 10. The cost at depth $k$ is at most
$[10(3/5)^6]^k<2^{-k}$. Thus for $a=K+1$ the total weight
at depths above $K$ is bounded by
$$
 T=\tfrac{10}{3}\tfrac52 a(a+1)(2/3)^a+2^{-K}.              \tag{5}
$$

### First crossing of the excess cutoff

At a retained parent of depth below $K$, take every integral
child $w$ for which $e(w)>E$. Sum over these children, with
their full weights, to define
$$
 F_j=\sum_w 2^{-e(w)}D_j(-w).
$$
This counts all descendants exactly $j$ further edges away,
including $w$ for $j=0$. No inverse path from such a $w$ can
return to the root. Excess never decreases, so each omitted
vertex of depth at most $K$ is counted at its first crossing
and at just one $j$.

Let $\overline F_j$ be upper bounds computed for $0\le j\le L$.
For $j\ge L$ keep only the first $L$ further edges, then use
$U$ for the rest. In this step first restrict to the children
with $k(w)+j\le\min(n,K)$. The remaining transfer depth
$j-L$ is strictly less than $n$ because $k(w)\ge1$.
Only after using the induction hypothesis do we extend the sum
of prefix weights to all children. There are at most $K-L$
indices $j=L,\ldots,K-1$. Hence
$$
 0\le C_n-S(n)\le
 \delta=T+\sum_{j=0}^{L-1}\overline F_j+(K-L)U\overline F_L .
                                                               \tag{6}
$$
In each calculation $S(K)+\delta<1.462254<U$.

## 3. The two possible leaders

Fix $n\ge1$ and let $M_n=\max_v D_n(v)$. A maximizing
class is a unit and cannot be 1 modulo 3 by (2). For a
contender 2 modulo 3 other than $-1$, take the exact
$r=v_3(v+1)$ in (4), so $1\le r<n$ and $b$ is a unit.
The vertices $1,3,11$ are all present, with weights
$1,1/4,1/16$. The last two are children of 1 with gaps 3 and 5.

* For $b\equiv1\bmod3$ the root term vanishes. This gives
  $D_n(v)\le(C_r-1)C_h$.
* For $b\equiv2\bmod3$, the root contributes
  $D_h(2b-2)/2$ by (2), and $16b-11\equiv0\bmod3$.
  Thus $D_n(v)\le(C_r-9/16)C_h$.

Here we induct simultaneously on the cap and the location, using
only the earlier maxima $C_h$. Both bounds are strictly below
$C_n$ since $C_r\le U$, $U-9/16<1$ and $C_h<C_n$.
For $n=1$ there is no such contender. This proves uniqueness
of $-1$ and the bound $M_n=C_n<U$ at every depth. Taking
$n$ to infinity in (6) now bounds the entire omitted mass
by $\delta$.

At depth 1 the second class is 1. At depth 2,
$D_2(2)=64/63$, obtained in (1) by repeating the three odd
gaps $1,3,5$ modulo 6, with corresponding terms
$2/3,1/3,0$ before repetition by ratio $1/64$.
Thus $N_n\ge64/63$ for $n\ge2$. The bounds $U/2$ and
$(U-1)U$ exclude residues 1 modulo 3 and the first case
above, respectively.

In the second case, suppose $2b\ne1\bmod 3^h$. Neither
$2b-2$ nor $4b-3$ is $-1$ modulo $3^h$. The terms at 1
and 3 therefore contribute at most $3N_h/4$ together.
The term at 11 is zero. The other terms cost at most
$(U-21/16)U<16/63\le N_n/4$. As $N_h\le N_n$, this
excludes the contender. Only $b=1/2\bmod 3^h$ remains.

## 4. Comparing the surviving family

The surviving classes are $x_r$, $1\le r<n$. Since $v_3(x_r+1)=r$
they are distinct. For $h,r\ge1$ write
$$
 \begin{aligned}
 B(h,r)&=D_{h+r}(x_r)=\tfrac34 C_h+R(h,r),\\
 R(h,r)&=\sum_{\substack{y>3\\ k(y)\le r}}2^{-e(y)}
                       D_h(2^{e(y)-1}-y).                 \tag{7}
 \end{aligned}
$$
This is (4) with $b=1/2$. The vertices at 1 and 3 give
$C_h/2$ and $C_h/4$. For each $h$ the expressions increase
weakly in $r$. For $h>L$ split after $L$ gaps in each reading.
Every continuation costs at most $U$, hence
$$
                     R(h,r)\le U R(L,r).                   \tag{8}
$$

Let $d_h$ be a lower table for $D_h$, with uniform additive
error at most $\epsilon_h$. Write $\widehat R(h,r)$ for
the sum in (7) restricted to retained vertices with $D_h$
replaced by $d_h$. For $h\le L$ set
$$
 \begin{aligned}
 b(h,r)&=\tfrac34 d_h(-1)+\widehat R(h,r),\\
 A_h&=S(K)\epsilon_h+U\delta .
 \end{aligned}
$$
The retained weights total at most $S(K)$ and the other
vertices have total weight at most $\delta$. Consequently
$$
 \begin{aligned}
 R(h,r)&\le \widehat R(h,r)+A_h,\\
 b(h,r)&\le B(h,r)\le b(h,r)+\epsilon_h+A_h .             \tag{9}
 \end{aligned}
$$
For $h>L$ equations (6) and (8) give
$$
 B(h,r)\le \tfrac34(S(h)+\delta)
             +U\big(\widehat R(L,r)+A_L\big).             \tag{10}
$$
The tables below compare lower endpoints with upper endpoints.
They also compare the upper bound for the second value with
$0.754$ times a lower bound for the first. The same
inequalities apply in the limit because the retained sums
stabilize and both leading values are increasing and bounded.

## 5. Certificate by truncating the gaps

Take $K=60$, $E=33$, $L=9$. In (1) keep $g\le48$.
The unrestricted sum of the weights of length $h$ words
with any larger gap is at most $h2^h 2^{-48}<2^{-30}$
for $1\le h\le9$, by the union bound for the original
probabilities. Use $\epsilon_h=2^{-30}$, also valid for
$h=0$. The common denominator in row $h$ is $2^{47h}$.
Each gap contributes the previous numerator times $2^{48-g}$.
For $v\equiv2\bmod 3$ the first argument is $(2v-1)/3$.
Increasing $g$ by two replaces the argument $z$ by $4z+1$.
The corresponding even gaps at $v/2$ use the same list with
half the weights.

At a parent with children, the first omitted child has total
excess 34 or 35. Sum its weight by the residue of its negative
modulo $3^9$, in units $2^{-35}$. The further omitted children
follow $w\mapsto4w-1$ with weights in ratio $1/4$. Thus $F_0$
is $4/3$ times the sum of the first weights. For each $0\le j\le9$
take 16 terms including the first, using $d_j(-w)$.
The discarded part has weight $4^{-16}F_0$, and $D_j\le2^j$
by summing all words. Adding
$F_0(2^{-30}+2^j4^{-16})$ therefore gives $\overline F_j$.

The computation visits 324,900 retained vertices, the deepest
at 36. It gives
$$
 S(60)=12560133795/2^{33},\qquad \delta<0.000062.
$$
The program tests the upper endpoint $S(60)+\delta$ directly.
The bound for $\delta$ rounded up here is not used to round
that endpoint. For the second class the comparisons are
$$
 \begin{aligned}
 \max_{1\le h\le9,\ h\ne3}\sup_r B(h,r)&<1.100452,\\
 \sup_{h>9,\ r\ge1} B(h,r)&<1.100178,\\
 B(3,15)&>1.100576 .
 \end{aligned}
$$
For the first two bounds set $r=60$ in the retained sums and
use $S(h)\le S(60)$ in (10). Thus $h=3$ wins at all $n\ge18$,
where $r=n-3\ge15$. For the uniform ratio on those rows use
the upper endpoint in (9) at $(3,60)$ and the lower bound $S(18)$.

The calculation compares every residue through depth 9.
For $10\le n\le17$ it compares (9) at $(3,n-3)$ against
(9) or (10) at every other $(h,n-h)$ with $1\le h<n$.
The ratio check uses $S(n)$ in those rows. The lower and upper
endpoints at $(3,60)$, divided respectively by $S(60)+\delta$
and $S(60)$, give the interval for the limiting ratio.
The separate tests for $C_\infty$ and $N_\infty$ use these
same bounds before division.

## 6. Certificate by division around the units

Here $K=64$, $E=34$, $L=10$. This calculation also encloses
the whole omitted sibling list, without truncating the gaps.
At a retained parent $y$ of depth below $K$ write $e=e(y)$.
The omitted gaps start at $g\ge E-e+2$, subject to integrality.
Put $g'=g-(E-e+1)$. In (1) with argument $-2^{E-e+1}y$,
the new gap $g'\ge1$ gives exactly the old child with a minus
sign and the same integrality condition. Including the weight
of the parent, the contribution to $F_j$ is
$$
                2^{-E-1}D_{j+1}(-2^{E-e+1}y).               \tag{11}
$$
Parents divisible by three contribute zero. Use upper table
endpoints in (11) through $j=L$, then (6).

For the tables through $h=11$ use integer units $2^{-80}$.
Starting at $x=1$ with lower estimate zero, iterate (2)
from $x$ to $x/2$ modulo $3^h$. Round the halved estimate
down, add the preceding lower row at $(x-1)/3$ if
$x\equiv1\bmod3$, and move to the next residue. The order
of 2 is $2\cdot3^{h-1}$, since $4-1=3$ and cubing a number
congruent to 1 modulo 3 increases the valuation of its
difference from 1 by exactly one. Thus after $82+h$ initial
updates a full period overwrites every unit. Other entries
are zero for $h\ge1$.

In integer units the initial error is at most $2^{80+h}$.
Each step halves the current error and adds at most $1/2$
plus the previous row's uniform error $a_{h-1}$. Hence after
the initial updates and at each later step the error is at most
$1/4+1+2a_{h-1}$. Starting from $a_0=0$, use
$a_h=3(2^h-1)$ and $\epsilon_h=2^{-80}a_h$.

There are 487,438 retained vertices, with
$$
 S(64)=1570026883/1073741824,\qquad \delta<0.000041.
$$
This time replace $S(K)$ by $U$ in $A_h$. In (10) use $S(K)$
in place of $S(h)$ and bound $R(L,r)$ by the upper endpoint
for $B(L,r)$ less $3d_L(-1)/4$. The program compares all
residues through depth 10. At $11\le n\le75$ it compares
$h=3$ with each other $h\le10$. For $n\ge12$ it also uses
(10) at $r=n-11$, the largest eligible $r$ for $h>10$.
At $n=75$ even this last $r$ reaches 64. Thus the comparisons
there cover every later row. For the ratio the denominator
is bounded below by $S(n)$. Using the stabilized endpoints
as in Section 5 gives the same stated intervals.

In particular the early rows from both calculations give
$r=0,1,1,2$ at depths 1 through 4 and $r=n-3$ from depth 5.
Together with the uniform comparisons this proves the claim.
