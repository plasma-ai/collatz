---
name: theory/g2_divergence/L14395_first_same_time_meetings_on_two_clocks/_proof
desc: |
  Test the two parents of the first common shortcut value.
  Seven inverse steps at either parent give a short list.
  Reflection bounds the odd counts at the earlier date and
  identifies the smaller starts at the meeting.
tags: []
sources: []
created: 2026-12-23T02:44:24Z
updated: 2026-12-23T02:44:24Z
---

***

For [[theory/g2_divergence/L14395_first_same_time_meetings_on_two_clocks/_index|L14395]]
we use only the two branches of each map. Write $J_s$ for the
number of odd departures in $s$ shortcuts and $J_s^-$ for the
same count under the reflected map $V$.

## The two dates

For $0<b<2^s a$, the positive shortcut path from $2^s a-b$
and the reflected path from $b$ have the same first $s$ parities.
Indeed at date $i\le s$ the first value is
$$
 2^{s-i}3^{J_i^-(b)}a-V^i b.                                    \tag{1}
$$
For $i<s$ the leading term is even, so either common parity
gives (1) at the next date.

Since $V$ cycles through $5,7,10$, the first $3r$ bits from
$X=8^r a-5$ are $(110)^r$, with one for odd. The values at
dates $3i$, $0\le i\le r$, are $9^i8^{r-i}a-5$. They increase
strictly, and so do the two odd steps within each triple.
Write $B=9^r a=177+256q$ with $q\ge0$. Applying $T$ gives
$$
\begin{array}{c|r}
 i&T^{3r+i}X\\ \hline
 0&172+256q\\
 1&86+128q\\
 2&43+64q\\
 3&65+96q\\
 4&98+144q\\
 5&49+72q\\
 6&74+108q\\
 7&37+54q\\
 8&56+81q
\end{array}
$$
The minimum in this table exceeds $27B/128-5$, which exceeds
$X$ since $27\cdot9^{14}>128\cdot8^{14}$. The ordinary map
inserts the double of each odd step's shortcut output before
halving, so all intermediate values also exceed $X$.

Put
$$
 t=3r+7,\qquad m=2r+3,\qquad Z=T^t X=(27B-43)/128 .
$$
Then $J_t(X)=m$ and $Z$ is odd. Thus $X$ reaches $Z$ at
ordinary date $t+m=5r+10$. Its next ordinary value is
$2E=3Z+1$, and the next shortcut value from $Z$ is $E$.

## Seven inverse steps

We shall test arrivals at $Z$ to prove minimality and at $2E$
to count matches. For a target $W$ in $\{Z,2E\}$ put $m_W=m$
or $m+1$, respectively. Then
$$
 W=(3^{m_W}a-D_0)/2^7,\qquad
 D_0=43\ \text{or}\ 1,
$$
in the same order. Consider any shortcut path to $W$ of length
$u$ with $7\le u\le t$ and $M\ge m_W$ odd departures.

Undo its last seven steps. With $h$ steps still to undo, write
the current value as $(3^{2r+k}a-D)/2^h$, beginning with
$k=m_W-2r$, $D=D_0$. An inverse even step doubles the value
and only decreases $h$ by one. An inverse odd step sends a
value $w$ to $(2w-1)/3$. It decreases $k$ by one as well and
replaces $D$ by $(D+2^{h-1})/3$, which must be integral.

The following table lists pairs $(D,h)$ initially and directly
after each inverse odd step. One may finish any row by doubling
$h$ times, keeping $D,k$ fixed.
$$
\begin{array}{c|l|l}
 k & Z & 2E\\ \hline
 4 & \varnothing & (1,7)\\
 3 & (43,7) & (1,1),(3,3),(11,5)\\
 2 & (15,1),(17,3),(25,5) & (4,0),(5,2),(9,4)\\
 1 & (6,0),(7,2),(9,1),(11,3) & (2,0)\\
 0 & (3,1),(4,0),(5,2) & \varnothing\\
 -1 & (2,0) & \varnothing
\end{array}                                                       \tag{2}
$$
For completeness, the children of $(D,h)$ are
$((D+2^d)/3,d)$ for $0\le d<h$ with $2^d\equiv-D\bmod3$,
obtained by skipping $h-1-d$ doublings. Thus a multiple of
three has no children. For $D$ congruent to one or two use
odd or even $d$, respectively. Both roots use $d=1,3,5$.
In the $Z$ column, $(17,3)$ uses $0,2$ and $(25,5)$ uses
$1,3$. Then $(7,2)$ uses $1$ and $(11,3)$ uses $0,2$.
Only $(5,2)$ continues, using $0$. In the $2E$ column only
$(11,5)$ continues from the first children, using $0,2,4$,
and then only $(5,2)$, using $0$. The last pairs with $h=0$
cannot continue. This gives the full upper list without
assuming that every inverse choice is needed.

## A bound for the reflected prefix

At the end of the $u-7$ step prefix the value is
$3^{2r+k}a-D$. Its odd count is $2r+k+(M-m_W)$.
If $M>m_W$, delete the initial segment through the
$(M-m_W)$-th odd departure. Otherwise delete nothing.
The remaining prefix has length $s\le3r$, strictly less if
there was a deletion, and $p=2r+k$ odd departures.

Write its input as $w$. Its endpoint is
$(3^p w+C)/2^s$ for an integer $C\ge0$, by composition.
Thus $b=2^s a-w=(2^s D+C)/3^p$ is a positive integer less
than $2^s a$. Formula (1) now gives
$$
                     V^s b=D,\qquad J_s^-(b)=p.                 \tag{3}
$$

Suppose $D\ge2$. Then $b\ge5$ since $s\ge2r-1$ and
$1,2,3,4$ reach the fixed point one within three steps.
The exact product over odd departures $v$ in (3) is
$$
               D=\frac{3^p b}{2^s}
                    \prod_v\left(1-\frac1{3v}\right).
$$
A three can occur only as the last odd departure, since
$3,4,2,1$ follow in order. Among the other odd departures,
two consecutive ones cannot both be five because $V(5)=7$.
Each consecutive pair therefore contributes at least
$(14/15)(20/21)=8/9$. A single leftover factor, including
a possible three, is at least $8/9$.

For $k\ge0$, pairing after setting aside a possible final three
gives at most $1+\lfloor p/2\rfloor$ groups, counting each
unpaired departure separately. Consequently
$$
 D\ge b\,2^{3r-s}3^k(8/9)^{1+\lfloor k/2\rfloor}.               \tag{4}
$$
For $k=1,2,3$ the lower bounds even at $b=5,s=3r$ are
$40/3,320/9,320/3$, respectively. They exceed the row maxima
$11,25,43$ in (2). At $k=4$ only $D=1$ occurs. At $k=0$,
$D\le5$ forces $s=3r$ and $b=5$. This requires $u=t$,
no deletion and original input $X$.

For $k=-1$ the target in (3) is two. The path avoids five
and seven since their cycle excludes two. Hence $b\ge6$ and
all odd departures except a possible three are at least nine.
It follows that
$$
 D\ge\frac b3(9/8)^r(8/9)(26/27)^{2r-2}
    =\frac b3(169/162)^{r-1}>2 ,
$$
a contradiction. This leaves only the original input for
$D\ge2$ and only the $2E$ column for $D=1$.

## Excluding earlier meetings on both clocks

A same-time meeting persists. It suffices to exclude a smaller
start $y$ reaching $Z$ at shortcut date $t$ or ordinary date
$t+m$. The first path has $u=t$ shortcuts. The second ends at
an odd value, so every odd departure is followed by its halving
within the path. If there are $M$ odd departures it compresses
to $u=t+m-M$ shortcuts with those same $M$ odd departures.

On either clock, $M\ge m$ gives $7\le M\le u\le t$.
The $Z$ column and (3) to (4) exclude $y<X$. If $M<m$,
then $u\ge t$. The largest affine constant for $u$ shortcuts
with $M$ odd steps comes from placing all the odd maps last.
Indeed replacing odd then even by even then odd increases
the constant from $1/4$ to $1/2$ in the two-step map.
Hence
$$
\begin{aligned}
 T^u y
 &\le 3^M2^{-u}y+(3/2)^M-1\\
 &\le 3^{m-1}2^{-t}(y+2^{r+5})\\
 &<3^m2^{-t}X\le T^t X,
\end{aligned}
$$
since $t-m+1=r+5$ and $2^{r+5}<2X$.
This rules out every earlier meeting, with no odd-count
restriction on $y$.

## Matching the odd count at the next step

A shortcut arrival at $E$ at date $t+1$ with $m+1$ odd
departures expands to an ordinary arrival at $E$ at date
$t+m+2$. Its last ordinary step halves $2E$. Conversely
append that halving to an ordinary arrival at $2E$ at date
$t+m+1$ with $m+1$ odd departures. The appended path ends
with a halving, so it compresses to such a shortcut arrival.
The two sets of matching starts therefore coincide.

For $y<X$, its shortcut predecessor of $E$ cannot be odd.
The unique odd predecessor is $Z$, already excluded at date
$t$. Thus $T^t y=2E$ and all $m+1$ odd departures have
already occurred. Apply the $2E$ column with $u=t$ and
$M=m+1$. There is no deletion. By (3) to (4) we must have
$D=1$ and $k=3$ or $4$. Hence $y=A-b$ with $V^{3r}b=1$
and exactly $e=r-k$ even departures. All of them precede
first entry at one since $V(1)=1$.

Conversely suppose $b$ first reaches one with this even
count and $\ell$ odd departures. Then $b\le2^e$, since
odd steps before the hit increase the value. Also $b>5$,
since $e\ge10$ and five is periodic. Apart from a possible
three, every odd departure is at least nine because five
and seven cannot reach one. Therefore
$$
 1\ge (12/13)b(13/9)^\ell 2^{-e}.
$$
Here $V(3)/3=4/3=(12/13)(13/9)$. Since $(13/9)^2>2$ and
$(12/13)b>1$, we have $\ell<2e$. The first hit thus occurs
before $3r$. By (1), $0<y=A-b<X$ gives
$$
 T^{3r}y=3^k B-1,\qquad J_{3r}(y)=2r+k .
$$
For $k=4$ the site is $256E$ and eight halvings suffice.
For $k=3$ the value $27B-1$ is even with odd half
$2389+3456q$. One halving and one odd shortcut give
$(81B-1)/4=64E$, followed by six halvings. Both paths
have $2r+4$ odd departures by the meeting.

## Size and least member

The largest possible $b$ is $2^{r-3}$, attained by pure
halving. For either $e$ construct more first-hit paths
backwards from one. At a current target $v$ prime to three,
double $d$ times, $1\le d\le6$, then take the odd predecessor
$(2^{d+1}v+1)/3$ under $V$. It is integral and prime to three
exactly when $2^{d+1}v$ is two or five modulo nine. The powers
of two run through all six units, so there are two choices.
Every new value exceeds one.

Take $\lfloor e/6\rfloor$ such blocks and finish by doubling
until exactly $e$ doublings have been used. Different choices
give different first-hit paths and hence distinct $b$ by
determinism. The two even counts give disjoint sets, proving
the stated bound and existence at both dates.

Finally $9^r$ is invertible modulo $256$. For $r=32j-2$
one can take $a=1$, since $9^{32}\equiv1$ and
$81\cdot177\equiv1\bmod256$. Substitution gives the displayed
subfamily on the card. Here $X=2^{96j-6}-5\equiv2\bmod3$.
Thus $y=(2X-1)/3$ is an odd integer in $(0,X)$, with
$T y=X$ and $F y=2X$.
