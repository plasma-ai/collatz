---
name: theory/models_computation/tao_power_rate/L14353_terminal_loss_at_different_depths/_proof
desc: |
  Transfer inverse cost words by their terminal trits. Two
  successive steps at negative integers bound one side of
  the comparison. A path from zero forces the last cost at
  a deeper level, and a positive lift realizes both tests.
tags: []
sources: []
created: 2026-12-23T00:42:58Z
updated: 2026-12-23T00:45:06Z
---

# theory/models_computation/tao_power_rate/L14353_terminal_loss_at_different_depths/_proof

***

For [[theory/models_computation/tao_power_rate/L14353_terminal_loss_at_different_depths/_index|L14353]]
we use the map and inverse table from
[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof|section 1 of the proof of L14189]].
We first compare all incoming paths at a fixed terminal through
their affine offsets. This allows us to calculate at dyadic
rationals and transfer the comparisons to positive paths.

## 1. Offsets and the last parent

Keep $K,G,r,L_d$ as on the card. For integers $d\ge1$ put
$$
 f_d(x)=\frac{3x+L_d}{2^d},\qquad
 P_d(y)=\frac{2^dy-L_d}{3},\qquad
 c_d=3L_d+3-2^d=
 \begin{cases}
    2 & d\text{ even},\\
    2-2^{d-1} & d\text{ odd}.
 \end{cases}
$$
At $y\in K$ every integral parent $P_d(y)$ belongs to $K$ and
maps to $y$ at cost $d$. The full inverse table is
$$
 \begin{array}{c|ccc}
 y\bmod3 &0&1&2\\ \hline
 d\bmod6 &1,0&2,5&3,4
 \end{array}                                                   \tag{4}
$$
by reduction modulo three. We may use (4) at any dyadic rational
$y$, requiring only that $P_d(y)$ be dyadic. Congruences of
dyadics use the inverse of the denominator modulo powers of
three. Formal words at such targets require no sign condition.

For a word of length $h$ and total cost $H$ from $x$ to $y$,
its offset is $r(y)-3^h2^{-H}r(x)$. Since
$2^d r(y)=3r(P_d(y))+c_d$, appending a cost $d$ sends an
offset $u$ to $(c_d+3u)/2^d$. Thus the offset depends only
on the word. Its maximum over all incoming words satisfies
$$
 \Phi_0(y)=0,\qquad
 \Phi_h(y)=\max_d\frac{c_d+3\Phi_{h-1}(P_d(y))}{2^d}
 \quad(h\ge1),                                                 \tag{5}
$$
using precisely the costs in (4). Put $\lambda=3/2$. Inductively,
$$
             \frac18\le\Phi_h(y)\le\lambda^h-1\quad(h\ge1).
$$
Indeed the costs $1,2,4$ in the three columns give at least
$1/8$. Every $c_d/2^d\le1/2$ gives the upper bound together
with $3/2^d\le\lambda$. At fixed $h$ the upper estimate
$(2+3(\lambda^{h-1}-1))/2^d$ tends to zero as $d$ grows,
so a finite comparison attains the maximum.

If two targets agree modulo $3^h$, their costs at the first
inverse step agree and corresponding parents agree modulo
$3^{h-1}$. By induction the same words occur and the same words
maximize (5). In particular at a lift $Y\in K$ every word is
realized by a positive path and $F_h(Y)=r(Y)-\Phi_h(Y)$.

For $Y=P_d(B)$ we have $64Y-7=P_{d+6}(B)$ since
$L_{d+6}=64L_d+21$. Put $R_h(y)=\Phi_h(y)-r(y)$. The test
$$
 R_h(64y-7)>64R_h(y)
 \quad\Longleftrightarrow\quad
 \Phi_h(64y-7)>64\Phi_h(y)+42                                \tag{6}
$$
uses $r(64y-7)=64r(y)+42$. The right side transfers to every
$Y\in K$ congruent to $y$ modulo $3^h$. There it is precisely
(1). Appending the two last edges gives
$$
 F_{h+1}(B)\le\frac{3}{2^{d+6}} F_h(64Y-7)
                 <\frac{3}{2^d}F_h(Y),
$$
as required for (2).

## 2. Bounds at negative integers

The recursion for $R_h$ reads
$$
 R_0(y)=1-3y,\qquad R_h(y)=\max_d\frac{3}{2^d}R_{h-1}(P_d(y)).
$$
For a negative integer $a$ put $s(a)=1-3a$. Each allowed parent
is a negative integer and one step has ratio
$$
 \frac{3s(P_d(a))}{2^d s(a)}=1+\frac{c_d}{2^d s(a)}.
$$
For $a\le-3$ this is at most $21/20$ since $s(a)\ge10$.
At $a=-1$ the largest $c_d/2^d$ is $1/8$ by (4). At $a=-2$
only $d=2$ exceeds the bound $21/20$, giving $15/14$ and
parent $-3$. Hence two consecutive ratios have product at most
$(21/20)(15/14)=9/8$. For $j\ge0$ this gives
$$
 R_j(a)\le C_j s(a),\qquad
 C_j=(9/8)^{\lfloor j/2\rfloor}(15/14)^{j\bmod2}.              \tag{7}
$$

Suppose $0<y<1/8$ and $2^m y$ is integral. An allowed reverse
step removes at least one remaining factor of two from the
denominator. A one keeps a positive value in $(0,1/8)$, while
any $d\ge2$ makes it negative since $L_d/2^d\ge1/8$.
Negative values stay negative. Every ancestor at depth $m$ is
therefore a negative integer, since the interval contains no
integer. Splitting the recursion there and applying (7) gives
$$
 R_{m+j}(y)\le C_jR_m(y)\le C_j(\lambda^m-3y)<C_j\lambda^m.    \tag{8}
$$

## 3. A defeating class inside every ternary class

Fix $a\bmod3^k$. Starting at $64a-7$, read $k$ inverse costs
using the current residue modulo three at each step. At the
start of a group choose $2$ for residue one and $3$ for residue
two, ending the group. For residue zero read a one and proceed
as follows.

- After $1$ choose $1,5,3$ for residues $0,1,2$ respectively.
  End the group unless the choice was one.
- After $11$ choose $6,5,3$ respectively. End the group unless
  the choice was three.
- After $113$ choose $6,5,3$ respectively and end the group.

Stop after $k$ letters even inside a group. Each step is allowed
by (4). To evaluate a group $d_1\ldots d_l$ forward use
$f_{d_1}\circ\cdots\circ f_{d_l}$. Here are upper bounds on its
output on $[0,1)$, obtained by evaluating at one.
$$
 \begin{array}{c|ccccccc}
 \text{group}&2&3&15&13&116&115&113d\ (d=6,5,3)\\ \hline
 \text{bound}&1&1/2&3/8&3/4&27/32&9/16&45/64
 \end{array}
$$
The maps are increasing with nonnegative constant term.
Thus each complete group preserves $[0,1)$. A final unfinished
group $1,11$ or $113$ is applied to zero, giving $0,0$ or
$9/32$. Each group, complete or unfinished, costs at most
three times its length.

Let $H\le3k$ be the total cost. Run the whole word forward
from zero, obtaining $0\le z<1$ with $2^H z$ integral.
Replacing the deepest dyadic parent by zero changes the output
by a dyadic multiple of $3^k$ since the slope is $3^k/2^H$.
Thus $z\equiv64a-7\bmod3^k$. This includes the empty word
for $k=0$. Set
$$
 y=(z+7)/64,\qquad m=H+6,\qquad j=2(H-k+6),\qquad n=m+j.
$$
Then $0<y<1/8$, $2^m y$ is integral, $y\equiv a\bmod3^k$
and $k\le n=3H-2k+18\le7k+18$. At zero one may prepend
ones at no change of value. Using this word for $z$ and (8)
for $y$ yields
$$
 \frac{R_n(z)}{\lambda^n}\ge2^{k-H}
       =64\cdot2^{-j/2}>\frac{64R_n(y)}{\lambda^n}.
$$
By (6) the refinement $Y\equiv y\bmod3^n$ works. Imposing
$Y\equiv1\bmod4$ as well gives infinitely many positive lifts
in $K$.

## 4. A loss at depth 21

Take $y_0=7/64$. At zero the all-one word attains
$R_h(0)=\lambda^h$ by the upper bound in section 1.
Using (8) with $m=6$ and $j=15$ gives
$$
 \frac{64R_{21}(y_0)}{\lambda^{21}}
 <64\cdot2^{-7}\frac57=\frac5{14}<1
     =\frac{R_{21}(64y_0-7)}{\lambda^{21}}.                  \tag{9}
$$
To prescribe deeper digits without changing this comparison,
read the following costs backwards from $y_0$.
$$
                     (2,1,2,2,3),(1,2)^8 .
$$
The first five parents are $-3/16,-1/8,-1/2,-1,-3$, and
each subsequent pair sends $-3$ to $-2$ and back to $-3$.
The 21 costs sum to 34. Replace the deepest input $-3$ by zero,
run forward and append a cost one. The two last values are
$$
 y_*=\frac7{64}+\frac{3^{22}}{2^{34}},\qquad
 b_*=\frac32 y_*=\frac{\nu}{2^{35}},\qquad
 \nu=3^{23}+21\cdot2^{28}.                                   \tag{10}
$$
In particular $y_*\equiv y_0\bmod3^{21}$. We have a word from
zero to $b_*$ of length 22 and cost 35 ending in one.

## 5. The last cost at every depth at least 70

Fix $h\ge70$. We show that **every** maximizing word at $b_*$
ends in one. Prepending ones at zero to the word in (10) gives
$$
                     R_h(b_*)/\lambda^h\ge2^{-13}.            \tag{11}
$$
Every ancestor 35 steps back is integral. A positive integer
has only positive integral parents, so it contributes a negative
value to $R_h$. Through any negative integer at this cut, each
further reverse ratio in section 2 is at most $9/8$. Its
contribution divided by $\lambda^h$ is therefore at most
$$
 \left(\frac34\right)^{h-35}
       \frac{R_{35}(b_*)}{\lambda^{35}}
 \le\left(\frac34\right)^{h-35}<2^{-14},
$$
since $(3/4)^5<1/4$. Every maximizing path thus passes through
zero. Replace its earlier part by ones at zero, preserving the
maximum and the last cost.

Remove the initial ones there. The remaining forward word
$d_1,\ldots,d_l$ begins with $d_1\ge2$. Its total cost is
exactly 35. Indeed the first numerator $L_{d_1}$ is odd,
and each later numerator is three times the preceding one
plus a multiple of the preceding denominator, which is even.
The final denominator is thus the full power of two in (10).
The normalized value in (11) for this word with its padding
is $2^{l-35}$, so $l\ge22$. With $H_i=d_1+\cdots+d_i$ and
$H_0=0$ we have
$$
              \nu=\sum_{i=1}^l 3^{l-i}2^{H_{i-1}}L_{d_i}.      \tag{12}
$$
All summands are nonnegative. Since $\nu<4\cdot3^{22}$, the
first term excludes $l\ge25$. For $l=23,24$ it forces
$L_{d_1}=1$, hence $d_1=2$ or $3$.

**Length 23.** All terms after the first in (12) are divisible
by four. But $3^{22}\not\equiv\nu\equiv3^{23}\bmod4$.

**Length 24.** The first term leaves $21\cdot2^{28}$.
Since $b_*\equiv0\bmod3$, a last cost $d\ne1$ must be
$6+6i$ or $7+6i$ for some $i\ge0$. Its contribution is
$2^{35-d}L_d\ge21\cdot2^{28}$, with equality only at $d=7$.
Indeed $L_6=L_7=21$ and $L_{d+6}=64L_d+21$ strictly increases
$L_d/2^d$ along each progression. Equality would force all
22 middle costs to be one. Then the total would be 31 or 32,
contrary to 35.

**Length 22.** Any such word has the same slope and the same
value at zero as the word in (10). Take one positive $B>b_*$
in $K$ with $B\equiv b_*\bmod3^{22}$, for instance by also
imposing $B\equiv1\bmod4$. Both words lift to actual paths to
$B$ with the same positive source $2^{35}(B-b_*)/3^{22}$.
The projected map and its cost are deterministic. Thus the
two words agree, and the last cost is one.

## 6. Positive targets realizing both comparisons

Fix $M\ge70$. Choose arbitrarily large integers $j\ge0$ with
$$
             64^j\equiv(9b_*-1)/8\pmod{3^{M+2}}.
$$
The right side is one modulo nine. Since $v_3(64-1)=2$,
successive cubing gives $v_3(64^{3^i}-1)=2+i$ by the
binomial theorem. Thus $64$ has order $3^M$ modulo $3^{M+2}$,
exhausting all classes equal to one modulo nine.

Now put
$$
 B=\frac{8\cdot64^j+1}{9}=P_{6j+2}(1),\qquad
 Y=\frac{2B}{3}=P_1(B).
$$
The first parent is integral, belongs to $K$ and has $GB=1$.
By construction $B\equiv b_*\bmod3^M$, in particular $3\mid B$,
so the second parent is also in $K$. It satisfies
$Y\equiv y_*\bmod3^{M-1}$. Hence (9) and (6) give (1) at
depth 21. At each $70\le h\le M$, the entire depth-$h$ word
comparison at $B$ agrees with the one at $b_*$. Section 5
therefore forces the last parent $Y$. A best path must minimize
at $Y$ before paying that last cost, and each such minimum
gives the same price at $B$. This proves (3) with $n=h-1$.

Finally, for each actual step $x\to y$ of cost $d$,
$$
 \frac{3r(x)}{2^d}=r(y)-\frac{c_d}{2^d}
        \ge r(y)-\frac12\ge\frac34 r(y).
$$
The last inequality is strict for $y>1$. Multiplying along
a path of length $h+1$ to one through $B>1$ therefore gives
a price strictly above $(3/4)^{h+1}r(1)$. Staying at one at
cost two per step attains this smaller price.
