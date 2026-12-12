---
name: theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/routing
title: "An inverse path into a set of residues"
desc: |
  A sumset bound, an entropy gain for binary marks and a
  finite schedule give a path to prescribed residues.
tags: []
sources: []
created: 2026-12-12T11:53:36Z
updated: 2026-12-12T11:53:36Z
---

# An inverse path into a set of residues

[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|..]]

***

A unit is prime to three. Write
$S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers.
An inverse step of valuation $a\ge1$ takes $x$ to
$(2^a x-1)/3$ when integral. The result is positive and odd,
and $S$ recovers $x$. We seek a path from any positive odd
unit $z$ to a unit $u$ in the prescribed classes modulo
$3^{300001}$. For each $y=1,2$ more than $e^{-9.72}3^{300000}$
of the prescribed classes have digit $y$ modulo three.
We require the first inverse step to reach a nonperiodic
point, and the length $s\ge1$ and total valuation $E$ to satisfy
$$
             E<3750000000,\qquad \log_2(u/z)>10s+11.
$$

We work up from the target in blocks, marking classes that can
reach it by inverse steps. First the marked fraction grows past
one half. Then an estimate for the growth of the complementary
sets in the opposite direction forces very few failures at the
top precision. A separate count of paths from a given integer
will reach more classes than can fail.

## 1. Blocks and sumsets

For a block of $r$ steps of total valuation $D$, write
$P=3^{n-1}$ and $Q=3^{r+1}$, where $n$ is the lower precision.
Fix a unit $x_0\bmod Q$ and an output digit $y=1$ or $2$.
For each row of exponents $D>b_0>\cdots>b_{r-2}>0$ put
$$
    H=3^{r-1}+\sum_{j=0}^{r-2}3^j2^{b_j},\qquad
    t=(2^Dx_0-3^ry-H)/Q .
$$
Use integral $t$ only, and let $T$ be their set modulo $P$.
The successive gaps from $D$ through the row to zero take
$x_0+Qv$ to $y+3(2^D v+t)$ by expansion. Every intermediate
denominator divides a power of three by forward substitution
from the start of the row and a power of two by substitution
from the end. Thus it is one. Every intermediate
state is a unit since it admits a further inverse step.

Mark the target classes at the lowest precision. At precision
$n+r$ mark a unit class if this block can take it to a marked
class at precision $n$. The formula works for every positive odd
representative. We use deficits, the negative natural logarithms
of fractions within one unit digit. For upward propagation from
marked higher parts $A$ in $y+3A$ at precision $n$, every slice
$x_0\bmod Q$ at precision $n+r$ has marked higher parts
containing $2^{-D}(A-T)$ modulo $P$. Conversely, for downward
propagation from a digit with failures at $n+r$, take its slice
of largest failure fraction, with failing higher parts $A$.
In each digit at $n$ the failing higher parts contain $2^DA+T$.

In either direction start with a nonempty set. Write $d_0,d_1$
for the old and new digit deficits, taking the slice of smallest
marked fraction in the new digit for the upward comparison.
Use $B=-A$ upward and $B=2^DA$ downward. Choose a nonempty
$B'\subseteq B$ minimizing $g=\ln(|B'+T|/|B'|)$. The sets $T$
will be nonempty by construction. Then
$$
 d_0\ge\ln(P/|B|)\ge d_1+g,\qquad
 |B'+jT|\le e^{jg}|B'|\quad(j\ge1).                         \tag{1}
$$
Indeed $PQ=3^{n+r}$, so each slice has $P$ higher parts.
The chosen $B$ has fraction at least $e^{-d_0}$ and $B+T$
has fraction at most $e^{-d_1}$ by the inclusions and the
choice of slice. For the last inequality add the translates
$B'+c$ for $c$ in any finite set $C$ one at a time. If the
part already covered corresponds to $Z\subseteq B'$, then
$Z+T+c$ is already covered in the same
ordering of $B'+T+c$. The increase there is at most
$|B'+T|-|Z+T|\le e^g(|B'|-|Z|)$ by minimality. Sum and iterate
with $C=(j-1)T$, starting with $0T=\{0\}$.

## 2. Realizing binary marks by inverse rows

Take $n\ge300001$ and an integer $k\ge2$. Set
$$
 \begin{aligned}
 N&=\lceil(1.585n+20)/18\rceil,\qquad m=18N,\\
 h&=1+\lceil1585k/34415\rceil,\qquad
 r=k+h+3,\qquad D=m+4441+4r .
 \end{aligned}
$$
The order of two modulo $3^d$ is $2\cdot3^{d-1}$, since
$v_3(4^{3^i}-1)=i+1$ by successive cubing. In particular the
powers of two run through all units.

Use 36 rows. In descending exponent order their columns are
$1+p$ initializations, $h$ corrections, $k-p$ marking columns
and a termination, where $0\le p\le3$ and $p<k$. We will use
$p=0$ or a fixed amount of padding determined by a grid.
Read positions $19,\ldots,m+18$ in increasing order as $N$
cells of 18 consecutive exponents each. One extra cell is
available at the top. In this order the marking columns have
indices $j=r-3,r-4,\ldots,h+p+1$ in $H$. Each uses consecutive
active cells followed by a filler cell, in disjoint ordered
intervals. There may be no active cells in a column.

Complete the marked positions in a column to six powers in
each unit class modulo nine, with the three lift counts modulo
27 a permutation of $(2,2,2),(3,2,1)$ or $(4,1,1)$. Two marks
per exponent residue modulo 18 fit the first quota. We can
also allow up to five marks per exponent residue modulo six
with at most four per residue modulo 18. Indeed a largest
requirement of four leaves at most one other mark, and three
leaves at most two. For each unused place take the exponent
of the required residue in the filler cell, with repetitions,
by a fixed rule depending only on completed marks. We show
that every such layout can be assigned to the rows.

Start each row at $2^Dx_0-3^ry-3^{r-1}$. Each column updates its
state by $s\mapsto(s-2^b)/3$. In each initialization use a
separate interval of 54 positions just below $D$, highest first.
In each of two groups of 18 rows prescribe the new states modulo
27 to be three copies each of $1,2,4,5,7,8$. Match $s-3s'$ modulo
81 to obtain the desired $s'$ modulo 27. Make these choices
independent of the marks.

After initialization let $\Sigma$ be the state sum, divisible
by 27. Write $r'=r-p$ and index the correction and marking
columns locally by $i=1,\ldots,r'-3$, with power sums $W_i$.
We require
$$
       \Sigma-\sum_{i=1}^{r'-3}3^{i-1}W_i
                          \equiv0\pmod{3^{r'}}.               \tag{2}
$$
For $1\le i\le h$ put $a=m+37$, $a_i=a+36(h-i)$.
Give the first group base exponents $a_i+[0,17]$ and the second
$a_i+[18,35]$. Each may be raised independently by 18. All
positions lie strictly above the marking cells and at most
$m+36h+54$, below initialization since $h\le2+k/20$.
Each group uses every unit residue modulo 27 once, so
$27\mid W_i$. In marking columns $9\mid W_i$, which suffices
for (2) modulo 27 since $i>1$.

Put $M=2^{36}$ and $C=(2^{18}-1)/27=9709$. Raising exponents
changes the sum in (2) by
$$
   27C2^a \sum_{i=1}^h M^{h-i}3^{i-1}v_i,\qquad 0\le v_i<M,
$$
where the binary digits of $v_i$ are the choices to raise.
These digit sums contain an interval of width at least $.99M^h$.
At depth one we have $[0,M-1]$. From $[A,B]$ at depth $j$
we get $[MA+3^j(M-1),MB]$ by matching the last digit modulo
$M$ and dividing by $M$. The loss in normalized width is at most
$1/M+\sum_{j\ge1}(3/M)^j<.01$. Since $\log_2 3<1.585$,
the choice of $h$ gives $.99M^h>3^{k+h}\ge3^{r'-3}$.
Restrict to a single fixed interval of $3^{r'-3}$ consecutive
integers. As $3\nmid C$, these meet every required congruence
after division by 27. The contribution of the correction
columns to the difference of any two sums of translations
has magnitude below
$$
             3^{p+1}27C2^a3^{r'-3}/Q=C2^a.                  \tag{3}
$$

If $S_i$ is the state sum just before column $i$, subtracting
the earlier columns in (2) and dividing by $3^{i-1}$ gives
$$
       S_i-W_i\equiv\sum_{j=i+1}^{r'-3}3^{j-i}W_j
                        \pmod{3^{r'-i+1}} .
$$
Thus $9\mid S_i-W_i$ at every update, since every $W_j$ is
divisible by three. At $i=r'-3$ the sum is empty and the
modulus is 81, so the last division by three leaves a state
sum divisible by 27. Once the assignments below preserve unit
states, match each pending state modulo 27 in positions $1,\ldots,18$.
This makes every $t$ integral, since the terminal coefficient
in $H$ is $3^{r-2}$. The terminal power sum is divisible by 27.

## 3. Assigning the correction columns

Call the residue modulo three the sign. For one input sign
$e\in\{1,2\}$ let $n_i$ count the states of class $e+3i\bmod9$,
with indices modulo three. Suppose $\sum n_i=3d$ and we have
$d$ powers of each of these classes. Give $x_i$ rows of class
$i$ powers of class $i-1$ and the rest class $i+1$, yielding
output signs 1 and 2. Call each such part of a power class an
edge. The quotas $x_{i+1}+n_{i-1}-x_{i-1}=d$ are equivalent,
for $M=\sum x_i$, to
$$
   3x_i=M+n_i-n_{i+1},\qquad
   3(n_i-x_i)=3d-M+n_i-n_{i-1}.
$$
There is one residue of $M$ modulo three for integrality,
since the $n_i$ sum to $3d$. For the two signs together the
sum of the two $M$'s is congruent to minus the state sum after
the update modulo three. Indeed, counting output signs gives
this identity even for formal integral flows with negative
entries. The updated sum is determined by the input and the
prescribed powers.

In each group of 18 maintain nine states of each sign, with
range $\max n_i-\min n_i\le5$. Use $d=3$ and $3\le M\le6$.
Choose the total of the two $M$'s in $\{8,9,10\}$ according to
its residue. Every such total allows all three residues for
the first $M$. Both displayed right sides are at least $-2$,
so the integral flows are nonnegative.

On an edge the next trit above the output sign is $u-v$ plus
a fixed offset modulo three, where $u,v$ are the lift trits
of state and power from modulo nine to modulo 27. Each power
class in the group has all three lifts once. For a split
$1+2$, order two distinct lifts on the pair to give distinct
differences, since at most one order fails. The two triples
of output counts, each centered at its own mean, have combined
squared norm $4/3$. For an unsplit class swap two lifts if all
differences coincide. Its centered counts are zero or a
permutation of $(1,0,-1)$. Adding a constant modulo three to
all power lifts in a class rotates the counts freely.

In each output sign combine the unsplit classes by canceling
opposite cyclic orientations in pairs, then equal orientations
in threes using all three rotations. Two leftovers of the same
orientation can sum to the negative of the unused rotation.
Thus the sum in each sign has squared norm at most two and
can still be rotated as a group. Rotate these groups and the
individual split classes independently and uniformly. One
rotation may be fixed to give one designated row any prescribed
lift in its assigned power class. All other rotated vectors
have mean zero. With $f$ unsplit classes, the expected squared
norm of all six counts centered within their output signs is
at most
$$
             2\min(f,2)+(6-f)4/3\le28/3.
$$
A count outside $[1,5]$ differs from its sign mean by at least
$8/3$. Since the three errors sum to zero, this forces squared
norm at least $32/3$. Choose a rotation assignment avoiding it.

Across both groups the number of outputs of sign 1 lies in
$[16,20]$ and is divisible by three by (2), hence equals 18.
If necessary exchange one surplus row each way to restore nine
of each sign per group. Only one count per sign per group
changes by one, giving range at most five. The combined range
within a sign is at most eight.

For strict decrease to the next correction column only a move
from group one to group two can cause a conflict, by the stride
36. Among the ten rows of the surplus sign in group one choose
a row with exponent at least $a_i+6$, possible since the group
exponents are distinct. In group two next time the first six
base positions cover every power class modulo nine. Even raised
they are at most $a_i-36+18+5+18=a_i+5$. Use the designated
row rule to give the incoming row the corresponding lift.
All other column boundaries outside the correction use disjoint
ordered intervals.

## 4. Assigning the marking columns

Use all 36 rows together. Maintain 18 of each sign with range
at most ten within each sign. Take $d=6$ and $8\le M\le10$
in the flow equations. The two $M$'s can sum to 18 by (2)
and the flow bounds are again at least $-2$ before division.

Let $e$ now be the size of the edge of a power class giving
sign 1. We can achieve these simultaneous upper bounds for
the two ranges of the output counts contributed by this class,
reversing the pairs for $6-e$. A star denotes a triple with
freely rotatable centered counts zero or a permutation of
$(1,0,-1)$.

| $e$ | Range bounds |
|---:|---|
| 0 | $(0,3)$ |
| 1 | $(1,2)$ |
| 2 | $(2,1)$ or $(1,3)$ |
| 3 | $(*,3)$ or $(3,*)$ |

Any five or six row trits contain a triple equal or all
distinct. Give it all three lifts and all three differences,
using $v=-u$ on distinct trits. For a $1+5$ split first give
the single row a most frequent lift, leaving all three lifts
available. This proves the first two lines. For $2+4$ the
long edge may take quotas $2,1,1$. A triple as above leaves
one row. Otherwise the four consist of two equal pairs of
different trits. Omit a different singleton lift on each
pair, ordering the omissions so the omitted differences differ.
Again the output counts are $2,1,1$ in some order. Alternatively
give the short edge two distinct lifts leaving at least two
different lifts for the long edge, possible for each allowed
quota. On either edge swap two different lifts if necessary
to avoid constant differences. For $3+3$ give the designated
edge all lifts and use the unsplit triple argument of Section 3.
Rotating the three lifts on this edge alone preserves its
quotas and leaves the other edge unchanged.

Temporarily count stars as zero. The six sizes $e$ sum to 18.
Take $(e,3-e)$ for $e\le3$ and $(e-3,6-e)$ for $e\ge3$.
If at most three sizes are strictly on either side of three,
choose the second formula exactly three times, giving sums
$(9,9)$. If four exceed three, both others are below three
and at least two sizes equal four. The sums are $(6,12)$.
On two fours replace $(1,2)$ by $(3,1)$, giving $(10,10)$.
Four below three follow by symmetry. Five on one side are
impossible. Ranges are subadditive. Restore stars one at a
time, putting the positive error at a unique minimum if one
exists, otherwise the negative at a unique maximum if present.
For integer counts this keeps range at most the larger of
two and the old range, including the all-equal case. This
proves the invariant and completes the row construction.

## 5. From binary entropy to growth

Write $\mathcal H$ for entropy $-\sum p_i\ln p_i$, with
$0\ln0=0$. Take $X$ uniform on the integers $0\le x<2^m$
with $\pi(x)=2^{19}x\bmod P\in B'$. Put
$\eta=m\ln2-\mathcal H(X)$. Each fiber size differs from
$2^m/P>2^{20}$ by less than one. Hence
$$
         |\eta-\ln(P/|B'|)|<10^{-5}.
$$
Allow a random layout of marking columns, keeping $p$ fixed.
Let $J$ be their total contribution to the 36 values of $H$,
including fillers with their original column indices. Define
$0\le Y<2^m$ by
$$
       Q(Y-X)\equiv-J/2^{19}\pmod{2^m}.
$$
For $G=\mathcal H(Y)-\mathcal H(X)$ we claim
$$
       g\ \ge\ \max\{(G-39)/36,\ (G-.000021)/51\}.            \tag{4}
$$

Fix a reference layout, denoted by a star. Write $w$ for the
sum of the 36 integral translations before reduction modulo
$P$, $W$ for the terminal power sum and $a_*$ for a centered
representative of $J_*/Q$ modulo $2^{m+19}$. In congruences
modulo powers of two division by $Q$ uses its inverse. Then
$$
   w-w_* = -(J-J_*)/Q-\Delta-b,\qquad b=(W-W_*)/27,
$$
where the initializations cancel and $\Delta$ is the change
in the correction contribution to the 36 values of $H$,
divided by $Q$. It vanishes modulo $2^{m+19}$ since $Q$ is
odd and all correction powers are above this precision.
Thus for some integer $c$ we have
$$
    2^{19}(Y-X)-(w-w_*)+a_*=b+2^{m+19}c .
$$
Here $b$ is even and $|b|<36\cdot2^{18}/27$, so $|b/2|<2^{18}$.
Summing $3^j/Q$ over marking indices $j\le r-3$ gives
$0\le J/Q<36\cdot2^{m+36}/54$. Thus by (3)
$$
             |c|<1.5+36\cdot2^{17}/54+C2^{18}<2^{32}.
$$
It follows that $\pi(Y)$ lies in at most $2^{52}$ translates
of $B'+36T$.

To absorb both integers exactly, form the set $U$ of integral
values of
$$
  \frac{81\,2^{i_1}+27\,2^{i_2}+9\,2^{i_3}
                    +3\,2^{i_4}+2^{i_5}-1822}{2187},
  \qquad 0\le i_1<\cdots<i_5\le30 .
$$
Then $5U$ contains $[239707,2563334]\cap\mathbb Z$. Here is
a finite integer check. Enumerate the $\binom{31}5$ tuples
and retain distinct integral quotients. There are 160, with
minimum zero, maximum 615654 and sum 39309347. Start with
$B_0=1$ and take $B_{j+1}$ to be the bitwise OR of $2^uB_j$
over $u\in U$, so bit $i$ records membership of $i$ in
$(j+1)U$. The populations from $B_1$ to $B_5$ are
$160,12266,447347,2028729,2842386$. Shifting $B_5$ right by
239707 and retaining its low 2323628 bits gives
$2^{2323628}-1$.

For a shift $v\in\{1,m+19,m+36\}$ use the five exponents
$v+i_j$ as the lowest five positive exponents in a row.
Their contribution to $H$ is $3^{r-6}2^v(1822+2187u)$.
Changing $u\in U$ changes this by a multiple of $Q$.
A common completion works. Subtract these terms from the
initial state, leaving a unit since $r\ge7$. For the first
$r-7$ exponents use four positions each, in descending
intervals. Of two exponents of the required parity their
powers differ modulo nine, so at least one leaves a unit
after division by three. Match the remaining unit modulo
$3^8$ in 4374 positions above $v+30$, since
$Q/3^{r-7}=3^8$. The highest position required is at most
$m+36+30+4374+4(r-7)<D$.

Each translation is a constant minus $2^v u$. For any
$0\le q<2^{21}$ choose five quotients summing to $2563334-q$.
Their translations sum to a constant plus $2^v q$. Use $v=1$
for $b/2+2^{18}$, and $v=m+19,m+36$ for the low 17 and high
16 bits of $c+2^{32}$. Thus $\pi(Y)$ also lies in a single
translate of $B'+51T$.

For a cover by $J_0$ translates of $B'+tT$, (1) and the fiber
bounds give $G\le\ln J_0+tg+2\cdot10^{-5}$, since entropy
is at most log support size by concavity of the logarithm.
The two covers prove (4).

## 6. Choosing marks from the input bits

We give two lower bounds for $G$ when $\eta\ge z_0>0$.
Read the bits of $X$ from low to high. Bit $i$ corresponds
to exponent $19+i$, starting at $i=0$. Given earlier bits,
let $p_i=(1+x_i)/2$ be the probability of the more likely
bit, breaking ties arbitrarily. Its conditional entropy deficit
is $D_i=d(x_i)$, where
$$
 d(x)=\tfrac12[(1+x)\ln(1+x)+(1-x)\ln(1-x)]
     =\sum_{j\ge1}\frac{x^{2j}}{2j(2j-1)}.
$$
Integrate $d'(x)=\operatorname{atanh}x$ and use continuity
at one. By the chain rule $\sum_i\mathbb E D_i=\eta$.

The past at a bit includes the grid phase, earlier input bits
and earlier auxiliary coins. Use fresh independent randomness
at each bit. The current column index and whether a cell is
active must be known at its start. Fillers depend only on
completed marks. The past therefore determines all preceding
output bits and the carry flip for this one. A mark here adds
one further flip because $3^j/Q$ is odd modulo two. Later
powers cannot affect this bit. The eventual assignment to
rows does not enter $Y$.

The input law given the past is unchanged from conditioning
on the earlier bits alone. Thus $G$ is at least the sum of the
expected conditional entropy gains given these pasts. Indeed
conditioning on the past can only lower the entropy of the
current output bit given earlier output bits, by concavity
of binary entropy. The chain rule follows by taking logarithms
of products of conditional probabilities and averaging.

## 7. Adaptive intervals

Use $p=0$ padding and $0<\tau\le.35$. Define $V_i=D_i/p_i$
on the more likely outcome and zero otherwise, on all bits
including fillers. With $B=\sum_i V_i$ we have
$$
   0\le V_i\le\ln2,\qquad \mathbb E B=\eta,\qquad
                     \operatorname{Var}B\le2\eta.
$$
Indeed let $L_i$ be the logarithm of twice the conditional
probability of the actual outcome. Both $L_i,V_i$ have
conditional mean $D_i$, and $D_i/p_i\le\ln(2p_i)$ because
the other log probability ratio is nonpositive. Subtracting
$V_i$ reduces the separation of the two values of $L_i$.
The conditional variance of $L_i$ is
$(1-x_i^2)\operatorname{atanh}^2x_i\le2d(x_i)$, since the
difference of right and left has derivative
$2x_i\operatorname{atanh}^2x_i$ and vanishes at zero.
Use limits at one. The $L_i-V_i$ are pairwise orthogonal by
conditioning and $\sum L_i=\eta$ pointwise by uniformity
of $X$. This proves the variance bound.

Set $B_*=z_0+\sqrt{z_0+16}$ and $I_i={\bf1}_{\sum_{j<i}V_j<B_*}$.
Then $\sum I_iV_i\le B_*+\ln2$ and
$$
 \begin{aligned}
 \sum_i\mathbb E I_iD_i
 &=\sum_i\mathbb E I_iV_i\ge\mathbb E\min(B,B_*)\\
 &\ge\tfrac12\big(\eta+B_*-\sqrt{(\eta-B_*)^2+2\eta}\big)\\
 &\ge z_0\left(1-\frac1{2\sqrt{z_0+16}}\right).
 \end{aligned}                                                  \tag{5}
$$
The inclusion $I_i$ is known before observing the bit, giving
the first equality. Use Cauchy on $\mathbb E|B-B_*|$ for
the next line. The middle bound increases in $\eta$ since
the radicand exceeds $(\eta-B_*+1)^2$.
Substitute $z_0$ and rationalize.

On the more likely outcome with $I_i=1$ set
$$
 u_i=\ln\frac{1+x_i}{1+(1-\tau)x_i},
 \qquad u_*=-\ln(1-\tau/2).
$$
Otherwise set $u_i=0$. Always $u_i\le u_*$. Count every bit,
including fillers, in the cell weights
$$
 w_c=\max_{e\bmod6}
    \left(\sum_{i\text{ in cell }c,\ i\equiv e\bmod6}u_i^2
                                                   \right)^{1/2},
 \qquad W_c=\sum_{j=1}^c w_j.
$$
With $\gamma=.5-\tau$, on a charged bit
$$
 u_i\le\frac{\tau x_i}{1+(1-\tau)x_i}
       \le\frac{\tau\sqrt{V_i}}{1+\gamma\sqrt{V_i}}.
$$
Indeed $d(x)\ge x^2/2$, so $\sqrt{V_i}\ge x_i/\sqrt{1+x_i}$,
and $\sqrt{1+x_i}\le1+x_i/2$. The increasing functions
$v/(1+\gamma\sqrt v)^2$ and
$\sqrt v/(1+\gamma\sqrt{v/3})$ are concave by differentiation.
Apply Jensen first to the three entries of a maximizing residue,
bounding their total $I_iV_i$ by that of the cell, then to
the cells. This gives
$$
 W_{N-1}\le
 \frac{\tau\sqrt{(N-1)(B_*+\ln2)}}
      {1+\gamma\sqrt{(B_*+\ln2)/(3(N-1))}}.                   \tag{6}
$$

Put $t=\sqrt3\,u_*$ and take $L\ge2t$ and $K=(k-1)L$
between the right side of (6) and $(N-1)t$. Use the clock
$$
       C_c=\max\{W_c,K-(N-1-c)t\},\qquad 0\le c\le N-1 .
$$
It goes from zero to $K$ with increments in $[w_c,t]$
since both arguments do. Choose a uniform phase in $(0,L]$
independent of $X$. Close a column after cell $c$ if
$(C_{c-1},C_c]$ contains the phase modulo $L$. Use the next
cell as filler. There are $k-1$ crossings and none consecutive.
Close the last column after cell $N$ with filler $N+1$, even
if cell $N$ was a filler and the last column is empty. Thus
all decisions needed at the start of a cell use only the past.

At every active bit draw a Poisson count of mean $u_i$, even
if capacity has run out. Let $A_i$ indicate that the bit is
active and earlier active counts in its column sum to at
most four in its residue modulo six and at most three in
its residue modulo 18. Mark when $A_i=1$ and the count is
positive. This respects both quotas. Given the past with
$A_iI_i=1$, the probability of a mark is
$p_i(1-e^{-u_i})=\tau x_i/2$, using $u_i$ for the more likely
outcome. The absolute bias is multiplied by $1-\tau$ before
the known flip. The series for $d$ therefore gives
$$
          G\ge\tau(2-\tau)\sum_i\mathbb E[D_i I_i A_i].
$$

Only now condition on all of $X$. The clock is fixed and the
phase remains uniform. In cell $c$ let $v\in[0,L)$ be the
distance from the last phase level to $C_{c-1}$, allowing
negative levels. It is uniform. If $v\ge t$ the cell is active,
since a crossing in the preceding cell would give $v<t$.
Earlier active cells in this column have total clock increments
at most $v$, including before the first crossing. By the
triangle inequality their three accumulated means in the
three lifts of the tested residue modulo six have Euclidean
norm at most $v$. Earlier bits in this cell add at most
$2u_*$ to other lifts and nothing to the tested lift.

Conditional on $X$ and the phase the counts are independent.
Their sums are Poisson with the summed means, by multiplying
the generating functions $\exp(u_i(z-1))$. Increase an
untested lift mean to bring the total to
$s=\sqrt3 v+2u_*$, which can only lower eligibility by adding
an independent Poisson count. At total at most four the only
further exclusion is four in the tested lift, of mean at most
$v$. Thus eligibility has probability at least
$$
 e^{-s}\left(\sum_{j=0}^4\frac{s^j}{j!}-\frac{v^4}{24}\right)
 \ge F'(s),\qquad
 F(s)=\frac{44}9-e^{-s}\sum_{j=0}^4(44/9-j)\frac{s^j}{j!},
$$
using $v^4\le s^4/9$. Integrate from $v=t$ to $L$. Since
$D_i I_i$ depends only on $X$, (5) yields
$$
 \begin{aligned}
 G&\ge\beta z_0\left(1-\frac1{2\sqrt{z_0+16}}\right),\\
 \beta&=\frac{\tau(2-\tau)}{\sqrt3 L}
              \big[F(\sqrt3 L+2u_*)-F(5u_*)\big].
 \end{aligned}                                                  \tag{7}
$$

## 8. Fixed intervals

Here $N>\ell$ since $n\ge300001$ and $\ell\le33$ in the
schedule below. Choose $\ell$ active cells followed by one
filler cell with a uniform phase modulo $\ell+1$. Use
$k=2+\lceil N/(\ell+1)\rceil$. Keep each interval whose active
cells meet the $N$ cells, clipping at the ends and putting
its filler immediately after the last retained active cell.
A leading filler with no retained interval contributes nothing.
There are between $\lfloor N/(\ell+1)\rfloor$ and
$\lceil N/(\ell+1)\rceil+1$ such columns. Use the difference
from $k$ as padding $p$ in Section 2. In each column allow two
marks in each exponent residue modulo 18, with one trial per
active cell in that residue. Complete to $(2,2,2)$ in each
power class.

A trial with success probability $b$ while capacity remains
can gain the fraction $1-(1-b)^\alpha$ of the conditional
deficit, where $\alpha=107/20$. Indeed, if the less likely bit
has probability $q$, on a success mark the more likely bit,
thinning independently to raise the smaller probability to
$\min(1/2,q+b(1-q))$ before the carry flip. We use
$$
        (1-q)\ln((1-q)/q)\ge\alpha d(1-2q)
                      \qquad(0<q\le1/2).
$$
With $x=1-2q$ the difference is
$$
  (1+(1-\alpha)x)\operatorname{atanh}x
                         -(\alpha/2)\ln(1-x^2).
$$
Its derivative is $1/(1-x)-(\alpha-1)\operatorname{atanh}x$,
so it is concave then convex with break at $1-2/\alpha$.
At $.78$ the value exceeds $.006$ and the derivative lies
between $-.002$ and zero. The tangent is positive throughout
the convex interval, and the chord from zero suffices on the
concave interval. These and subsequent logarithmic bounds use
$$
 \ln y=2\sum_{j=0}^{100}\frac{t^{2j+1}}{2j+1}+R,\qquad
 t=\frac{y-1}{y+1},\qquad |R|\le
                  \frac{2|t|^{203}}{203(1-t^2)}.
$$
Until equalization the derivative of the remaining deficit
in $b$ is therefore at most $-\alpha/(1-b)$ times that
deficit. Integration gives the asserted gain, including
$q=0$ by continuity.

Count every success against capacity, even if unused. At clipped
ranks include dummy trials. The capacity process is independent
of $X$. For $j$ remaining trials and $a$ remaining places let
$V(j,a)$ be the maximum expected sum of gain fractions in one
residue, zero if either argument is zero. With
$v=V(j-1,a)$ and $w=V(j-1,a-1)$, maximize
$1-(1-b)^\alpha+(1-b)v+bw$ over $0\le b\le1$. The maximizer
has $1-b=((v-w)/\alpha)^{1/(\alpha-1)}$, giving
$$
       V(j,a)=1+w+(\alpha-1)((v-w)/\alpha)^{107/87}.          \tag{8}
$$
Indeed $0\le v-w\le\alpha$ by induction. The maximization
is increasing in both arguments and commutes with adding a
common constant, so it preserves these difference bounds.
For the first difference use $w=0$ and the value $\alpha$
at $v=\alpha$.

Use a maximizing probability at every trial. Each position
has uniform rank under the phase, including the filler rank.
Thus the average conditional gain in Section 6 is at least
$\eta V(\ell,2)/(\ell+1)$ by independence of capacities
from the input. Choose a fixed phase attaining at least
this average. This fixes $p$ before applying (4) and gives
$$
                 G\ge\beta z_0,\qquad
                 \beta=V(\ell,2)/(\ell+1).                    \tag{9}
$$

## 9. The finite schedule

Store a threshold $d$ on the deficit, starting at
$n=300001,d=9.72$. Build blocks in order of increasing precision
throughout. First use row 1 unconditionally until $d\le.678$
for upward propagation of marks. At this junction reset
$d=.678$. Use the first applicable row until $d\ge.177n$ for
downward propagation of failures. Rows 1 through 5 use (7),
the rest (9). The last column gives lower bounds on $\beta$
scaled by $10^5$.

| Row | Condition | $100\tau$ | $100L$ | $\ell$ | $10^5\beta_0$ |
|---:|---|---:|---:|---:|---:|
| 1 | $d/n<.018,\ d<6$ | 35 | 330 | | 35040 |
| 2 | $d/n<.018,\ d<40$ | 30 | 350 | | 31006 |
| 3 | $d/n<.018,\ d<400$ | 25 | 375 | | 26314 |
| 4 | $d/n<.018,\ d<3000$ | 30 | 350 | | 31006 |
| 5 | $d/n<.018$ | 20 | 400 | | 21359 |
| 6 | $d/n<.029$ | | | 33 | 24208 |
| 7 | $d/n<.045$ | | | 27 | 28066 |
| 8 | $d/n<.072$ | | | 22 | 32367 |
| 9 | $d/n<.110$ | | | 18 | 36886 |
| 10 | otherwise | | | 14 | 42842 |

Here are rational checks of the coefficients. Write $P_4(s)$
for the polynomial in $44/9-F(s)=e^{-s}P_4(s)$ and $E_j$
for the degree $j$ Taylor polynomial of $\exp$ at zero.
Round $\sqrt3$ and $\sum_{i=1}^{30}(\tau/2)^i/i$ down to
20 decimals, obtaining $\rho,u$. The log series tail is at
most $(\tau/2)^{31}/(31(1-\tau/2))<2\cdot10^{-25}$.
Put $x=5(u+2\cdot10^{-20})$, $y=\rho L+2u$. By monotonicity
of $F$ and the signed Taylor remainders a lower bound is
$$
 \frac{\tau(2-\tau)}{(\rho+10^{-20})L}
    \left[E_{33}(-x)P_4(x)-P_4(y)/E_{60}(y)\right].
$$
For $\tau=.35,.30,.25,.20$ the floors after multiplying by
$10^{15}$ are respectively $350400102272856$,
$310070168600651$, $263148385760130$, $213590714621563$.

For (8) use scale $S_0=10^{12}$, $A=\alpha S_0$,
$B=(\alpha-1)S_0$. With $v,w$ now the scaled preceding
values take $S_0+w+j$, where $j$ is the largest nonnegative
integer with $j^{87}A^{107}\le B^{87}(v-w)^{107}$. Differences
stay in $[0,A]$ and monotonicity makes this a lower bound.
For $\ell=33,27,22,18,14$ the resulting scaled values at
capacity two are $8230966595283$, $7858653415930$,
$7444608124191$, $7008443249457$, $6426394662668$.
Division by $\ell+1$ gives the required bounds.

Write $\lfloor\cdot\rfloor_8,\lceil\cdot\rceil_8$ for rounding
down and up to multiples of $10^{-8}$. Use
$z_0=\lfloor.99d\rfloor_8-.0001$ on the upward part and
$z_0=d-.0001$ on the downward part. For an adaptive row take
$$
 \begin{aligned}
 b&=d+\lceil\sqrt{d+16}\rceil_8+.7,\\
 k&=1+\left\lceil
   \frac{\tau\lceil\sqrt{(N-1)b}\rceil_8}
   {L(1+(.5-\tau)\lfloor\sqrt{d/(3(N-1))}\rfloor_8)}
                    \right\rceil,\\
 G_0&=\left\lfloor\beta_0z_0
     \left(1-\frac1{2\lfloor\sqrt{z_0+16}\rfloor_8}\right)
                                                     \right\rfloor_8.
 \end{aligned}
$$
Since $d\le B_*+\ln2\le b$ (upward $d\le9.72$), this $k$
covers (6). For a fixed row use $k=2+\lceil N/(\ell+1)\rceil$
and $G_0=\lfloor\beta_0z_0\rfloor_8$. In both cases set
$$
     g_0=\left\lfloor\max\{(G_0-39)/36,\
                      (G_0-.000021)/51\}\right\rfloor_8 .
$$
Increase $n$ by $r$ and the accumulated cost by $D$ from
Section 2. Replace $d$ by $d-g_0$ upward or $d+g_0$ downward.

The following integer checks use the displayed recurrences,
restarting only the block count at the junction. For instance
to round $\sqrt{x}$ down at eight decimals take the largest
integer $j$ with $j^2\le10^{16}x$ and divide by $10^8$,
and use the opposite inequality and smallest $j\ge0$ to
round up. In all rows $k\ge43$, $z_0>0$ and $g_0>0$.
Upward $g_0/d<.00615$. In adaptive rows the maximum of
$(k-1)L/(\tau(N-1))$ is $18690/44483<\sqrt3/2$, so
$K\le(N-1)t$ by $u_*\ge\tau/2$. Also $L\ge2t$.

| Through | Blocks | $n$ | Cost | $10^8d$ |
|---|---:|---:|---:|---:|
| Upward | 441 | 326090 | 221504167 | 67679205 |
| 1 | 361 | 346996 | 415412812 | 602128340 |
| 2 | 704 | 375413 | 612497235 | 4008230917 |
| 3 | 1172 | 454744 | 917283461 | 40153448614 |
| 4 | 1451 | 639711 | 1153389160 | 301440723193 |
| 5 | 1766 | 1012298 | 1551850671 | 1822506622125 |
| 6 | 1887 | 1405394 | 1783438204 | 4080518441365 |
| 7 | 1986 | 1946227 | 2046279867 | 8786509608711 |
| 8 | 2081 | 2845906 | 2406102410 | 20547601208625 |
| 9 | 2160 | 4170808 | 2844735657 | 45960560413842 |
| 10 | 2244 | 6975940 | 3580214997 | 124139279786477 |

To verify propagation, (1) gives $d_0-d_1\ge g$ and
$\eta\ge d_1-10^{-5}$. Upward, if $d_0\le d$ but
$d_1>d-g_0$, then $d_1>.99d$ and hence $\eta\ge z_0$.
This forces $G\ge G_0$ and $g\ge g_0$, a contradiction.
Downward, if $d_0\le d+g_0$ at higher precision but $d_1>d$
at lower precision, again $\eta\ge z_0$ gives a contradiction.
Here $d$ is always the threshold before building the block.

Consequently at $n_*=6975940$ every unit digit has failure
fraction below $e^{-.177n_*}$. Otherwise apply the downward
comparisons in reverse block order. They give failure fraction
at least $e^{-.678}$ at the junction, where the upward part
gives marked fraction at least $e^{-.678}$. This is impossible
since $.678<\ln2$.

## 10. Reaching a marked class from any unit

First construct probabilities for integral unit steps
$y_a=(2^av-1)/3$ from every positive odd unit $v$, with
$1\le a\le20$. Put $P_0=3^{11}$, $C=10^7$ and $p=.98$.
We need a function $f$ on unit residues modulo $P_0$ with
$148050\le f\le C$ and
$$
  \Pr(a\mid v)\le p,\qquad
  \Pr(a\mid v)\le (3/2^a)^{21/25}f(y_a)/f(v).                 \tag{10}
$$
Here is an integer certificate. Use weights
$w_a=\lfloor C(3/2^a)^{21/25}\rfloor$, computed by comparing
25th powers. In order they are
$$
 \begin{gathered}
 14057777,\ 7853286,\ 4387188,\ 2450874,\ 1369165,\\
 764875,\ 427292,\ 238704,\ 133350,\ 74495,\\
 41616,\ 23248,\ 12987,\ 7255,\ 4053,\\
 2264,\ 1264,\ 706,\ 394,\ 220 .
 \end{gathered}
$$
Set $f_0=C$ on units and keep all functions zero on nonunits.
For each unit $u\bmod P_0$ use its three lifts $v\bmod3P_0$.
At each lift take the sum $S$ and maximum $H$ of
$w_a f_j(y_a\bmod P_0)$ over even $a$ if $v\equiv1\bmod3$
and odd $a$ otherwise. Take
$$
   g_j(u)=\min_{v\equiv u\bmod P_0}
           \lfloor\min(S,50(S-H))/C\rfloor,\qquad
   f_{j+1}(u)=\left\lfloor
              \frac{C g_j(u)}{\max_b g_j(b)}\right\rfloor .
$$
On the unit residues iteration gives
$$
 \begin{aligned}
  \sum f_{55}&=160268025773,& \sum g_{55}&=161242329213,\\
  \min f_{55}&=148050,& \min(g_{55}-f_{55})&=901 .
 \end{aligned}
$$
Use $f=f_{55}$. Divide the summands by $Cf(v)$. Their sum
is at least one, with at least $.02$ outside the largest.
Capping each at $.98$ leaves sum at least one even if several
hit the cap. Normalize to obtain (10).

Write $\theta=\log_2 3$, so $1.58496250072<\theta<1.58496250073$
by the log series of Section 8. Put
$$
 M=\lfloor(n_*-1)\theta\rfloor=11056601,\qquad
 R=9M,\qquad L=M-1088.
$$
Start at any positive odd unit $v$ and use (10) successively.
With $S_j=\sum_{i=1}^j(a_i-\theta)$ the value at step $j$ is
$$
               2^{S_j}v-\frac13\sum_{i=1}^j2^{S_j-S_i}.
$$
At fixed $j$ the endpoint determines the path by forward
iteration. A first crossing of $S_j$ below $-1024$ requires
$j>1700$ and overshoots by less than one. For each $j$ there
is thus at most one possible total valuation. Each summand
is at most one, giving at most $j+1$ integer endpoints.
The probability of this lower crossing is at most
$$
      \sum_{j>1700}(j+1)p^j=87550p^{1701}<.001 .
$$

Paths confined to $[-1024,L)$ through step $R$ number at most
$20R(1+R2^{M-64})<2^{M-4}$, counting integer endpoints per
total and using $R<2^{27}$. By convexity the sum of powers
$1.1$ of the conditional probabilities at any step is at most
$$
 p^{1.1}+(1-p)^{1.1}<.97803+.01353<.9916<2^{-.012}.
$$
Indeed shifting mass toward the larger of two atoms until one
reaches its bound only increases the sum. The numerical bounds
follow by tenth and 250th powers. Successive conditioning gives
a bound $2^{-.012R}$ on the sum of powers $1.1$ of all path
probabilities at step $R$. By Hölder the confined paths have
mass at most $2^{(.1(M-4)-.012R)/1.1}<.001$.

Thus with probability above $.998$ the sums $S_j$ first reach
or exceed $L$ by step $R$ without a prior lower crossing.
Group these stopped paths by length, total valuation and
output digit. There are at most $42R$
groups since $L\le S_j<L+20$. In each group the endpoints
lie in an interval of length at most $R2^{M-44}<3^{n_*}$,
so are distinct modulo $3^{n_*}$. Each stopped path has
probability at most $(C/148050)2^{-.84L}$ by telescoping
(10). Some group therefore contains at least
$$
       \frac{.998\cdot148050}{42RC}2^{.84L}
                         >3^{n_*-1}e^{-.177n_*}
$$
classes in one unit digit. Indeed the prefactor exceeds
$2^{-39}$ and by Section 8 the natural logs of the two sides
are respectively above $6436900$ and below $6429200$.
A class in this group is marked by Section 9. Reaching it
uses at most $R$ steps of total valuation below
$L+20+R\theta<15.3M$.

## 11. The first predecessor and total cost

From $z$ first use two inverse steps with valuations $37-a,a$.
Exactly two $1\le a\le36$ satisfy
$2^a\equiv2^{37}z-12\bmod27$ by the order of two. Both give
$(2^{37}z-2^a-3)/9\equiv1\bmod3$ after the two steps.
The immediate predecessors $(2^{37-a}z-1)/3$ are integral
and distinct. At most one can be periodic, since a cycle
containing $z$ has a unique predecessor of $z$ on it. Choose
the other. From the resulting two-step endpoint use Section 10
and then the blocks in decreasing order of precision. This
ends at a unit $u$ in the target.

The block lengths telescope in precision, so
$$
 \begin{aligned}
  1\le s&\le 2+9M+n_*-300001=106185350,\\
  3580214997&<E<37+15.3M+3580214997
                       =3749381029.3<3750000000 .
 \end{aligned}
$$
At any integral step $2^ax\ge4$, so
$(2^ax-1)/3\ge2^{a-2}x$. Multiplication gives
$\log_2(u/z)\ge E-2s>10s+11$ as required.
