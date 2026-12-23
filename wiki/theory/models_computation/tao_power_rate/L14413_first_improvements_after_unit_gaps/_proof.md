---
name: theory/models_computation/tao_power_rate/L14413_first_improvements_after_unit_gaps/_proof
desc: |
  Translate the common site to one to compare all inverse
  prefixes. After an exit by two, translate the run start to
  minus one. A recurrence for reverse magnitudes bounds the
  possible saving, with two explicit words attaining the cutoffs.
tags: []
sources: []
created: 2026-12-23T03:04:51Z
updated: 2026-12-23T03:04:51Z
---

# theory/models_computation/tao_power_rate/L14413_first_improvements_after_unit_gaps/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14413_first_improvements_after_unit_gaps/_index|L14413]]
by comparing affine gap lists of equal length. We use the
notation of the statement. All the estimates are elementary.

## Depth and the common site

One odd return takes $g(x)$ steps of the positive shortcut map
$T(2u)=u$, $T(2u+1)=3u+2$. If two units reach the same odd site
at depth $j$ with gap totals $A,B$, initial delays can make their
times equal. At any common time $t\ge\max(A,B)$ obtained this way,
the scaled starts are $2^{t-A}u,2^{t-B}v$. This gives exactly
the comparison in the statement. A synchronized meeting with
equal odd counts at an even site continues to the next odd site
without another odd departure. Zero odd departures cannot give a
strict saving. Once a saving holds it persists at every later
odd depth, including on periodic paths.

Write $p_0=16n+1$. Both $p_0$ and $4p_0+1$ reach $q$ in one
return, with gaps two and four respectively. Only the specified
one is used. For $j\ge3$ and $b$ odd, a gap two takes
$1+2^j b$ to $1+2^{j-2}3b$. Starting at $q=1+2^{a+2}3d$,
we have exponent $c\in\{1,2\}$ after $r$ returns. Thus
$S^L v=y$. All prefix gaps are two except that the initial
gap is four when $v=4p_0+1$. Call this the exceptional prefix. It has
$L\ge1$ and $3\mid p_0$. We have $G=1$ for $c=1$ and
$G=2+v_2(3M+1)\ge3$ for $c=2$.

## Comparing prefixes at a formal value of one

A gap $k\ge1$ acts by $a\mapsto(3a+1)/2^k$, with inverse
$b\mapsto(2^k b-1)/3$. A unit $b$ has a unit predecessor.
Choose $k=1$ or $2$ giving an integer. If it is divisible by
three, increasing $k$ by two replaces it by four times itself
plus one. In particular arbitrary numbers of unit inverse steps
are available.

We also apply the affine formulas formally, without testing
parity. An identity carrying a positive integer to a positive
odd integer by a prescribed gap list guarantees the actual
gaps. Indeed a nontrivial power of two in a reduced intermediate
denominator would persist to the end, since each step triples,
adds one and divides by a power of two. Thus all intermediate
sites are integers. Reversing from the odd terminal makes
every preceding site positive and odd. Every site except
possibly the start is prime to three by the forward formula.

Take any $l\ge0$ further gaps from $y$ of sum $B$. Compare a
rival ending at the same terminal at depth $L+l$, with prefix
sum $C$ through $L$ steps and sum $B+A$ thereafter. First set
$y=1$ in the reference formulas and reverse the rival from the
resulting formal terminal. Let $w$ be its formal site at depth
$L$ and $U$ its formal start.

All its formal sites are dyadic rationals. The actual terminal
minus the formal one is $3^l(y-1)/2^B$, divisible by $3^{l+r+1}$
in the dyadic rationals. Each inverse step loses just one
factor of three and $L\le r+1$. At the position of $y$ the
actual rival exceeds $w$ by $2^A(y-1)$. Thus $w$ is nonzero
modulo three. The same holds at every later position.

Compare the weighted formal starts $2^{2L-C-A}U$. Restoring
the actual terminal adds $4^L(y-1)/3^L$ to every such value by
the inverse slope. This weighting differs from the one in the
statement only by a common factor. The original formal start is
one, or five on the exceptional prefix, so its weighted value is
one or $5/4$ respectively.

**Prefix test.** A rival with $w$ a positive integer and
$R=2^{-A}w\ge1$ cannot improve. Indeed earlier formal inverse
steps give positive odd integers by dyadicity. Telescoping along
the prefix gives
$$
 2^{2L-C-A}U
   = R\prod_{\text{prefix departures }a}\frac{4a}{3a+1}\ge R .
 \tag{1}
$$
To beat $5/4$ we would need $A\ge0$, since otherwise $R\ge2$.
Then $w$ is odd by the even perturbation. A departure at least
five contributes at least $5/4$. A three must lead to five,
since the next site is odd. If that five is $w$, then
$R=5/2^A\ge1$ gives $R\ge5/4$ as well. Thus all departures
would have to be one. This forces $w=1$, $C=2L$ and $A=0$.
Restoring the actual terminal then gives $p_0$, excluded on
this branch. In particular taking $l=0$ protects both prefixes
through $L$.

Conversely, suppose a unit $y'$ reaches the same terminal in
$l$ returns with gap change $A$ and $y'<2^A(y-1)$. Its formal
value $w$ is negative. Prepend any $L$ unit predecessors.
The formal start stays negative, proving a strict saving.

## A test using sums of final gaps

For the two run families, replacing $y$ by one makes $x$ equal
formally to
$$
 f=\begin{cases}1&c=1,\\2^{2-G}&c=2.\end{cases}
$$
Write $V$ for the rival formal value at the position of $x$,
and $\delta$ for the rival excess in total gap from there.
Suppose
$$
 \delta\ge0,\qquad V=2^\delta f+e,\qquad
 e\in\mathbb Z_{\ge0},\qquad \delta=0\ \Longrightarrow\ e=0 .
 \tag{2}
$$
For $c=1$ we have $w=V$ and $A=\delta$, so (1) applies. For
$c=2$ let $k$ be the preceding rival gap. Then
$$
 A=k+\delta-G,\qquad 3w=2^{A+2}+2^k e-1 .
$$
The only possibility with $A<-2$ is $G=4,k=1,\delta=0$,
giving the nondyadic $w=-1/6$. Otherwise $w$ is a nonnegative
integer by dyadicity and cannot be zero by the unit test.
For $A<0$ we get $R\ge2$. For $A\ge0$ we have
$R\ge(4-2^{-A})/3\ge1$. This proves the obstruction (2).

Here is a sufficient condition for (2). In lists of $s$ gaps
from $x$, let $B_i$ and $B'_i$ sum the final $i$ gaps of the
reference and rival, respectively. Suppose $B'_i\ge B_i$ for
each $i$, with equal totals only for identical lists. The
reference terminal is
$$
 3^s f/2^{B_s}+\sum_{i=1}^s 3^{i-1}/2^{B_i}.
$$
The rival offset is at most the displayed sum term by term.
Equating the terminals gives $e\ge0$, and multiplication by
$2^{B'_s}$ gives $3^s e\in\mathbb Z$. Since $e$ is dyadic,
this proves (2).

## The run and the first two returns

At the first return from $y$, a rival gap $k$ has the parity
of $G$ since the terminal determines $2^G$ modulo three.
For $G\le4$ its formal predecessor
$w=(2^{k-G+2}-1)/3$ cannot have $k<G$, since that would give
zero. If $k\ge G$ then $w$ is a positive integer with
$R=(4-2^{G-k})/3\ge1$. For $G\ge5$ we have $M\equiv5\bmod8$.
The unit $(M-1)/4$ reaches $Sy$ with gap $G-4$ and is below
$(y-1)/16$, so both first improve at $L+1$.

Consider $m$ gaps one from $x$ followed by $h\le2$. Here we
can also allow $m=0$. The last rival gap must be at least $h$
by parity, and all others from $x$ have minimum one. Thus (2)
applies. Taking the last gap to be one protects every partial
run, including the depth just before an exit.

For $m\ge1$ write $x=2^{m+1}b-1$ and $Z=S^m x=2\cdot3^m b-1$,
using $Sx+1=3(x+1)/2$ on a gap one. Suppose $h\ge3$.
Then $Z\equiv5\bmod8$. From $t=(x-1)/2$, use
$$
                 1^{m-1},2,h-2 .                              \tag{3}
$$
After the initial ones the numerator $3S^{m-1}t+1$ is $Z-1$.
The gap two gives $(Z-1)/4$, whose numerator is $(3Z+1)/4$.
Thus (3) saves one shortcut and reaches the same terminal.

We record how to extend **any** such replacement from $t$ saving
one shortcut at equal odd depth. The start $4t+1=2x-1$ adds
two to its first gap with the same endpoint.

* For $c=1$ take $2q-1$ from the $q$ side. It follows the
  original $r$ twos to $2x-1$ and is below $2q$ with one
  additional shortcut. On the $p$ side, $2p_0-1$ follows
  $r+1$ twos to $2x-1$. For $n\equiv2\bmod3$ this is a unit
  below $p/2$ with one fewer shortcut overall. For
  $n\equiv1\bmod3$ use $4(2p_0-1)+1<8p$, a unit with three
  additional shortcuts. The prefix identities follow by
  applying the gap two formula to $2a-1$ at each step.
* For $c=2,G=3$ the condition $x\equiv3\bmod4$ gives
  $M\equiv7\bmod8$. Use the unit $(M-1)/2$ at $y$ with gap
  one to $t$. The total change is $-3$.
  For $c=2,G=4$ use the unit $2M-1$ with gap two to $2x-1$,
  for a change of $-1$. Both substituted units are strictly
  below $2^A(y-1)$ for their respective changes $A$. Thus the
  prefix comparison applies on both sides.

This proves the run test and handles $G=1$ at the second return
by taking $m=1$. For $G=3,4$ it remains to treat a single gap
$H$ from $x=Sy$ when $H\ge3$. If $G=4$ and $H=3,4$, shortening
$H$ by two requires $(x-1)/4$, divisible by three since
$x\equiv1\bmod3$. Equal or larger final gaps satisfy (2).
The remaining cases have the following replacements at $y$.
$$
\begin{array}{c|c|c|c|c}
 (G,H)& y'& \text{new gaps}& Sy'& A\\ \hline
 (3,H),\ H\ge3 &2M-1&4,H-2&(3M-1)/8&-1\\
 (4,H),\ H\ge5 &2M-13&7,H-4&(3M-19)/64&-1
\end{array}
$$
Indeed $x=(3M+1)/2^{G-2}$. The hypotheses give respectively
$M\equiv3\bmod16$ and $M\equiv113\bmod128$ from $3x+1$.
Thus $y'$ is a positive unit, $Sy'$ is odd, and its numerator
$3Sy'+1$ is $3x+1$ divided by four or sixteen respectively.
Both starts are below $(y-1)/2$. This completes the first
two returns.

## Shortening the gap after a two

From now on $h=2$, $s=m+1$, $z=S^s x$ and $J=g(z)$. We have
$$
 z=(3^s b-1)/2\equiv1\pmod3 .
$$
Compare at $D+1$. With the same final gap $J$ a rival would
already improve at $D$. With a larger final gap the increase
is at least two, covering even a decrease from two to one in
the preceding gap. All final sums dominate with strictly
larger total, so (2) applies.

The only remaining last gaps are $J-2d'$ with $1\le2d'<J$
and $d'$ a positive integer. Write $a'=2d'+1$. The rival
predecessor must be
$$
 z'=\frac{z-(4^{d'}-1)/3}{4^{d'}} .
$$
In particular $d'=1$ gives $(z-1)/4$, a nonunit. This proves
the result for $J\le4$.

For the remaining possibilities temporarily set $x=-1$.
Then $z=-1/2$. From the resulting $z'=-u_0$, reverse another
$s$ gaps $k_1,\ldots,k_s$ in that order. Write the formal sites
as $-u_i$ and put
$$
 \begin{aligned}
 u_0&=(1+2^{-a'})/3,\qquad u_i=(2^{k_i}u_{i-1}+1)/3,\\
 K_i&=k_1+\cdots+k_i,\qquad C_i=2^{i+a'-K_i}u_i,\qquad K_0=0,\\
 \delta&=K_s-s-a',\qquad C_s=2^{-\delta}u_s .
 \end{aligned}                                                  \tag{4}
$$
The perturbation at $z'$ is $3^s b/2^{a'}$. Reversing $i$
gaps leaves $3^{s-i}2^{K_i-a'}b$. Hence every $u_i$ is dyadic
for an actual rival. For $i<s$ it is a unit modulo three.
At $i=s$ we use no such unit condition. The actual rival at
the position of $x$ is $2^\delta(x+1)-u_s$. Returning
to the substitution $y=1$ gives
$$
                 V=2^\delta(f+1)-u_s .                         \tag{5}
$$
Consequently if $u_s$ is an integer at least two and $C_s<1$,
we get $\delta>0$ and (2) with $e=2^\delta-u_s$.

## The exact bound for shortening by four

At $J=5,6$ only $d'=2$ remains, so $a'=5$ and $u_0=11/32$.
We show for $s\ge7$ that
$$
        u_7\ge5,\qquad C_7\le5/4,\qquad
        C_s<1\ \text{if }s\ge8 .                               \tag{6}
$$
Two useful identities from (4) are
$$
 3C_i=2C_{i-1}+2^{i+5-K_i},\qquad
 \frac{C_i}{C_{i-1}}=\frac{2u_i}{3u_i-1} .
$$

The first gap is odd by reduction modulo three. A one gives
$9/16$, excluded modulo three. For $k_1=3$ we get $u_1=5/4$
and $k_2$ even. When $k_2\ge4$ we have $u_2\ge7$ and $C_2\le7$.
For $k_1\ge5$ we have $u_1\ge4$, $C_1\le8$ and $K_2\ge8$,
since $(5,1)$ gives three and $(5,2)$ gives $17/3$.
Then $u_2\ge 2^{K_2}u_0/9>5$ and $C_2\le11/2$.

In these cases $u_2$ and all later magnitudes are odd integers
at least five. Indeed $K_2\ge7$ has cleared the binary
denominator, and an odd integer above $11/3$ is at least five.
Each ratio from $i=3$ is at most $5/7$. Two successive ratios
have product at most $(5/7)(7/10)=1/2$, since five cannot follow
five in (4). Hence $C_7\le7(1/2)^2(5/7)=5/4$.

The remaining pair $(3,2)$ gives $u_2=2$. The next gap is even,
and two gives three, forbidden at this position. Thus
$u_3\ge11$, $C_3\le11/2$. A five or seven would require the
preceding odd magnitude to be seven or five, respectively.
Nine is excluded modulo three through step six. Hence
$u_4,u_5,u_6\ge11$ and $u_7\ge9$, giving
$$
 C_7\le(11/2)(11/16)^3(9/13)<5/4 .
$$
One further ratio at most $5/7$ proves (6). Thus for $s\ge8$
the comparison after (5) excludes improvement.

For $s=7$ and $c=1$, (6) gives $\delta\ge2$ and
$V\ge3\cdot2^\delta/4$. Here $V=w$ is odd, by its even
perturbation, and prime to three. If $\delta=2$ we get
$V\ge5$. Otherwise $V\ge3\cdot2^\delta/4+1$. Since $r\ge1$
there is a preceding gap $k$. Including it gives normalized
cost
$$
           \frac{4(V-2^{-k})}{3\cdot2^\delta}>1 .
$$
On the exceptional prefix there is a second preceding
departure. It must be at least five because both one and
three reach one in two odd returns and $V\ge5$. Its factor
in (1) is at least $5/4$. This excludes improvement for
$s=7,c=1$ as well.

## Attaining the cutoffs

For $2\le s\le7$ take the first $s$ reverse gaps of
$(3,4,1,2,1,2,1)$ before the shortened final gap $J-4$.
Substitution in (4) gives
$$
 \begin{array}{c|rrrrrr}
  s&2&3&4&5&6&7\\ \hline
  u_s&7&5&7&5&7&5\\
  \delta&0&0&1&1&2&2\\
  C_s&7&5&7/2&5/2&7/4&5/4
 \end{array}
$$
At $s=7$ we use this only for $c=2,G=3$. For $s=7,c=2,G=4$
use $(3,4,1,2,3,1,1)$ instead. From $u_4=7$ the last three
magnitudes are $19,13,9$ and $\delta=3$.

The candidate at $x$ is integral by $2^\delta(x+1)-u_s$.
The prescribed list has the given positive odd terminal, so
the integrality argument above gives a genuine path, including
positivity and oddness of this candidate.

For $s\le5$, and for $s=6,c=2$, (5) gives $V\le-1$.
If the actual candidate is divisible by three, replace it by
four times itself plus one, increasing the first gap by two.
Its formal value stays negative. Prepend any required unit
predecessors. Every earlier formal value stays negative, which
proves strict improvement.

At $s=6,c=1$ and $s=7,c=2$ we have $V=1$. For $c=2$ prepend
a gap two, giving formal one at $y$ and total change
$A=2+\delta-G=1$. For $c=1$ we already have $A=2$ there.
In both cases the actual value is $1+2^A(y-1)$. Prepend
$L$ twos. These inverse steps are integral since $3^L$
divides $y-1$, and leave formal start one. If the actual start
is divisible by three, replace it by four times itself plus
one. The weighted value is at most $(5/4)2^{-A}<1$.
This proves first improvement at $D+1$ in precisely the
stated cases for $J=5,6$.

For the example on the card, the displayed references and
rivals have the following gap lists up to $165221$.
$$
 \begin{array}{c|l|c}
 \text{start}&\text{gaps}&\text{total}\\ \hline
 412585&2,1^5,2,5&14\\
 2200453&4,2,1^5,2,5&18\\
 1650337&2,2,1,2,1,4,3,1&16\\
 8801797&4,2,2,1,2,1,4,3,1&20
 \end{array}
$$
The next numerator $3\cdot165221+1=495664$ has valuation four.

For $J=6$ let $k$ be the following gap, of any size.
Use the two lists
$$
 \begin{array}{c|l}
 x&1^m,2,6,k\\
 (x-1)/2&1^{m-1},4,1,1,k+2 .
 \end{array}
$$
The reference value just before its last gap is
$(3^{m+2}b-1)/128$. On the replacement path the three
values after the initial ones are
$(3^m b-1)/8$, $(3^{m+1}b+5)/16$, $(3^{m+2}b+31)/32$.
Both terminals are $(3^{m+3}b+125)/2^{k+7}$, so these
affine identities certify the gaps. The replacement saves
one shortcut and extends to both prefixes exactly as in (3).
For $m>4+c$ this is the first improvement, at $D+2$.

## Bounds for general following gaps

Consider a shortening by $2d'$ as in (4) with $m\ge7d'+3$.
The recurrence for $3C_i$ holds with $a'$ in place of five.
Since $K_i\ge i$,
induction gives $C_i\le2^{a'}$. At step $a'$ the dyadic
magnitude is integral because each step removes at least
one power of two from any remaining binary denominator.
No first arrival at one is possible. Its immediate predecessor
would be $2^{1-k_i}$, whereas $1/3<u_0<1/2$ and all later
magnitudes exceed $1/2$. Hence $u_{a'}\ge2$ and every later
magnitude is an odd integer at least three. The ratios are
then at most $3/4$. For $m\ge7d'+3$ this gives
$$
 C_s\le2^{2d'+1}(3/4)^{5d'+3}<1 .
$$
The right side is below one at $d'=1$ and has successive
ratio $4(3/4)^5<1$. By (5) no improvement is possible.
Taking the largest possible $d'$ proves the first bound.

Conversely suppose $J\ge7+s\log_2(3/2)$. Of the two largest
positive even shortenings $2d'<J$, choose one for which
$z'=(z-B)/4^{d'}$ is a unit, with $B=(4^{d'}-1)/3$.
Both predecessors are positive odd integers by the last gap formula,
and the two subtractions differ by a power of four, so at
most one is a multiple of three. We have $2d'\ge J-4$,
giving $B>(3/2)^s$.

Write $z=3^D v/2^{H_D(v)}+E$. From the initial
value zero the offset evolves by $E\mapsto(3E+1)/2^g$.
All gaps before $x$ are at least two, so its offset is
less than one. Across the $m$ ones, one plus the offset
multiplies by $3/2$ per step. The closing two gives offset
less than $(3/2)^{m+1}$. Thus $B>E$. Prepend any $D$ unit
predecessors to $z'$ with total gap $C$. Their start divided
by $2^{C+J-2d'}$ is at most
$$
 \frac{z-B}{3^D 2^J}
 <\frac{z-E}{3^D 2^J}=\frac{v}{2^{H_{D+1}(v)}} .
$$
The run test gives the matching lower bound on the first depth.

## Counting the specified successes

Take relative natural densities over $3\nmid n$. The weights
of odd and even $a$ are $1/3$ and $2/3$. Conditional on $a$,
$d$ and hence $M$ are uniform over the odd residues modulo
every fixed power of two. This follows by the Chinese remainder
theorem and also holds on each branch modulo three.

For $c=1$ the condition $H\ge3$ is $M\equiv1\bmod8$.
For $c=2$ the three successes by $L+2$ are respectively
$M\equiv5\bmod8$, $3\bmod16$ and $113\bmod128$ for
$G\ge5$, $G=3$ and $G=4$, with their required second gaps.
These follow from $G=2+v_2(3M+1)$ and the formulas for $x$.
Their conditional fractions total $25/64$, so the combined
fraction is
$$
 \frac13\frac14+\frac23\frac{25}{64}=\frac{11}{32}.
$$

For an odd input uniform on odd binary residues, a gap $k$
has probability $2^{-k}$ and leaves the same uniform law.
Its class modulo $2^{k+1}$ is unique, and each increment by
$2^{k+1}$ translates the next site by six. Thus successive
gaps have this law independently at all fixed lengths.
For $c=1$, $x$ is uniform on $3\bmod4$, fixing the first
one. For $c=2$, $G=3,4$ have conditional probabilities
$1/2,1/4$ respectively, and the next site is uniform on odd
residues in each case by $x=(3M+1)/2^{G-2}$.

Given a first one, the exact length $m\ge1$ has mass $2^{-m}$.
At its exit $h=2$ and $h\ge3$ have equal probabilities.
Beyond the first two returns, the added successes require
$m\ge2$ for $c=1$, or $G=3,4$ and a first one from $x$
for $c=2$, followed in either case by $h\ge3$. This gives
$$
 \frac{11}{32}+\frac13\frac14+
 \frac23\left(\frac12+\frac14\right)\frac12\frac12
 =\frac{53}{96}.
$$
At $h=2$, the next gap is five or six with probability $3/64$.
Taking the two respective cutoffs on $m$ adds
$$
 \frac{3}{64}\frac12
 \left(\frac13\frac{31}{32}+\frac14\frac{63}{64}\right)
 =\frac{437}{32768}.
$$
All calculations reduce to finitely many residue classes by
truncating $a$ and the run length, with geometric tails.
Every fixed positive run length followed by two occurs with
positive relative density in each run family, so the finite
tests allow arbitrarily long waits as the starts vary.
