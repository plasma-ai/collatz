---
name: theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/_proof
desc: |
  Invert the two heads, project each smaller visitor onto an
  integer orbit and count the resulting phases on a translated
  grid. Twelve odd returns and a shift of nineteen steps let
  one escaping orbit supply many shared prefixes.
tags: []
sources: []
created: 2026-12-23T03:00:38Z
updated: 2026-12-23T03:05:21Z
---

***

For [[theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/_index|L14409]],
we use the suffix comparison and restricted merger in
[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_proof|L14403 §§1 and 3]].
Only the lower bound uses the merger and the reciprocal bound of
L6000. The [finite check](evidence/main.py) covers the two short
inverse trees and constants in the branching argument.

## 1. Cutting a visitor at a specified odd count

Write $A=111101110001$, $B=111101101001$. The reference word is
$U=aw$ with $a\in\{A,B\}$ and $w$ a concatenation of $1,110,111010$.
Write $J_i$ for the number of ones before position $i$, using
the departure bits when the argument is a site. Put $l=|w|$,
$t=12+l$, $r=J_l(w)$ and $J_t(U)=8+r$.
For any word $P$ put
$$
 c(P)=\sum_{i:P_i=1}2^i3^{-J_{i+1}(P)},
 \qquad T^{|P|}x=\frac{3^{J_{|P|}(P)}}{2^{|P|}}(x+c(P))
$$
when $x$ realizes $P$. Positions start at zero. A start $n$
realizing $U$ has
$$
 Y=T^{12}n=\frac{6561n+C_a}{4096}>n,\qquad
 (C_A,C_B)=(9137,9521),\qquad
 c(U)=\frac{C_a+4096c(w)}{6561}.
$$
Each prefix of $w$ is allowed in L14403. In particular its
multiplier is at least one and $J_i(w)\ge2i/3$ for $i\le l$,
by parsing into the three blocks. Also $c(w)<5$. Indeed the
shifted offset in L14403 §1 is $c(w)-1+2^l/3^r<4$.
Thus $c(U)<30001/6561<5$.

Assume $3^M\mid n$ with $M\ge1$, and reverse a path from $T^t n$
towards a positive $z<n$. At each reverse step the choices at
a site $x$ are $2x$ and, when integral, $(2x-1)/3$. Call the
second an odd inversion.

### Removing the tail

For any suffix of $w$ and any path of the same length to the
same endpoint, L14403 §1 gives a nonnegative difference $f$
of the suffix odd count minus the other count. If the suffix
starts at $X$ and the other path at $Z$, it gives
$$
                  4Z+1\ge3^f(4X+1).
$$
For the entire word $w$, equality of the counts implies $Z=Y$.
This last conclusion uses the start of the allowed word. We
do not apply it at an arbitrary position inside a run.

During the first $l$ inverse steps the site is therefore at least
$Y$. If $w$ is nonempty, the first bit is one, so a shorter
suffix has fewer than $r$ ones. The $r$th odd inversion can
occur no earlier than step $l$. At step $l$ the site is
$3^fY+D_0$ with $0\le D_0<5\cdot3^f$ by the displayed
inequality and the affine formula. It has $D_0=0$ if $f=0$
and $D_0>0$ otherwise.

After $d$ more inversions of which $i\le f$ are odd, subtract
$2^d3^{f-i}Y$ from the site. The difference is an integer
mapping to $D_0$ in $d$ steps. Indeed adding a multiple
$2^d m$ preserves the $d$ bits and adds $3^i m$ at the end.
Nonpositive integers stay nonpositive under the same signed
formulas. Thus for $f>0$ this difference is positive and at
most $2^d D_0/3^i$. No smaller source occurs before the
$r$th odd inversion. Stopping exactly there gives
$$
          2^dY+z_0,\qquad
 z_0=0\ \text{if }d=0,\qquad 0<z_0<5\cdot2^d
       \ \text{odd if }d>0.                                      \tag{1}
$$
Oddness follows from the final inversion. For the empty tail
start directly at $d=z_0=0$.

### Inverting the head

After $j$ further inverse steps with $8-h$ odd inversions,
write the site as
$$
                 (2^{d+j}3^h n+Z)/4096.
$$
Initially $Z=2^d C_a+4096z_0$. While $h>0$ an even inversion
doubles $Z$ and an odd one changes it to $(2Z-4096)/3$,
decreasing $h$ by one. The numerator must be divisible by
three for the odd inversion, independently of $n$ since $h>0$.
Stop a branch on the first coefficient of $n$ below one
or at $h=0$.

The following pruning test covers arbitrarily many intervening
doublings. If
$$
 d+j+h>12,\qquad (Z+4096)2^h>4096\cdot3^h,                       \tag{2}
$$
then through $h$ further odd inversions the coefficient stays
strictly above one and the constant term positive. In fact odd
inversions multiply the coefficient and the shifted offset
$Z/4096+1$ by $2/3$, and doubling can only help while the
offset is positive. The all-odd lower bounds suffice. This
covers every $d\ge5$ already at the root.

For $0\le d\le4$ take all 76 possibilities in (1) per head.
The [exact recursion](evidence/main.py) checks $Z\ge0$ at
each visited node, strictly for $h>0$, and $Z=0$ whenever
$h=0$ and $d+j=12$. After the stopping and pruning tests it
expands every legal branch. The tree is finite since between
odd inversions repeated doubling eventually gives (2) for a
positive offset.

| Head | Nodes visited | First coefficients below one |
| --- | --- | --- |
| $A$ | 506 | None |
| $B$ | 460 | Only $d=z_0=0$ and two odd inversions |

The exceptional site is $m=(729n+489)/1024=(4Y-5)/9$ on B.
Indeed $1024(4Y-5)=6561n+4401$ is divisible by nine.
Thus $m$ is odd, and $9m+5=4Y$ gives $m\equiv3\pmod4$,
so it reaches $Y$ by two odd steps. Here $n\ge3$,
$n/2<m<n$ and $m\equiv3\pmod9$. Its only predecessors at
positive depths are successive doubles, all above $n$.
Thus the only smaller pair on this branch is exactly
$(m,l+2)=(m,t-10)$, which the statement deletes.

### A further $M$ odd inversions

All remaining smaller visitors must pass the $(8+r)$th odd
inversion. There the duration back from the endpoint is $t+D$
and the site is $2^D n+z_1$ with $D\ge0$. If $D=0$ the offset
vanishes by the tree test, and only doublings can precede $n$.
Hence $D\ge1$. The integer $z_1$ is odd by the final inversion,
nonnegative by the tree, and bounded above by
$2^D c(U)<5\cdot2^D$ by omitting the inverse subtractions.

After $p$ more inversions, $i\le M$ of them odd, the site is
$Rn+b$ where $R=2^{D+p}/3^i$. Subtracting this multiple of
$2^p$ again gives an integer $b$ with $T^p b=z_1$ and
$J_p(b)=i$. Thus
$$
               0<b\le 2^p z_1/3^i<5R .
$$
If $R<1$, then $b\le4$ and $z_1\ge 3^i b/2^p>2^D b\ge2b$.
None of $1,2,3,4$ can reach an **odd** value above twice
itself, as seen from $3,5,8,4,2,1,2$ and the cycle $1,2$.
Consequently the path reaches the $M$th extra odd inversion
before it can reach $z<n$.

At that cut put $H=D+p$. There remain $t+H$ forward steps
with $J_t(n)+M$ odd departures. The earlier part from $z$
has $g=J_s(z)-J_t(n)-M$ odd departures. Its final site is
$v=Rn+b$, with
$$
             R=2^H/3^M>1,\qquad 0<b<5R,\qquad R<(3/2)^g.        \tag{3}
$$
The first bound uses coprimality. The last follows from
$Rn<v+1\le(3/2)^g(z+1)\le(3/2)^g n$.

## 2. Eliminating a shared tail

Set $e=J_H(b)-M$, $D_b=T^H b$ and
$F_H(b)=2^H D_b/3^{J_H(b)}$. Since $v=2^H(n/3^M)+b$,
the site after $H$ steps is $3^e n+D_b$. Let $P$ be the
last $t$ bits on the visitor. Then $J_t(P)=J_t(U)-e$.
Equating the two endpoint formulas gives
$$
          \frac{F_H(b)}R=\frac{D_b}{3^e}
                   =c(U)-3^{-e}c(P).                            \tag{4}
$$
In particular $b\le F_H(b)<5R$. For $e\ge12$ we have
$$
                  0\le3^{-e}c(P)\ll(8/9)^{e/2}.                 \tag{5}
$$
Indeed the first $\lfloor3e/2\rfloor$ positions contribute
at most $2^{3e/2}3^{-e}$. For $i\ge12$, the suffix comparison
applied to the remaining $t-i$ steps gives
$e+J_i(P)\ge J_i(U)\ge2i/3$. Thus the rest costs at most
the geometric tail of $\rho^i$ for $\rho=(8/9)^{1/3}$.
The same geometric estimate on the two original words gives
$$
        c(Bw_B)-c(Aw_A)=\Delta+O(\beta^{-k}),\qquad
        \Delta=384/6561,\qquad \beta=81/64
$$
if $w_A,w_B$ share the first $6k$ bits. The shared positions
after the heads cancel since both heads have eight ones.
For identical tails of any length the error is zero.

Write $\theta=\log_2 3$, $\phi=\{M\theta\}$ and
$j=H-\lfloor M\theta\rfloor$. Put $f=2^{-j}F_H(b)$.
Then $R=2^{j-\phi}$, so the left side of (4) is $2^\phi f$.
If $e\ge K\ge12$ on each side, subtraction yields
$$
             f_B-f_A=\Delta 2^{-\phi}
                       +O((8/9)^{K/2}+\eta),                    \tag{6}
$$
where $\eta=0$ for complete agreement and $\eta=\beta^{-k}$
for a shared prefix. The labels $(j,b)$ may differ.

## 3. Counting exponents

Suppose $R\le W$ on both sides, $W\ge1$. By (3) we need
only $1\le j\le1+\log_2 W$ and $1\le b<5\cdot2^j$, giving
$O(W)$ labels per side. For a fixed label, $H$ increases
strictly with $M$. The product $F_H(b)$ starts at $b$,
is unchanged on even steps and gains a factor
$1+1/(3T^i b)$ at each odd departure $i$.

For a label, first count exponents admitting a witness with
$e<K$. At these dates $T^H b<5\cdot3^K$ by (4). Charge
each such date $H$ to the next odd occurrence $v'$ on the
orbit of $b$, including the current one if odd. The dates
charged to one occurrence are distinct, and their states
have the form $2^a v'<5\cdot3^K$ with distinct $a\ge0$.
There are $O(3^K/v')$ of them. The log product increases by
at least $1/(4v')$ on the odd departure. Except for the last
charged occurrence these increases precede another selected
date with $F_H(b)<5\cdot2^j$. Thus even on a repeating orbit
the count is
$$
           O\left(3^K(1+\ln(5\cdot2^j/b))\right).
$$
The sum of the parentheses over $b$ is $O(2^j)$ by integrating
$1+\ln(1/x)$ on $(0,1]$. The exceptional dates cost
$O(W3^K)$ in total, counting once per side.

For the remaining dates fix both labels. Truncate each $f$
at five, preserving all selected values by (4). Their difference
has total variation at most ten. For $N=q^2$ with $q$ a
convergent denominator of $\theta$, split $[N,2N)$ into $q$
blocks of length $q$. On each, the phases $\phi$ lie within
$1/q$ on the circle of a translated uniform grid, one per
grid point. Indeed the convergent has error below $1/q^2$.
Thus the count in an interval of length $a$ in $[0,1]$ is
$qa+O(1)$, uniformly.

Freeze the difference at the start of each block and enlarge
the tolerance in (6) by the variation on that block. Since
$\Delta 2^{-\phi}$ has derivative bounded away from zero in
magnitude, the permitted phases form an interval of length
at most a constant times the enlarged tolerance. Summing over
blocks and label pairs gives the total bound
$$
           O\left(W3^K+W^2\left(N((8/9)^{K/2}+\eta)+q\right)\right).
                                                                    \tag{7}
$$
The constants are absolute. Each exponent is counted only
for existence, regardless of the number of words it permits.

For complete agreement with $g\le(\log_{3/2} N)/80$ on both
sides, take $W=N^{1/80}$ and $K=\lceil0.9492\log_3 N\rceil$
for large $N$. Since $(9/8)^{9492}>3^{1016}$, the count is
$O(N^{0.9742})$. For a fixed budget $G\ge1$ and agreement on
$6k$ bits take $W=(3/2)^G$ and $K=4k+150$. Then
$(8/9)^{K/2}\le\beta^{-k}$ and $3^{4k}<\beta^{19k}$ for
$k>0$. At $k=\lfloor(\log_\beta N)/40\rfloor$, (7) gives
$O_G(N^{39/40})$.

## 4. Two cuts on one escaping orbit

Assume some positive orbit escapes. Choose an odd site $b$ on it.
The logarithmic correction estimate of
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
at lower cutoff one applies to every prefix by distinctness.
Hence $F_H(b)$ increases weakly to a finite $F(b)>0$. Let
$b'=T^p b$ be the twelfth subsequent odd site, so $J_p(b)=12$.
We will use $b$ for A and $b'$ for B. Choose the clocks
$$
     H=\lfloor M\theta\rfloor+j,\qquad H'=H+19-p,
$$
where $j$ will be fixed. Both are positive eventually. Write
$D=T^H b$, $e=J_H(b)-M$, $V=D/3^e$ and use primes for B.
Then
$$
 D'=T^{19}D,\qquad e'=e+J_{19}(D)-12,\qquad
 V'=S(V+3^{-e}c_{19}),\quad S=3^{12}/2^{19}.
$$
Here $c_{19}$ is $c$ on the nineteen bits from $D$, hence
$0\le c_{19}<2^{19}$. The value
$$
 V_*=\frac{384}{6561(S-1)}
 \quad\text{satisfies}\quad
 6561V_*-9137=6561 S V_*-9521.
$$

Choose $j$ so that $j+\log_2(V_*/F(b))\in[0,1)$. Then
$\xi_M=j+\log_2(V_*/F_H(b))$ decreases weakly to this value
and eventually lies in $[0,1]$, including when the limit is
zero. We have $V=V_*2^{\phi-\xi_M}$. Thus
$|\phi-\xi_M|\le\epsilon=\beta^{-k}/1000$ implies
$|V-V_*|\le\beta^{-k}/100$, since $4<V_*<9/2$ and
$|2^u-1|\le2|u|$ for $|u|\le1$.

On each block of $q$ exponents freeze $\xi_M$ as in §3, now
shrinking the radius by the variation on that block. Clipping
to $[0,1]$ leaves length at least the reduced radius when
positive. The grid estimate and total variation at most one
give at least $\epsilon N-O(q)$ hits. On these hits $V<5$.
If $e<4k+150$ then $D<5\cdot3^{4k+150}$. Since the $H$ are
distinct and $b$ escapes, this discards only $O(3^{4k})$
exponents. Consequently $\gg N^{39/40}$ exponents satisfy
$$
                |V-V_*|\le\beta^{-k}/100,\qquad e\ge4k+150.      \tag{8}
$$
This step needs no convergence rate for the corrected product.

## 5. Branching before separate mergers

Fix one exponent in (8). Starting at $X=n$ and $Y=3^e n+D$,
use A on the first path. In a separate comparison use the
primed quantities and B. At every step write
$Y+1=3^E(X+1)+C$ for the moving sites, $u=C/3^E$.
For reference bit $x$ the other bit is $y=(x+C)\bmod2$ and
$$
          E'=E+y-x,\qquad
          u'=\frac{3^x}{2}\big(u-(1-x)+(1-y)3^{-E}\big).
                                                                    \tag{9}
$$
Here primes in (9) denote a single update. This is the integer
recursion of L14403 §3. As long as $E$ stays nonnegative the
initial relation and the chosen reference bits determine the
offsets and companion bits independently of the lift of $n$.

After the two heads both exponents are at least $e-20$.
Both coordinates differ from
$$
                  u_*=(6561V_*-9137)/4096-1
$$
by at most $2|V-V_*|+10^{13}3^{-e}$. In fact for A the
coordinate is $(6561 V-9137)/4096-1$ plus the affine additive
term of the companion head, increased by one and divided by
$3^E$. That numerator is at most $(3/2)^{12}$ by taking
all odd steps. For B replace $V,9137$ by $V',9521$. Use the
identity for $V_*$, $6561 S/4096<2$ and the bound on $c_{19}$.
The coefficient of $3^{-e}$ is then at most
$(3/2)^{12}3^{20}+2\cdot2^{19}<10^{13}$.

First omit the term involving $3^{-E}$ in (9) and start at
$u_*$. Each of the two allowed six-bit blocks acts affinely,
$$
   111010:\quad u\mapsto\beta u-7/8,\qquad
   110110:\quad u\mapsto\beta u-17/16 .
$$
Their fixed points are $a_0=56/17$ and $4$. With
$r=(u-a_0)/(4-a_0)$ the maps become $\beta r$ and
$\beta r-(\beta-1)$. Keep paths with $1/10\le r\le9/10$
at every block boundary. Put $z=(r-1/10)/(4/5)$,
$d=(\beta-1)/8$ and $w_0(z)=\max(0,z(1-z))$. Then
$$
       w_0(\beta z+d)+w_0(\beta z-9d)\ge(6/5)w_0(z)
                 \qquad (0\le z\le1).                             \tag{10}
$$
The difference is concave on each interval between
$0,17/72,55/72,1$ since at least one summand is active and
$\beta^2>6/5$. The [check](evidence/main.py) evaluates
the four endpoints and puts the initial $r$ in $(2/5,3/5)$.
Thus initially $4w_0(z)>9/10$. Discarded children have zero
weight, and each retained child has weight at most $1/4$.
Iteration gives at least $(9/10)(6/5)^k$ distinct prefixes.

Use each retained sequence on both actual paths. During block
$l$ numbered from one the exponent remains at least $e-20-4l$
since each block has four reference ones. The propagated error
from the omitted terms within that block is at most
$100\cdot3^{-e+20+4l}$, using $6(3/2)^6<100$. At any of the
first $k$ boundaries the total error is therefore bounded by
$$
 \frac2{100}+10^{13}\beta^k3^{-e}
       +100\cdot3^{-e+20+4k}\sum_{i\ge0}(\beta/81)^i<1/25 .
$$
This uses (8) and permits different companion bits on the two
sides. At the last boundary each actual $u$ lies in
$(1/8,399/100)$ and $E\ge130$.

From here work separately. While $u\ge5/4$ append $110$.
During the first 52 blocks $E\ge130-104=26$. One such block
sends $u$ to $(9/8)u-1/2$ plus a number in $[0,10\cdot3^{-26}]$.
Its output exceeds $1/8$. The distance below four grows by a
factor at least $28/25$ since it starts at least $1/100$.
As $(28/25)^{52}>275$, each side reaches $[1/8,5/4)$ within
52 blocks.

Now $Y=3^E X+D_1$ with $D_1=3^E+C-1$ integral and
$9/8\le(D_1+1)/3^E<9/4$. The merger of
[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_index|L14403]]
applies since $E\ge26$. It appends an allowed word, gives
equality and consumes the remaining count difference $E$.
Concatenation preserves the tail rule. For the entire reference
word of length $t$, the count difference from its companion
is the initial $e$ on A and $e'$ on B by (9).

## 6. Positive lifts and the comparison

Both $2^H/3^M$ and $2^{H'}/3^M$ have fixed upper bounds
$2^j$ and $2^{j+19-p}$. Fix an integer $G\ge1$ with
$(3/2)^G$ above both bounds. For each constructed word on A
take $n=3^M u_0$ realizing it and require
$$
                 2^H u_0+b+1\equiv0\pmod{3^G}.
$$
The word fixes one class of $u_0$ modulo $2^t$ by binary
lifting, so there are arbitrarily large solutions. Put
$$
              v=2^H u_0+b,\qquad z=2^G(v+1)/3^G-1.
$$
For large lifts $0<z<n$ by the strict slope inequality.
Its first $G$ departures are odd and reach $v$. The next
$H$ lift the path of $b$ to $3^e n+D$ with $M+e$ odd
departures. The final $t$ reach $T^t n$ with $J_t(n)-e$
odd departures. Thus $s=G+H+t$ and the excess is exactly
$G$. The primed construction on B works independently,
also at excess $G$, and has $s>t$, avoiding the deleted pair.

Every prefix from (10) works at the same exponent with
the same two projected orbits and clocks. This gives the
lower bound on exponents and the multiplicity on that subset.
Together with (7) it proves the claimed order. Since
$0.9742<39/40$, even allowing a new word on each side, the
exponents with a complete common tail at the logarithmic
budget occupy a vanishing fraction of those successes.
