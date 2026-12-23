---
name: theory/g2_divergence/L14405_delayed_contact_without_extra_affine_congruences/_proof
desc: |
  Reverse the prescribed gaps to classify short arrivals by
  six auxiliary labels. At larger depths a bounded multiplier
  determines the opening blocks. Count larger multipliers by
  first crossings. Expose opposite ends of the word for the
  binary and ternary congruences.
tags: []
sources: []
created: 2026-12-23T02:56:42Z
updated: 2026-12-23T02:56:42Z
---

***

Use $T,S,g,d,k,r,a,L,w,q,x_i,z,Y,V$ from
[[theory/g2_divergence/L14405_delayed_contact_without_extra_affine_congruences/_index|L14405]].
We derive the visitor and digit estimates separately in the
original experiment. All counts use the two integer branches of
$T$. The argument with an auxiliary odd map requires no assumption
about the fate of its orbits.

## The sample

A word of $t$ shortcut departure bits specifies one residue
modulo $2^t$. Indeed, adding $2^t$ to a start preserves those
bits and adds $3^j$ at date $t$ if $j$ of them are odd. The
two lifts thus split the next bit, proving the rule by induction.
The prescribed gaps take $p-1$ steps, where $p=7+5d$, and the
terminal is odd. These $p$ bits and the ternary condition give
one progression of step $2^p3^{a+1}$. Its size in the sample is
$$
             N=2^{L-p}3^{-a-1}+O(1)>2^{9L/10}                    \tag{1}
$$
for large $d$, uniformly in $L$. It is nonempty throughout since
$p=5k/4+2$, $a\le k$ and $L\ge50k$.

The first gap gives $z=(3q+1)/4>3q/4$. The next four gaps
are ones. Every nonempty prefix of a subsequent block has
multiplier at least one. Thus every odd site after $z$ through
$Y$ exceeds $q$. Direct composition gives the two block maps
$$
          x\longmapsto (81x+73)/32,\qquad
          x\longmapsto (81x+85)/32,                              \tag{2}
$$
in the order $1121,1211$. The slope from $z$ to $Y$ follows.

We have $q\equiv4\pmod{27}$, as $23\cdot4-11=81$.
The source $y_*=(8q-5)/9$ is odd, divisible by three and
strictly between $z$ and $q$. Its successive odd returns are
$(4q-1)/3,q,z$, with gaps $1,2,2$. We must exclude all other
visitors below $q$ except $z$. An even visitor would first give
its odd part below $q/2<z$, so we work with odd visitors.

## Reversing the last gaps

Read a path to $Y$ backwards alongside the reference path, for
at most the last $k$ returns. Over an odd reference site $u$
write the competing site as $2^h u+e$, starting at $h=e=0$.
For reference gap $g$ and competing gap $f$ in one inverse step,
$$
            h'=h+f-g,\qquad 3e'=2^f e+2^{h'}-1 .                 \tag{3}
$$
Here $h$ counts the excess of competing halvings on the part
already read. At the first disagreement the common site fixes
the gap parity by integrality modulo three. Since $g\le2$, we
have $f\ge g+2$.

After any disagreement, $h'\ge1$ and $e'$ is positive odd with
$e'<C_g2^{h'}-1$, where $C_1=5,C_2=7$. For the first differing
step this follows directly from (3). In the induction, as long
as $h'\ge1$, use
$(2\cdot7+1)/3=5$, $(4\cdot5+1)/3=7$ and the absence of
consecutive twos in $w$. Indeed the old bound with constant
$C$ gives $3e'<(2^g C+1)2^{h'}-2^f-1$. Oddness also follows
from the two odd sites. The only possible loss of positivity
of the shift is $h=1,g=2,f=1$. The preceding inverse then used
reference gap one and also competing gap one, since it ended
at shift one and could not be the first disagreement. Thus
$3e\equiv3\pmod4$ by (3) and $0<e<9$. Neither $1$ nor $5$
makes $2e/3$ integral. This proves the induction.

A changed source using at most $k$ returns therefore exceeds
$2z>q$. An unchanged one is a reference site. For a path with
at least $k$ returns write $h_i,e_i$ for the shifts and offsets
over $S^i z$, $0\le i\le k$, and $h=h_0,e=e_0$. Put
$H_i=\sum_{j=1}^i w_j$, with $H_0=0$. Dividing (3) by the new
power of two and iterating gives
$$
      \frac e{2^h}
       =\sum_{i=0}^{k-1}\frac{2^{H_i}}{3^{i+1}}(1-2^{-h_i}).       \tag{4}
$$
Since $w$ begins with one and has no $22$, $H_i\le3i/2$.
The tails in (4) are uniformly geometric.

For an infinite continuation by the allowed blocks define
$\omega=\sum_{i\ge0}2^{H_i}/3^{i+1}$. Prepending a gap $g$
acts on a tail value $t$ by $(1+2^g t)/3$. Prepending a block
thus gives $(73+32t)/81$ or $(85+32t)/81$. These maps send
$I=[73/49,85/49]$ into disjoint subintervals of $I$, since
$32(85-73)/49<85-73$. They contract by $32/81$, so any
infinite block list gives a point of $I$ that determines the
list. Prepending the four initial ones sends $t$ to
$1+(16/81)(t-1)$, preserving injectivity. In particular
$$
 0\le e/2^h\le\omega\le 1+\frac{16}{81}\left(\frac{85}{49}-1\right),
 \qquad \frac43(14+23e/2^h)<54 .                                 \tag{5}
$$

## Visitors using at most $r+a$ returns

Take $k+s$ returns with $1\le s\le a+1$. At the cut over $z$
start with the label $b_1=14\cdot2^h+23e$. Invert the $s$
earlier competing gaps by $b'\mapsto(2^f b'-23)/3$. Denote
the final label by $b$ and the total of these gaps by $E$.
The initial difference from 23 times the actual cut is
$$
 23(2^h z+e)-b_1=2^h(23z-14)=2^h\frac34(23q-11).
$$
This is divisible by $3^{a+2}$. Each inverse multiplies the
difference by $2^f/3$, leaving at least one factor of three.
Hence all labels are integral, those after the first inverse
are odd, and divisibility by three agrees with the actual site.
Only the final inverse may produce a multiple of three. At the
source $y$ we get
$$
 23y=b+c(23q-11),\qquad c=\frac{2^{E+h-2}}{3^{s-1}},
 \qquad b<\frac{2^E b_1}{3^s}=\frac{4c}3(14+23e/2^h)<54c .        \tag{6}
$$

All labels are nonsquares modulo 23. The nonzero squares, from
squaring $1$ through $11$, are
$1,2,3,4,6,8,9,12,13,16,18$. Thus $2,3$ are squares and $14$
is a nonsquare. Write $U(b)$ for the odd part of $3b+23$ at
positive odd $b$. Its cycles include $(5,19)$ and $(7,11)$.
Starting at an odd label above $11$ outside these cycles, an
integral inverse is positive and odd. It cannot be on either
cycle because it maps forward to the old label. The only
positive odd nonsquares through $11$ are $5,7,11$, so the
inverse again exceeds $11$.

If $h=0$, we start at $14$. The least inverse gaps from
$14,11,7$ are respectively $2,2,1$, yielding $11,7,-3$.
At $7$ gap three returns to $11$. All other choices give at
least $51$ outside the cycles. The exit to $-3$ must be final.
For $b\ge11$ the first forward correction in (6) gives
$56c/3\ge b+23/3$, so $c\ge1$ and $y\ge q$. At $7$ we have
$c\ge4/3$. At $-3$ the initial gaps in reverse are $2,2$,
then some number $j\ge0$ of pairs $3,2$, then $1$, giving
$c=(8/9)(32/9)^j$. Only $j=0$ gives $y<q$, precisely $y_*$.

If $h>0$, then $b_1$ is odd and at least $51$, so $b>11$.
A visitor $y<q$ requires $c<1$, which forces $s\ge2$ by (6).
Retaining the first two forward corrections gives
$$
 b+\frac{23}3\left(1+\frac23\right)
          \le \frac{2^E b_1}{3^s}<54 .
$$
Indeed the second correction is $23\cdot2^{f_1}/9$ for the
first forward gap $f_1$. The odd nonsquares from $13$ through
$41$ are $15,17,19,21,33,37$. Their paths under $U$ are covered
by the two cycles and
$$
 \begin{aligned}
 15&\to17\to37\to67\to7,\\
 33&\to61\to103\to83\to17,\\
 21&\to43\to19 .
 \end{aligned}
$$
For $h>0$ the forward path must reach the odd label $b_1$.
By (5), $b_1\le103$ allows only $51$ or $79$ from $h=1,2$
and $e=1$. Neither occurs. This finishes the bounded count.

## A bounded multiplier fixes the opening blocks

Every additional odd visitor below $q$ must use more than
$m_0=r+a$ returns. Its odd site $v$ exactly $m_0$ returns
before $Y$ is a unit, since an odd return always gives a unit.
Apply (6) at $v$ with $s=a+1$. The negative label is excluded
by the unit condition. Thus
$$
 23v=b+c(23q-11),\qquad c=2^{E+h-2}/3^a,\quad 0<b<54c,
 \qquad v>c(q-1).                                                \tag{7}
$$

Fix $W>1$ and a positive integer $M$. We claim that eventually,
over all possible $q$, the chance over $w$ of even one such cut
with $c\le W$ is at most $\lceil54W\rceil 2^{-M}$.

Fix a positive label $b<54W$. Let $B_j=U^j(b)$ and let $G_j$
sum the first $j$ halving counts for $U$. The labels on the
forward path from $b$ to $b_1$ are odd apart from the possible
last label $14$ when $h=0$. In that case $U$ takes one further
halving to reach $7$. Thus in both cases
$$
 Z_j=\frac{2^{G_j}B_j}{3^j}
     =b\prod_{i<j}\left(1+\frac{23}{3B_i}\right),\qquad
 Z_{a+1}=\frac{4c}3(14+23e/2^h)<54W .                            \tag{8}
$$
If such cuts recur along a sequence with $d\to\infty$, then
$a\to\infty$ and the increasing sequence $Z_j$ is bounded.
The factors must tend to one, hence $B_j\to\infty$.

At every fixed $i$ the shift $h_i$ of (4) then tends to infinity.
To see this, define dyadic rationals $P_0=14$,
$2^{w_{i+1}}P_{i+1}=3P_i+23$ and put
$R_i=2^{h_i}P_i+23e_i$. Equation (3) gives
$2^{f_i}R_{i+1}=3R_i+23$ with $f_i$ the corresponding forward
gap of the competitor. First $R_0=b_1$. Divergence of $B_{a+1}$
excludes $h=0$ eventually and forces $h\to\infty$ by (5).
Thus $R_0=B_{a+1}$ eventually. Given $R_i=B_{a+1+i}$, the odd
part of $R_{i+1}$ after removing all powers of two, including
denominators, is $B_{a+2+i}$. Bounded $h_{i+1}$ on a subsequence
would allow only finitely many values of $R_{i+1}$ by (3) and
the finite choices of $P_{i+1}$, contradicting that divergence.
Hence $h_{i+1}\to\infty$. Eventually $2^{h_{i+1}}P_{i+1}$ is
even integral and $e_{i+1}$ odd, so $R_{i+1}=B_{a+2+i}$.
This proves the induction.

Pass to a subsequence fixing each finite prefix in turn. By (4)
and its uniform tail, $e/2^h$ tends to the corresponding infinite
sum $\omega$. If two distinct openings of $M$ blocks occurred
at arbitrarily large common $d$ for this $b$, take two such limits
with distinct fixed openings. For each pair the two values of
$14+23e/2^h$ have ratio a power of two by (7) and (8), since
$a,b$ agree. Their limits lie between $37$ and $54\cdot3/4$.
The only possible limiting ratio is one. Injectivity in (5)
then gives identical openings, a contradiction. Each of the
finitely many $b$ permits at most one opening eventually.
Since every opening has probability $2^{-M}$, the claim follows.

## Counting larger multipliers at arbitrary arrival times

Fix a full word. Count lifts admitting a visitor below $q$ with
a cut (7) of multiplier $c>W$. Write
$$
 \lambda=\log_2 3,\qquad \beta=\lambda-1,\qquad
 \delta=\lambda r-(p-1),\qquad H_*=\lfloor99L/100\rfloor .
$$
Here $\delta>0$ and $m_0\le L/45$ for large $d$. All terminals
in this progression are distinct by the positive affine slope.
They satisfy
$$
  2^{L+\delta}\le Y=2^\delta q
       \prod_{i<r}\left(1+\frac1{3x_i}\right)<2^{L+\delta+2}
$$
since the product is at most $\exp(4r/(9q))$.

For each such lift choose one finite witness and restart at its
last shortcut site $u\le q$ before $v$. Since $v>W(q-1)>q$ for
large $L$, this exists and $Tu>q$, so $u>q/2$. All sites
through $v$ after $u$ exceed $q$. From any site $x$ between
$v$ and $Y$ there are at most $m_0$ odd departures left. An
odd step multiplies $x+1$ by $3/2$ and an even one decreases
it. Consequently the entire path from $u$ through $Y$ stays
above
$$
              B_*=2^{L+\delta-\beta m_0-1}.
$$
Indeed $\delta-\beta m_0=r-(p-1)-\beta a\le0$ and the part
after $v$ has $x+1\ge(Y+1)2^{-\beta m_0}$.

**Long paths.** Call a positive integer $b'\le2^{L+\delta+2}$
exceptional if $T^{H_*}b'\ge B_*$. Writing $J$ for its odd count
through $H_*$ steps, expansion of the branches gives
$$
         T^{H_*}b'\le3^J(b'/2^{H_*}+1).
$$
The correction inside the parentheses is bounded by the sum
of the powers $2^i/2^{H_*}$ for $0\le i<H_*$. Thus $J>31H_*/50$
for large $L$. In fact $3^{17}<2^{27}$ and
$$
 \frac{99}{100}\left(1-\frac{31}{50}\frac{27}{17}\right)
       >\frac{10}{17\cdot45},
$$
so $(1-31\lambda/50)H_*>\beta m_0+4$.

For $\rho=31/50$ put
$H_2(\rho)=-\rho\log_2\rho-(1-\rho)\log_2(1-\rho)$.
Under independent bits of bias $\rho$ each word with at least
$\rho H_*$ ones has mass at least $2^{-H_* H_2(\rho)}$.
Also $1-H_2(\rho)\ge 2(\rho-1/2)^2/\ln2>1/25$, by the second
derivative and $\ln2<7/10$ from the exponential series.
Counting one residue modulo $2^{H_*}$ per word therefore gives
$O(2^{L+\delta-H_*/25})$ exceptional sites.

If the chosen path from $u$ to $Y$ has at least $H_*$ steps,
then $u$ is exceptional. At each such $u$ take the longest
of these finitely many chosen paths. All its assigned terminals
lie on that path by determinism. A terminal at a date at least
$H_*$ steps before its end is itself exceptional. At most $H_*$
other distinct terminals remain per $u$. Distinctness across
lifts now bounds the fraction by
$$
 O\left(L2^{\lambda m_0-H_*/25}\right)=o(1)                       \tag{9}
$$
using (1), $\delta+p+\lambda(a+1)=\lambda m_0+1+\lambda$ and
$\lambda/45<99/2500$. This argument allows repeated sites and
places no deadline on the visitor.

**Short paths.** For fewer than $H_*$ steps from $u$ to $Y$,
the slope from $u$ to $v$ exceeds
$R=c(1-2H_*/2^L)>1$ for sufficiently large $L$. Indeed
$v/u>c(1-1/q)$ and the correction product on this part is at
most $\exp(2H_*/(3q))$. Fix $E+h$, hence $c$. Read backwards
from $v$ towards $u$ and stop the first time the slope
$3^j/2^t$ on the part read exceeds $R$, where $t$ is its
shortcut length and $j$ its odd count.

For a possible witness with total length $s'<H_*$ from $u$
to $Y$ and total odd count $J'$, we have
$3^{J'}u\le2^{s'}Y$ and $j\le J'-m_0$. Thus
$$
  3^j\le2^{H_*+\delta+3-\lambda m_0},
      \qquad 3^j/N=O(2^{H_*-L}).                                \tag{10}
$$
Keep only stopped words satisfying (10). For each, inverse
integrality fixes a residue of $v$ modulo $3^j$ by the
affine formula with numerator $2^t v$ minus a fixed integer.
For a fixed label $b$, (7) gives progression step
$3\cdot2^{p+E+h-2}$ for $v$ as $q$ advances. If one value is
integral all are. Since $j\ge1$, the fraction compatible with
the residue is at most $3^{1-j}+1/N=O(3^{-j})$.

For each stopped word there are at most $54c/138+1$ possible
labels. Indeed $b$ is odd, (7) fixes it modulo 23 at fixed
$c$, and $b\equiv23v\pmod3$ since $3^{a+1}\mid23q-11$.
The word already fixes this last residue. At a crossing,
$3^{-j}<R^{-2}3^j/4^t$. The factors $3^j/4^t$ sum to at most
one over the stopped words since these form a prefix-free
family in reverse order under bits of bias $3/4$. The fraction
at this $c$ is therefore $O((c+1)/c^2)$. Successive possible
values of $c$ lie on a doubling sequence, giving $O(1/W)$
in total with an absolute constant.

By (9) and the opening bound, the probability of any additional
visitor below $q$ is at most
$\lceil54W\rceil2^{-M}+O(1/W)+o(1)$ for fixed $W,M$.
Take $d\to\infty$, then $M\to\infty$, then $W\to\infty$.
Any visit to an earlier site, even or odd, continues to $Y$.
This proves the size comparison in (1) of the statement.

## The score comparison

We have $q\equiv1\pmod{12}$ by the first gap and the ternary
condition. Write $q=12n+1$, so $z=9n+1$. Four successive odd
steps give $16\mid z+1$, hence $n\equiv2\pmod4$. It follows
that $z\equiv7\pmod{12}$, $v_2(q-1)=3$ and
$V(q)=9\sqrt3(q-1)/8$. Also $v_3(q-1)=1$ since
$q\equiv4\pmod{27}$. The last gap is one, so $Y\equiv2\pmod3$.

Suppose the size list holds and an odd unit $y\ne q$ visits
$Y$ with $V(y)\le V(q)$. We can exclude $1$ since $S1=1$.
While $y\equiv1\pmod{12}$ and $J=v_2(y-1)\ge4$, the gap is
two and $Sy-1=3(y-1)/4$. This preserves $V$, decreases $J$
by two and raises $v_3(y-1)$ by one. Such steps remain in
$1\bmod12$, so cannot pass through $Y$, and cannot reach $q$
by the ternary valuation. At $J=2,3$ in that class the score
bound gives $y\le q$. In either linear branch it gives $y<q$
directly. Thus we obtain a unit visitor strictly below $q$ of
score at most $V(q)$. The only such candidate is $z$, but
$12z>V(q)$. This proves the remaining comparison.

## One site after revealing part of the word

We return to the original experiment without conditioning on
the visitor list. For $0\le i\le r$ let $l_i$ count the remaining
halvings from $x_i$ to $Y$. Given the whole word, (1) and the
slope to $x_i$ give the progression step
$$
                  2^{l_i+1}3^{a+1+i}.                            \tag{11}
$$
At precision $1\le s\le2L$ the fraction in a prescribed residue
modulo $\ell^s$ is at most $\ell^{-(s-v)_+}+1/N$, where $v$
is the valuation of (11) at $\ell$ and $u_+=\max(u,0)$.

**Base two.** Expose the blocks through the cut at $x_j$,
including any split block. A prescribed residue modulo $2^s$
fixes the first $s$ departure bits from $x_j$. The two blocks
have distinct five-bit patterns $11101,11011$. At most six
initial steps remain before the unexposed blocks, so the
residue fixes at least $\min(s,l_j)/5-O(1)$ independent
choices. At each resulting full word use (11) for the remaining
precision. The exponent
$\min(s,l_j)/5+(s-l_j-1)_+$ is at least $s/5-1$.
By (1) the additive $1/N$ is harmless. Thus even a residue
chosen from the exposed data has conditional probability
$O(2^{-s/5})$.

**Base three.** Expose the blocks from the cut at $x_i$ onward,
again including a split block. A prescribed residue modulo $3^s$
fixes the last
$$
        b=\min\{\lfloor(i-5)_+/4\rfloor,\lfloor(s-1)/4\rfloor\}
$$
complete blocks before the cut. Otherwise at the end of the
last differing block the two values differ by
$(81D'\pm12)/32$ for some integer $D'$, by (2). This has
ternary valuation exactly one. Each common gap thereafter
increases that valuation by one, and there are at most $4b-1$
such gaps including any split part. The resulting valuation
is at most $4b<s$, impossible. This argument allows different
lifts in the two realizations. The $b$ independent choices cost
$2^{-b}$. At fixed full word (11) gives the further factor
$3^{-(s-i-a-1)_+}+1/N$. Since
$b+(s-i-a-1)_+\ge(s-a)/4-O(1)$, the conditional probability
is $O(2^{-(s-a)/4})$.

Both bounds are uniform in the initial exposure, including
the endpoint cuts. They also apply to a fixed residue with
no exposure by averaging.

## All pairs and precisions

Take $i<j$ and $H,D$ as in the statement. With $t=j-i$ we have
$t\le H\le2t$ and $0<D<2^H3^t$ by expanding the gaps. Indeed
each correction has the form $2^{H'}3^{t-1-u}$ at a prior
halving sum $H'<H$ and index $0\le u<t$. Write
$$
            U_0=2^{m/32},\qquad F=2^H A+3^t B .
$$
If $F=0$, coprimality gives $(A,B)=(u3^t,-u2^H)$ for an
integer $u$. For $u\ne0$ we have
$|uD|<U_0^2/|u|$. Thus in all cases
$|C-uD|\le U_0+U_0^2<2^m$, and divisibility forces
$C=uD$. With just one nonzero state coefficient, the original
test, if soluble, fixes one residue at precision at least
$31m/32$.

Now take $ABF\ne0$. For $\ell=2$ and $H>v_2(B)$ we have
$v_2(F)=v_2(B)$. Otherwise $t\le H\le m/32$, so
$2^H,3^t\le U_0^2$. For $\ell=3$ and $t>v_3(A)$ we have
$v_3(F)=v_3(A)$. Otherwise $3^t\le U_0$ and
$2^H\le4^t\le U_0^2$. In both remaining cases
$|F|\le2U_0^3$. Thus $v_\ell(F)\le3m/32+1$.

In base two multiply the tested expression by $3^t$, giving
$F x_j-AD+3^t C$. In base three multiply by $2^H$, giving
$F x_i+BD+2^H C$. The respective initial exposures determine
$H,D,F$ and hence, if soluble, one residue at precision
$s=m-v_\ell(F)\ge29m/32-1$. We can apply the preceding bounds
at the unexposed end in each case.

There are $O(k^2 2^{3m/32})$ choices of the pair and coefficients
for each $m$. Summing the two probability bounds gives failure
probability at most
$$
 O\left(k^2\sum_{m\ge64\log_2 k}
       \left(2^{-7m/80}+2^{a/4-17m/128}\right)\right)=o(1).
$$
The sum extends the geometric majorants beyond $2L$ only for
the estimate. Adding the visitor error proves the simultaneous
claim uniformly in $L$.
