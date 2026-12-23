---
name: theory/g2_divergence/L14443_synchronized_arrivals_on_periodic_tails/_proof
desc: |
  Locate first meetings on a periodic tail and count inverse
  words by their odd positions. Removing initial odd departures
  gives the degree. On escape a uniform product bound places
  every visitor inside the cutoff.
tags: []
sources: []
created: 2026-12-23T03:07:23Z
updated: 2026-12-23T03:07:23Z
---

# theory/g2_divergence/L14443_synchronized_arrivals_on_periodic_tails/_proof

***

We prove [[theory/g2_divergence/L14443_synchronized_arrivals_on_periodic_tails/_index|the counting laws of L14443]]
using the shortcut identities and elementary counting. Use the
notation of the statement throughout.

## 1. Two identities and the ordinary cycle

For the odd positions $0\le i_1<\cdots<i_j<t$ on the path from
$y$ to $z=T^t y$, expanding the steps gives
$$
 2^t z=3^j y+D,\qquad D=\sum_{b=1}^j 3^{j-b}2^{i_b}.          \tag{3}
$$
Conversely any integral solution $y$ for a given positive $z$ and
these positions realizes the word. A wrong branch first introduces
an odd numerator over two, and each later branch increases the
power of two in the reduced denominator. The endpoint could not
be integral. The input must be positive since $T$ extended by the
same parity rules preserves the nonpositive integers.

Multiplying the actual step ratios gives
$$
 2^t T^t y=3^{J_t(y)} y U_t(y),\qquad
 U_t(y)=\prod_{\substack{0\le i<t\\T^i y\ \mathrm{odd}}}
                              (1+1/(3T^i y)).              \tag{4}
$$
In particular $2^s\le x4^{J_s(x)}$ and $2J_s(x)>aq-1$.
The first date $t$ with $J_t(x)=q$ is at most $s$.
Here $T^t x\equiv2\bmod3$ by its last step. The unit
$2^t T^t x$ meets $x$ with deficit $q$ at $t$. Both equalities
persist through $s$, so $W_q$ exists. There are at most $2^s$
members of $D_q$ by (3).

For an input reaching one let $c_y=t-2J_t(y)$ at a visit to one.
Each further lap adds two steps and one odd departure, so $c_y$
is well defined. By (4),
$$
 \frac{y}{2^{c_y}}=
 \prod_{\substack{0\le i<t\\T^i y\ \mathrm{odd}}}
                         \frac{4}{3+1/T^i y}\ge1 .
$$
Suppose $x$ reaches one. Eventually $b=2q+c_x$ is a visit to
one with $q$ odd departures and $b\le s$ since
$c_x\le\lfloor\log_2 x\rfloor$. Thus $2^b\in D_q$. Continuing
any common path to one gives $c_y=b$ for every $y\in V_q$. Thus $2^b$ is
also the unrestricted minimum. If $y$ is not a power of two,
the last odd site before its first visit to one is at least
five, since three leads to five. Its
factor alone is at least $5/4$. Thus $W_q=2^b$ and $N_q=1$.

## 2. First meetings and scaling on any periodic tail

Suppose $x$ is eventually periodic. Put $\lambda=2^{P/K}$.
Every cycle has at least one odd departure. Multiplication
around the lap gives $\lambda$ as the geometric mean of
$3+1/v$ over the odd sites $v$. Thus $3<\lambda\le4$, with
equality at four only on the ordinary cycle.
Let $U_q^*$ be the least unit in $V_q$, allowing all common
dates. The halving witness from section 1 gives
$U_q^*\ll_x\lambda^q$, since $2^t T^t x/\lambda^{J_t(x)}$
is eventually positive and periodic.

For $y\in V_q$ take its first meeting $t$ with $x$. The deficit
there is already $q$. For large $q$ we have $t\ge q$ strictly
past the entry of $x$ on the cycle. Then $y$ first enters the
cycle at $t$, since otherwise the two predecessors would agree
by injectivity on the cycle. Its sites before $t$ are distinct.
Writing $j=J_t(y)$ and using (4),
$$
 y=\frac{2^t T^t x}{\lambda^{J_t(x)}}\,
        \frac{\lambda^q(\lambda/3)^j}{U_t(y)},\qquad
 U_t(y)\le\prod_{b=1}^j(1+1/(3(2b-1)))\ll (1+j)^{1/6}.
$$
The product bound follows by summing the reciprocals of the first
$j$ odd numbers. Thus for any fixed $A>0$, the restriction
$y\le A\lambda^q$ bounds $j$ in terms of $x,A$ alone, since
$\lambda/3>1$. It follows from $J_t(x)=q+j$ that
$t=(P/K)q+O_{x,A}(1)$. In particular the first meeting
of a least unit has this form. So does every first meeting below
$C2^{nP}$ at $q=p+nK$ for fixed $p,C$, as $2^{nP}=\lambda^{q-p}$.
All these visitors have therefore met by $3q+\lfloor\log_2 x\rfloor$
eventually, and by $2q+\lfloor\log_2 x\rfloor$ when $P/K<2$.
The deficit is unchanged after meeting.

Adding $P$ initial halvings and comparing at a sufficiently late
date on the periodic tail gives
$$
               2^P V_q=V_{q+K}\cap 2^P\mathbb N .           \tag{5}
$$
Indeed $T^{t+P}x=T^t x$ and $J_{t+P}(x)=J_t(x)+K$ there.
For the reverse inclusion remove the same $P$ halvings after
extending the meeting to such a date.

The order of two modulo $3^b$ is $2\cdot3^{b-1}$ for $b\ge1$.
This follows from $4-1=3$ since cubing a number congruent to one
modulo three increases the valuation of its difference from one
by exactly one. In (3) for $U_q^*$, set $i_{j+1}=t$. If
$i_b+2\cdot3^b<i_{b+1}$, move $i_b$ right by $2\cdot3^b$.
The resulting increase in $D$ is divisible by $3^{j+1}$, giving
a smaller positive unit by (3). This is impossible. Since $j$
is bounded, all odd positions lie a bounded distance from $t$.
Thus $2^P\mid U_q^*$ eventually, including when $j=0$.
Equation (5) now gives $U_{q+K}^*=2^P U_q^*$ eventually.

For each $b\ge0$ the sets in the union defining $B_b$ are nested
by (5). Their minima stabilize to $w_b$, so $w_{b+K}=2^P w_b$.
In particular $U^*_{p+nK}=2^{nP}w_p$ eventually. This also gives
$W_{p+nK}=2^{nP}w_p$ by the deadline argument and, for the
shorter deadline on the ordinary cycle, section 1.

## 3. Exact count on a phase

Fix $p$ and any real $C>0$. Put $q=p+nK$. We count first meetings
below $C2^{nP}$. By section 2 only finitely many pairs $(j,t_0)$
occur with $t=nP+t_0$. Use all pairs in the resulting bounded
ranges. For each pair $J_t(x)=q+j$ is either always true or always
false for large $n$, and $z=T^t x$ and the last branch of $x$
are then fixed. Keep the pairs passing the odd count test.

For such a pair, (3) must be integral and the last branch must
differ from that of $x$. This is exactly the first meeting test,
since equal last branches into the same endpoint force equal
predecessors, and an earlier meeting persists. Hence each start
is counted once. For $j=0$ there is only the all-even word, with
eventually constant contribution. Otherwise set $d_b=t-i_b$.
The count for this pair is exactly the number of tuples with
$t\ge d_1>\cdots>d_j\ge1$ satisfying the last branch test,
integrality and
$$
         \sum_{b=1}^j3^{j-b}2^{-d_b}>z-3^j C2^{-t_0}.          \tag{6}
$$
The last branch is odd exactly when $d_j=1$. Integrality is
$D\equiv2^t z\bmod3^j$, determined by the residues of $t,d_b$
modulo $L=2\cdot3^j$. This period also decides the extra unit
condition $D\not\equiv 2^t z\bmod 3^{j+1}$ when required.

On all positive tuples, failure of (6) is upward closed in each
coordinate. There are finitely many minimal failures, since any
infinite list of distinct tuples has a coordinatewise nondecreasing
subsequence by successive extraction in each coordinate. Each
failure dominates a minimal one by descent. Fix an integer $M>1$
exceeding every coordinate of these minimal tuples. The truncated
distances $\min(d_b,M)$ decide (6), including equality, as well
as the last branch.

Fix $n$ modulo $L$, all distances below $M$, and the residues of
the others modulo $L$. Discard choices failing any test. If there
are $k>0$ remaining distances at least $M$, write them in increasing
order as $M+a_i+L u_i$, $0\le a_i<L$. Here $u_1\ge0$ and
$u_{i+1}\ge u_i+[a_{i+1}\le a_i]$, where brackets denote indicators.
Subtracting the cumulative forced increments gives a weakly
increasing list from zero through
$$
 U=\left\lfloor\frac{t-M-a_k}{L}\right\rfloor
                 -\sum_{i=1}^{k-1}[a_{i+1}\le a_i].
$$
The contribution is exactly $\binom{U+k}{k}$ for large $n$,
with $U$ affine on this residue class. For $k=0$ it is one.
Summing these contributions and taking a common multiple of
the finitely many periods proves eventual quasipolynomiality
for both counts.

## 4. Degree and leading coefficient

For any $y\in V_q$ put $i=v_2(y)$ and
$$
                  F(y)=3y+2^i=2^{i+1}T^{i+1}y .
$$
This unit reaches the same site as $y$ after $i+1$ steps with one
fewer odd departure. Extending both meetings gives $F(y)\in V_{q+1}$.
Its valuation at two is the date of the next odd departure of $y$.
Iterating, $F^l$ replaces the first $l$ odd departures by halvings.
For $l\ge1$ and a unit $Z\in V_{q+l}$, all preimages under $F^l$
are given by
$$
 \begin{gathered}
 0\le i_1<\cdots<i_l<v_2(Z),\qquad
 D=\sum_{b=1}^l 3^{l-b}2^{i_b}\equiv Z\pmod{3^l},\\
                         y=(Z-D)/3^l .
 \end{gathered}                                             \tag{7}
$$
Indeed (3) at $i_l+1$ with endpoint $Z/2^{i_l+1}$ gives the
specified word and ensures positivity. This also proves $y\in V_q$.
Different tuples give different starts by their first $l$ odd
positions, and $Z$ is determined by $y$.

For $l\ge0$ put $\tau_l=3^{-l}w_{p+l}$. We have
$$
 \tau_{l+1}>\tau_l,\qquad
 \tau_{l+K}=(2^P/3^K)\tau_l .
$$
For strictness take the least unit $Z=2^{nP}w_{p+l+1}$ at level
$q+l+1$ for large $n$. Write $Z=2^v u$ with $u$ odd. Choose
$1\le g\le6$ with $2^g u\equiv4$ or $7\bmod9$, possible by the
order of two. Since $v=nP+O(1)$, (7) with one position $v-g$
gives a unit at level $q+l$ strictly below $Z/3$.
The scaling follows from section 2 and shows $\tau_l\to\infty$.

For each fixed $b\ge0$ and $A<w_{b+1}/3$, only finitely many
members of the scaled union defining $B_b$, even with the
unit restriction dropped, are at most $A$. Otherwise take distinct such
points $2^{-nP}y$ with $n$ increasing by nesting. Section 2
bounds $j$ and $t-nP$ for their first meetings. Formula (3)
gives only finitely many scaled values when $j=0$ or when the
first odd position satisfies $i_1\ge nP-O(1)$. Thus along a
subsequence $i_1-nP\to-\infty$. But then
$$
 w_{b+1}\le 2^{-nP}F(y)=3\cdot2^{-nP}y+2^{i_1-nP}
                  \le3A+o(1),
$$
a contradiction. Taking $b=p$ proves stabilization of both
counts for $C<\tau_1$ by nesting. For $C\ge\tau_1$ there is
a largest $r\ge1$ with $\tau_r\le C$. Since
$3^r C<w_{p+r+1}/3$, the same argument proves $h$ finite
and gives a positive gap from $3^r C$ to all larger
elements of $B_{p+r}$ by taking $A$ slightly larger than $3^r C$.
Also $w_{p+r}\le3^r C$, so $h\ge1$.

For each of these $h$ points $b$, take $Z=2^{nP}b\in V_{q+r}$
for all sufficiently large $n$. Every tuple in (7) for $l=r$
gives $y<C2^{nP}$, **including** when $b=3^r C$, since $D>0$.
For $v=v_2(Z)=nP+O(1)$ and $L=2\cdot3^r$, each prescribed
tuple of residues of the positions modulo $L$ occurs
$$
                  \frac{v^r}{L^r r!}+O_r(v^{r-1})
$$
times before imposing the congruence. Choose $r$ distinct full
periods in order. Sharing a period or using a partial period costs
only $O_r(v^{r-1})$ tuples. For each first $r-1$ residues the last
power must have one specified unit value modulo $3^r$. Exactly
three residues of the last position modulo $L$ give that value.
They give the three different lifts modulo $3^{r+1}$, of which
exactly two yield $D\not\equiv Z\bmod 3^{r+1}$. Thus the
fraction allowed is $1/(2\cdot3^{r-1})$ for the full count
and $2/3$ of that for units. This gives the terms in (1).

For the remaining starts below the cutoff, those with $j<r$
give $O_{x,C}(n^{r-1})$ words by section 2. For $j\ge r$ take
$Z=F^r(y)$. If $2^{-nP}Z>3^r C$, the positive gap just proved
forces $D=Z-3^r y\gg_{x,C} 2^{nP}$ in (7). Thus $i_r\ge nP-O_{x,C}(1)$.
All odd positions from the $r$th to the $j$th have boundedly many
choices since $t=nP+O_{x,C}(1)$. This again gives $O_{x,C}(n^{r-1})$
possibilities. Formula (1) with this error holds along the whole
phase, fixing the leading coefficient on every refinement.

## 5. Two applications of the cutoff law

At $C=\tau_r$ the only scaled unit counted by $h$ is the
minimum. In particular the cutoff $3^r y<W_{q+r}$ gives
(1) with $h=1$ on every phase by the stabilized minima.
Replacing $Pn$ by $Pq/K$ changes the expression by
$O_{x,r}(q^{r-1})$ since $p$ is bounded.

For $x=1$, section 1 gives $U^*_q=4^q$ for every
$q\ge1$, so $w_b=4^b$ and $\tau_r=(4/3)^r$. This proves
the example on the card. At $s=2q$ the endpoint is one
and $J_s(1)=q$, so a visitor must use only halvings and
must be $4^q$.

For an extra cycle take $C=6w_p/5$. Section 2 identifies the
strict cutoff at either deadline with the one defining $N_q$.
The odd part of any least unit is at least $31$. Indeed all
smaller odd units reach one along the chains of successive
odd sites
$$
 25,19,29,11,17,13,5,1\qquad 7,11\qquad 23,35,53,5 .
$$
Applying $F$ to a least unit gives
$U^*_{q+1}\le(3+1/31)U^*_q$. Hence
$\tau_{l+1}\le(94/93)\tau_l$ by the stabilized minima, so
$\tau_{17}\le(94/93)^{17}w_p<C$ by
$5\cdot94^{17}<6\cdot93^{17}$. This yields $r\ge17$.

## 6. All synchronized arrivals on escape

Suppose $x$ escapes. We first give the uniform product estimate
of [[theory/g2_divergence/L14002_counts_at_one_fixed_start/_proof|L14002, section 1]]
in the form needed here. On any escaping path $T^l$ is injective
on its sites since the path has no repeats. Among its sites
$y\le2^l$ with $J_l(y)\le3l/5$, (3) gives
$T^l y\le2\cdot3^{3l/5}$ by bounding each $2^{i_b}$ by $2^l$.
Each parity word of length $l$ occurs at most once among the
integers from one through $2^l$. Indeed, common parities divide
the difference by two at each step up to odd factors, forcing
divisibility by $2^l$. Weighting a word by $(3/2)^{J_l}$ thus
bounds the number with $J_l>3l/5$ by
$$
  \frac{\sum_{j=0}^l\binom{l}{j}(3/2)^j}{(3/2)^{3l/5}}
            =\left(\frac{5/2}{(3/2)^{3/5}}\right)^l .
$$
Both exponential bases are less than two by taking fifth powers.
Summing reciprocals on dyadic intervals shows that the sum over
sites above $R$ tends uniformly to zero as $R\to\infty$. Hence
$U_\infty(y)$ in (4) exists and is finite on escape, and its
factors from sites above $R$ have product tending uniformly to one.

Write $H(y)=yU_\infty(y)$. Continuing any meeting in $V_q$ gives
$H(y)=3^q H(x)$ by (4). A fixed site can occur at only one date
among all such paths over all $q$. Two different dates would
produce a repeated site on $x$ by following the common future
past both meetings. Only finitely many starts reach a given site
at that date, and each has a unique deficit. Therefore for large
$q$ all these paths avoid any prescribed finite set. We conclude
uniformly over $V_q$ that
$$
                 y=(1+o(1))3^q H(x),\qquad y\le3^q H(x).
$$
In particular all members of $D_q$ are below $6W_q/5$ eventually,
and the upper bound in (2) follows.

## 7. Many units before the shorter deadline

By (4), $2^s\le3^{J_s(x)}H(x)$, so
$J_s(x)\ge2q/\log_2 3-O_x(1)>5q/4$ eventually since $3^5<2^8$.
For a single $1\le k\le q/4$ take the first $t$ with
$J_t(x)=q+k$. Then $q+k\le t\le s$ and $z=T^t x$ is a unit.

Starting backwards at $z$, from each unit $v$ choose a positive
length $g$ with $2^g v\equiv4$ or $7\bmod9$. The predecessor
$(2^g v-1)/3$ is an odd positive unit. Its path uses one odd
step followed by $g-1$ halvings. The two allowed residues of
$g$ modulo six differ by two or four. In increasing order the
two lengths in $1,\ldots,6$ are therefore at most four and six.
Number the choices at each step by increasing length. The costs
$g-1$ in order are bounded above by the list
$$
                  3+6j,\ 5+6j\qquad(j=0,1,\ldots).
$$
Any $k$ choices with total listed cost at most $q$ have actual
total length $G\le q+k\le t$. Multiply the resulting odd start
by $2^{t-G}$ to pad with initial halvings. It reaches $z$ at $t$
with $k$ odd departures, giving a unit in $D_q$. Its odd positions
and final distance to $t$ recover the lengths and hence all choice
indices, so the construction is injective.

Let $\rho\in(0,1)$ solve $\rho^3+\rho^5+\rho^6=1$. Give each
listed cost $d$ probability $\rho^d$. These sum to one and have
finite variance. Their mean is
$$
 \mu=\frac{3\rho^3+5\rho^5}{\rho^3+\rho^5}
                       +\frac{6\rho^6}{1-\rho^6}>4 ,
$$
using $\rho>3/4$. For small fixed $\epsilon>0$ take
$k=\lfloor q/(\mu+\epsilon)\rfloor$. By Chebyshev's inequality
at least half the mass of $k$ independent choices eventually has
total cost in $[(\mu-\epsilon)k,(\mu+\epsilon)k]$. Each such
string has mass at most $\rho^{(\mu-\epsilon)k}$ and cost at most
$q$. Letting $\epsilon$ decrease to zero gives lower limit at
least $-\log_2\rho$ for the binary log of the unit count divided
by $q$. Substitution in the defining equation gives
$3/4<\rho<98/125$, and $2^7 98^{20}<125^{20}$. Hence
$-\log_2\rho>7/20$, proving (2).
