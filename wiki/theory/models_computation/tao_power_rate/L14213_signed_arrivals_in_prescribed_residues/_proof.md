---
name: theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_proof
desc: |
  Lift a strict inverse word through a positive integer terminal
  in the required ternary class. Condition one shorter row on an
  odd modulus and balance the odd count after an early merger.
tags: []
sources: []
created: 2026-12-22T23:08:50Z
updated: 2026-12-22T23:13:05Z
---

***

For [[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213]] use the notation
of the statement. Write $T=T_1$ and distinguish $J_n^{(c)}$
from $J_n^{(1)}$ when both maps occur. We use L13814 and
L13804 for the first two estimates. The count at prescribed
clocks uses the strict integer rows of L14031 and the class
estimate of L13897.

## 1. A common final gap and the lift

Put $K=2^{16}$. Try the twelve consecutive exponents starting at
$$
             g_0=\left\lceil\log((3K+1)D/z)\right\rceil .
$$
In every six, $2^gz$ runs through the units modulo nine. Exactly
two give $2^gz-c$ divisible by three but not by nine. The
quotient $a=(2^gz-c)/3$ is odd. This gives four distinct choices,
so we can avoid both exclusions. Fix one choice for all classes.
We have
$$
 (3K+1)D\le 2^g z<2^{12}(3K+1)D,\qquad
 KD\le a\le 2^{32}D,\qquad g\le\log(D/z)+40 .
$$
One odd shortcut and $g-1$ halvings lead from $a$ to $z$, all
earlier sites exceeding $z$.

Choose a positive odd $w\ge K$ with
$$
 cw\equiv a\pmod {3^{H_0+e}},\qquad H_0=\lceil128m\rceil+1 .
$$
Such $w$ are arbitrarily large and prime to three. For an
inverse word $\epsilon_1,\ldots,\epsilon_n$, put
$$
 k_i=\sum_{j=1}^i\epsilon_j,\qquad
 A_i=2^i3^{-k_i},\qquad B_i=\sum_{j=1}^i\frac{\epsilon_j}{3A_j}.
$$
Read backwards from $w$ using $T$ and from $a$ using $T_c$.
The signed inverse at bit $\epsilon$ is $(2y-c\epsilon)/3^\epsilon$.
Thus the two sites at reverse date $i$ are
$$
 s_i=A_i(w-B_i),\qquad x_i=A_i(a-cB_i),\qquad
 x_i-cs_i=A_i(a-cw)\in 2^i3^e\mathbb Z\quad(i\le H_0).       \tag{11}
$$
Integrality holds on both sides together. Each integral inverse
has the required parity since $c$ is odd.

For the ordinary shortcut $T$ the actual strictness test is
$s_i>2^{i/128}w$ for every $i>0$. This implies (4) since
$B_i\ge0$. Under (4) alone,
$$
 0\le B_i\le\frac{1}{3(2^{1/128}-1)}<62 .
$$
With $\rho=62/K$, $2^{1/128}(1-\rho)>1$. Both numerical
inequalities follow by taking 128th powers, or by
$2^{1/128}>1+(\ln 2)/128$ with $\ln 2>69/100$.
Hence $x_i/a\ge A_i(1-\rho)>1$ at every positive reverse
date. For either sign,
$$
           1-\rho\le\frac{x_n/a}{s_n/w}
                   \le\frac{1+\rho}{1-\rho}.                 \tag{12}
$$
The upper numerator allows $c<0$. Multiplying the interval
$[9/16,11/16]$ by any factor in (12) keeps it inside
$(1/2,3/4)$.

In the prescribed binary class let $v$ be the initial number
of halvings, taking exactly $v=d$ in the zero class, even if
$d=0$. Otherwise the class fixes $v<d$. Write
$$
 X'=X2^{-v},\qquad Y=X'/a,\qquad l=\max(1,d-v).
$$
We seek $x=2^v x_n$ with $x_n$ odd. Since
$\log Y=m-v-O(1)$,
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
applies at both cutoffs $9Yw/16,11Yw/16$ with binary parameter
$l-1$ and ternary parameter $e$, for sufficiently small $\delta$.
In each odd class modulo $2^l3^e$, the number of actual strict
ordinary arrivals with $9Yw/16<s_n\le11Yw/16$ is
$$
            \frac{Y}{2^{l-1}3^e}\left(b_w/8+o(1)\right)
                     \gg\frac{Y}{2^l3^e}.
$$
The coefficient $b_w\asymp1$ is common to the cutoffs and
the error is uniform in $w$.

Since $s_n/w\le2^n$ and $s_n/w>2^{n/128}$, the duration obeys
$$
              l\le\log(9Y/16)\le n<128\log Y<H_0
$$
for large $m$. Thus $x_n\equiv c s_n\bmod 2^l3^e$. Dividing the
original class by $2^v$ strips $v$ low bits and acts invertibly
on trits. The requirement that $x_n$ be odd fixes the one extra
bit if $v=d$. Multiplication by $c$ permutes these odd classes,
so one ordinary class suffices. By (12), $X'/2<x_n<3X'/4$.
The first hit of $a$ from $x_n$ recovers $n$ and the word,
hence also $s_n$. There is no multiplicity. As $v+l\le d+1$,
$a\asymp D$ and $v+n\le128m$, adjoining the final gap proves (1).

## 2. Agreement before the visit

Choose $\delta_0$ sufficiently small for the preceding argument
at $l=t-v$ and for the local estimate below at binary depth $2t$.
Then choose $\delta$ sufficiently small compared with $\delta_0$.
In particular $t>d+1$ and $3u+d+3$ is within the width allowed
at time $t$ in
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]].
That estimate gives a fraction at least
$$
                P_1=\exp(-C_1(1+(u+d)^2/m))
$$
of ordinary residues modulo $2^t$ with equal site and adjusted
count for the whole family at width $3u+d+3$.

Shift each such residue by some $0\le f<2^{d+1}$ so that after
multiplication by $c$ it has the prescribed $d$ bits and
valuation $v$. With a large positive representative $r$ of
the shifted residue, the ordinary tracks $3^i r+b$ still
agree, since $|3^i f+b|\le2^{3u+d+3}$. Each resulting class
has at most $2^{d+1}$ preimages. There are at least
$2^{t-d-1}P_1$ distinct classes for $x$ modulo $2^t$.

For any $x=cr+2^t b'$ and $y=3^i x+cb$, induction gives
$$
 T_c^j y=c T^j(3^i r+b)+
       2^{t-j}3^{i+J_j^{(1)}(3^i r+b)} b'\qquad(0\le j\le t).
$$
The parities agree up to the departure at $t-1$. Equality of
the adjusted counts makes the last term common at $t$, giving
(2). For $x$ in the required interval the starting value is
at least $X/2-q2^u$. On positive sites $T_c y\ge(y-q)/2$,
so inductively $T_c^j y\ge2^{-j}y-q>z$ through $t$, using
$X=2^m D$ and $t,u$ small fractions of $m$.

For each retained class apply Section 1 with $l=t-v$ instead
of $\max(1,d-v)$. Here $n>t-v$. The number per class is
$\gg X/(D2^t3^e)$. Summing proves the simultaneous bound in
(2) after enlarging $C$. All starts follow the same continuation
from date $t$, including the same final gap.

## 3. The coefficient of the multiplier test

For a positive odd $w$ prime to three let $K_w(N,H)$ be the
sum of $w/s_N$ over actual strict arrivals under $T$ at duration
$N$ and odd count $H$, **including even starts**. We use the
integer row in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 1]],
before imposing its separate nonnegative excess condition.
In the notation here that input gives
$$
 K_w(N,H)=\sum_{r=0}^N\sum_{i=0}^r E_{w,i}(r)\,p_{N-r}(H-i),
 \qquad \sum_{r\ge n}\sum_i|E_{w,i}(r)|\ll(1+n)^{-8},         \tag{13}
$$
with $\kappa_w=\sum_{r,i} E_{w,i}(r)\asymp1$ uniformly.
In particular $\sum_H K_w(N,H)=\kappa_w+O((1+N)^{-8})$.

Uniformly in $H$,
$$
                 K_w(N,H)=\kappa_w p_N(H)+O((1+N)^{-1}).      \tag{14}
$$
Indeed the maximum adjacent difference of $p_l$ is
$O((1+l)^{-1})$. Fourier inversion bounds it by a constant
times the integral of $|v||\cos(v/2)|^l$ on $[-\pi,\pi]$,
which has this order by Gaussian comparison. Pascal's identity
then gives the same bound for a change of row by one.
For $r\le N/2$ the shift in (13) costs $O(r/(1+N))$.
Sum by the bounded absolute first moment and use the absolute
tail for $r>N/2$.

For $v=a/c$, take $w$ tending to infinity through positive odd
integers with $w\to v$ modulo every fixed power of three. At
each fixed depth $N$ the inverse words stabilize. Indeed by
the formula for $s_i$ integrality at every step is eventually
equivalent to
$$
                  B_i\equiv v\pmod{3^{k_i}}\qquad(1\le i\le N)
$$
using modular inverses for all denominators.
By (11), actual strictness at $w$ implies (4). Conversely
every word with (4) has a strictly positive margin at each
of its finitely many dates and thus passes the actual tests
for all sufficiently large $w$. Its weight tends to
$3^{k_N}2^{-N}$. Consequently
$$
 \kappa(v)=\lim_{N\to\infty}
       \sum_{\substack{\text{length }N\text{ words satisfying (4)}\\
                        B_i\equiv v\bmod 3^{k_i}\ \forall i}}
                      3^{k_N}2^{-N}                           \tag{15}
$$
exists and equals $\lim_w\kappa_w$. Indeed for every fixed
$N$ the finite sum is within $O((1+N)^{-8})$ of every limit
point of $\kappa_w$, by (13). This proves uniqueness and
$\kappa(v)\asymp1$. We use the limit in the terminal at fixed
word length, with uniform estimates in that terminal throughout.

## 4. One class at a prescribed pair

Take $h,k$ as in (3). Then $h=2m/\nu+O(\sqrt m)<6m$ and
$h-2k=O(\sqrt m)$. We first prove (6). For this calculation
we need only the size strip in (3), $4m<h<6m$ and
$m<k<3m$. The same argument works with $X=2^m D$ and
$KD\le a\le 2^{32}D$ even when $D$ is a reference scale
other than $z+q$, provided $D\ge q$ and $a$ is prime to six.
The final gap enters only in the compatibility condition.

A prescribed binary class fixes all first $d$ departure bits.
Conversely each word of $d$ bits specifies exactly one class,
since adding $2^l$ keeps the first $l$ bits and adds the odd
number $3^{J_l}$ at step $l$. This argument works for both
maps. For fixed $h$ use positive odd $w\to\infty$ as in
Section 3, with $cw\equiv a\bmod 3^{h+e}$. The exact source
relation in (11) is
$$
       x=c s_h+B,\qquad B=2^h(a-cw)/3^k\in2^h3^e\mathbb Z .    \tag{16}
$$
The integral words passing (4) at $a$ correspond for all
sufficiently large $w$ to exactly the actual strict words at
$w$. All the signed words land in the requested interval since
$x=A_h a(1-cB_h/a)$, $|cB_h/a|\le\rho$ and (3) holds.
They first reach $a$ at $h$ and then $z$ at $h+g$.

The class modulo $2^d3^e$ pulls back under multiplication by
$c$. The pulled back prefix has the same count $j$, since
$T_c(cy)=cT(y)$ and $h\ge d$. Modulo $L$ the condition is
$c s_h\equiv s-B$. It requires $s\equiv B\bmod C_0$, which
is (5) since $3a=2^g z-c$. Conversely, under (5), division by
$C_0$ gives exactly one class of $s_h$ modulo $R$, as
$(c/C_0,R)=1$. No coprimality of $C_0$ and $R$ is needed.
The class may depend on $w$.

### Removing the binary prefix

Put $U=T^d s_h$, $N=h-d$, $H=k-j$ and
$$
       \Delta=N-\theta H,\qquad Q=3^{j+e}R .
$$
For a sufficiently small absolute $\eta>0$, whenever
$d,e,\log R\le\eta m$ we have $m/2\le\Delta\le2m$, since
$h-\theta k=m+O(1)$. Write the prefix equation as
$2^d U=3^j s_h+F$. The fixed ordinary word has
$0\le F/2^d\le(3/2)^d$ by composing its maps at zero.
If $s_h$ lies in the prescribed binary class then increasing
it by $2^d$ increases $U$ by $3^j$. Thus imposing the
additional odd class modulo $3^e R$ gives precisely one
class of $U$ modulo $Q$. This is a bijection on the integer
progressions. Positivity on inversion follows below.

The remaining strict arrivals with clocks $N,H$ at $w$ have
their starts $U$ in
$$
                  2^\Delta(w-62)\le U\le2^\Delta w.           \tag{17}
$$
This follows from (11) and the strictness bound on $B_N$.
Throughout (17) the first $\lfloor m/8\rfloor$ tests are
automatic. Indeed $T^i U\ge2^{-i}U$ and
$\Delta-m/8\ge3m/8> N/128$ with a linear margin.
Therefore whether a point of (17) gives the required strict
arrival is determined by its site and count after
$\lfloor m/8\rfloor$ steps. The remaining tests are relative
to the terminal $w$.

Let $K_w(N,H\mid r,Q)$ restrict the row to $U\equiv r\bmod Q$.
For every such residue,
$$
            QK_w(N,H\mid r,Q)=K_w(N,H)+O(m^{-4}).             \tag{18}
$$
In fact split the integers of (17) into full blocks of
$D'=2^{\lfloor\Delta/2\rfloor}$ consecutive starts and a
possible shorter end. On each full block use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with step one, error exponent 5 and time parameter $1/16$.
Indeed $\lfloor m/8\rfloor\ge(\log D')/16$, and
$\log Q\le(2\theta+1)\eta m$ is within its allowance after
choosing $\eta$ small. The estimate applies **conditional on
one class**. Its fraction in the block is $1/Q+O(1/D')$.
The weight $w/U\asymp2^{-\Delta}$ varies by a relative
$O(2^{-\Delta/2})$ there. So after multiplying by $Q$ the
error per block is
$$
       O\left(D'2^{-\Delta}
              (m^{-5}+Q/D'+2^{-\Delta/2})\right).
$$
The entire interval has length $O(2^\Delta)$ independent of
$w$. The short end costs $O(Q2^{-\Delta/2})$. This proves (18).

Restoring the prefix at an allowed $U$ gives
$s_h=2^d3^{-j}(U-F/2^d)\gg w2^{h-\theta k}$. Its first
$d$ tests hold by the same halving bound since
$h-\theta k-d>h/128$ with a linear margin. For some absolute
$\beta>0$ its weight is
$$
       \frac w{s_h}=(1+O(2^{-\beta m}))\frac{3^j}{2^d}\frac wU .
$$
Thus $3^j$ cancels the extra factor in $Q$, and (18) gives
the restricted ordinary mass
$$
           \frac{1}{2^d3^e R}\big(K_w(N,H)+O(m^{-4})\big).
$$
Apply (14) and let $w$ tend to infinity at the fixed data of
the count. Although the class of $s_h$ in (16) can change,
the retained signed starts and words stabilize, as the class
on $x$ is fixed. Each retained ordinary weight tends to
$3^k2^{-h}$. Equation (15) now gives (6).

## 5. Balancing the count

Use the preceding proof with $2\delta_0<\eta$ and then
$\delta$ sufficiently small. For an original pair in (3)
the number $k-j$ can be far from $(h-d)/2$.
The absolute error in (6) alone would not give (7).

Inside the given binary class, the good residues at time
$t$ from Section 2 occupy a fraction at least $P_1/2$.
Under uniform choice in the whole class the count through
$t$ has law $j+\operatorname{Bin}(t-d,1/2)$ by the binary
bijection. The two tails outside
$$
             |J_t(x)-t/2|\le C_2(u+d+\sqrt m)
$$
have total mass at most $P_1/4$ for sufficiently large $C_2$.
Indeed $|j-d/2|\le d/2$ and the binomial tail at distance
$B$ from its mean is at most $2\exp(-2B^2/(t-d))$.
Thus at least $P_1/4$ of the original class meets both tests.

Append $t$ free parity bits. For any prescribed integer $l$
with $|l-t|\le\sqrt m$ the needed number $l-J_t(x)$ lies in
$[t/4,3t/4]$ for large $m$ and sufficiently small $\delta$.
Stirling's formula gives
$$
 \Pr(J_{2t}(x)=l\mid\text{given prefix of length }t)
         \gg m^{-1/2}\exp(-C_3(1+(u+d)^2/m)).
$$
Indeed the entropy loss at count $t/2+B$ in this interval is
$O(B^2/t)$ in the exponent. Summing over $|l-t|\le\sqrt t$
removes $m^{-1/2}$. Each retained prefix of length $2t$
gives a separate binary class. In (6) applied to this class,
$k-l=(h-2t)/2+O(\sqrt m)$, so the binomial mass is
$\gg m^{-1/2}$ and the error is smaller. Condition (5) is
unchanged. Since $2^h3^{-k}\asymp X/D$, summing over the
retained classes proves (7), increasing $C$ as necessary.
Keeping just one specified $l$ costs the additional $\sqrt m$.
The agreement at $t$ propagates along the common path, including
the count after adding the track index.

## 6. Summing clock pairs

For a fixed $k$ the allowable $h$ in (3) form the integers
in a translate of an interval of length $\log(11/9)<1$.
Distinct pairs give disjoint sets of centers by first arrival
and the departure count. We give the rotation estimate also
for a prescribed pair of residues of $h,k$ modulo $r$, where
$1\le r\le c_1\log m$.

Along the progression for $k$ the condition on $h$ tests a
translate of the rotation by $\theta$ on an arc of length
$\log(11/9)/r$, after division by $r$. Let $Q_1=\lfloor
m^{1/4}\rfloor$. Pigeonholing the first $Q_1+1$ multiples
of $\theta$ gives a reduced fraction $b/l$ with
$1\le l\le Q_1$ and $|l\theta-b|\le1/Q_1$. In particular
$$
           1\le |3^l-2^b|\ll 3^l/Q_1,
$$
so $l\gg\log m$. Each consecutive block of $l$ terms is
within $1/Q_1$ of a translated complete $l$-grid, term by
term. Shrinking the arc by $1/Q_1$ at each end leaves at least
$l\log(11/9)/r-2l/Q_1-1$ grid points. This is $\gg l/r$
for sufficiently small $c_1$. The number of terms is
$\asymp\sqrt m/r$, whose ratio to $l$ tends to infinity.
This proves a lower bound $\gg\sqrt m/r^2$ for
each pair of residues. The same proof works for any fixed
positive arc length before division by $r$ and any interval
of $k$ of length comparable to $\sqrt m$.

For $C_0=1$ take $r=1$. Otherwise suppose $z$ is a unit
modulo $C_0$ and take $r$ to be the exponent of $G$ as
in the statement. The homomorphism
$(h,k)\mapsto 2^h3^{-k}$ from $(\mathbb Z/r)^2$ onto $G$
has fibers of size $r^2/|G|$. For $s\in zG$ exactly one
such fiber satisfies (5). This proves the two stated sums
of (7).

We also need the sum **without** agreement when $C_0=1$.
Use the same size strip but replace the range on $k$ in (3)
by
$$
 \frac{M-d+\theta j}{\nu}-2\sqrt m\le k-j\le
                  \frac{M-d+\theta j}{\nu}-\sqrt m .          \tag{19}
$$
Here $h-d-\theta(k-j)=M-d+\theta j+O(1)$, so
$k-j=(h-d)/2+O(\sqrt m)$. As $M=m-O(1)$ and
$d\le\delta m$, taking $\delta$ small gives $4m<h<6m$
and $m<k<3m$, the range used in Section 4. The rotation
estimate with $r=1$ gives $\gg\sqrt m$ pairs. Each contributes
$\gg V/(L\sqrt m)$ by (6). The sum is $\gg V/L$ and
$h+g\le H_*$, as needed.

## 7. Varying the last gap or the target

### Negative offsets

Take $c=-q$ and $(L,q)=1$. When $q/z$ is bounded, use
Section 6 directly. For $q/z$ larger than an absolute
constant, take integers $1\le g'\le\log(q/z)$ with
$$
             a'=(2^{g'}z+q)/3\quad\text{prime to six}.
$$
By the six consecutive exponent calculation, $\gg\log(q/z)$
choices remain even after excluding two predecessors. We have
$z<q/3<a'\le2q/3$. For each, choose
$a=(2^{g''}a'+q)/3$ prime to six by trying twelve exponents
from $\lceil\log((3K+1)D/a')\rceil$. This gives
$KD\le a\le2^{32}D$ and $g''\le40$ since $D/a'\le6$.

Use Sections 4 to 6 up to this $a$, keeping the same $D$.
Here $C_0=1$ so no constraint on the clocks comes from the
final gaps. We get $\gg V/L$ centers, or $\gg VP/L$ with
agreement. Follow the two gaps $g'',g'$. Every intermediate
site exceeds $z$, the arrival date is at most
$6m+40+\log(q/z)\le H_*$, and the different last odd
predecessors $a'$ give disjoint first visits. This proves (8).

### One band of targets

Now set $D_0=Z+q$, $m=\log(X/D_0)$ and $L=1$, as in (9).
Choose pairs of integers $H,J$ by
$$
      m/\nu-2\sqrt m\le J\le m/\nu-\sqrt m,\qquad
      \frac35\le 2^H3^{-J}Z/X\le\frac{61}{100}.
$$
Section 6 with $r=1$ gives $\gg\sqrt m$ pairs independently
of $z$ and the source class. Choose $a,g$ for each eligible
$z$ by Section 1 with its own $z+q$, avoiding the exclusions.
Then $g=\log(D_0/Z)+O(1)$. Take $h=H-g$, $k=J-1$.
We have $h-2k=O(\sqrt m)$, $4m<h<6m$, $m<k<3m$. Also
$$
 \frac{2^h3^{-k}a}{X}=\frac{2^H3^{-J}z}{X}
                      \left(1-\frac{c}{2^gz}\right),\qquad
 x=2^H3^{-J}z\left(1-\frac{c(1+3B_h)}{2^gz}\right).
$$
The nominal fraction $2^H3^{-J}z/X$ lies between $3/5$
and $671/1000$. Both relative corrections have magnitude
at most $187/(3K+1)$. Thus the size strip in (3) holds and
the starts are in the required interval. Section 4 uses
$\log(X/a)=m+O(1)$, still true here since $D_0\le z+q\le
11D_0/10$. All its scale margins hold with the common $m$.
In particular the use of (6) in Section 5 needs only these
margins and $h-2k=O(\sqrt m)$, with no endpoint assumption
on the interval for $k$ in (3). It gives (9), including the
option of fixing $J_{2t}(x)$.

Before $a$ the center's sites exceed $a$, and the last gap
prior to arrival stays at least $\min(a,2z)>11Z/10$.
Through $t$ the other starts also stay above the band by
Section 2. The first entrance into the band determines both
the target and $H$ for the center, and then $J$ is fixed.
This proves the disjointness.

## 8. First entrances

Fix $c$ and a set $\mathcal R$ as in (10). For $z\in\mathcal R$
exclude all odd predecessors in $\mathcal R$ when choosing
$a$ in (1). Every center so obtained enters $\mathcal R$
for the first time at $z$. An earlier odd member would force
$a\in\mathcal R$ by forward invariance. The choices are made
against the full set even when we sum over a finite subset.

Modulo $q$ each step multiplies by $2^{-1}$ or $3/2$.
Thus every center reaching a target in $A$ is itself in $A$.
For any finite selection of such targets we can apply (1)
with $d=e=0$ to all of them for large $X$. The disjoint
sets fit among $X|A|/(4q)+O(|A|)$ integers. Divide by $X$,
let $X$ tend to infinity with the selection and $q$ fixed,
then take the supremum over finite selections. This proves
the reciprocal bound of (10).

Take $\mathcal R$ to be the union of the odd sites on positive
cycles in $A$. These are prime to three since an odd departure
gives a unit modulo three, and halving preserves this property.
Each has only one predecessor in the union. The product around
a least lap gives
$$
       S-\theta p=\sum_{z\text{ odd on the lap}}
                           \log\left(1+\frac{c}{3z}\right).
$$
All terms have the same sign. At $z\ge q$ their absolute
values are $O(q/(z+q))$, covered by the first bound of (10).
For $c=-q$ a positive site below $q$ decreases strictly
or leaves the positive integers, precluding a positive cycle
through that site. For $c=q$ each odd $z<q$ costs
$O(1+\log(q/z))$. Charge the integers $2^i z\le q$, $i\ge0$.
They lie in $A$ and are distinct across all charges by
uniqueness of the odd part. Hence their number is at most
$|A|$. This proves the cycle sum.
