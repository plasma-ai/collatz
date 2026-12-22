---
name: theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof
desc: |
  Track competing unit paths as the depth increases. Equality
  forces two fixed lists of gaps separated by zero or more
  copies of one pair. A rational cycle reduces optimality for
  every repetition count to a finite comparison of six gaps.
tags: []
sources: []
created: 2026-12-22T05:54:07Z
updated: 2026-12-22T05:54:07Z
---

# theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof

***

For [[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
we derive the unit comparison in
`paper/parts/p04_backward_tree/inverse_duration.tex`. The labels
below refer to that file. The finite calculation at the end uses
`paper/checks/duration_equality.py`.

## Attainment and changes in duration

Each odd return $x\mapsto Sx$ takes $g(x)$ shortcuts. Multiplying
$2^{g(x)}Sx/(3x)=1+1/(3x)$ along the path gives the formula
for $Q_n$. At fixed depth and target we minimize $x2^{-H_n(x)}$.
At depth zero the sole source is $z_0=y$, with $h_0=0$.
At $y=1$ the constant odd path attains $(4/3)^n$, the product
of the largest possible factors.

Suppose the minimum at depth $i$ is attained at $z=z_i$ of
duration $h_i$. For the unit case of `rank_ordering`, let $a$
be the least positive gap giving a unit $(2^az-1)/3$.
Writing $t=[z]_3\in\{1,2\}$, the first integral gap is $3-t$.
If its predecessor $w$ is divisible by three, the next integral
gap gives $4w+1\equiv1\pmod3$. Thus $a$ exists.

Consider any unit source $u$ at depth $i+1$ at least as good as
this direct predecessor. Write $\Delta=H_{i+1}(u)-h_i$, $r=[u]_3$.
Comparing with the direct predecessor and deleting the first
return from $u$ give, respectively,
$$
 3u2^{-\Delta}\le z-2^{-a},\qquad z\le (3u+1)2^{-\Delta}.
$$
Hence
$$
        2^{\Delta-a}\le \beta:=2^\Delta z-3u\le1.              \tag{1}
$$
There are finitely many possibilities since $i+1-h_i\le\Delta\le a$
and each $\Delta$ bounds $u$. This proves attainment. Equality of
normalized values forces equal durations and equal sources by
oddness, giving uniqueness. Now take $u=z_{i+1}$ and denote its
duration by $h_{i+1}$.

If $\Delta\ge0$, integrality gives $\beta=1$, and parity excludes
$\Delta=0$. Thus $u$ is a direct predecessor with gap $\Delta=a$.
The possibilities for $(\Delta,r)$ are $(3-t,1),(3-t,2),(5-t,1)$.
If $\Delta=-s$ with $s=1,2$, then $2^s\beta$ is positive, odd, prime
to three and at most four. Therefore
$$
          z=3\cdot2^su+1,\qquad t=1,\qquad \beta=2^{-s}.       \tag{2}
$$

## Competitors and the bound

We use the state comparison of `rank_duration`. A pair $(q,c)$
at $z$ records a unit $w=(z+c)2^{-b}$ for some integer $b\ge q$,
with $S^i w=y$ and $H_i(w)=h_i-b$. Here $q$ is integral and $c$
is dyadic. Minimality gives $c\ge0$. We always have $(0,0)$.
At $i\ge1$, $t=1$, we have $(-2,1/4)$ since $4z+1$ is a unit
with the same next odd site as $z$ in two more steps.

For an integer $q'\le q+\Delta-1$ put
$$
             c'=\frac{2^\Delta c+\beta-2^{q'}}3.               \tag{3}
$$
If $c'$ is dyadic and $r+c'\not\equiv0\pmod3$, we have
$(q',c')$ at $u$. Indeed the positive gap $b+\Delta-q'$ gives
$$
           \frac{2^{b+\Delta-q'}w-1}{3}=(u+c')2^{-q'} .
$$
This is an odd integer since it is dyadic with odd numerator
over three. It passes the unit test and takes $h_{i+1}-q'$
steps. Thus a negative $c'$ passing the tests excludes a change.

For $i\ge1$ the following table gives the residue, potential $P_i$
and additional pairs at each state. A letter among the pairs
includes all pairs of that row. The last columns give the next
state for the three direct changes. A dash excludes the change.
$$
\begin{array}{cccl|ccc}
 &t&P_i&\text{pairs}&(3-t,1)&(3-t,2)&(5-t,1)\\ \hline
 X&1&9&&X&B&C\\
 Y&2&10&&X&Y&X\\
 B&2&7&(-1,1/2)&X&B&C\\
 C&1&6&(1,1),(-1,3/2)&C&B&D\\
 D&1&3&C,(3,3),(2,7)&E&-&-\\
 E&1&4&C,(2,3),(3,7)&E&F&G\\
 F&2&4&B,(2,3)&H&B&D\\
 G&1&1&D,(5,27)&J&-&-\\
 H&1&5&(2,1)&C&-&-\\
 J&1&2&E,(6,15),(4,31)&L&-&-\\
 L&1&3&E,(5,31),(4,15)&L&F&M\\
 M&1&0&G,(7,123)&N&-&-\\
 N&1&0&J,(8,79)&-&-&-
\end{array}
$$

To check `rank_states`, take $\beta=1$ in (3). The pairs $(-2,1/4)$
for $t=1$ and $(-1,1/2)$ for $t=2$ each give the pair of state
$B$ in the second column of changes and both pairs of $C$ in
the third. Either $(1,1)$ or $(2,1)$ gives both pairs of $C$
at $(\Delta,r)=(2,1)$. The remaining substitutions, with $\Delta$ over
the arrow and $q'$ the first coordinate of each output, are
$$
\begin{aligned}
 (1,1)&\xrightarrow{4}(3,3),&
 (-1,3/2)&\xrightarrow{4}(2,7),\\
 (3,3)&\xrightarrow{2}(2,3),&
 (2,7)&\xrightarrow{2}(3,7),\\
 (2,3)&\xrightarrow{1}(2,1),&
 (2,3)&\xrightarrow{3}(4,3),(2,7),\\
 (3,7)&\xrightarrow{4}(5,27),&
 (5,27)&\xrightarrow{2}(6,15),(4,31),\\
 (6,15)&\xrightarrow{2}(4,15),&
 (4,31)&\xrightarrow{2}(5,31),\\
 (5,31)&\xrightarrow{4}(7,123),&
 (7,123)&\xrightarrow{2}(8,79).
\end{aligned}
$$
At $\Delta=2$ the pairs $(q,2^q-1)$ for $2\le q\le5$ reproduce
themselves whenever the unit test passes. A larger first
coordinate suffices at the same $c$, so $(4,3)$ supplies $(3,3)$.
For the dashes at $(2,2)$ use $(3,3)$ on $D,G,M$, $(2,1)$ on
$H$ and $(6,15)$ on $J,N$. Taking $q'=4,3,6$ respectively gives
$c'=-1$. At $(4,1)$ raise these choices by two to get $c'=-5$.
On $N$ at $(2,1)$ the pair $(8,79)$ gives $(9,-65)$.
All pass the unit test.

After a decrease choose $X$ for $r=1$ and $Y$ for $r=2$, with
one exception. For $\Delta=-2$ from either $G$ or $M$, choose
$H$ for $r=1$ and $B$ for $r=2$. Indeed (2) gives $\beta=1/4$
in (3), so $(5,27)$ gives $(2,1)$ at $r=1$ and $(2,7)$ gives
$(-1,1/2)$ at $r=2$.

We claim that at each step from depth $i\ge1$,
$$
              2\Delta-5+P_{i+1}\le P_i,                         \tag{4}
$$
strictly for decreases. Direct steps follow by subtraction in
the table. If $\Delta\le-3$, the left side is negative since
$P_{i+1}\le10$. For $\Delta=-1,-2$ we need $t=1$ by (2).
At $\Delta=-1$ the pair $(2,7)$ would force $z\equiv1\pmod4$,
whereas $z=6u+1\equiv3\pmod4$. Only $X,C,H$ remain, with
$P_i\ge5$ and left side at most three. At $\Delta=-2$ the left
side is at most one. Among states of potential at most one,
$G,M$ give a negative left side by the exception. In $N$ the
pair $(6,15)$ forces $z\equiv1\pmod8$, incompatible with
$z=12u+1\equiv5\pmod8$.

At depth one choose $X,Y$ according as $z_1$ is $1,2$ modulo
three. The first gap is at most four, and gaps three and four
both give $X$. Hence $2h_1-5+P_1\le12$, with equality only
at gap four. Adding (4) yields
$$
                 2h_n-5n+P_n\le12\qquad (n\ge1).
$$
Nonnegativity of $P_n$ proves the bound. It is strict at depth zero.

## The forced gaps

As in `rank_rigidity`, equality requires an initial four, equality
in every step of (4) and $P_n=0$. All steps are direct. Substituting
the three column headings into (4) gives exactly the following
edges with equality, written as pairs of states,
$$
 XC,\ YX,\ BC,\ CB,\ CD,\ DE,\ EG,\ FB,\ FD,\ GJ,\ HC,\ JL,\ LF,\ LM.
$$
For $YX$ only the change $\Delta=3$ gives equality.
Only $M$ can be the last state since no listed edge enters $N$.

An edge $LF$ retains the extra pair $(4,15)$ by (3). Following
it by $FD$ gives $(6,19)$, which on $DE$ gives $(7,-17)$.
Following it by $FB,BC$ gives $(4,5)$ and then $(5,3)$.
The exits $CB,CD$ would give $(4,-1),(6,-5)$ respectively.
All three negative results pass the unit test. Thus after $LF$
there is no way to finish at $M$ using only the listed edges.
Starting from $X$ forces
$$
          XC(BC)^kDEGJLM,\qquad k\ge0.
$$
Including the initial gap of four gives the inverse list from $y$
$$
      4,4,(2,3)^k,4,2,4,2,2,4,\qquad z_n\equiv1\pmod3.        \tag{5}
$$
In particular $n=8+2k$. The first $r=2+2k$ gaps have sum
$H=8+5k$ and the last six have sum $18$.

## The target class

For any inverse list $g_1,\ldots,g_j$ write $s_i=\sum_{a=1}^i g_a$.
Composing the inverse steps $v\mapsto(2^{g_i}v-1)/3$ gives
the offset identity of `rank_offset`,
$$
 Y_j=\sum_{i=1}^j3^{i-1}2^{-s_i},\qquad
 y=Y_j+3^j2^{-s_j}x,\qquad 0\le Y_j\le(3/2)^j-1.            \tag{6}
$$
The bound uses $s_i\ge i$. Reduce rationals with denominator
prime to three by modular inversion. We use the gap test of
`ll_words_progressions` in `paper/parts/p04_backward_tree/inverse_words.tex`.
Integrality is equivalent to $y\equiv Y_j\pmod{3^j}$. Indeed
$Y_j=2^{-g_1}(1+3Y'_{j-1})$
for the remaining list, so the congruence tests the first step
and gives the same test one power lower for the rest. Each integral
step from a positive odd site gives a positive odd predecessor.
One further power of three specifies $x\bmod3$. Thus the allowed
unit lists depend only on $y\bmod3^{j+1}$. At fixed $y$ we maximize
$Y_j$ since $Q_j=y/(y-Y_j)$.

Put $p=3^7$ and $y_*=67/736$. The first two gaps of (5) send
$y_*$ to $7/46$ and then $11/23$. Each pair $2,3$ returns to
$11/23$. Thus at $y$ the first $r$ gaps give
$$
               \frac{11}{23}+\frac{2^H}{3^r}(y-y_*).
$$
For the last six gaps the residue $1\bmod3$ of the source
requires the site here to be $1330\bmod p$. Indeed applying
$a\mapsto(3a+1)2^{-g}$ from $a=1$ with forward gaps
$4,2,2,4,2,4$ gives this residue. The unknown multiple of
three at the source contributes a multiple of $3^7$.
Since $23\cdot1330-11\equiv-39\pmod p$, the necessary class is
$$
 23\cdot2^H(y-y_*)\equiv-39\cdot3^r\pmod{3^r p},
 \quad\text{or}\quad
 2^{5k+3}(736y-67)\equiv-13\cdot3^{2k+3}\pmod{3^{2k+9}}.    \tag{7}
$$
Conversely (7) ensures integrality of the first $r$ gaps by (6)
and the required residue for the last six. Applying (6) again
gives the full path with a unit source. We must still prove
that no other unit path improves its offset.

## Reducing the competitors to one cycle

We follow the reduction of `rank_equality`. Suppose (7) holds.
Apply the first $r$ inverse gaps of any competitor to $y_*$,
writing $H+c$ for their sum. Since $y-y_*$ is divisible by
$3^{r+1}$ and each step loses just one power, the tests for
integrality and for units at three still hold. The first gap
must be even. Two gives $-39/184$, divisible by three. If the
gap is four, the site is $7/46$, again requiring an even gap,
and two gives $-3/23$, also excluded.

Starting at $11/23$ instead, the following lists have the
same endpoint as the competing segment at $y_*$,
$$
\begin{array}{c|l}
 g_1=4   &2,3,2,g_2-1,g_3,\ldots,g_r\\
 g_1\ge6 &2,5,g_1-5,g_2,\ldots,g_r .
\end{array}
$$
In the first row the initial three steps give $7/23$, twice
$7/46$. In the second the initial two give $67/23=2^5 y_*$.
The adjusted gaps compensate for these factors. All gaps are
positive and the added sites are units at three. Each new list
has $r+2$ steps and total duration $H+c+2=5(r+2)/2+c$.

On numerators over $23$, write $G(b)$ for the odd part of
$3b+23$ and charge $\nu_2(3b+23)$ for this step. The cycle is
$7\to11\to7$ with costs $2,3$. An inverse step at numerator
$a$ gives $(2^ga-23)/3$, an odd integer prime to three by the
tests above. We need the sign and product comparisons from
the proof of `rank_cycle`.

Every positive unit numerator feeding this cycle is $7,11$ or
greater than $11$. Indeed $5$ cycles with $19$, and $1$ cannot
reach $7$. The map $G$ preserves nonzero squares modulo $23$
since $2\equiv5^2$, $3\equiv7^2$, whereas $7^{11}\equiv-1$.
The first negative numerator backwards could therefore come
only from gap one at $7$ or $11$, giving $-3$ or $-1/3$,
both excluded. The endpoint has the form $b/23$ with $b$ a
positive odd unit and $G^{r+2}b=11$.

The first hit of $11$ occurs at an even time $j$, possibly
zero, since all remaining steps are complete circuits. Its
cost is $5j/2+c$. In particular $b$ determines $c$. Compare
with $j$ steps on the cycle ending at $11$. Up to the first
cycle site every off-cycle factor is smaller than either cycle
factor, and the remaining factors agree. Thus
$$
 \frac{11\cdot2^{5j/2+c}}{3^jb}
   =\prod_{i=0}^{j-1}\left(1+\frac{23}{3G^i b}\right)
   \le\frac{2^{5j/2}}{3^j},\qquad b\ge11\cdot2^c.             \tag{8}
$$

## The finite comparison

At $y$ the site after $r$ gaps differs from $b/23$ by
$2^{H+c}(y-y_*)/3^r$. By (7) its residue is
$v=(b-39\cdot2^c)/23\bmod p$. Let $Y$ be the offset of the
last six gaps. Splitting (6) after $r$ terms gives
$$
        \frac{23\cdot2^H}{3^r}(y_*-Y_n)=2^{-c}(b-23Y).
$$
We minimize the right side. List (5) has $b=11$, $c=0$ and
$Y=34243/262144$ by (6), giving a value below eight.
Since $Y\le665/64$, any value below eight requires
$$
 b<23\cdot665/64+8\cdot2^c\le23\cdot665/64+8b/11,
$$
by (8). Hence $b<877$ independently of $k$.

Here is the exact finite input from `paper/checks/duration_equality.py`
in `rank_equality`. For a unit class $v\bmod 3^{i+1}$ let $L_i(v)$
be the largest offset of $i$ gaps allowing any odd source, and
$L_i^*(v)$ the largest requiring a unit source. Set
$L_0(v)=L_0^*(v)=0$ for every residue $v\bmod 3$. For $i\ge1$
the input class is a unit and by (6) either function $F$ satisfies
$$
 F_i(v)=\max_g 2^{-g}\bigl(1+3F_{i-1}(w\bmod3^i)\bigr),
 \qquad w=(2^g v-1)/3 .
$$
Take $g\ge1$ with $w$ integral and prime to three, dropping
the latter test only at $i=1$ for $L$. A unit choice exists
through gap four. The program's `_offset` stops once
$2^{-g}(1+3((3/2)^{i-1}-1))$ is at most the best value so far,
since (6) bounds this and all later choices by that quantity.

Iterate $G$ from the $292$ positive odd units $b<877$ up to
repetition or the first hit of $11$. Within $61$ steps there
are $172$ repetitions without a hit, $60$ odd-time hits and
$60$ even-time hits. Only the last group can occur. Subtract
$5j/2$ from the cost to get $c$. The strict cutoff
$b<23\cdot665/64+8\cdot2^c$ leaves
$$
 11,17,65,67,89,91,97,103,113,125,149,155,175,203,217,229,295.
$$
We can include all these numerators even if their first hit
takes more than $r+2$ steps. For each except $11$, the program computes
$d=\lceil16L_6(v)\rceil$ and checks
$$
                  b-23d/16\ge8\cdot2^c.
$$
This rules them out even using the larger set of odd sources.
For $11$ we have $c=0$, $v=1330$, and the needed calculation is
$$
                  L_6^*(1330)=34243/262144 .
$$
It equals the offset of the proposed last six gaps. The program
also checks the residue and offset of that list directly.
Its separate value of $L_6(1330)$ is unnecessary here.
Thus (5) maximizes the unit offset and gives
$2h_n=2(H+18)=5n+12$.

## Sharpness

The coefficient of $y$ in (7) is prime to three, so there is one
class modulo $3^{2k+9}$. It is $1$ modulo three and has positive
odd representatives because the modulus is odd. At $k=0$,
$$
        8(736\cdot1969-67)+13\cdot3^3=589\cdot3^9 .
$$
Moreover (7) forces $\nu_3(736y-67)=2k+3$, determining $k$
at any fixed target. Equality at depth eight forces the constant
six at slope $5/2$. Equality for unbounded $k$ rules out any
smaller slope with a fixed additive constant.
