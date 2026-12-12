---
name: theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting
title: "A first-visit count from a set of residues"
desc: |
  Binary cancellation with the gap total retained gives a
  large set of residues with an explicit first-visit count.
tags: []
sources: []
created: 2026-12-12T11:53:36Z
updated: 2026-12-12T11:53:36Z
---

# A first-visit count from a set of residues

[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|..]]

***

For odd $x>0$ put $Sx=(3x+1)2^{-v_2(3x+1)}$. A gap $g\ge1$
from $v$ to $w$ in the inverse direction means $3w+1=2^gv$
with $v,w$ positive and odd. In the forward direction this
is one odd step $Sw=v$ and $g+1$ ordinary steps, one
application of $3w+1$ followed by $g$ halvings.

We construct a set $\mathcal G$ modulo $3^{300000}$ and a set
$\mathcal A$ of units modulo $3^{300001}$. The set $\mathcal A$
occupies more than $\exp(-9.72)$
of each nonzero class modulo three. Every positive odd
representative $u$ of the latter set admits an inverse gap at
most $13122$ to some $t$ in $\mathcal G$.

Suppose a positive odd $t$ in $\mathcal G$ is reached by $s\ge1$
inverse gaps from a positive odd $z$ prime to three. Require the
first site after $z$ in this direction to be off cycles and
$\ell=\log_2(t/z)>10s$. For
$$
                 n=\log_2(X/t)\ge2^{27},\qquad
                 0\le e\le n/2048
$$
and every class modulo $3^e$ we will count at least
$$
                            2^{-13}\frac{X}{t3^e}
$$
odd $x$ in that class in $(X/4,X)$ whose first visit to $z$
takes at most $\ln(x/z)/\ln(4/3)$ odd steps and at most
$3\ln(x/z)/\ln(4/3)$ ordinary steps. Here $e$ is an integer.

The proof first bounds the change in the residue distribution
when more digits are prescribed, keeping the gap total in the
test. We select prefixes whose inverse images have controlled
spacing. This lets us apply the distribution bound at a single
target. An entropy estimate supplies the extra digits for the
class of the start.

## 1. Gaps, words and residues

Set $\theta=\log_2 3\in(1.584,1.585)$ and $\nu=2-\theta$.
In independent fair bits let $H_j$ be the position of the
$j$-th one, starting at position one. Put $H_0=0$ and
$$
              g_j=H_j-H_{j-1},\qquad
              Y_j=\sum_{i=1}^j3^{i-1}2^{-H_i}.
$$
The gaps are independent with $\Pr(g_j=k)=2^{-k}$ for $k\ge1$.
Successive substitutions $v\mapsto(2^{g_i}v-1)/3$ from $t$
give $2^{H_j}(t-Y_j)/3^j$ after $j$ gaps. We use both the real
offset $Y_j$ and its residues, inverting two modulo powers of three.

For a bit word of length $L$ and count $c$ of ones write
$y=Y_c$ for its offset and $\lambda=3^c2^{-L}$. Appending a
word of offset $y'$ gives $y+\lambda y'$. At fixed $L,c$ the
integer $2^Ly$ recovers the word. Its parity gives the last
bit. Subtract $3^{c-1}$ and decrement $c$ if the bit is one,
then halve and repeat. Also $0\le Y_j\le(3/2)^j-1$, by
$H_i\ge i$.

On $L$ fair bits $\mathbb E y=L/4$, and
$$
                   \Pr(y>x)\le 4/(x+2)\qquad(x\ge0).              \tag{1}
$$
Indeed the first bit gives $y'/2$ or $(1+3y')/2$ for the
remaining offset $y'$. This proves the mean by induction.
For $x>2$ the induction for the tail uses
$1/(x+1)+6/(2x+5)\le4/(x+2)$. The bound passes to the
increasing limit $Y_\infty$ and applies also at every $Y_j$.
For the count $c$ the upper and lower tails at distance $a\ge0$
from $L/2$ are each at most $\exp(-2a^2/L)$, by the centered
moment $\cosh(u/2)^L\le\exp(Lu^2/8)$ at $|u|=4a/L$.
Here $\ln\cosh v\le v^2/2$ since its second derivative
is at most one.

We will use
$$
       \frac{1}{\sqrt{\pi(m+1/2)}}\le4^{-m}\binom{2m}m
           \le\frac{1}{\sqrt{\pi m}}\qquad(m\ge1).               \tag{2}
$$
Let $I_k$ be the integral of $\sin^k v$ on $[0,\pi/2]$.
By integration by parts
$I_k=(k-1)I_{k-2}/k$ for $k\ge2$, so with $C=4^{-m}\binom{2m}m$
the inequality $I_{2m+1}\le I_{2m}\le I_{2m-1}$ reads
$1/((2m+1)C)\le\pi C/2\le1/(2mC)$.

All decimal bounds below can be checked by rational arithmetic.
Reduce logarithms by powers of two to $1\le x\le2$ and put
$w=(x-1)/(x+1)$. Sum $2w^{2j+1}/(2j+1)$ for $0\le j<40$
with remainder at most $2w^{81}/(81(1-w^2))$. For exponentials
use reciprocals and repeated squaring to reduce to $[0,1]$,
where degree 40 leaves remainder at most $3/41!$. Square roots
may be enclosed by squaring endpoints on the grid $10^{-24}$.
The bounds $3.14159<\pi<3.14160$ follow by the alternating
series through degree 11 in $16\arctan(1/5)-4\arctan(1/239)$,
which equals $\pi$ by the tangent addition formula.

## 2. Cancellation with a test of the total

Write $\mathrm e(x)=\exp(2\pi i x)$ and
$\chi_{s,A}(y)=\mathrm e((Ay\bmod3^s)/3^s)$. On residues
modulo $D$ take the Fourier coefficient of $F$ at $a$ to
be the uniform mean of $F(x)\mathrm e(ax/D)$. For a mass
function use its density $D$ times that function. The sum
of squared moduli of the coefficients is the uniform mean of
$|F|^2$ by expanding and summing the geometric series in $a$.
Likewise for a polynomial on the unit circle the mean squared
modulus is the sum of squared coefficients, by integration
of the cross terms.

Put
$$
 K(v)=
 \begin{cases}
 0& v\le50,\\
 .013(v-50)&50<v\le240,\\
 2.47+3.12\ln(v/240)+.23\ln^2(v/240)&v>240 .
 \end{cases}
$$
For $s\ge1$, $3\nmid A$ and every complex $f$ with $|f|\le1$,
we claim
$$
             |\mathbb E f(H_s)\chi_{s,A}(Y_s)|\le e^{-K(s)}.       \tag{3}
$$
This holds also with $H_d,Y_d$ in place of $H_s,Y_s$ for
$d\ge s$. Indeed $Y_d\equiv Y_s\bmod3^s$ and we can average
$f$ over the independent remaining gaps.

If (3) fails, take the largest quotient of its left side by
its right side through a failing level, over all numerators
and tests. This maximum $M>1$ exists by aligning the phases
separately at each total. Fix a maximizing choice. Then $s>50$.
Take $|A|<3^s/2$ and write $A=2^{m-1}a$ with $a$ odd, so
$m<1.585s$.

Read $N=m-1+p$ bits for an integer $p\ge1$. At count $c<s$
the continuation has numerator $2^{-N}A$ modulo $3^{s-c}$
and test $f(N+\cdot)$ on the remaining $s-c$ gaps. Thus after
normalization by $Me^{-K(s)}$ the contribution is the mean
of $\chi_{s,A}(y)$ times a function of $c$ alone, bounded by
$$
                  U(c)=e^{K(s)-K(s-c)}\le e^{.013c}.
$$
This includes $c=0$ by maximality. Here $K$ has slopes at
most $.013$ and is concave on $[50,\infty)$ by differentiation.
Set the function to zero for $c\ge s$, charging this event
separately. Its normalized cost is at most
$e^{K(s)}\Pr(c\ge s)$. For $N\le\gamma m$ and
$1.585\gamma<2$ the tail bound in Section 1 gives at most
$$
 \exp\left(-.65+s\left(.013-
       \frac{2(1-1.585\gamma/2)^2}{1.585\gamma}\right)\right).
                                                                    \tag{4}
$$
Indeed $(s-N/2)^2/N$ decreases up to $N=2s$.

With $V=2^Ny$ and $B$ an inverse of $3^s$ modulo $2^p$,
the exact phase splits as
$$
       \chi_{s,A}(y)=
          \mathrm e\left(\frac{A}{3^s}y\right)
          \mathrm e\left(\frac{-aBV}{2^p}\right).                \tag{5}
$$
The first factor uses the real value of $y$. To check (5)
combine the two fractions and use that $(1-3^sB)/2^p$ is
an integer representing $2^{-p}$ modulo $3^s$.

For $m=1$ use $N=2$. The two words of count one have a phase
difference of $(A/3^s+k)/4$ turns with $k$ odd, by (5).
The distance to an integer is at least $1/8$. The normalized
bound is therefore at most
$e^{.026}(1+\cos(\pi/8))/2<.99$, with no discard.

For $2\le m<300$ use $N=m$. By (4) with $\gamma=1$ and
$s\ge51$ the discard costs less than $.065$. The second
factor in (5) is the sign given by the last bit. To
bound the cost at fixed count absorb $e^{.013c}$ into the
law of the bits. The normalizer is at most $e^{.006522m}$
since $\ln\cosh(.0065)\le .0065^2/2$. The bits now have
success probability $v=e^{.013}/(1+e^{.013})<.50325$,
and the expectation of $\sqrt\lambda$ per bit is
$(1-v+v\sqrt3)/\sqrt2<.968$.

Through $m=84$ pair the endings $10$ and $01$. At prefix
slope $\lambda$ the real offsets differ by $\lambda/4$.
The mean of the two phases has modulus at most
$\min(1,\pi\lambda/8)\le\sqrt{\pi\lambda/8}$ by the opposite
signs. The equal-bit cases have probability below $.500022$.
Since $2v(1-v)\sqrt{\pi/8}<.314$, the result before
discards is at most
$$
                 e^{.006522m}(.500022+.314(.968)^{m-2})<.904 .
$$
The expression is convex and its endpoint values are below
$.825$ and $.903$.

For the remaining short cuts use an even suffix length $h$.
At each suffix count pair as many endings of opposite sign
as possible. At count $j$ the unpaired number is
$|\binom{h-1}j-\binom{h-1}{j-1}|$, symmetric about $h/2$.
Summing by telescoping gives $\binom h{h/2}$. The tilted
unpaired mass is at most its fair mass times $\cosh(.013h/2)$,
by pairing symmetric counts and using the centered normalizer
$\cosh(.0065)^h\ge1$.

For paired suffix offsets $y,y'$ the mean phase has modulus
at most $\sqrt{(\pi/2)\lambda|y-y'|}$ with $\lambda$ the
preceding slope. With each pair weighted by the combined
probability of its two equally likely words, the sum of
$|y-y'|$ is at most twice the tilted suffix mean. By the
first-bit recursion that mean is
$(v/2)\sum_{i=0}^{h-1}(.5+v)^i\le h e^{.004h}/\pi$.
Cauchy-Schwarz thus gives the following bound before discards,
with endpoint checks again sufficient by convexity.
$$
 e^{.006522m}\left(2^{-h}\binom h{h/2}\cosh(.013h/2)
                +\sqrt h\, e^{.002h}(.968)^{m-h}\right)
$$

| $m$ | $h$ | bound at left | bound at right |
|---:|---:|---:|---:|
| 85–145 | 6 | .876 | .876 |
| 146–220 | 16 | .669 | .854 |
| 221–299 | 44 | .650 | .900 |

Each bound plus the discard is below one. This rules out a
maximizer with $m<300$.

## 3. A longer binary cut

For $m\ge300$ choose
$$
 p=\begin{cases}14&m<3000,\\
       \lceil\log_2 m\rceil+3&m\ge3000,\end{cases}\qquad
 k=\lceil\min(.7m,.1m+300)\rceil,\qquad L=N-k .
$$
Thus $p\le L<2^{p-2}$, $L\ge90$, and $N\le1.045m$.
The discard (4) costs less than $.008$ using $s\ge300/1.585$.

We first bound the weight $U$ near the mean count. Set
$$
 X_*=\max(m/1.585,50+N/2),\quad Y_*=X_*-N/2,\quad
 R=e^{K(X_*)-K(Y_*)},\qquad u=\frac{K(Y_*)}{Y_*-50}
$$
with $u=.013$ at $Y_*=50$. Then
$$
             U(c)\le R e^{u(c-N/2)_+},\qquad Nu^2<.66.           \tag{6}
$$
If $s<X_*$ then $Y_*=50$ and $K(s)\le\ln R$. Otherwise
concavity bounds the increment of length $N/2$ ending at
$s$ by $\ln R$. Any further increment to the left, ending
at $s-N/2\ge Y_*$, has average slope at most $u$. This
follows by extending to 50 and using concavity, with the
constant part below 50 only decreasing the average.

For $Y_*\le400$ use $u\sqrt{Y_*}\le.013\sqrt{400}=.26$.
For $y\ge400$ the difference
$.26(\sqrt y-50/\sqrt y)-K(y)$ at 400 exceeds $.42$ and
its derivative in $\ln y$ there exceeds $-.44$. Its second
derivative is $.065(\sqrt y-50/\sqrt y)-.46>.67$. Thus the
difference stays positive since $.42>.44^2/(2\cdot.67)$.
Now $N/Y_*\le1.045/(1/1.585-1.045/2)<9.64$ proves (6).

In (5) replace the first factor by its value on the first
$k$ bits. For prefix count $b$ and remaining offset $y'$
the absolute change is at most
$\sqrt{8\cdot3^b2^{-k}y'}$ by $\min(2,\pi x)\le\sqrt{8x}$
for $x\ge0$. After dividing by $R$ the cost is at most
$$
   2\sqrt L\left((.966)^k+(.968)^k e^{u^2 L/4}\right)
                           \le4.5\sqrt L\, (.968)^k .            \tag{7}
$$
Indeed use $e^{uz_+}\le1+e^{uz}$. With the centered exponential
the prefix half moment per bit is
$(e^{-u/2}+\sqrt3 e^{u/2})/(2\sqrt2)<.968$ for
$0\le u\le.013$, and below $.966$ at zero. For the other
$L$ bits use Cauchy-Schwarz with $\mathbb E y'=L/4$ and the
centered count moment at $2u$.

It remains to bound the second factor at each remaining
count $j=c-b$. Put $x=-3^{-c}V\bmod2^p$. Its first $p$
parities under the map
$$
          x\longmapsto
            \begin{cases}x/2&x\text{ even},\\
                        (3x+1)/2&x\text{ odd}\end{cases}
$$
are the last $p$ bits in reverse order. Indeed the last bit
is the parity of $V$, and either branch removes that bit from
$-3^{-c}V$, lowering the precision by one. These parities
$\epsilon_1,\ldots,\epsilon_p$ identify $x$ bijectively.
At each step the prescribed branch is invertible from its
image modulo the next lower power of two, since three is odd.
Thus $x$ is uniform and independent of the preceding bits.
At fixed prefix the coefficient of the continuation at $b+j$,
apart from the fixed first factor of (5), is
$$
 D_{b,j}=\mathbb E_x\left[
   \mathrm e\left(\frac{a3^{b+j-s}x}{2^p}\right)
   [z^j]\left(\frac{1+z}2\right)^{L-p}
                      \prod_{i=1}^p z^{\epsilon_i}\right],        \tag{8}
$$
using modular powers in the numerator. Here the count of
the middle $L-p$ bits has generating function
$((1+z)/2)^{L-p}$ independently of $x$. At a fixed prefix,
sum $D_{b,j}$ times the normalized continuation at $b+j$
over $j$. By (6) the absolute value of this sum is at most
$R\sum_j e^{u(b+j-N/2)_+}|D_{b,j}|$.

Expand each parity factor as
$(1+z)/2+(2\epsilon_i-1)(z-1)/2$. Translation by $2^{p-1}$
fixes the first $p-1$ parities and toggles the last since
each branch has odd numerator slope. At an odd frequency
only products containing the last sign survive. Write $F_r$
for the sum of the products of $r$ signs containing this
sign, and
$$
        B_r(j)=[z^j]\left(\frac{1+z}2\right)^{L-r}
                         \left(\frac{z-1}2\right)^r .
$$
The contribution of order $r$ in (8) is $B_r(j)$ times the
Fourier coefficient of $F_r$ at the displayed frequency.
Independence of the parities gives
$\mathbb E F_r^2=\binom{p-1}{r-1}$. The frequencies at
$0\le j\le L$ are distinct because three has order $2^{p-2}$
modulo $2^p$. Indeed $v_2(3^{2^h}-1)=h+2$ for $h\ge1$ by
successive squaring from $h=1$. No two frequencies are
negatives since powers of three are 1 or 3 modulo eight.
The coefficients of the real $F_r$ at opposite frequencies
have equal absolute value. Parseval therefore bounds the sum
of squared moduli over these $j$ by half the squared norm.
Cauchy-Schwarz gives, for $w(j)\ge0$,
$$
 \sum_{j=0}^L w(j)|D_{b,j}|
 \le\sum_{r=1}^p\left(\frac12\binom{p-1}{r-1}
                      \sum_{j=0}^L B_r(j)^2w(j)^2\right)^{1/2}. \tag{9}
$$

Write $C_r=\sum_j B_r(j)^2$. By Parseval on the circle
this is the average of $\sin^{2r}v\cos^{2L-2r}v$ on
$[0,\pi]$. Integration by parts gives
$$
 C_0=4^{-L}\binom{2L}L,\qquad
 \frac{C_{r+1}}{C_r}=\frac{2r+1}{2L-2r-1}.
$$
Thus at $w=1$ the first term in (9) is
$\sqrt{C_0/(2(2L-1))}$, and successive squared ratios are
bounded by $3(p-1)/(2L-2p+1)$ since
$(p-r)(2r+1)/r\le3(p-1)$.

Use $w(j)=\exp(u(b+j-N/2)_+)$ and average over the prefix.
By Cauchy-Schwarz in $b$ the multiplier on each term of (9)
relative to unit weight is at most
$$
     \left(\mathbb E e^{2u Z_+}\right)^{1/2},\qquad
     Z=b+j-N/2,\qquad \Pr(j=i)=B_r(i)^2/C_r ,
$$
where $j$ is independent of the binomial $b$.
For the moment of $j-L/2$ at $2u$ use Parseval at radius $e^u$.
After centering, this gives the integral of
$$
       (\sin^2 v+w_0)^r(\cos^2 v+w_0)^{L-r},
                    \qquad w_0=\sinh^2(u/2)
$$
divided by the integral at $w_0=0$. In the expansion choose
$i,h$ factors $w_0$ from the two powers. The ratio of the
remaining integral to the denominator is
$$
              \frac{(L)_{i+h}}{(r-1/2)_i(L-r-1/2)_h}
$$
in falling factorials. Indeed reducing the sine exponent
by two multiplies the integral by $L/(r-1/2)$ by integration
by parts, and the cosine reduction is symmetric.
Including both binomial factors bounds this ratio by
$(2L)^{i+h}/(i!h!)$ since $t/(t-1/2)\le2$ for integers
$t\ge1$. Summation gives $e^{4Lw_0}$ as an upper bound.
Hence
$$
       \mathbb E e^{2u Z}\le e^{ku^2/2+4Lw_0}
           \le e^{1.001Nu^2},\qquad
       \mathbb E e^{2u Z_+}\le 1+e^{1.001\cdot.66}<1.72^2 ,
$$
using $4\sinh^2(u/2)\le1.001u^2$ for $0\le u\le.013$.

Combining (2), (6), (7) and (9), the cost before discards
is at most
$$
 R\left(4.5\sqrt L\, (.968)^k+
       \frac{.66 L^{-3/4}}{1-\sqrt{3(p-1)/(2L-2p+1)}}\right).   \tag{10}
$$
Here we summed the geometric bound on (9), using
$1.72/(2\pi^{1/4}\sqrt{1-1/(2L)})<.66$. The square root
in the denominator is below one by the choices of $p,k$.

For $300\le m<3000$ the following finite bounds use $p=14$
throughout. The functions $k,L,X_*,Y_*$ are nondecreasing.
For each $a=300,330,\ldots,2970$ put $b=a+30$ and use
subscripts for evaluation at the indicated endpoint with
$N=m+13$. The entry bounds (10) on $[a,b)$ by taking the
maximum, over the indicated $a$, of the upper estimates
$$
 e^{K(X_{*,b})-K(Y_{*,a})}
 \left(4.5\sqrt{L_b}\, (.968)^{k_a}
       +\frac{.66 L_a^{-3/4}}{1-\sqrt{39/(2L_a-27)}}\right).
$$

| range of $a$ | maximizing $a$ | upper bound |
|---:|---:|---:|
| 300–570 | 300 | .835 |
| 600–1170 | 1170 | .915 |
| 1200–1770 | 1530 | .961 |
| 1800–2370 | 1800 | .938 |
| 2400–2970 | 2400 | .844 |

For $m\ge3000$ we have $N\le1.005m$, $p\le.0055m$,
$L\ge.8m$ and $k\ge .1m+300$. Indeed
$(\log_2 m+3)/m$ decreases from a value below $.005$,
$p\le\log_2 m+4$ and $N\ge m+1$ while $k<.2m+1$.
In $R$ increase $N$ to $1.005m$. This only increases the
increment since $X_*$ stays at $m/1.585$ and $Y_*$ decreases
to $X_*-.5025m>240$.
The value at 3000 is below 364 and the logarithmic derivative
is $.46\ln(X_*/Y_*)<.74$. Thus
$R\le364(m/3000)^{.74}$. Multiplying the parentheses in
(10) by $m^{3/4}$ gives at most
$$
 4.5\sqrt{1.005}\, m^{1.25}(.968)^{.1m+300}
      +\frac{.66(.8)^{-.75}}{1-\sqrt{.0165/1.589}}<.89 ,
$$
since the first term decreases from its value at 3000.
Thus (10) is at most $.89\cdot364/3000^{3/4}<.80$ in
this range. In every case (10) plus $.008$ is below one. This
contradicts the normalized maximum and proves (3).

## 4. Comparison across ternary precisions

For $30000\le q\le d$, $x=q/30000$ and $|f|\le1$ let
$$
       R_a^f(v)=3^a\mathbb E\left[f(H_d)
                             {\bf1}_{Y_d\equiv v\bmod3^a}\right]
                    \qquad(q\le a\le d).
$$
View these as functions modulo $3^d$ with uniform probability.
We claim a decomposition
$$
 R_d^f-R_q^f=g+h,\qquad
 \|g\|_2\le .0014x^{-4.1},\qquad
 \|h\|_1\le1.12\cdot10^{-9}x^{-2.5}.                            \tag{11}
$$

Starting at $a=q$ take successive endpoints
$b=\min(d,\lfloor1.03a\rfloor)$ until reaching $d$. For the
difference from $a$ to $b$ impose the same selection at both
endpoints. Read $l=\lceil\theta b\rceil-1$ fair bits and keep
$$
            |j-l/2|\le\sqrt{2b\ln b},\qquad y\le b^{5/2},
$$
where $j,y$ are the count and offset. By Section 1 the discarded
probability is at most $2b^{-4/\theta}+4b^{-5/2}\le6b^{-5/2}$.
Its difference costs at most twice this in $L^1$.

On the kept words
$$
 a-j\ge a-.7925(1.03a)-\sqrt{2(1.03a)\ln(1.03a)}
                         \ge4700(a/30000),
$$
by evaluation at 30000 and monotonicity after dividing by $a$.
The retained difference has only characters of exact orders
$3^u$ with $a<u\le b$, because the lower function is the
projection of the upper one. At each such character the
continuation from a fixed $j$ has conductor $3^{u-j}$ and
test $f(l+\cdot)$ on $d-j$ gaps. It depends on the prefix
only through $j$, and by (3) its modulus is at most
$1.03\cdot10^{-6}(a/30000)^{-4.48}$. Indeed
$e^{-K(4700)}<1.03\cdot10^{-6}$ and $vK'(v)>4.48$ for
$v\ge4700$.

Let $\gamma_j(v)$ be the probability of a kept prefix of
count $j$ with offset congruent to $v$ modulo $3^b$.
At fixed $j,v$ the distinct offsets differ by multiples
of $\Delta=3^b2^{-l}\in[1,2]$ by recovery of the word.
Each offset $y$ thus has at most $y/\Delta$ smaller ones.
Counting both orders of each unequal pair at its larger
offset, and counting the diagonal once, gives
$$
 \begin{aligned}
 3^b\sum_{j,v}\gamma_j(v)^2
 &\le\mathbb E[(\Delta+2y){\bf1}_{\rm kept}]\\
 &\le2+8\ln(1+b^{5/2}/2)\le22\ln b ,
 \end{aligned}
$$
using (1). There are at most $2.84\sqrt{b\ln b}$ kept counts.
A Fourier coefficient of the retained difference in this
range of orders is the sum over $j$ of the Fourier transform
of $\gamma_j$ times its continuation. By Cauchy-Schwarz
over $j$ and Parseval on residues, its contribution summed
in squares over the range is at most
$$
             366000(1.03\cdot10^{-6})^2(a/30000)^{-8.31}.
$$
Here $2.84\cdot22\sqrt b(\ln b)^{3/2}$ is below 366000
at $b=30900$ and its logarithmic derivative is below $.65$
thereafter.

The retained differences are orthogonal since their orders
are disjoint. Take their sum for $g$ and the discarded
differences for $h$. Each nonfinal ratio is at least $1.029$,
so the constants for $\|g\|_2$ and $\|h\|_1$ are bounded by
$$
   1.03\cdot10^{-6}\sqrt{\frac{366000}{1-1.029^{-8.31}}}
     <.0014,\qquad
   \frac{12(30000)^{-5/2}}{1-1.029^{-5/2}}<1.12\cdot10^{-9}.
$$
The first sum gives $x^{-4.155}\le x^{-4.1}$, proving (11).

## 5. Selecting prefixes

We first establish the finite lower bound
$$
           3^8\Pr(Y_8\equiv6275\bmod3^8,\ Y_\infty\le3/4)
                             >.764.                              \tag{12}
$$
Here is an integer recurrence for the calculation. With
integer $b>0$ put $U(t,a,b)=0$ for $a\le0$. For $a>0$ use
$$
 \begin{aligned}
 U(0,a,b)&=\max\left(0,\left\lfloor4096
                       \frac{a-2b}{a+2b}\right\rfloor\right),\\
 U(t,a,b)&=U(t-1,2a,b)+U(t-1,2a-b,3b)\qquad(t>0).
 \end{aligned}
$$
Dividing by $2^{12+t}$ gives a lower bound for
$\Pr(Y_\infty\le a/b)$, first by (1), then by conditioning
on the first bit.

Let $V(r,v,a,b,L)=0$ if $a\le0$ or if $r>0$ and $3\mid v$.
Otherwise set
$$
 \begin{aligned}
 V(0,v,a,b,L)&=2^L U(8,a,b),\\
 V(r,v,a,b,L)&=3\sum_g
 V\left(r-1,\frac{2^gv-1}{3}\bmod3^{r-1},
                      2^ga-b,3b,L-g\right)\qquad(r>0),
 \end{aligned}
$$
where $g=3-(v\bmod3),\,5-(v\bmod3),\ldots$ up to $L$.
These are exactly the positive gaps at most $L$ for which
$2^gv\equiv1\bmod3$. Removing the first gap sends the
remaining threshold to $(2^ga-b)/(3b)$ and the residue to
the one displayed. Thus $2^{-20-L}V$ bounds from below
$3^r$ times the probability of the prescribed residue and
real upper bound with $H_r\le L$. The factor $2^{-g}$ is
absorbed by reducing $L$. At $(8,6275,3,4,28)$ the nonzero
contributions by first gap, including the leading factor three,
are as follows.

| $g$ | contribution |
|---:|---:|
| 1 | 45360631254060 |
| 3 | 152719942138992 |
| 7 | 16660656762687 |
| 9 | 330014494620 |
| 15 | 27508016016 |

Adding gives
$$
        V(8,6275,3,4,28)=215098752666375>.764\cdot2^{48},
$$
which proves (12).

Now put
$$
 p_0=270000,\quad q_i=\lceil p_i/9\rceil,\quad
 p_{i+1}=N_i=p_i+q_i,\quad Q=N_0=300000,\quad x_i=p_i/p_0.
$$
Select the first $p_0$ gaps if
$$
      Y_8\equiv6275\bmod3^8,\qquad Y_{p_0}\le.75,\qquad
                       |H_{p_0}-2p_0|\le9\sqrt{p_0}.
$$
For each following block of $q_i$ gaps require its own total
to be within $12\sqrt{q_0}x_i^{.55}$ of $2q_i$. Let $A_i$
mean that all tests through $p_i$ gaps have passed.

The initial total test fails with probability below
$5\cdot10^{-8}$ and the $q_i$ test with probability below
$6\cdot10^{-14}x_i^{-2.5}$. Indeed the centered log moment
of one gap is $-u-\ln(2-e^u)$, with second derivative
$2e^u/(2-e^u)^2<2.30$ on $|u|\le.031$. For $r$ gaps and
tolerance $a\le.07r$, applying the exponential bound at
$|u|=a/(2.30r)$ gives two-sided failure probability at most
$2e^{-a^2/(4.6r)}$. The ratios of tolerance to size are
at most $9/\sqrt{p_0}$ and $12/\sqrt{q_0}$, respectively.
Use $q_0x_i\le q_i\le1.000034q_0x_i$ to bound the second
failure probability by $2\exp(-31.30x_i^{.1})$ and apply
$x^{.1}\ge1+.1\ln x$ for $x\ge1$.

At $p=p_i$ a selected prefix with total $G$ satisfies
$$
 \begin{aligned}
   |G-2p|&\le\sqrt{p_0}\,B_i,\qquad B_i=68x_i^{.55}-59,\\
   G&>1.9577p,\qquad Y_p<.751 .
 \end{aligned}                                                    \tag{13}
$$
Indeed $10/9\le p_{i+1}/p_i\le1.111115$. The tolerances
after the first, divided by $\sqrt{p_0}$, sum to
$4\sum_{j<i}x_j^{.55}$. This is at most $68(x_i^{.55}-1)$
by telescoping since $4/((10/9)^{.55}-1)<68$. The maximum of
$(68x^{.55}-59)/x$ occurs at $x^{.55}=59/(.45\cdot68)$
and is below $21.86$. For $p\ge2.5\cdot10^8$ substitution
on the decreasing side gives the stronger $G>1.993p$.
Each offset increment after $p_i$ through the next block
is at most $3^p2^{-1.9577p}(3/2)^{q_i}<2^{-.30p}$.
These bounds sum to less than $.001$ even over all integers
$p\ge p_0$.

## 6. The two sets of residues

Fix an odd target $t$. For each selected prefix through
$p=p_i$ gaps with total $G$ put
$$
              v=\frac{2^G(t-Y_p)}{3^p},\qquad w=3^p2^{-G}.
$$
Sum only over prefixes for which $v$ is integral. At fixed
$G$ and for every nonnegative function $F$ modulo $3^r$ we have
$$
               \sum w F(v)\le .376\,\mathbb E_{\rm unif} F
                    \qquad (r\le .235p).                         \tag{14}
$$
If $p\ge2.5\cdot10^8$ we allow $r\le.255p$. In fact for one
residue of $v$ the distinct integers $2^G Y_p$ differ by
multiples of $3^{p+r}$ and are odd since the last bit is one.
They have spacing at least $2\cdot3^{p+r}$ in an interval of
length $.751\cdot2^G$. The sum of weights there is at most
$$
             3^{-r}(.751/2+3^{p+r}2^{-G})<.376\cdot3^{-r}
$$
by (13), $1.235\theta<1.9576$ and $1.255\theta<1.990$.
Summing the bound over possible $G$ replaces $.376$ by
$$
            \Lambda_i=392B_i\ge .376(2\sqrt{p_0}\,B_i+1).
$$
This also works for functions depending on $G$ by using a
common upper bound on their uniform means.

For $d\ge0$ define the measure on integer totals
$$
 M_{i,d}(t,l)=3^{p_i+d}\Pr(A_i,\ H_{p_i+d}=l,\,
                              Y_{p_i+d}\equiv t\bmod3^{p_i+d}).
$$
Write $D_i=\|M_{i,0}\|_1=\sum w$, $M_i=M_{i,q_i}$ and
$Z_i=\|M_i\|_1$. Norms on totals use counting measure.
Let $M'_0$ be $M_0$ with the $q_0$ test imposed as well,
and write $Z=\|M'_0\|_1$. In particular $Z=D_1$. The set of
good targets is
$$
       \mathcal G=\{t\bmod3^Q: Z-.25D_0\ge.36\}.                 \tag{15}
$$
Both $Z$ and $D_0$ depend only on $t\bmod3^Q$.

Over extensions of $6275\bmod3^8$ the mean of $D_0$ is
$3^8\Pr(A_0)\ge .764-3^8(5\cdot10^{-8})$ by (12).
The mean of $Z$ is lower by at most $3^8(6\cdot10^{-14})$.
Thus the mean of $Z-.25D_0$ exceeds $.572$ there. Also
$Z\le\Lambda_0=3528$. Indeed, for a suffix of $d$ gaps
the full offset is
$$
                      Y_p+3^p2^{-G}Y'_d
$$
with $Y'_d$ independent of the prefix. The full congruence
tests the suffix at $v\bmod3^d$ with prefix weight $w$.
At $d=q_0$ the suffix density with its selection has uniform
mean at most one, so (14) gives the bound. It follows that
the relative fraction of $\mathcal G$ in the specified class
is greater than
$$
                       \frac{.572-.36}{3528}>e^{-9.72}.          \tag{16}
$$

For each unit class $u_0\bmod3^9$ choose $1\le g\le13122$
such that $2^gu_0\equiv1+3\cdot6275\bmod3^9$. Indeed two
has order $2\cdot3^8=13122$ there, by cubing successively
from $v_3(2^2-1)=1$ since $v_3(a^3-1)=v_3(a-1)+1$ when
$3\mid a-1$ and $a>1$. On the extensions of $u_0$ modulo
$3^{Q+1}$ the map $u\mapsto(2^gu-1)/3$ is bijective onto
the extensions of $6275\bmod3^8$ modulo $3^Q$, since on
extension indices it has unit slope $2^g$. Take the inverse
image of $\mathcal G$ in each class. By (16) the union
$\mathcal A$ has relative size greater than $\exp(-9.72)$
in each unit digit. For every
positive odd representative, $2^gu-1$ is positive, odd and
divisible by three, giving the asserted inverse gap.

## 7. Propagating the totals

Fix $t$ in $\mathcal G$. Let $\pi_d$ denote the law of $H_d$,
with $\pi_0$ the point mass at zero. Set
$$
 \begin{aligned}
 c_i&=.0014\sqrt{\Lambda_i}\,x_i^{-4.1},\\
 b_i&=1.13\cdot10^{-9}\Lambda_i x_i^{-2.5},\qquad
 E_i=c_i\sqrt{D_i}+b_i.
 \end{aligned}
$$
For $d\ge q_i$ in the range of (14),
$$
 \begin{aligned}
 \|M_{i,d}-M_i*\pi_{d-q_i}\|_1&\le E_i,\\
 \|M_{i+1}-M_i*\pi_{q_{i+1}}\|_1&\le E_i.
 \end{aligned}                                                    \tag{17}
$$
To prove the first bound test the measures against $f$ with
$|f|\le1$. At each $G$ apply (11) to the suffix with test
$f(G+\cdot)$, $q=q_i$ and $q_i/30000\ge x_i$. Evaluate
at $v$ with weight $w$ as in Section 6. The projection at
$q_i$ gives exactly the convolution, since the first $q_i$
digits ignore the additional gaps. For the $L^2$ part $g_G$
of (11) use
$$
       \sum w|g_G(v)|\le\sqrt{D_i}\left(\sum w|g_G(v)|^2\right)^{1/2}
                    \le c_i\sqrt{D_i}.
$$
The last inequality uses (14) at each $G$ before summation.
The $L^1$ part costs at most
$1.12\cdot10^{-9}\Lambda_i x_i^{-2.5}$ by (14). For the
second bound take $d=q_i+q_{i+1}<.235p_i$ and impose the
$q_i$ test on the longer measure. Its discarded suffix
density has uniform mean below $6\cdot10^{-14}x_i^{-2.5}$.
After (14) this cost and the $L^1$ cost fit in $b_i$.
Taking the supremum over $f$ proves (17). The same discard
bound gives $\|M_0-M'_0\|_1\le6\cdot10^{-14}\Lambda_0$.

We claim
$$
                  \|M_0-M'_0\|_1+\sum_{i\ge0} E_i\le.67Z.        \tag{18}
$$
First $.083<c_0<.084$, $\sum_{i\ge1}c_i<.242$ and
$\sum_i b_i<.0002$. Indeed Cauchy-Schwarz on the factors
$x_i^{-3.825/2}$ and $\sqrt{B_i x_i^{-4.375}}$ gives
$$
 \begin{aligned}
 \sum_i c_i&\le .0014\sqrt{392U(68U-59V)}<.324,\\
 U&=(1-(10/9)^{-3.825})^{-1},\qquad
 V=(1-1.111115^{-4.375})^{-1}.
 \end{aligned}
$$
Use $(10/9)^i\le x_i\le1.111115^i$ for the two series.
For $b_i$ sum $1.13\cdot10^{-9}\cdot392\cdot68(10/9)^{-1.95i}$.

By (15), $Z\ge.36$ and $D_0\le4(Z-.36)$. If the preceding
partial sums in (18) obey the claim, then
$D_i\le Z_{i-1}\le1.67Z$ for $i\ge1$ up to the current index.
The first inequality follows by imposing the next test, the
second by (17) and preservation of mass by convolution. Hence
the current partial sum is at most
$$
         .168\sqrt{Z-.36}+.242\sqrt{1.67Z}+.00021<.67Z .
$$
Indeed $\sqrt{Z-.36}/Z\le1/(2\sqrt{.36})$. This proves
(18) by induction, including the initial difference.

## 8. The extra digits

We need a separate comparison only beyond the number of gaps.
Suppose
$$
       W=d/(3\cdot10^7)\ge1,\qquad e+1<.0021d .
$$
Use counting measure on totals and uniform probability on
residues modulo $3^{d+e}$. For any integer $a$ let $P$ be
the density of
$$
                   (H_d,\ Y_d+3^d2^{-H_d}a\bmod3^{d+e}).
$$
Let $U$ retain the total and the low $d$ digits of this law,
making the rest uniform. We prove
$$
                \int(U/2-P)_+<1.3\cdot10^{-7}W^{-3/2}.           \tag{19}
$$
The translation given the total preserves $U$ and the integral.
It suffices to take $a=0$.

Number ternary digits starting at one. Given $H_r$ and the
first $h-1$ digits of $Y_r$, let $\alpha_i$ be the conditional
probabilities of digit $h$ and put
$$
        J_h(r)=\mathbb E\left[3\sum_{i=0}^2(\alpha_i-1/3)^2\right].
$$
The statistic inside the mean is
$2|\sum_i\alpha_i\mathrm e(i/3)|^2$ and lies in $[0,2]$.
Revealing more information can only increase the expectation
by convexity. Thus
$$
 J_{h+1}(r+1)\le J_h(r),\qquad
 J_h(r)\le J_h(u)J_{h-u}(r-u)/2\quad(0<u<\min(h,r)).            \tag{20}
$$
For the first inequality reveal the first gap $g$. The new
total determines the remaining total given $g$. In
$(1+3Y_r)/2^g$ the low $h$ digits then determine the low
$h-1$ digits of $Y_r$ and conversely. The next digits
correspond by a permutation. For the second inequality split
after $u$ gaps. Reveal both block totals and the low $h-1$
and $h-u-1$ digits of the respective offsets. This determines
the lower digits of the combined offset and the carry into
digit $h$. The next digits are conditionally independent.
They add modulo three up to translation and multiplication
of the second by a unit. Their Fourier magnitudes multiply,
and the two blocks of revealed data are independent. This
proves the product bound.

For $b\ge690000$ and $r=\lfloor.8b\rfloor$ we claim
$$
                  \frac12\sum_{h=1}^b J_h(r)\le .75\ln b+14.5.  \tag{21}
$$
Entropy is the mean of the negative logarithm of the mass
of the observed outcome. Factoring joint probabilities into
conditional ones and taking logarithms gives the chain rule.
For three probabilities the deficit from uniformity
$D=\sum_i\alpha_i\ln(3\alpha_i)$ satisfies
$$
      \sum_i(\alpha_i-1/3)^2\le D\le3\sum_i(\alpha_i-1/3)^2 .
$$
The upper bound uses $\ln x\le x-1$. For the lower let $t$
be the sum of the positive deviations and group those entries
against the rest. The sum of squares is at most $2t^2$.
By convexity of $x\ln x$, grouping decreases the deficit.
The two-point relative entropy as a function of the first
probability has second derivative $1/x+1/(1-x)\ge4$ and
minimum zero at its reference probability. Thus the grouped
deficit is at least $2t^2$, with the uniform case immediate.

Put $L=H_r$, $N=\lceil L/\theta\rceil$ and $A=2^LY_r$.
The first $N$ digits given $L$ recover $A\bmod3^N$.
The quotient $B=\lfloor A/3^N\rfloor$ is at most $Y_r$.
Together these data recover the word by Section 1. Its
entropy is $\mathbb E L\ln2=2r\ln2$ since each list has
probability $2^{-L}$. Also $\mathbb E N\ln3\le2r\ln2+\ln3$.

Entropy is at most the expected negative logarithm
of any reference probabilities, by $\ln x\le x-1$. Comparing
$B$ with probabilities proportional to $(1+k)^{-2}$ for
$k\ge0$ bounds its entropy by $\ln2+2(\ln4+1)$, since
the normalizer is at most two and (1) gives
$$
   \mathbb E\ln(1+Y_r)\le\int_0^\infty\min(1,4e^{-v})\,dv
                          =\ln4+1 .
$$
Compare $L$ on the integers with probabilities proportional
to $\exp(-|k-2r|/\sqrt{2r})$. Their normalizer is at most
$1+2\sqrt{2r}\le3\sqrt r$ by integration, and
$\mathbb E|L-2r|\le\sqrt{2r}$ since each gap has variance
two. This bounds the entropy of $L$ by $1+\ln(3\sqrt r)$.

The entropy chain rule now bounds the expected sum of
conditional digit deficits through $N$ by
$$
           \ln3+\ln2+2(\ln4+1)+1+\ln(3\sqrt r)
                          <\tfrac12\ln b+9 .
$$
Indeed the entropy of these digits given $L$ is at least
the word entropy less the entropies of $L$ and $B$.
The chain rule applies at each $L$, which fixes $N$.
For $u\ge0$ the log moment of $-(g_1-2)$ at $u$ is at
most $u^2$ since its second derivative is at most two.
Hence
$$
      \Pr(N<b)\le e^{-(2r-\theta b)^2/(4r)}\le b^{-1},
$$
using $2r-\theta b>.0149b$ and $.0149^2 b/3.2>\ln b$.
Through $N$ the half statistic costs at most $1.5$ times
the deficit. Each missing digit costs at most one, so their
expected cost is at most $b\Pr(N<b)\le1$. This gives (21).

Put $F_b(l)=J_b(b-l)$ for $0\le l<b$. By (20) it decreases
weakly in $b$ for fixed $l$. For $l<v<b-r$ choose
$r+v<h\le b$ minimizing $J_h(r)$. Splitting at $r$ in
$F_h(l)$ and using (20) and (21) yields
$$
       F_b(l)\le F_h(l)\le
              \frac{.75\ln b+14.5}{b-r-v}F_v(l).                \tag{22}
$$
Indeed $h-r>v$ so $F_{h-r}(l)\le F_v(l)$.

For each $1\le l\le e$ use (22) successively from each
argument to the next in
$$
 b_0=d+l,\quad b_1=\lfloor.16 b_0\rfloor,\quad
 b_2=\lfloor.145 b_1\rfloor,\quad b_3=l+1.
$$
The first three exceed $.023d$ since
$b_2>.0232d-1.145$. The denominators are at least
$.040d,.0087d,.0025d$, respectively, by subtracting the
next argument from $.2$ times the current one. Their product
exceeds $8\cdot10^{-7}d^3$. Each numerator is below
$28W^{1/6}$ using $b\le1.0021d$ and
$\ln W\le6(W^{1/6}-1)$. At the last argument use $F_{b_3}(l)\le2$.

The relative entropy of $P$ from $U$ is the sum of the
expected deficits of these extra digits by the chain rule.
Indeed the ratio $P/U$ on the support of $P$ is the product
over the extra digits of three times the conditional
probability of the observed digit.
Thus
$$
 \int P\ln(P/U)\le\sum_{l=1}^e J_{d+l}(d)
   \le\frac{.0021d\cdot 2\cdot28^3 W^{1/2}}{8\cdot10^{-7}d^3}
   <1.3\cdot10^{-7}W^{-3/2}.
$$
Since $(1/2-x)_+\le x\ln x-x+1$ for $x\ge0$ by
$x\ln x\ge-1/\exp(1)$ and convexity, integration at $x=P/U$
on $U>0$ proves (19).

## 9. A prescribed total at the final length

Return to the assumed path from $z$ to $t$ and the stated
$n,e$. Choose $p=p_i$ with
$$
                        1.128p\le n/\nu<1.254p .
$$
The intervals overlap since $1.128\cdot1.111115<1.254$, and
$p>2.5\cdot10^8$ by $n\ge2^{27}$ and $\nu<.416$.
At every integer length in
$$
          n/\nu-.2\sqrt p\le j\le n/\nu
$$
put $d=j-p$, $q=q_i$, $h=\lfloor n+\theta j\rfloor$.
Then
$$
   .127p<d<.254p,\qquad q<d,\qquad d+e<.255p,\qquad e+1<.0021d,
$$
since $e\le .416(1.254)p/2048$. In particular
$W=d/(3\cdot10^7)>1$.

We show
$$
                        M_{i,d}(t,h)>.0065/\sqrt p.              \tag{23}
$$
First consider $M'_0*\pi_u$ with $u=j-Q\in(p,1.254p)$.
For every $l$ in the support of $M'_0$,
$$
  |h-l-2u|\le1+.2\nu\sqrt p+9\sqrt{p_0}+12\sqrt{q_0}
                                          <.52\sqrt p .
$$
For $a\ge u$ the total law is
$\pi_u(a)=2^{-a}\binom{a-1}{u-1}$ by choosing the earlier
ones. Thus $\pi_u(2u)\ge1/(2\sqrt{\pi(u+1/2)})$ by (2).
The ratios one step outward from $2u+v$ and $2u-v$ are
$$
           1-\frac{v+2}{2(u+v+1)},\qquad
           1-\frac{v-1}{2u-v-1}.
$$
For $0\le v\le.52\sqrt p$ both exceed $1-.27/\sqrt p$.
The product to the required displacement is at least
$1-.52\cdot.27$ by $(1-x)^k\ge1-kx$ for $0\le x\le1$.
Therefore
$$
         \pi_u(h-l)\ge
           \frac{1-.52\cdot.27}{2\sqrt{1.255\pi p}}
                          >.216/\sqrt p .
$$

Compare $M_{i,d}$ with $M'_0*\pi_u$ by telescoping (17).
The initial difference is convolved with $\pi_u$. The error
at $k<i$ is convolved with $\pi_{j-N_{k+1}}$, since the total
length is $j$ and the laws of independent totals convolve.
The final comparison at $k=i$ uses the first line of (17)
without further convolution.

For $p_k\le.1p$ the smoothing length is at least $p$ since
$N_{k+1}\le1.111115^2p_k$ and $j>1.127p$. For any $r\ge p$
the largest atom of $\pi_r$ is
$$
                \pi_r(2r-1)=\frac12 4^{1-r}\binom{2r-2}{r-1}
                                     <.29/\sqrt p
$$
by the successive ratios and (2). By (18) the pointwise cost
of these terms and the initial difference is at most
$.29(.67)Z/\sqrt p$.

For all remaining terms use their full absolute masses,
including the final comparison. By $D_k\le1.67Z$ and $Z\ge.36$,
$$
            E_k/Z\le.5x_k^{-3.825}+.000085x_k^{-1.95}.
$$
Here $x_k>90p/(2.5\cdot10^8)$ and the ratios are at least
$10/9$. Thus after multiplying by $\sqrt p$ the sum of these
bounds is at most
$$
 \sqrt{2.5\cdot10^8}\left(
       \frac{.5\cdot90^{-3.825}}{1-(10/9)^{-3.825}}
      +\frac{.000085\cdot90^{-1.95}}{1-(10/9)^{-1.95}}\right)
                                                       <.002 .
$$
This proves (23) since $(.216-.29(.67)-.002)Z>.0065$.

## 10. Counting starts and checking both times

Fix a desired class $a\bmod3^e$. Sum $3^{j+e}2^{-h}$ over
words of $j$ gaps of total $h$ passing $A_i$ for which
$$
                x=\frac{2^h(t-Y_j)}{3^j}
$$
is integral and congruent to $a$ modulo $3^e$. For a prefix
of total $G$ the suffix has total $h-G$ and
$v=Y'_d+3^d2^{-(h-G)}x$. Thus an integral $x$ requires an
integral $v$, since the two formulas for $v$ have denominators
dividing powers of two and three, respectively. At integral
$v$ the condition on $x$ is equivalent to
$$
                  v\equiv Y'_d+3^d2^{-(h-G)}a\bmod3^{d+e}.
$$
Hence the sum is exactly $\sum wP(h-G,v)$ with the prefixes
and weights of (14) and the density of Section 8. Replacing
$P$ by $U$ gives $M_{i,d}(t,h)$ since only the first $d$
digits of the suffix remain prescribed.

By (14) the loss from half this latter sum is at most
$.376\int(U/2-P)_+$. Indeed apply (14) at each $G$ to the
positive part at total $h-G$. Distinct $G$ give distinct
suffix totals, so the sum costs just one integral. By (19)
and (23) the original weighted sum is greater than
$$
           \frac{.00325}{\sqrt p}
                  -.376(1.3\cdot10^{-7})W^{-3/2}
                          >\frac{.002}{\sqrt p},
$$
using $\sqrt p<15400\sqrt W$ by $d>.127p$.

The real offsets obey
$$
        0<Y_j<.751+3^p2^{-1.993p}(3/2)^d<1<t/2,
        \qquad 2^{n-1}<2^h/3^j\le2^n=X/t .
$$
Thus $X/4<x<X$. Every intermediate site is integral since
in the inverse direction from $t$ its denominator divides a
power of three and in the forward direction from $x$ it divides
a power of two. Positivity follows forward from $x$ and
oddness backward from $t$. This gives actual odd steps with
the exact listed gaps.

At fixed $j$ the start determines all the gaps by forward
iteration. Appending the given path from $t$ forward to $z$
gives a first visit to $z$. An earlier visit would put the
whole intervening return, including the immediate predecessor
of $z$, on a cycle. This contradicts the path hypothesis.
Consequently different $j$ count disjoint starts. There are
at least $.19\sqrt p$ integer lengths and each word weighs
at most $3^e2^{1-n}$. The count is at least
$$
                    \frac{.19\cdot.002}{2}\frac{X}{t3^e}
                                >2^{-13}\frac{X}{t3^e}.
$$

Finally let $E$ be the sum of the $s$ gaps from $z$ to $t$,
and put $m=\log_2(X/z)=n+\ell$. Each inverse gap satisfies
$(2^gv-1)/3\ge2^{g-2}v$ since $2^gv=3w+1\ge4$.
Thus $E\le\ell+2s$. The first odd and ordinary times for
each counted start are $J=j+s$ and $O=j+h+E+s$, respectively,
since $z$ is odd. From $\nu j\le n$ and $h\le n+\theta j$,
$$
 \nu J\le m-\ell+\nu s<m-2,\qquad
 \nu O\le3m-(1+\theta)\ell+3\nu s<3(m-2).
$$
Both strict inequalities use $\ell>10s$ and $s\ge1$.
Since $\log_2(x/z)>m-2$ and $\nu\ln2=\ln(4/3)$, these
give the two asserted time bounds on the same starts.
