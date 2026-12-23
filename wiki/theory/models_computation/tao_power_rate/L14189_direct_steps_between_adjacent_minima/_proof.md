---
name: theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof
desc: |
  Project the odd sources onto retained representatives. Two
  comparisons with actual paths restrict the changes of minimizer.
  A potential on residues then bounds the number of direct steps
  on each interval, including both endpoints of a lap.
tags: []
sources: []
created: 2026-12-22T21:33:09Z
updated: 2026-12-22T21:37:20Z
---

# theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof

***

For [[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_index|L14189]]
we use the labels, attainment and limits of
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828, sections on labels and attainment]].
The aim is to bound the shortcut label gain on an interval in terms
of its length and the number of adjacent minima related by $S$.
We first change coordinates so that a direct step has only three
possible costs. The [[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence/_index|finite comparisons]]
in sections 3 through 7 use only integer and rational arithmetic.

## 1. Change of coordinates

Use the notation of the statement. Give every odd source $w$ in
the component the level and shortcut label of the unit $Sw$ less
$(1,g(w))$. Define
$$
 K=\{2^a v:a\in\mathbb Z_{\ge0},\ v>0\text{ odd},
                        \quad(-1)^{a+(v-1)/2}=1\}.
$$
For $z=2^a v$ the condition is $3^{a+1}v\equiv3\bmod4$.
Thus the retained odds in
[[theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_proof|L13850, sections 1 and 2]]
are exactly $2z-1$ with $z\in K$. Write $A(w)=4w+1$.
By that partition every odd source is uniquely
$A^b(2^{c+1}z-1)$ with $z\in K$, $b\ge0$, $c=0,1$. It meets
$2z-1$ at equal odd depth with $2b+c$ more shortcuts. Indeed
$A$ adds two shortcuts to the first return and the index-one
lift $2(2z-1)+1$ uses one extra shortcut by the meeting in
L13850 (2). Going back from that meeting, the representative
$2z-1$ has the same level and a shortcut label larger by $2b+c$.
Use its labels for $z$. The two paths need not merge on the
first return.

Put $R(z)=3z-1$, $e_z=v_2(R(z))$ and $P(z)=S(2z-1)$.
On $K$, $e_z=0$ for even $z$ and $e_z=1$ for odd $z$, since
odd members are $1\bmod4$. Hence $P(z)=2^{-e_z}R(z)$.
If $z$ has labels $(i,h)$, the unit $P(z)$ has labels
$(i+1,h+1+e_z)$. Its phase is $2/3$ times
$2^h R(z)/3^i$, the projected phase.

Every minimizing unit is represented. For $u\equiv1\bmod3$,
$z=(2u+1)/3$ is $1\bmod4$ and $P(z)=u$. For
$u\equiv2\bmod3$, $z=(u+1)/3$ is even and $S(2z-1)=u$.
If $z\notin K$, then $z/2\in K$. In that case $2z-1$ is the
first lift of $z-1$. Give $2z-1$ labels $(i,h)$, so $z-1$ has
labels $(i,h+1)$. Both outputs are units at level $i+1$.
Their phases satisfy
$$
 Q(S(z-1))=\frac{2^{h+1}}{3^{i+1}}\,2R(z/2)
           <\frac{2^{h+1}}{3^{i+1}}\,R(z)=Q(u)
$$
since $2R(z/2)=3z-2<3z-1$. This is impossible at a minimum.
The two residue classes force the respective formulas for $z$.
Thus the projected choices $z_i$ minimizing $2^hR(z)/3^i$ are
unique, their phases increase strictly, and with labels $h_i$
they satisfy
$$
 P(z_i)=x_{i+1},\qquad
 \widehat h_{i+1}=h_i+1+e_{z_i}.                              \tag{1}
$$

For $x\in K$ let $Gx=y$ when $2y-1$ is the retained representative
of $P(x)$. The cost $d$ of this actual step is the gap from
$2x-1$ plus the lift index discarded at $P(x)$. It is the
increase of the projected label. Substitution gives
$$
 2^d y=3x+L_d,\qquad L_d=(4^{\lfloor d/2\rfloor}-1)/3,
 \qquad 2^d R(y)=3R(x)+c_d,
$$
where $c_d=2$ for even $d$ and $c_d=2-2^{d-1}$ for odd $d$.

Indeed, even $x$ gives gap one and $y=3x/2\in K$ with $d=1$.
Odd $x$ gives gap two. If $P(x)=A^b(2^{c+1}y-1)$, then
$d=2+2b+c$ and substitution of
$A^b(w)=4^b w+(4^b-1)/3$ into $3x-1=2P(x)$ gives the formula.
Conversely for $y\in K$ any integral parent $x=(2^d y-L_d)/3$,
$d\ge1$, is positive since $L_d<2^d$. It gives this step.
For $d=1$, multiplying by $2/3$ changes the parity of the
valuation and interchanges the odd parts modulo four, preserving
the defining sign of $K$. For $d\ge2$, $L_d\equiv1\bmod4$
gives $x\equiv1\bmod4$ and $P(x)$ is precisely the lift of
$2y-1$ of index $d-2$. Reducing the parent formula modulo three
gives the complete table
$$
\begin{array}{c|ccc}
 y\bmod3&0&1&2\\ \hline
 d\bmod6&1,0&2,5&3,4\\
 \text{best cost}&1&2&4
\end{array}                                                   \tag{2}
$$
since $L_d\bmod3$ repeats every six costs.

## 2. Comparing the choices

A step of $G$ will be called an actual step. If it goes from
$x$ to $y$ with cost $d$, then each label pair $(i,h)$ of $x$
gives $(i+1,h+d)$ at $y$. Conversely a lift of $y$ gives one
of $x$ by subtracting $(1,d)$, since the odd sources meet as
in section 1. This holds for every periodic lift.

We use two consequences of minimality separately.

* Every actual path of $k$ steps from a chosen site minimizes
  $2^{-H}R(x)$ over actual paths of that length to its endpoint,
  each with its own start $x$ and total cost $H$. A cheaper path
  lifts back from the same endpoint label to beat the choice.
* Following any actual path from a choice gives a candidate at
  its ending level with its actual cost added to the initial label.
  It can be compared there even when intervening choices changed
  source.

For the first comparison one maximizes the offset
$R(y)-3^k2^{-H}R(x)$ at a fixed endpoint $y$. At one step this
is $c_d/2^d$, uniquely maximized by the last row of (2). The
three winning offsets are $1/2$, $1/2$ and $1/8$ respectively.
Indeed odd costs from three onward give negative offsets and
the even offsets decrease with cost. Appending cost $d$ takes
an offset $B$ to $(3B+c_d)/2^d$. Thus at every endpoint and
every positive length an offset of at least $1/8$ is available
by taking these best parents successively backwards.

In particular the actual cost out of any chosen site is $1,2$ or
$4$, even just before a change of source. Cost four at a choice
is equivalent to $x\equiv9\bmod16$.
In fact an odd choice can use four only when $16\mid 3x+5$,
and there the cost-two candidate $(3x+1)/4$ is $3\bmod4$.

Let $x=z_i$, $y=z_{i+1}$ be adjacent projected choices and
$\ell=h_{i+1}-h_i$. Write $d(x)$ for the actual cost from $x$.
Multiply the adjacent comparison
[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_proof|L13829 (3)]]
for $P(x),P(y)$ by $2^{e_x}$. Using (1) gives
$$
             0<2^\ell R(y)-3R(x)\le c_{d(x)}=2^{e_x}.          \tag{3}
$$
Here $c_{d(x)}=2^{e_x}$ because $d(x)$ is one on an even
choice and two or four on an odd choice. The upper bound is
also the comparison with the actual step out of $x$. By uniqueness
equality holds exactly when $y=Gx$, in which case $\ell=d(x)$.
Call strict inequality a switch. A switch with $\ell\ge0$ would
require odd $x$ and difference one. Modulo three this makes
$\ell$ odd, forcing $2^\ell R(y)$ even while $3R(x)+1$ is odd.
Thus on a switch we can write
$$
 \ell=-a,\quad y=3\cdot2^a x-b,\quad 1\le b<2^a,\qquad
 2^{-a}R(y)-3R(x)=3-(3b+1)/2^a .
$$
Indeed the difference belongs to $(0,2)$, giving the displayed
range for $b$. At $a=1$ the switch sends $x$ to $6x-1$, with
$x$ odd by strictness in (3). At $a=2$, $b=1$ would give difference two,
and $b=2$ needs odd $x$ but puts $2(6x-1)$ outside $K$.
Thus the size-two switch sends $x$ to $12x-3$.

On a switch the unit label change $\ell+e_y-e_x$ in (1) is
negative, since at size one both sites are odd. On an actual
projected transition, divide the equality in (3) by $2^{e_x}$
to obtain $2^{\ell+e_y-e_x}P(y)=3P(x)+1$. By oddness this is a
genuine unit return. Conversely a genuine return has positive
unit label change.
Consequently the number of transitions $z_{j+1}=Gz_j$ in $n$
steps from $i$ is exactly $D(i+1,n)$. Call these projected
transitions direct as well. By (1) the two label gains differ
by $e_{z_{i+n}}-e_{z_i}$, of absolute value at most one.

## 3. Direct runs and changes of source

A word of positive digits denotes actual costs, in written order.
For length $m$ the endpoint satisfies $2^H y=3^m x+c$. Appending $d$
changes $(H,c)$ to $(H+d,3c+2^H L_d)$ from initial $(0,0)$.
For an integral start, an integral endpoint in $K$ certifies
legality. A nonintegral dyadic value could never become integral
again, and (2) gives positivity and membership of $K$ backwards.

The following actual words from a choice are impossible. The rival
starts at $(x+b)/2^k$ where $k$ is the difference of the two
cost sums. The last column is $R(x)-2^kR((x+b)/2^k)$.

| Actual | Rival | $k$ | $b$ | Saving |
| --- | --- | --- | --- | --- |
| $444$ | $113$ | 7 | 39 | 10 |
| $445$ | $142$ | 6 | $-89$ | 330 |
| $4424$ | $1123$ | 7 | 39 | 10 |
| $4425$ | $2212$ | 8 | $-217$ | 906 |

For each row of length $m$, the two intercepts satisfy
$c_{\rm actual}-2^k c_{\rm rival}=3^m b$. The endpoint equation
forces $2^k\mid x+b$. The rival therefore reaches the same
endpoint and the saving is positive. In particular no site
$9\bmod32$ can follow actual $44$ or $442$ from a choice. Its
candidate output at cost four is even, and either it or its half
belongs to $K$, giving cost four or five.

A run of $r$ direct edges of total cost $C$ satisfies $C\le3r+2$.
Relative to cost three each four adds one. Group consecutive
fours together. The next lower cost offsets an isolated four.
Two consecutive fours need a one or at least two twos before
another four, by the exclusions of $444$ and $4424$. Only the
last group of fours can leave an excess, at most two.

After a size-one switch the choice $6x-1$ is $5\bmod8$ because
$x\equiv1\bmod4$. Its actual cost is two. The output $(9x-1)/2$
is even and has cost one. Thus a nonempty direct run after this
switch has $C\le3r-1$. For $r=1$ the cost is two, and for $r\ge2$
apply the run bound after the initial $2,1$.

Split any finite interval into its initial direct run and blocks,
each consisting of a switch of size $a$ and the $r$ direct edges
following it up to the next switch or the cut. Define the defect
of such a block by
$$
               E=7r-2C+2a-2 .
$$
At $a=1,r>0$ this is at least $r+2$. At $a\ge2$ it is at least
$r+2a-6$. For $r=0$ the defect is exactly $2a-2$. Thus to list
all defects through two only $0\le r\le4$, $1\le a\le3$ need be
examined. Substitute each run on $1,2,4$ excluding $444$ and
$4424$. For $a=1$ require the initial $2,1$ as far as the run
extends. This gives no negative defect and leaves only the
following lists of increments at defects zero through two.
$$
\begin{array}{c|l}
 E&\text{blocks}\\ \hline
 0&U=(-1),\quad V=(-2,4,4)\\
 1&W=(-2,4)\\
 2&L=(-2),\quad(-3,4,4),\quad(-2,4,2,4,4)
\end{array}                                                   \tag{4}
$$

## 4. Strings of defect zero

The site maps for $U,L,W,V$ are respectively $6x-1$, $12x-3$,
$(9x-1)/4$ and $(27x+17)/64$. In a string of $U,V$, write $N$
for the number of $U$ blocks. The valuation $v_2(5x-1)$ is at
least two at a $U$ input and increases by one under $U$. Three
consecutive $U$ would therefore end at $13\bmod32$, whose actual
cost is three since $(3x+1)/8\equiv5\bmod12$ there, an odd
member of $K$. This is impossible even at the end of the interval.
The last choice is still optimal at every depth, so the
one-step test applies beyond the cut.

A $V$ input is $61\bmod64$ by integrality.
Two $U$ immediately before $V$ require $36x-7\equiv61\bmod64$,
so $x\equiv9\bmod16$. Its actual four is impossible after two
direct fours, by the $444$ test.

Consequently a string containing $V$ has at most one extra initial
$U$ before a list of tokens $0=V$, $1=UV$, with at most two final
$U$ after the list. Pair each $V$ with the preceding $U$ if present.
An extra initial $U$ occurs only before a first token 1.
The maps of the tokens and their input classes are
$$
 F_0(x)=(27x+17)/64,\quad x\equiv61\bmod64,\qquad
 F_1(x)=(81x-5)/32,\quad x\equiv21\bmod32 .
$$
Both inputs are $5\bmod8$. Two trailing $U$ after a $V$ must
start at $1\bmod16$. Indeed $v_2(5x-1)$ must start at two to
avoid $13\bmod32$ at their end. This leaves $1,9\bmod16$,
and $9\bmod16$ would complete $444$. Their exit is
$36x-7\equiv29\bmod64$. They cannot follow token 1, since
$F_1(x)\equiv1\bmod16$ requires $x\equiv405\bmod512$, whose
cost-three output $(3x+1)/8$ is in $K$.

## 5. Restrictions on the tokens

**Two consecutive tokens equal to one.** After $11$, neither
$F_0$ nor $F_1$ can give an integer $1\bmod4$. In addition,
$F_0$ cannot give an even integer. These tests use the affine
formula on the last token even if that token is never selected.
The following table gives the forced start $x=x_0+2^b t$, $t\ge0$,
and two words with equal formal endpoints. The first word starts
at $x$, the second at $v$. In the even case both final costs
may need adjustment.

| Tokens | Final residue | $x_0$ | $b$ | First word | $v$ | Rival | Common endpoint |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $110$ | $1\bmod4$ | 154645 | 18 | $2111128$ | $2x-13$ | $2124242$ | $5161+8748t$ |
| $111$ | $1\bmod4$ | 48149 | 17 | $21111243$ | $x-1$ | $11322114$ | $9641+26244t$ |
| $110$ | $0\bmod2$ | 89109 | 17 | $2111128$ | $2x-13$ | $2124242$ | $2974+4374t$ |

To obtain the classes compose $F_0,F_1$ in order and clear powers
of two. The coefficient of $x$ is odd. Substitution in the two
words gives the last column. In the odd cases the endpoints are
$1\bmod4$. In the even case, if the endpoint is outside $K$, raise
both final costs by one. Since $L_8=L_9$ and $L_2=L_3$ both words
then end at its half in $K$. In the first and third rows the rival
uses one more shortcut in projected cost, with saving
$2R(x)-R(2x-13)=38$ on a common scale. In the second the costs
agree and $R(x)-R(x-1)=3$. All three contradict the first
comparison in section 2.

**A second actual path.** At a choice $x$ with label $h$, write
$(v,k)$ for another eligible site $v$ at label $h-k$. Define
$$
 P_1=(x+1,0),\quad P_2=(4x+1,2),\quad
 P_3=(16x-2,4),\quad P_4=(32x-10,5).
$$
The following table updates the comparison with $x$ now denoting
the new choice in the final column.

| Initial | Selected | Actual costs | Final |
| --- | --- | --- | --- |
| $(x,0)$ | $UV$ before $V$ | $2111$ | $P_1$ |
| $P_1$ | $V$ | $121$ | $P_2$ |
| $P_2$ | $V$ | $211$ | $P_3$ |
| $P_3$ | $U$ | $1$ | $P_2$ |
| $P_3$ | $V$ | $131$ | $P_4$ |

Substitute the site maps in the two words in each row. The
label deficit increases by the selected label change minus
the actual cost. In the first row the new $x$ starts a $V$, so
$x+1\equiv62\bmod64$ lies in $K$. In the other rows the final
site is either $1\bmod4$ or twice an odd number $3\bmod4$.
This certifies the actual words by (2). Both $1000$ and $10010$
therefore give $P_4$. Its even site has cost one and at the next
level offers
$$
             2^{-5}(3R(32x-10)+1)=3R(x)+1/8 .
$$
A token would start with $U$ or $L$, giving $3R(x)+1$ or
$3R(x)+1/2$. Both lose to this candidate. Neither string can
have another token following.

**The longer comparison.** The tokens $101010$ take 21 edges.
A following token imposes $5\bmod8$ at their end. The total
label gain is 33, so the initial choice must be
$x=49438472469+2^{36}t$. Through date 20 the chosen site $z$
has gained 29. The actual word $21111212111111312137$ costs 34,
ends at $v=10033911945+4\cdot3^{20}t\equiv1\bmod4$ and satisfies
$32R(v)=R(z)-10$. This beats the choice at date 20 by the second
comparison. Thus $101010$ cannot have a following token either.

**Counting.** A list of tokens ending at an odd site has at most
four ones, and four require final $11$. All inputs are odd.
Thus every token ends at an odd site, necessarily $1\bmod4$,
so $11$ can occur only at the very end. Suppose the first four
ones were separated. Each of the first two intervening gaps of
zeros must be exactly one. Three or more give $1000$ with
continuation. Two give $10010$ with continuation because the
next gap is positive and a further one follows. This forces
$101010$ with continuation, also impossible. Five ones would
necessarily separate the first four.

For an even endpoint, erase the last token to see that there
are at most five ones in all. No trailing $U$ is then possible.
For an odd endpoint four ones force last token 1, after which
two trailing $U$ are impossible. Thus in either case the ones
and the trailing $U$ together account for at most five copies of
$U$. Including the extra initial $U$ gives $N\le6$. With no
$V$ we have $N\le2$ directly.

## 6. The two short blocks preceding a string

Group each positive-defect block with the entire string of
zero-defect blocks immediately after it, possibly empty.

**After $W$.** If the string is nonempty then $w=W(x)$ is odd
in $K$, giving $x=16m+13$. The actual cost at $x$ is two, so
$12m+10=2(6m+5)\in K$ forces odd $m$. Thus
$w=36m+29\equiv1\bmod8$. Both tokens require $5\bmod8$.
If there is a $V$ the string must start $UUV$, so $w\equiv9\bmod16$.
The actual cost at $w$ is four. Put $v=(3w+5)/16$, reached by
actual $44$ from the choice $12x-3$ inside $W$. The selected
endpoint of $UUV$ is $u=81v-28$.

A further $V$ requires $v\equiv9\bmod64$, impossible after
$44$. The class $u\equiv21\bmod128$ is also impossible. It would give
$v\equiv97\bmod128$, with $(3v+1)/4\equiv73\bmod96$ in $K$.
This actual step of cost two reaches $9\bmod32$ after $442$.
But $F_1(u)\equiv1\bmod4$ requires exactly $u\equiv21\bmod128$.
Thus any further token must be a final 1 ending even. Without
a further token, at most one $U$ can follow since $UUV$ ends
in token 1. In particular $N\le3$.

When $N=3$, the group is either $WUUVU$ or $WUUVUV$.
Only the latter has even exit.
The site $y$ just after $WUUVU$ is $(6561x-1277)/32$ and is
$5\bmod8$. If $y\equiv5\bmod16$, then $x\equiv125\bmod512$
and the site $(27x-5)/2$ after $WU$ is $149\bmod256$ with
actual cost three. If $y\equiv13\bmod32$ the cost at $y$
itself is three. Hence
$$
                 y\equiv29\bmod32,\qquad x\equiv381\bmod1024. \tag{5}
$$

**After $L$ with odd input.** Its output is $1\bmod8$, so a
string containing $V$ requires the extra initial $U$. For $N\ge5$
the first two tokens must be $10$. Indeed with only one token
there can be at most one trailing $U$, and after $11$ only a final
token ending even or at most one trailing $U$ is possible. The endpoint
of $LUUV$ equals $81(9x-1)/4-28$. Requiring $61\bmod64$ there
to start the next $V$ gives
$$
                         x\equiv61\bmod256.                    \tag{6}
$$

**After $L$ with even input.** Its output is $5\bmod8$, so there
is no extra $U$. Suppose $N\ge5$. After any initial zero tokens
the list must start $1010$ with another token. To see this, there
must be at least three ones. With three, two trailing $U$
require a final zero token, so consecutive ones are impossible.
With four the tokens end odd since a trailing $U$ is needed.
Their final $11$ is the only consecutive pair. With five the
tokens end even and erasing the last token reduces to four.
In each case the first two gaps are positive. The first is one
by the $1000,10010$ tests since there is a third one.
With no leading zero, $12x-3\equiv21\bmod32$ forces $x\equiv2\bmod8$
outside $K$. For one, two, three, four or at least five leading
zeros use the following prefixes, each followed by another token.

| Tokens after $L$ | $x\bmod 2^b$ | $b$ | Actual costs | Margin | Comparison |
| --- | --- | --- | --- | --- | --- |
| $010$ | 164704 | 18 | $1111128$ | 3 | $2347/32768$ |
| $001010$ | 13265990112 | 35 | $11111212111111312137$ | 2 | $-2684354560$ |
| $000101$ | 28051755488 | 35 | $111112121112111311$ | 12 | $-117440512$ |
| $00001$ | 623628768 | 30 | $11111212111311$ | 12 | $-3670016$ |
| $00000$ | 1663816160 | 31 | $11111212111311$ | 13 | $-1572864$ |

Obtain each residue by composing the indicated prefix after
$12x-3$ and imposing $5\bmod8$ for the next token. The displayed
actual word starts at $x$. At each prefix of length $k$ and cost
$C_k$, changing $x$ by $2^b t$ changes the output by
$3^k 2^{b-C_k}t$. The margin is the minimum of $b-C_k$ minus
the valuation of the corresponding output at the displayed
representative, over nonempty prefixes. The outputs there are
positive integers in $K$. Each margin is at least two, so the
valuation and the two low bits of each odd part are fixed on the
whole class. Thus all these paths are actual.

In the first row the comparison
is the offset $R(v)-3^7 2^{-15}R(x)$ at the actual endpoint $v$.
It is below $1/8$, contradicting the available offset in section 2.
In each other row, if the actual word has length $m$, cost $H$
and endpoint $v$, compare with the first $m$ individual selected
edges beginning at $L$, of label gain $h'$ and endpoint $z$.
The comparison is $2^H R(v)-2^{h'}R(z)$. Its slope in $x$ cancels
since both paths have length $m$. All four differences are negative.
Thus all five classes are impossible, proving $N\le4$ after $L$
with even input.

## 7. Summing the costs

Write $A_0$ for the class $61\bmod256$, $B_0$ for $125\bmod256$
and $B_*$ for $381\bmod1024$ inside $B_0$. Put $\Phi=6$ on $A_0$,
$\Phi=3$ on $B_*$, $\Phi=2$ on the rest of $B_0$ and $\Phi=0$
elsewhere.

No $U$ ends in $A_0$ or $B_*$. Its input would be $53\bmod128$
or $405\bmod512$, respectively, both of actual cost three. No
$11$ ends in $A_0$ or $B_0$ because $F_0$ there is respectively
even or $1\bmod4$, excluded by the affine tests in section 5.
No $11U$ ends in $B_0$ since the last $U$ would start at
$21\bmod128$, making $F_1$ there $1\bmod4$.

We will use two consequences of section 5. Without an extra
initial $U$ we have the following bounds.

* At $N=5$ the exit potential is zero. An even exit suffices.
  An odd exit requires either final tokens $11$ followed by $U$,
  or two trailing $U$ giving $29\bmod64$. These also avoid
  $A_0$ and $B_0$.
* At $N=4$ the exit potential is at most two. An odd exit
  without trailing $U$ requires final $11$, and a last $U$
  excludes $A_0,B_*$.

With the extra initial $U$ apply the same statements at $N=6,5$
respectively.

In a group of $n$ edges with projected label gain $h$ and $D$
direct steps, let the first block have $r$ direct steps and
defect $E>0$.
The remaining blocks each contribute four for $U$ and zero for
$V$ to the following expression. We claim
$$
 22h+26n-105D=4-2r-11E+4N
             \le \Phi(\text{entry})-\Phi(\text{exit}).          \tag{7}
$$
The identity follows by substituting $h=C-a$, $n=r+1$, $D=r$
for the first block. Since the range of $\Phi$ has width six,
only values greater than $-6$ need a check.

* For $W$ the value is $4N-9$. At $N=3$ the entry is in $B_*$
  by (5). An odd exit is $WUUVU$. It cannot be in $A_0$ and
  exit in $B_0$ would require $u\equiv21\bmod128$, already
  excluded after $442$ in section 6. Thus the exit has potential
  zero. At $N=2$ the exit is $81x-16$ for $WUU$, preserving
  membership in both $A_0$ and $B_0$, or $81v-28$ for $WUUV$,
  which cannot be $61\bmod64$ by the $44$ test. Either raises
  potential by at most one. At $N=1$ the last block is $U$.
* For $L$ the value is $4N-18$. At $N=5,6$ the entry is in
  $A_0$ by (6) and the even-input exclusion. There is an extra
  initial $U$, so the exit potential is at most two for five
  and zero for six. At $N=4$ it suffices to bound the exit
  potential by two when the entry is outside $A_0$. Without the
  extra this was shown above. With the extra the tokens must
  start $11$ since $10$ requires (6). A third token then ends
  even, and any trailing $U$ excludes $A_0,B_*$.
* Both other blocks of defect two end in $44$, so no extra $U$
  is possible and $N\le5$. Only $r=2,N=5$ needs a check, and
  its exit has potential zero. For $E\ge3$, use $N\le6$ and
  $r\equiv E\bmod2$ to get at most $-7$.

Apply this division into blocks to the interval itself. At its
right endpoint include only the available direct steps in the
last switch block, possibly none. The defect calculation (4)
allowed this cut. The initial run of $r$ direct steps contributes
at most $22\min(4r,3r+2)-79r\le18$. The string of zero-defect
blocks before the first group contributes at most $4\cdot6$.
All remaining contributions telescope by (7), costing at most
six in total. This also covers intervals with no such group.
Translating by (1) therefore gives, uniformly in $b$ and $n$,
$$
       22(\widehat h_{b+n}-\widehat h_b)+26n
                         \le105D(b,n)+O(1).                   \tag{8}
$$
Only an absolute bounded error is needed.

## 8. Periodic and escaping components

On a cycle shifting by $p$ changes the labels by $(p,s)$ and
multiplies every candidate phase by $2^s/3^p$. By uniqueness
the list of minimizing units repeats with that shift, including
the edge across the period. Apply (8) over arbitrarily many
laps and divide by their number to get $22s+26p\le105D$.
The product over the actual odd cycle sites $u$ gives
$2^s=\prod_u(3+1/u)>3^p$. Thus $s/p>\theta$, giving the strict
bound for $D/p$.

On escape write $B_j=2^{\widehat h_j}x_j/3^j$ and
$Q_j=2^{t_j}r_j/3^j$. For $j<b$, $2^{\widehat h_j}\le3^j B_b$
by monotonicity. Thus
$\widehat h_b-\widehat h_{b-n}\ge\theta n-O_b(1)$, giving the
backward lower limit by (8).

For $j\ge0$ we have $t_j\ge j$ and $Q_j$ tends to a finite
limit with $r_j\ge1$, so $1\le\lambda\le\theta$. The comparison
at the end of
[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_proof|the proof of L13829]]
uses $B_j\le Q_j$ and their common limit. The future increase
of the minima is therefore at least that of the reference phases.
In detail, $B_{i+1}-B_i\le2^{\widehat h_i}3^{-i-1}$ by comparing
with $Sx_i$, and $Q_{i+1}-Q_i=2^{t_i}3^{-i-1}$. Summing gives
$$
 \sum_{i\ge j}2^{\widehat h_i}3^{-i}
                 \ge\sum_{i\ge j}2^{t_i}3^{-i}.               \tag{9}
$$
If the claimed lower bound on the forward limsup failed, some
$\epsilon>0$ would give
$105D(b,n)\le(22(\lambda-2\epsilon)+26)n$ for every sufficiently
large $n$. By (8) with $i=b+n$, the fixed initial terms can be
absorbed to give $\widehat h_i\le(\lambda-\epsilon)i$ eventually.
Since $\lambda\le\theta$, the left of (9) would be
$O((2^{\lambda-\epsilon}/3)^j)$ by geometric summation. But
$t_j\ge(\lambda-\epsilon/2)j$ eventually by definition of the
liminf. The first term on the right alone contradicts this upper
bound. A deficit in $D(b,n)/n$ along only a subsequence would
not give the required estimate on the whole tail.
