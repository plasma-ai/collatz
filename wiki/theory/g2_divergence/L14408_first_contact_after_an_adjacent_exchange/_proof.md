---
name: theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/_proof
desc: |
  Reduce the last negative odd count difference to a shift by
  four. Project longer visits to small odd starts and count the
  two progressions together at the first inverse crossing.
  Coalescence transfers strict arrivals to the translated start.
tags: []
sources: []
created: 2026-12-23T02:58:18Z
updated: 2026-12-23T02:58:18Z
---

***

The first two parts of
[[theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/_index|L14408]]
use elementary arguments and two
[[theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence/_index|finite computations]].
The observation and conditioning results use L14135 and L13814.

## Equal durations on a suffix

Use $A=110$, $D=101$, $P=A^{m+7}D^7A^5$, $Q=A^{m+7}D^8A^4$
and $n=3m+57$. Each length-$l$ word specifies one class modulo
$2^l$. Indeed adding $2^l$ preserves the first $l$ departures and
adds $3^{J_l}$ to their output, so the two lifts split the next
parity. Each full block grows with multiplier $9/8$ and positive
addition. The only internal multiplier below one is $3/4$ after
the first two bits of $D$. Already $(3/4)(9/8)^3>1$, so every
site at dates 1 through $n$ exceeds the original start.

Call dates through $n$ on $P$ and through $n-2$ on $Q$ protected.
Consider any segment $X_0,\dots,X_l$ of the prescribed path
ending at a protected date, and any positive path
$Y_0,\dots,Y_l$ with $Y_l=X_l$. We prove
$$
 e=J_l(X_0)-J_l(Y_0)\ge0,\qquad
               4Y_0+1\ge3^e(4X_0+1).                            \tag{1}
$$
If $X_0$ is at the original date zero and $e=0$, we also prove
$Y_0=X_0$.

Let $j_i=e+J_i(Y_0)-J_i(X_0)$, the remaining odd count on $X$
minus that on $Y$. Put
$$
 c_i=2^i3^{-J_i(X_0)},\qquad
 Z_i=c_i\big[3^{-j_i}(4Y_i+1)-(4X_i+1)\big].
$$
The identity $2(4Tx+1)=3^{x\bmod2}(4x+2)$ gives
$$
             Z_{i+1}-Z_i=c_i(3^{-j_i}-1),\qquad j_l=Z_l=0.       \tag{2}
$$
If $j_i\ge0$ throughout, $Z_0\ge0$ gives (1).

Suppose $j_{i-1}$ is the last negative value. Then $j_i=0$,
$X$ has just halved and $Y$ has just stepped from odd. The
halving follows an odd step in the full prescription, since the
word starts odd and has no $00$. Thus $X_i,Y_i$ are respectively
1 and 2 modulo three. They differ, so $i<l$. The next reference
bit is one, forcing the same on $Y$ since $j_{i+1}\ge0$.
As $Z_i\ge0$, we have
$$
                       d=Y_i-X_i>0,\qquad d\equiv4\pmod6 .
$$

From this boundary write $p_q$ for the number of ones among
the next $q$ reference bits, completing the word and continuing by
$A$ blocks for the purpose of an infinite sum. For $q\le l-i$
we have $j_{i+q}\le q-p_q$. Summing (2) from $i$ and dividing by
$c_i$ gives
$$
 4d\le\sum_{q<l-i}\left(2^q3^{-p_q}-(2/3)^q\right)
            <S-3,\qquad S=\sum_{q\ge0}2^q3^{-p_q}.               \tag{3}
$$
All omitted differences are nonnegative and some are positive.
At a block boundary $S\le27$ since each block contributes at
most $3$ times the initial weight, with successive weights in
ratio $8/9$. Immediately after the zero in $D$ the bound is
$1+(2/3)27=19$. Thus the only possibility is $d=4$ after $A$.

With no negative $j_i$, a tie $e=0$ at the origin likewise obeys
(3) starting at zero if $Y_0>X_0$. For $l\ge2$ the competitor must
copy the first two ones, forcing $4\mid Y_0-X_0$. Once again
only four is possible. For $l=0,1$ equal counts and a common
endpoint already give the same start.

## The shift by four

From the origin or a boundary just after $A$, compare a reference
site $w$ with $w+4$. We need a later tie in both value and count
with the shifted count never below the reference count before
the tie. On an initial $A^k$,
$$
          T^{3k}w+5=(9/8)^k(w+5),\qquad 8^k\mid w+5 .
$$
The site $w+4$ therefore starts with $3k$ ones, since an odd
step multiplies the site plus one by $3/2$. There is no tie
during this part. The first two steps preserve distinctness and
the first zero puts the shifted count strictly ahead. This
also handles a pure final string of $A$ blocks.

Otherwise the remaining full word is $A^kD^jA^{12-j}$ with
$j=7,8$. If $k>24$, the lead of $k$ exceeds the remaining 24
reference ones. For $0\le k\le24$ the finite comparison gives

| $j$ | $k$ with a tie before a deficit | First tie from the boundary |
| --- | --- | --- |
| 7 | none | none |
| 8 | $7,8,9,10$ | $3k+35$ |

To reproduce the table, for word length $l'$ and bits $b_i$
compute $C_0=0$, $C_{i+1}=3^{b_i}C_i+2^i b_i$.
Take $w$ in $[1,2^{l'}]$ congruent to
$-C_{l'}3^{-\sum b_i}\bmod 2^{l'}$. Step $w,w+4$ together,
testing the two equalities at each date until a tie, a deficit
or the end. Lifting both by a multiple of $2^{l'}$ preserves
both words and adds equal amounts to the two sites at every
date of equal counts. The table therefore covers every lift.

All the ties occur at absolute date $3(m+7)+35=n-1$ on $Q$.
This excludes the last negative value and the nontrivial
initial tie at every protected date, proving (1) and uniqueness
at the origin.

For a start $x$ in $Q$, put $w=T^{3m}x$ and
$z=(x+5)/2^m-1$. As $8^{m+7}\mid x+5$, we have $0<z<x$
and $z$ starts with $2m$ ones. Thus
$$
            T^{2m}z+1=(9/8)^m(x+5)=w+5 .
$$
The row $j=8,k=7$ supplies a meeting after 56 more steps,
with equal counts from that boundary. At $n-1$ the visitor
has saved $m$ steps and the two odd counts equal $2m+38$.

## Visitors with a bounded excess

Suppose $T^s z=T^t x$ with $0<z<x$, $t$ protected and
$3^M\mid x$. If $s\le t$, (1) on the suffix of length $s$
gives $z\ge T^{t-s}x\ge x$. Thus $r=s-t>0$. Set
$$
 Y=T^r z,\quad k=J_r(z),\quad e=J_t(x)-J_t(Y),\quad
 D_0=Y-3^e x,\qquad S_t(u)=\sum_{i<t}2^i3^{-J_i(u)}.
$$
By (1) and (2) for the last $t$ steps,
$$
 e\ge0,\qquad
 3^e-1\le4D_0=3^e(1+S_t(x))-1-S_t(Y)<28\cdot3^e ,               \tag{4}
$$
using the aligned block bound 27. Also $e=0$ forces $Y=x$.

If $k-e\le M$, the integer $w=z-2^r3^{e-k}x$ has the same
first $r$ parities as $z$ under the same formulas on signed
integers. Thus $T^r w=D_0$. When $e=0$, zero has only zero
as predecessor, forcing $w=0$, $k=0$ and $z=2^r x$, impossible.
Otherwise $D_0>0$ implies $w>0$, since nonpositive inputs
stay nonpositive. From $z<x$ we get $2^r<3^{k-e}$, so
$$
             D_0\ge 3^k w/2^r>3^e w,\qquad 1\le w<7 .
$$
None of these six inputs ever exceeds three times itself.
The odd inputs follow $3,5,8,4,2,1,2$ or a suffix or the
cycle, and the even inputs first halve. This proves
$s-t\ge k-e=J_s(z)-J_t(x)>M$.

## A lower bound on the size at a cut

Take $M\ge265$ and test just $t=n$ on $P$ and $t=n-2$ on $Q$.
Any earlier meeting persists at the tested date. Since $3\mid x$,
only doubling can be used backwards from $x$, so $e=0$ is
impossible. For $a=m+7$ and $\rho=8/9$ the finite sum is
$$
 \begin{aligned}
 S_t(x)&=19-\rho^a\Delta_*,\\
 \Delta_P&=8\rho^7+19\rho^{12}-8,\qquad
 \Delta_Q=8\rho^8+18\rho^{11}-8.
 \end{aligned}                                                   \tag{5}
$$
Use $\Delta_*$ for the corresponding word. Prepending $A,D$
sends a sum $s'$ to $19/9+\rho s'$
and $3+\rho s'$ respectively. The tested part after $A^a$
on $Q$ is $D^8 A^3 1$. Both deficits exceed $1/100$ by
multiplication. Since $t\ge3a+34$ we have
$3(2/3)^t<\rho^a/100$. Using $S_t(Y)\ge3-3(2/3)^t$ in (4)
gives $4D_0<20\cdot3^e-4$, hence $D_0\le5\cdot3^e-2$.

Cut the first $r$ steps of $z$ immediately before the first
of their last $M+e$ odd departures. Write $h$ for the remaining
duration to $Y$ and $v$ for the odd cut site. Since $k>M+e$,
the approach from $z$ to $v$ is nonempty. Put $x=3^M u$ and
$R=2^h/3^M$. Subtracting $2^h u$ from $v$ preserves the
remaining $h$ bits and subtracts $3^e x$ from $Y$. Thus
$$
 \begin{aligned}
 v&=2^h u+b=Rx+b,\qquad b>0\ \text{odd},\\
 T^h b&=D_0,\qquad J_h(b)=M+e,\qquad
 b\le RD_0/3^e<5R .
 \end{aligned}                                                   \tag{6}
$$
Here positivity again follows by sign, and the last bound
uses the forward multiplier. For $e=1$ we have $b\le13R/3$.

The second finite input is
$$
 \max_{\substack{1\le b<14\,000\,000\\ b\ \mathrm{odd}}}
       \max_{h\ge0}(2J_h(b)-h)=92,\qquad
       \text{least maximizing } b=8\,400\,511 .                  \tag{7}
$$
For $b=1$ the maximum is one by the two-cycle. For each larger
odd $b$ in order, start at score zero and add one on odd
departures, subtract one on even departures. Stop at the first
smaller odd site. The maximum is the larger of the prefix peak
and the score at that site plus its stored maximum. The
[full check](evidence/main.py) reaches such a cut in every
case and verifies (7). This induction uses no assumption about
termination beyond the finite calculation.

If $R\le2\cdot10^6$, then $b<10^7$ and (7) implies
$h\ge2(M+e)-92\ge2M-90$. But
$$
 R=\frac{2^{440}}{3^{265}}(4/3)^{M-265}2^{h-(2M-90)},\qquad
               10^6<2^{440}/3^{265}<2^{20}.
$$
Only $h=2M-90$ and $265\le M\le267$ remain, forcing $e=1$
and surplus 92. Then
$b\le(13/3)(16/9)2^{20}<8\,400\,511$, contradicting first
attainment in (7). Hence $R>W=2\cdot10^6$.

## Removing long incoming paths

Fix $m,M$. One may optionally prescribe an extra one at date
$n$ on each progression. Write $\epsilon=1$ in this case and
$\epsilon=0$ otherwise. The modulus on each side is
$2^{n+\epsilon}3^M$.

We derive the needed truncation bound by the last visit
argument in
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_proof|L14217]].
For starts through $X$, the tested targets and all smaller
sources lie in $I_0=[1,2^n\lfloor X\rfloor]\cap\mathbb Z$,
since $Tx\le2x$. At most $H\,\#T^H(I_0)$ distinct targets in
$I_0$ can be reached from $I_0$ in $s\ge H$ steps. Indeed take
the last date $i\le s-H$ in $I_0$ on such a path. From the
site at $i+H$ the target is among the first $H$ visits to $I_0$,
counting the new initial site if applicable. If $i=s-H$ it
is the target itself. Otherwise no visit intervenes through
$s-H$ and only $H$ dates remain.

For fixed $H$, the mean of $\sqrt G$ over complete binary
periods for $G=3^{J_H}/2^H$ is $\theta^H$, with
$\theta=(1+\sqrt3)/(2\sqrt2)<1$. Hence the fraction with
$G>\theta^{2H/3}$ is at most $\theta^{2H/3}+o(1)$ as
$X\to\infty$. The other images are at most
$\#I_0\cdot\theta^{2H/3}+(3/2)^H$, by summing the additive
terms. The target $T^t x$ is injective on its fixed progression.
Thus the upper relative density of starts with a visit of
duration at least $H$ is $O_{m,M}(H\theta^{2H/3})$.

At any fixed deadline the event is eventually a finite union
of classes. For each inverse word of length $s$ with $q$ odd
inversions the source for target $y$ is $(2^s y-C)/3^q$ for
a fixed integer $C$. Integrality imposes a ternary congruence,
since the target is affine with dyadic coefficients. Each odd
inverse tests divisibility by three before dividing, and the
remaining powers of two are units modulo three, so integrality
at the end implies it throughout. Legal inverse steps preserve
positivity. The comparison to the original start is affine and
eventually constant for this word. Thus fixed deadlines, on
one side or jointly after any fixed translation between the
classes, give densities. The preceding tail estimate implies
existence of the unrestricted densities by letting deadlines
increase with the translation fixed.

## One set of ternary tests for the pair

Choose $H\ge M+4$ **before** choosing the translation, large
enough that the two upper relative losses from the preceding
argument sum to less than $10^{-13}$. They concern each fixed
progression separately. For the desired precision $p$ take
$d>0$ with
$$
          3^{\max(H,p)}\mid d,\qquad
          3^{M+2m+30}d\equiv-1\pmod{2^{14+\epsilon}}.
$$
Put $a_0=3m+43$, $I=2^{a_0}3^M d$ and $x'=x+I$. Through
$a_0$ steps there are $2m+29$ odd departures. Thus the
increment at that date is $\Delta=3^{M+2m+29}d$. The original
site is 1 modulo four since the pair there is $10$.
The new site is 2 modulo four since $3\Delta\equiv-1\bmod4$.
It gives $01$, and after the pair the increment is
$(3\Delta+1)/4$, divisible by $2^{12+\epsilon}$. This
preserves all remaining prescribed bits. Translation takes
the first progression onto the second up to finitely many
initial terms, so each tail bound still applies.

For either input and any witness of duration at most $H$, the
multiplier of its approach to $v$ in (6) exceeds $R$ for all
sufficiently large starts. Otherwise the approach has slope
strictly below $R$ by unique factorization, as equality would
give $3^{q+M}=2^{l+h}$ for $l$ steps and $q$ odds. Its bounded
additive term cannot give $v>Rx$ from $z<x$ for large $x$.
There are only finitely many possible durations and words.
The argument on the second side uses $x'$ in place of $x$.

For fixed $h,b$ read the approach backwards from $v$, stopping
at the first length $l$ with $q$ odd inversions for which
$3^q/2^l>R$. The reverse word forces one residue of $v$
modulo $3^q$, hence one of $u$ in (6). The second side uses
$u'=u+2^{a_0}d$, identical modulo $3^q$ since $q\le H$.
In the first progression $u$ varies by $2^{n+\epsilon}$,
so the relative density is $3^{-q}$. Drop every condition
selecting the cut or the side. The stopped words are prefix
free in reverse order, and
$$
                 3^{-q}<R^{-2}\frac{3^q}{4^l}.
$$
The last weights sum to at most one, being probabilities for
independent inverse letters of odd probability $3/4$. This
bounds the cost for **both** progressions by $R^{-2}$ for
each $h,b$. At most $(5R+1)/2$ positive odd offsets occur
at each $h$. The possible $R$ double with $h$, so the upper
relative density of any failure, including long paths, is at most
$$
  \sum_{h:\,2^h/3^M>W}\frac{5R+1}{2R^2}+10^{-13}
   \le\frac5W+\frac{2}{3W^2}+10^{-13}
   <\frac{2500001}{10^{12}}.                                    \tag{8}
$$
The sum bounds a finite union for the fixed $H$. Density for
the unrestricted event uses the second limit of deadlines
with this $I$ unchanged.

If the extra one is prescribed, the last three bits before
it are $110$. The consecutive odd sites at $n-2,n$ have
indices $2m+37,2m+38$ starting at zero. The visitor at
$n-1$ continues by a halving without changing its odd count.
This gives the stated odd-site comparison.

## Simultaneous exceptions

Put $g=M+4$, $h=2M+2$ and require
$2^h u+2\equiv0\pmod{3^g}$. This has relative density $3^{-g}$
and holds on the second side as well. With $v=2^h u+1$ put
$$
 z=2^g(v+1)/3^g-1=(64/81)(8/9)^M x+2(2/3)^g-1 .
$$
This positive integer is below $x$. Its first $g$ steps are
odd and end at $v$. The next $h$ steps copy the word of one
and give $T^h v=3^{M+1}u+1=3x+1$ by lifting. One halving
reaches $Tx$. Date zero is impossible at a multiple of three.
This proves first contact at one for both inputs on this class.

## Late observations and strict arrivals

For fixed $I$, use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135 at zero count offset]]
on intervals of $2^L$ consecutive integers. The upper relative
density on the prescribed progression of pairs failing to
agree in site and count by $L$ is $O_{I,m,M}(L^{-1/2})$.
Indeed take $X\to\infty$ with $L$ fixed, discarding the last
incomplete interval and paying at most the fixed reciprocal
density of the progression. Agreement persists. Taking $L$
large proves agreement with probability tending to one at
any integer date $h(X)\to\infty$.

Fix an odd $y$ prime to three. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
the relative density of strict arrivals at $y$ on every fixed
odd class modulo $2^{d+1}3^f$ is the same positive number
$\lambda_y=2b_y/y$. This follows by dividing by the count of
the whole class. The finite deadline events for the pair are
unions of such classes up to finite errors. Thus requiring
strict arrival of the first member multiplies their densities
by $\lambda_y$. Since the absolute truncation loss tends to
zero, the same holds for the unrestricted event.

We show that requiring both members to arrive strictly at a
common date and count has the same effect. Fix $K>L$ and
suppose the paths agree in site and count by $L$. Discard
finitely many starts to ensure any arrival at $y$ is later
than $K$, since $T^i x\ge x/2^i$. If either member $u_0$
arrives strictly at $r$, its partner reaches $y$ then with
the same count. A failure of strictness on the partner must
occur before $L$, implying $2^{r/128}y\ge x2^{-L}$. By
strictness at $K$ this requires
$$
                     T^K u_0>x2^{-L-K/128}.
$$
For fixed $L$ the upper relative density of this last event
tends to zero as $K\to\infty$. Indeed $u_0/x\to1$ and the
additive term is bounded for fixed $K$, so for large $x$ the
multiplier exceeds $2^{-L-K/128}/2$. On a complete binary
period the odd count has law $\operatorname{Bin}(K,1/2)$.
The fraction exceeding this multiplier threshold tends to
zero because $1-(\log_2 3)/2>1/128$. Restriction to our fixed
progression costs only a constant factor. Send $X$ to infinity
first, then $K$, then $L$. This proves the joint conditioning
claim. The density of simultaneous strict arrivals is positive,
so late agreement still has probability tending to one under
this conditioning.

Finally on a pair satisfying the two first contact conditions
and late agreement, the two allowed observations coincide.
The initial trits agree by construction, the swapped bits
have the same sum and the common state determines all later
states. The correct decisions differ. Choosing a member by a
fair coin forces conditional error $1/2$ on every such pair
even with randomization. Equation (8) gives the lower limit
with or without the strict arrival condition.
