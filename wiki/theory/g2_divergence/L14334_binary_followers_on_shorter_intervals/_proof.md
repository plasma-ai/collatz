---
name: theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_proof
desc: |
  A short polynomial relation at the real place leads to
  relations of successively smaller degree by divisibility at
  two. This forces many intervals with nonzero weighted sum.
  One such interval between two strips identifies a frequency.
tags: []
sources: []
created: 2026-12-23T00:43:22Z
updated: 2026-12-23T00:43:22Z
---

# theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_proof

[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_index|..]]

***

The proof uses elementary estimates at the real place and at two.
Each Fourier coefficient is bounded in terms of the number of
nonzero integers $9x_i-8x_{i+1}$ formed from its phases $x_i$.
We show that even after grouping the integers into intervals,
many intervals have nonzero weighted sum. This gives pointwise
decay and lets us recover a frequency from a short list.

## 1. Weighted sums on intervals

Put $r=8/9$, $C=10^5$ and $\eta=10^{-4}$. Take positive
integers $s,L$. Let $y_i$ be rational numbers of absolute
value at most one for $s\le i\le(C+1)s$. Suppose $y_s$ has
reduced denominator $2^v$ with $3s/2\le v\le3s$ and
$$
                 f_i=9y_i-8y_{i+1}\in\mathbb Z
                         \qquad(s\le i<(C+1)s).
$$
Partition the integer indices of $f$ into consecutive intervals
of length at most $L$. Call $[p,b)$ active if
$$
                    \sum_{i=p}^{b-1} f_i r^{i-p}\ne0 .
$$

**Lemma.** If $R=s/L$ is sufficiently large, at least $\eta\ln R$
intervals are active. The threshold is absolute.

Suppose instead that only $a<\eta\ln R$ are active.
For each active left endpoint $p$ use the coordinate $(p-s)/s$.
Place the fractional parts of the simultaneous multiples from
zero through $10^{300a}$ into boxes of side $10^{-300}$.
Subtracting two in the same box gives integers $q,j_p$ with
$$
 \begin{gathered}
 1\le q\le 10^{300a}\le R^{7/100},\qquad
 0\le j_p\le Cq,\\
 |q(p-s)/s-j_p|\le10^{-300}.
 \end{gathered}
$$
Here $300\eta\ln10<7/100$. If $a=0$, take $q=1$.
Set $D=\lfloor s/q\rfloor$, $M=Cq$ and $z=r^D$.
As $R\to\infty$ we have $s/(Dq)\to1$ and
$q+L+\ln s=o(D)$ uniformly, since $q\le R^{7/100}\le s^{7/100}$
and $Lq/s\le R^{-93/100}$. Thus on each active interval,
$$
 |i-s-Dj_p|
 \le10^{-300}(D+1)+Cq+L\le2\cdot10^{-300}D
$$
eventually. This aligns the active terms at powers of $z$.

Telescoping $y_i=f_i/9+r y_{i+1}$ and omitting zero sums gives
$$
 \begin{aligned}
 F(Z)&=\frac19\sum_{[p,b)\ {\rm active}}Z^{j_p}
                  \sum_{i=p}^{b-1} f_i r^{i-s-Dj_p},\\
 y_s&=F(z)+r^{Cs} y_{(C+1)s},\qquad |y_s-F(z)|\le z^M .
 \end{aligned}                                                   \tag{4}
$$
Use $\|\,\cdot\,\|_1$ for the sum of absolute coefficient values.
With $a_0=\lceil2\cdot10^{-300}D\rceil$ the integer
$B=9\cdot72^{a_0}$ clears both signs of the residual powers in
$F$. Since $|f_i|\le17$,
$$
 \max(B,\|BF\|_1)\le B(1+17Cs(9/8)^{a_0})\le\exp(10^{-295}D)
$$
for large $R$.

## 2. A relation at the real place

We use a box count twice. In $m$ homogeneous integer equations
on $n>m$ unknowns let $H\ge1$ bound the sum of absolute values
in each row. There is a nonzero integer solution with coordinates
of absolute value at most the positive integer $B_0$ if
$$
                         B_0^{n-m}>(3H)^m .
$$
Indeed the $(B_0+1)^n$ vectors in the box from $0$ to $B_0$
have at most $(3HB_0)^m$ images. Subtract two with equal image.

Take $k=5300q$. Seek an integer polynomial $P(Z,T)$ of degrees
at most $k,18$ respectively, such that the coefficients of
$Z^0,\ldots,Z^{M-1}$ in $B^{18}P(Z,F(Z))$ vanish. There are
$19(k+1)$ unknowns and $M$ equations, a surplus of $700q+19$.
For fixed $T$ degree $j$, the entries of a row are coefficients
of $B^{18-j}(BF)^j$ at distinct indices. Thus we can take
$H=19\exp(18\cdot10^{-295}D)$. Since the ratio of equations to
surplus is below $143$, the box count with
$B_0=\lfloor\exp(10^{-280}D)\rfloor$ gives a nonzero $P$.

The coefficient sum of $P(Z,F(Z))$ is at most
$19(k+1)B_0\max(1,\|F\|_1)^{18}$. On evaluation at $z$ we gain
a factor $z^M$ by the vanishing conditions. Replacing $F(z)$ by
$y_s$ costs at most $19(k+1)B_0\cdot18\cdot2^{17} z^M$ by (4)
and $|F(z)|\le2$. Thus
$$
                    |P(z,y_s)|\le e^{10^{-270}D} z^M .
$$
Its denominator divides $9^{Dk}8^{18s}$. The two numerical
inequalities used here and below are
$$
 \begin{aligned}
 C\ln(9/8)-5300\ln9-18\ln8&>95,\\
 105750\ln8-100000\ln9-18\ln8&>141 .
 \end{aligned}                                                   \tag{5}
$$
For instance, for $x=2,3$ set $u=(x-1)/(x+1)$ and sum
$2\sum_{j=0}^{15}u^{2j+1}/(2j+1)$. The positive remainder in
$\ln x$ is at most $2u^{33}/(33(1-u^2))$, giving
$$
 0.69314718<\ln2<0.69314719,\qquad
 1.09861228<\ln3<1.09861230 .
$$
By the first line of (5) and $s/(Dq)\to1$, multiplying the
bound for $|P(z,y_s)|$ by the denominator gives less than one.
Thus $P(z,y_s)=0$. Now remove any common power of $Z$, so that
$P(0,T)\ne0$.

## 3. Descent in degree at two

At each step we have a nonzero integer polynomial $P$ with
$P(z,y_s)=0$, $P(0,T)\ne0$, $\deg_Z P\le100000q$ and
$d=\deg_T P\le18$. The coefficients have absolute value at most
$\exp(\epsilon D)$, initially with $\epsilon=10^{-280}$. Each
step multiplies $\epsilon$ by $10^9$, so through $18$ steps it
stays at most $10^{-118}$.

The polynomial $P(0,T)$ cannot be a nonzero constant. The terms
with positive $Z$ degree at $(z,y_s)$ have absolute sum at most
$19\exp(\epsilon D)z/(1-z)<1$ for large $R$. Thus $d\ge1$.
Put
$$
 b=d-\deg_T P(0,T),\qquad P^*(Z,T)=T^dP(Z,1/T).
$$
The lowest degree of $P^*(0,T)$ is $b$ with $0\le b\le d-1$.

Set $K=100000q$, $H_0=105750q$, $J=300000$. Seek integral
polynomials $Q,V$ satisfying
$$
 \begin{gathered}
 Q\equiv VP^*\pmod{(Z^{H_0},T^J)},\\
 \deg_Z Q\le K,\quad\deg_T Q<d,\qquad
 \deg_Z V<H_0,\quad\deg_T V<J-b .
 \end{gathered}                                                   \tag{6}
$$
There are $JH_0$ equations with surplus
$$
 d(K+1)-bH_0\ge(105750-5750d)q+d\ge2250q .
$$
The ratio of equations to surplus is at most $14100000$.
The log of the largest absolute row sum is at most
$\ln(1+19(K+1)\exp(\epsilon D))\le2\epsilon D$ eventually.
The box count gives a nonzero solution with coefficient bound
$\exp(10^9\epsilon D)$.

Necessarily $Q\ne0$. Otherwise $V\ne0$, and the coefficient of
the first nonzero power of $Z$ in $V$ has lowest $T$ degree
below $J-b$. Its product with $P^*(0,T)$ survives truncation
at $T^J$ in that same $Z$ layer, contradicting (6). This also
proves injectivity of truncated multiplication on that rectangle.
Allowing the next $T$ degree would admit the kernel element
$Z^{H_0-1}T^{J-b}$.

At $(z,1/y_s)$ the product $VP^*$ vanishes. The two arguments
have valuations $3D,v$ at two. Both are positive, so (6) yields
$$
 v_2(Q(z,1/y_s))\ge\min(3DH_0,vJ)=3DH_0 ,
$$
using $v\ge3s/2$ and $Dq\le s$. Reverse back by setting
$$
 Q_1(Z,T)=T^{d-1}Q(Z,1/T),\qquad N=9^{DK}Q_1(z,y_s).
$$
The denominator of $N$ is a power of two, and its valuation at
two is at least $3DH_0-(d-1)v\ge3(DH_0-(d-1)s)$. Thus $N$ is
an integer divisible by $8^{DH_0-(d-1)s}$. But
$$
              |N|\le9^{DK}d(K+1)\exp(10^9\epsilon D).
$$
By the second line of (5), $s/(Dq)\to1$ and $\ln(K+1)=o(D)$,
the bound is smaller than the divisor. Hence $Q_1(z,y_s)=0$.

The new polynomial $Q_1$ is nonzero of $T$ degree at most $d-1$.
Remove common powers of $Z$ and repeat. Degree zero is impossible
by the constant term argument. There are at most $18$ steps, so
all estimates hold at a common absolute threshold for $R$.
This proves the lemma.

## 4. The individual Fourier coefficients

Return to $F_n$, $W(n)$ and the frequency cutoff $T$ of the
statement. A word $w_0,\ldots,w_{n-1}$ in $\{0,1\}$ fixes one
residue
$$
                  x\equiv\sum_{j=0}^{n-1}8^j9^{-j-1}w_j
                                       \pmod{8^n}.
$$
Indeed $8S(x)=9x-w_0$ when $x\bmod8=w_0$. Conversely reducing
the congruence modulo eight recovers $w_0$, and applying $S$
leaves the congruence for the shorter word modulo $8^{n-1}$.
Thus $|F_n|=2^n$ and the uniform law comes from independent
fair digits.

Choose an odd integer $U\equiv u9^{-n}\pmod{8^n}$. Let $x_i(t)$
be the representative in $[-1/2,1/2)$ of
$$
                    tU9^{i-1}/8^i\bmod1,\qquad 1\le i\le n .
$$
Reversing the digit order in the Fourier product gives
$$
               G(t)=|\widehat\mu(t)|
                    =\prod_{i=1}^n|\cos(\pi x_i(t))|.
$$
The translation by $v$ affects only the phase. For $1\le i<n$
put $e_i(t)=9x_i(t)-8x_{i+1}(t)$. These are integers of absolute
value at most eight. Let $K(t)$ count the nonzero entries.
The Euclidean triangle inequality gives
$$
 K(t)\le\sum_i e_i(t)^2\le17^2\sum_i x_i(t)^2 .
$$
On the centered interval $|\cos(\pi y)|\le\exp(-\pi^2 y^2/2)$,
by integrating $\tan a\ge a$ from zero to $\pi|y|$ and using
continuity at the endpoint. Consequently
$$
           G(t)\le\exp(-\gamma K(t)),\qquad \gamma=\pi^2/578 .  \tag{7}
$$

For $1\le t\le8^{n/2}$ write $t=8^a t_0$ with $8\nmid t_0$.
Dropping the first $a$ phases leaves the same formula with
$t_0$ and the odd multiplier $9^a U$, and at least $n/2$
phases remain. At new index $s$ the reduced denominator is
$2^{3s-v_2(t_0)}$ with $v_2(t_0)\le2$. Apply the lemma to
singleton intervals on disjoint blocks of edges starting at
$$
 s=\lceil\sqrt n\rceil(C+1)^j,\qquad j\ge0,\qquad
 (C+1)s\le n/2 .
$$
For all sufficiently large $n$ there are at least
$\ln n/(3\ln(C+1))$ such blocks, each contributing at least
$\eta\ln n/2$ nonzero entries. This proves
$$
                         K(t)\ge c_0(\ln n)^2                    \tag{8}
$$
for some absolute $c_0>0$, and hence the first part of (1).

## 5. How many frequencies have the same number of nonzero entries?

Use $1\le t\le T=\lceil e^{4W(n)}\rceil$. Let $d$ be the least
integer with $8^d>2T$ and put
$$
  R=\ln(n/d),\qquad L=\lceil\sqrt{nd}\rceil,\qquad
  s_0=\lceil\sqrt{nL}\rceil .
$$
Now $R=A\sqrt{\ln n}+O(1)$, since $d=4W(n)/\ln8+O(1)$.
In particular $d<L$, $d/s_0\to0$ and $T<8^{n/2}$ eventually.

Fix a nonempty class $K(t)=K$. For each $t$ mark the edges in
$d$ consecutive residue classes modulo $L$, read cyclically.
Each nonzero entry is marked for $d$ of the $L$ possible offsets.
Choose the least offset attaining the minimum number of marked
nonzero entries, at most $Kd/L$. Record the offset and the
positions and signed values of these entries.

Within each class of this first record let $t_*$ be the least
frequency. For $t\ne t_*$ put
$$
 y_i=x_i(t)-x_i(t_*),\qquad
 f_i=e_i(t)-e_i(t_*)=9y_i-8y_{i+1}.
$$
Thus $|y_i|\le1$, the $f_i$ vanish on every marked strip, and
at most $2K$ of them are nonzero in all. For $s\ge s_0$ the
reduced denominator of $y_s$ has exponent $3s-v_2(t-t_*)$
at two. This is between $3s/2$ and $3s$ since $0<t-t_*\le T$
and $3d=o(s_0)$.

Apply the lemma on blocks $[s,(C+1)s)$ for
$s=s_0(C+1)^j$, $j\ge0$, $(C+1)s\le n$. Partition by marked
strips and unmarked gaps, clipping at the ends. Full strips
have length $d$ and full gaps length $L-d$. Both
$\ln(n/s_0)$ and $\ln(s_0/L)$ equal $R/4+o(1)$, so eventually
there are at least $R/(5\ln(C+1))$ blocks, and
$\ln(s/L)\ge R/5$ in each.

The active intervals must be gaps. Discard the first and last
two pieces of each partition. Every remaining gap has a full
strip on both sides, and at least $\eta R/5-4\ge\eta R/6$
active gaps remain per block. This gives at least
$$
                           B=2\cdot10^{-7}R^2
$$
disjoint active gaps since $\eta/(30\ln(C+1))>2\cdot10^{-7}$.
Some such gap contains at most $2K/B$ nonzero difference entries.
For the second record use the leftmost such gap, its endpoints
and the positions and signed values of its nonzero $f_i$.
Give the reference frequency its own flag instead.

**Recovery from the two records.** Suppose $t,t'$ are two
nonreference frequencies with the same records. They have the
same $t_*$. Put $l=t-t_*$, $l'=t'-t_*$ and denote the differences
for $t'$ by $y'_i,f'_i$. Then
$$
                           Z_i=l'y_i-l y'_i
$$
is integral since the unreduced rational terms cancel.
Also $|Z_i|\le2T$. On either flanking strip,
$8Z_{i+1}=9Z_i$, so $8^d$ divides its first value. As $8^d>2T$,
the strip starts and ends with zero. Thus for the recorded gap
$[p,b)$, both $Z_p$ and $Z_b$ vanish. Throughout this gap
$f'_i=f_i$, so telescoping gives
$$
 0=9(Z_p-r^{b-p}Z_b)=(l'-l)\sum_{i=p}^{b-1}f_i r^{i-p} .
$$
The weighted sum is nonzero by activity. Hence $l'=l$ and
$t'=t$. This step needs control of the whole weighted sum,
since different nonzero entries can cancel.

**Counting the records.** Each listed entry has at most $40n$
choices, since the position is below $n$ and $|f_i|\le16$.
Pad lists to the integer parts of the indicated bounds with
an empty symbol. The offset, endpoints and flag have only
polynomially many possibilities. Thus
$$
 \ln\#\{1\le t\le T\mid K(t)=K\}
 \le O(\ln n)+\left(\frac{Kd}{L}+\frac{2K}{B}\right)\ln(40n+1).
$$
After division by $K$ the first term is $o(1)$ uniformly by (8).
Since $d/L\le e^{-R/2}$ and $R^2\sim A^2\ln n$, the limsup of
the remaining bound is at most $10^7/A^2=1/1000<\gamma/2$.
Now (7) bounds the sum over the class by $e^{-\gamma K/2}$
for large $n$. Summing this geometric bound from (8) proves
the second part of (1).

## 6. Intervals and additional digits

Use the probability density
$$
             F_T^*(y)=\frac1T\left|\sum_{j=0}^{T-1}
                                       e^{2\pi i j y}\right|^2 .
$$
Its Fourier coefficients are $1-|t|/T$ at $|t|<T$ and zero
elsewhere. By (1), the density of $\mu*F_T^*$ differs from
one uniformly by $O(e^{-c(\ln n)^2})$. At distance
$0<\|y\|\le1/2$ from an integer, the geometric series and
$|\sin(\pi y)|\ge2\|y\|$ give $F_T^*(y)\le1/(4T\|y\|^2)$.
The mass at distance at least $\delta=T^{-1/2}$ is $O(\delta)$.

Add an independent displacement with this density to a sample
from $\mu$. Except on a set of probability $O(\delta)$, the
displaced point is in the enlargement of $I$ by $\delta$ at
each end whenever the original point is in $I$. Conversely
membership in the contraction forces the original point into
$I$ on the same event. Use the full circle or the empty interval
if enlargement or contraction reaches those limits. The change
in length is at most $2\delta$. It follows that
$$
 \mu(I)=|I|\big(1+O(e^{-c(\ln n)^2})\big)+O(\delta).
$$
Here $\delta/|I|\le e^{-W(n)}$ and $W(n)/(\ln n)^2\to\infty$.
Multiplication by $2^n$ proves (2). For a progression of odd
step take $u$ its inverse modulo $8^n$ and translate the first
residue to zero. A half-open interval then selects exactly the
desired consecutive residues.

For (3) take $n=m+h$, $u=1$, $v=0$ and $I=[0,8^{-h})$.
The function $W$ is eventually increasing and
$h\ln8\le W(m)\le W(n)$ in the stated range. The main term
is $2^n8^{-h}=2^m4^{-h}$. Removing the fixed points zero and
one costs only two, absorbed in the error since $h=o(m)$.
Decreasing $c$ if necessary gives all estimates with one
absolute constant.
