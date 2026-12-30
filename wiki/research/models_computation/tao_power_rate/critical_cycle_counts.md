---
name: research/models_computation/tao_power_rate/critical_cycle_counts
title: How many critical cycles have one prescribed denominator?
desc: |
  On either side of the critical weight, a single reduced denominator
  attains the entropy bound. Confining the sites to a fixed ratio
  changes the exponent. At the first admissible ratios, counting
  over the divisors of the denominator gives an exact formula.
tags: []
sources: []
created: 2026-12-26T06:26:07Z
updated: 2026-12-26T06:26:07Z
---

# How many critical cycles have one prescribed denominator?

***

The [[research/models_computation/tao_power_rate/exact_cycle_denominators|affine sieve of rbajaj5]]
isolates one exact denominator among the cycles of a two-period
construction. We combine the sieve with the independent exchanges
in [[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|L14456]].
Allowing the number of periods to grow gives a matching count
for **all** classes at the specified length, weight, and denominator.
The count also measures the cost of confining a cycle to an interval.

## The counts

A binary word $w$ of length $n$ and weight $k>0$ specifies the
parities of successive sites of the shortcut map
$x\mapsto(3^e x+e)/2$, where $e$ is the parity of $x$.
On rationals of odd denominator use the parity of the numerator.
With $J_i$ the number of ones before position $i$, starting at
zero, put
$$
 D=2^n-3^k,\qquad N(w)=\sum_{i:w_i=1}2^i3^{k-J_i-1},
 \qquad x_0=N(w)/D,\qquad q=|D|/\gcd(N(w),|D|).
$$
Indeed $N(uv)=3^{|v|_1}N(u)+2^{|u|}N(v)$, with $|v|_1$ the
weight and $|u|$ the length. The numerator has the parity of
the first bit, and one step rotates that bit to the end.
Since $(D,6)=1$, all sites $x_i$ have reduced denominator $q$.
The word is determined by its numerator at fixed length and
weight, by reading the first bit and then the remaining numerator.

Count words of least period $n$ up to rotation. Define the width
using **all** shortcut sites by
$$
 W_x=\log_3\frac{\max_i |x_i|}{\min_i |x_i|}.
$$
Write $\theta=\log_2 3$, $\lambda=1/\theta$, and
$H=H_2(\lambda)$, with $H_2$ binary entropy in bits.
For each choice of sign we construct triples $(n,k,R)$ with
$$
 0<\pm(n\lambda-k)\longrightarrow0,\qquad
 \log_2 R\asymp\sqrt n\,(\ln n)^2.
$$
The plus sign gives positive sites and the minus sign negative
ones. Let $C_W$ count the classes with $W_x\le W$, using either
of these denominator conditions:

* $q=R/G$ for any **one** prescribed divisor $G$ of $T_1$
  defined below, in particular $G=1$.
* $q\mid R$, counting all divisors together.

For either condition, uniformly in the choice of $G$,
$$
 C_\infty=R^{H+o(1)},\qquad
 C_W=R^{h(W)+o(1)}\quad(1<W<\infty,\ W\text{ fixed}).
 \tag{1}
$$
Here $h$ is nondecreasing and 1-Lipschitz, with $0<h(W)<H$
for $W>1$. Its first two linear pieces are
$$
 h(1+v)=v-(2-\theta)(v-1+\lambda)_+,\qquad 0\le v\le\lambda ,
 \tag{2}
$$
where $u_+=\max(u,0)$. For $W\to\infty$ with
$W=o((\ln\ln n)^{1/4})$,
$$
 \frac{\ln C_W}{\log_2 R}
 =H\ln 2-\frac{\pi^2\lambda(1-\lambda)/2+o(1)}{W^2}.
 \tag{3}
$$
Thus *any* divergent ratio bound gives the unrestricted exponent
by first imposing a slower growing one. For $W\le1$ there are
eventually no classes. We give an exact count just above one
under the second denominator condition.

## Choosing the periods

Take reduced convergents $\ell/m$ to $\lambda$ on the desired
side. Then $0<|m\lambda-\ell|<1/m$. Choose a power of two
$b\asymp(\ln m)^2/\sqrt{\ln\ln m}$. Multiply consecutive primes
starting at five, with product $A$ maximal subject to
$3bA\le m/\ln\ln m$. Append the largest power of three keeping
$g=bA3^u\le m/\ln\ln m$. Write $t_1,\ldots,t_r$ for the primes
and the appended power, and $\mathcal V=\{b,t_1,\ldots,t_r\}$.
These are powers of distinct primes. We have
$$
 g>m/(3\ln\ln m),\quad r=O(\ln m/\ln\ln m),\quad
 \sum_i t_i=O((\ln m)^2/\ln\ln m)=o(b).
$$
Indeed the first omitted prime is $O(\ln m)$ by the prime
number theorem, the power of three is less than three times
that prime, and the product of the first $j$ primes exceeds
$j!$. Set
$$
 n=mg,\quad k=\ell g,\quad \alpha=k/n,\quad
 \delta=n\lambda-k,\qquad |\delta|<g/m=o(1).
$$
With $X=3^\ell$, $Y=2^m$, put
$$
 F_j=|X^j-Y^j|,\qquad P_j=F_j/F_1,\qquad
 P_*=\prod_{i=1}^r P_{t_i},\qquad R=F_bP_*,\qquad M=F_g/R.
$$
For distinct $v,v'\in\mathcal V$, $(F_v,F_{v'})=F_1$ by
the Euclidean algorithm. Hence the $P_v$ are pairwise coprime,
$R=\operatorname{lcm}_{v\in\mathcal V}F_v$, and $M$ is integral.
Also $P_b$ is coprime to $F_1$, since it reduces to
$bY^{b-1}$ modulo the odd number $F_1$. Define $T_1$ as the
largest divisor of $F_1$ prime to $P_*$. Thus the largest
divisor of $R$ prime to $P_*$ is $T_1P_b$.

Put $B=\max(X,Y)$. Since $B^{j-1}\le P_j\le jB^{j-1}$ and
$\log_2 B=m+O(1/m)$,
$$
 \log_2 R=mb\left(1+O((\ln\ln m)^{-1/2})\right),\qquad
 \log_2 F_g\ge n-m .
 \tag{4}
$$
This gives the announced size of $R$. Also $\log_2 G\le m+O(1)$,
so the exponent at any of the exact denominators in (1) is
unchanged if expressed in terms of $q$.

## Recovering a cycle from a short prefix

Let $S_i=J_i-\alpha i$ and $A_w=\max_i S_i-\min_i S_i$ over
a lap. At an odd step the change in $\log_3|x_i|$ is
$1-\lambda+\log_3(1+1/(3x_i))$, and at an even step it is
$-\lambda$. The odd correction has constant sign, since all
sites have the sign of $D$, and the sum of the corrections
is $\delta$. Over any cyclic interval the correction differs
from its proportional share of $\delta$ by at most $|\delta|$.
It follows that
$$
                         |A_w-W_x|\le|\delta| .
 \tag{5}
$$

Rotate to start at a minimum of $S$. Every prefix now has weight
at least $\alpha$ times its length and every suffix at most that
amount. As in the deletion argument of L14456, remove the suffix
$v$ of length
$$
 d_0=\left\lfloor
       \frac{\log_2 M-\log_2(n+1)}{\max(1,\theta\alpha)}
      \right\rfloor .
$$
At position $j$ of $v$, a term of $N(v)$ is at most
$2^j3^{\alpha(d_0-1-j)}\le2^{d_0\max(1,\theta\alpha)}$.
Hence $0\le N(v)<M$. The prefix determines the weight of $v$.
It determines $N(v)$ modulo $M$ by concatenation, since $M$ is
odd and $q\mid R$ means $M\mid N(w)$. This recovers $v$ exactly.
The retained length is
$$
 l=n-d_0=\log_2 R+O(m+\ln n)
$$
by (4) and $n\max(1,\theta\alpha)=n+o(1)$. Each retained
prefix has Bernoulli-$\alpha$ probability at least
$2^{-lH_2(\alpha)}$ since $\alpha>1/2$. This proves the
unrestricted upper bound in (1). With a width condition, the
prefix must in addition stay in the strip $0\le S_i\le W+|\delta|$.

## Counting paths in a strip

Let $A_l(\beta,z,W)$ count integer sequences $y_0,\ldots,y_l$
with increments zero or one and
$$
                z+\beta i\le y_i\le z+\beta i+W .
$$
Allow every admissible initial value. The count is periodic in
$z$ with period one and positive for $W\ge1$, by rounding the
lower boundary up. Put $K=\lceil4(W+1)\rceil$. For $\beta$
near $\lambda$, any allowed heights at distance $K$ can be
joined. Their difference lies in $[0,K]$. Take the maximum
of the lower ceiling, the initial height, and the terminal
height less the number of remaining steps. The upper floor
is nondecreasing with increments at most one, so this path
stays in the strip.

For every fixed $W\ge1$ there is a number $h(W)$ such that
uniformly in $z$,
$$
 \log_2 A_N(\beta,z,W)=N(h(W)+o(1))
           \quad(N\to\infty,\ \beta\to\lambda).
 \tag{6}
$$
In fact, for each $l\ge K$, with
$I_l=\int_0^1\log_2 A_l(\lambda,z,W)\,dz$,
$$
                  (I_l-K)/l\le h(W)\le I_l/l.
$$
Partition into blocks of length $l$. Multiplying their counts
is an upper bound. At each join one can replace the last $K$
steps of the preceding block to match the next, at a cost
of at most $2^K$ preimages. The last incomplete block costs
$O_W(l)$ bits. The starting phases of the blocks advance by
$l\beta$. Their averages at each fixed nonzero integer frequency
tend uniformly to zero by geometric summation, since $l\lambda$
is irrational. This gives uniform distribution on intervals
by trigonometric approximation. At fixed $l$ the log count has
finitely many phase breaks, and varying $\beta$ affects only
shrinking neighborhoods of them. The lower and upper limits
therefore lie in the displayed interval for every $l$.
This proves (6). Prescribing the two endpoint heights costs
at most $2^{2K}$ choices once $N\ge2K$, by the same joins.

For $0<t<1$, increasing $W$ by $t$ at slope $\lambda$ raises
the upper floor by one at a proportion $t+o(1)$ of the indices.
Clip an enlarged path to the original upper floor by taking
the pointwise minimum. This preserves legal steps. At most
one bit at each changed index recovers the original path,
proving the Lipschitz bound. Monotonicity now gives (6) also
for widths tending to $W$ from within $[1,\infty)$.

For (2), let $s_i=\lceil z+\lambda i\rceil-z-\lambda i$.
If $0\le v<\lambda$, two levels are available precisely when
$s_i\le v$, a proportion $v$ in the limit. For consecutive
such indices one must have $s_{i+1}=s_i+1-\lambda$, with
baseline step one. There are no triples since
$2(1-\lambda)>\lambda$. The limiting number of adjacent pairs
per step is $(v-1+\lambda)_+$. On entry from a single level the
baseline step is zero, and on exit it is one. Each isolated
double level contributes two choices and each adjacent pair
three, apart from bounded endpoint effects. This proves (2),
including the endpoint by continuity, and gives positivity
for all $W>1$.

**Wide strips.** Let $V$ be a Bernoulli bit of mean $\beta$
minus $\beta$. To estimate survival of the independent walk
in $[0,w]$, put
$$
 t=\pi/w,\qquad
 e^u=\frac{(1-\beta)\sin(\beta t)}
                 {\beta\sin((1-\beta)t)},\qquad
 f(x)=e^{ux}\sin(tx).
$$
For large $w$, $u=O(t^2)$ and $\rho_w=\mathbb E e^{(u+it)V}$
is real. Expansion at zero gives, uniformly near $\lambda$,
$$
 \ln\rho_w=-\frac{\pi^2\beta(1-\beta)}{2w^2}+O(w^{-4}).
$$
Before killing, $\mathbb E f(x+V)=\rho_w f(x)$. At exit the
value of $f$ is nonpositive. Thus survival for $l$ steps
from the middle third has probability $\gg\rho_w^l$, since
$f$ is bounded and there bounded below by a positive constant.
For an upper bound use the corresponding function for
$[-1,w+1]$. Its value at exit from $[0,w]$ is nonnegative,
and on $[0,w]$ it is $\gg1/w$. Survival from any point is
therefore $\ll w\rho_{w+2}^l$.

A path in the strip has probability $2^{-lH_2(\beta)}e^{O(w)}$
for a specified starting level. Taking a fixed larger strip
with $\rho_{w+2}<1$ gives $h(W)<H$ at each finite $W$.
When $w\to\infty$, fixing both endpoints, one can start the
free part in the middle third and reserve $K=\lceil4(w+1)\rceil$
steps on either side for joins. Thus for $l\ge2K$ the log
count with prescribed endpoints is
$$
 lH_2(\beta)\ln 2-
 \left(\frac{\pi^2\beta(1-\beta)}2+O(1/w)\right)\frac{l}{w^2}
 +O(w).
 \tag{7}
$$
The estimates from above apply also with arbitrary endpoints
by summing over initial levels. Applied to the retained prefix
at width $W+|\delta|$, (6) and (7) prove the upper estimates
in (1) and (3), since $m+\ln n=o((\log_2 R)/W^2)$ in (3).

## Realizing the count at one exact denominator

For fixed $W>1$ choose $1<U<W$. In (3) take $U=W-1$.
In each of the $g$ cells of length $m$ use the path with
prefix counts $\lceil\alpha i\rceil$ as a baseline. The
allowed discrepancies are in $[0,U]$. Choose a small fixed
$\gamma>0$ with $\gamma<\min(U-1,1-\lambda)$. An interior
height with
$$
                   0<\lceil\alpha i\rceil-\alpha i<\gamma
$$
has incident bits $01$. Raising just this height replaces
$01$ by $10$. The pairs are disjoint and the gaps between
them, including the end gaps, are bounded uniformly for large
$m$. Indeed an initial segment of the irrational rotation
by $\lambda$ is $\gamma/4$-dense, also after translation.
This property with $\gamma/3$ holds for $\alpha$ near $\lambda$.

Reserve $r$ such pairs as markers, the $i$th within a bounded
distance of $im/(r+1)$. Keep the baseline counts at both ends
of each marked pair. In cell $j$, raise marker $i$ exactly
when $t_i\mid j$. The other paths may vary with $j\bmod b$.
Write $C_0,\ldots,C_{b-1}$ for the cell numerators with all
markers temporarily set to $01$. Every cell has weight $\ell$.
Raising marker $i$ subtracts $c_i=2^{a_i}3^{d_i}$, where
$a_i$ is the position of the pair start and $d_i$ the number
of ones after the pair. These exponents are fixed by the
endpoint counts. Summing the contribution of each period gives
$$
 Z=\frac{N(w)}M
 =P_*\sum_{j=0}^{b-1}Y^j X^{b-1-j} C_j
   -\sum_i c_i X^{t_i-1}\frac R{F_{t_i}} .
 \tag{8}
$$
Indeed a $v$-periodic list contributes its first $v$ terms
with weights $Y^jX^{v-1-j}$ multiplied by $F_g/F_v$ before
division by $M$. Modulo $P_{t_i}$ only the indicated marker
term survives, and it is a unit. Thus
$$
                     \gcd(Z,R)=\gcd(Z,T_1P_b).
$$

**Ordinary entries.** Leave a fixed number of the $b$ entries
for the two adjustments below. Choose all other entries
pairwise distinct. Before excluding repeats, their individual
counts have base-two logarithm $m(h(U)+o(1))$ in the fixed
case by (6). The segments between the markers and the ends
have lengths comparable to $m/(r+1)$, so (6) applies uniformly.
In the growing case (7) gives natural log count
$$
          mH\ln 2-(\pi^2\lambda(1-\lambda)/2+o(1))m/W^2
$$
per entry, since $(r+1)W=o(m/W^2)$. Excluding $O(b)$ previous
choices changes either count by a vanishing fraction.

**Prescribing the common factor.** For the reserved entries
use only the baseline and the remaining eligible exchanges.
Their gaps are still bounded, since the deleted marker positions
are far apart. Write $2^{a_j}3^{d_j}$ for the exchange magnitudes
in increasing order of $a_j$, $1\le j\le s$. The end gaps
$a_1,d_s$ and the successive differences $a_{j+1}-a_j$ and
$d_j-d_{j+1}$ are bounded. Moreover $d_1=\ell-O(1)$.

Modulo $T_1$, all entries in (8) have the same unit multiplier
because $X\equiv Y$. Reserve a final pair of adjacent entries
with complementary choices at each exchange. Their combined
contribution modulo $T_1$ is already fixed. We show that a
constant number of other entries now suffices to prescribe
$Z\equiv G\bmod T_1$.

In fact every residue modulo $T_1$ is a sum
$\sum_j u_j2^{a_j}3^{d_j}$ with $|u_j|\le L$ for a constant
$L$ depending only on the gap bound. Divide the target by
the unit $2^{a_1}3^{d_s}$ and choose a representative $z_1$
of size at most $T_1$. Then $|z_1|/3^{d_1-d_s}=O(1)$ since
$T_1\le F_1\le B$. For $j<s$, choose $u_j$ nearest to
$z_j/3^{d_j-d_s}$ among the integers making
$$
       z_{j+1}=(z_j-u_j3^{d_j-d_s})/2^{a_{j+1}-a_j}
$$
integral. The modulus of this congruence is bounded, and
$|z_{j+1}|/3^{d_{j+1}-d_s}\le3^{d_j-d_{j+1}}/2$. Finish
with $u_s=z_s$. Back substitution proves the assertion.
Translating the target by $-L\sum_j2^{a_j}3^{d_j}$ gives
coefficients between zero and $2L$. Realize these as the
numbers of entries using each exchange among $2L$ entries.
This fixes the desired residue, including the trivial case
$T_1=1$.

**Removing all further cancellation.** Use independent fair
exchanges in the first of the final two entries and their
complements in the second. The sum of their two cell numerators
is constant. In (8) the slope on the first numerator is
$P_*(X-Y)$ times a product of powers of two and three,
a unit modulo $P_b$. Here are the details for applying the
affine sieve to this restricted sample.

For a nonzero frequency modulo $d\mid P_b$, $d>1$, the absolute
characteristic function is a product of $|\cos(\pi y_j/d)|$.
The $y_j$ are signed least residues of the frequency times
the changes in $Z$, oriented consistently. They are nonzero
and satisfy
$$
            2^{a_{j+1}-a_j}y_j
              \equiv 3^{d_j-d_{j+1}}y_{j+1}\pmod d .
$$
When both residues have magnitude less than $cd$ for a small
fixed $c>0$, this holds over the integers by the gap bound.
A run of $h$ such small residues forces $4^{h-1}$ to divide
the last one. Thus in every $O(\ln(2d))$ consecutive exchanges
one cosine factor is bounded away from one. Fourier inversion
gives
$$
             |\Pr(d\mid Z)-1/d|\ll\exp(-c' m/\ln(2d)).
$$
For a prime $p\mid P_b$ above $y=\exp(\xi\sqrt m)$, with
$\xi>0$ small, expose everything after an initial segment of
length $\lfloor\log_3 y\rfloor-O(1)$ cut between pairs.
This segment has fixed weight and $\gg\sqrt m$ independent
exchanges. Its numerator is below $p$ by comparison with the
all-ones word, and has a unit coefficient. Thus at most one
choice gives $p\mid Z$.

Apply the large-divisor and truncated inversion estimates of
the affine sieve with $T=P_b$. Here $\ln P_b=O(m(\ln m)^2)$,
so the union bound on large primes still costs a polynomial
factor. The product over primes in the smooth-divisor estimate
is at most $\exp(O((m(\ln m)^2)^{1/3}))=\exp(o(\sqrt m))$,
and the second moment is polynomial. Consequently
$$
      \Pr((Z,P_b)=1)=\varphi(P_b)/P_b+O(e^{-c''\sqrt m})>0
$$
for large $m$, since the totient ratio is at least the
reciprocal of one plus the number of distinct prime factors.
As $(P_b,T_1)=1$, the two adjustments give $\gcd(Z,R)=G$.

**Primitivity and width.** Every period is a multiple of $m$
by $(m,\ell)=1$. A cell shift preserving the word must preserve
each marker, hence be a multiple of every $t_i$. Removing the
markers then recovers the list of $b$ entries. More than
$b/2$ are distinct, so it has full period $b$. This gives
least period $n$. We may keep one completion per ordinary
tuple and divide by at most $n$ for rotations. The width
condition follows from (5), since every cell begins and ends
at discrepancy zero. Now (4), followed by $U\uparrow W$ in
the fixed case, proves the lower bounds in (1) and (3).
In particular all these cycles retain the divisor $P_*$ of
their denominators, which rules out integer cycles in this
construction.

## How many exchanges must remain free?

Fix all choices through the adjustment modulo $T_1$. Write
$T=P_b$ and let $f$ indicate $(Z,T)=1$ on the $s\asymp m$
fair switches in the complementary pair. This is exactly
the event $q=R/G$. The following research argument for review
concerns these labelled completions before quotienting by
rotations. Keep the eligibility parameter $\gamma$ fixed.

**Local sieve.** In any interval $I$ of $t$ consecutive
switches, with arbitrary values fixed off $I$,
$$
 \Pr(f=1\mid\text{off }I)=(1+o(1))\varphi(T)/T
 \qquad\left(\frac{t}{\ln m\,\ln\ln m}\to\infty\right).
$$
The error is uniform in the interval and the fixed values.
In particular **every** such partial assignment extends
to the exact denominator.

To see this, first take any fixed $C>0$ and $1<d\le m^C$
dividing $T$. Use the residues $y_j$ from the cosine argument
above. In a block of $h=2+\lceil\log_4 d\rceil$ switches the
integer carries
$$
 (2^{a_{j+1}-a_j}y_j-3^{d_j-d_{j+1}}y_{j+1})/d
$$
have a bounded alphabet and determine the frequency. Indeed,
if two carry lists agree, the last residue difference is
divisible by $4^{h-1}>d$, hence zero, and the last slope is a
unit. Mark the positions with $|y_j|\ge cd$. Only carries
incident to a mark can be nonzero. Thus the number of
frequencies with $k$ marks is at most $\binom hk K^{2k}$
for a constant $K$, with only frequency zero for $k=0$.

Take $B_0=\lfloor t/h\rfloor$ disjoint blocks and discard
leftovers. Each mark costs a factor at most
$\rho=\cos(\pi c)<1$. By Hölder over nonzero frequencies,
with one factor per block and exponent $B_0$, the sum of
absolute Fourier coefficients of the probability law away
from zero is at most
$$
                 (1+K^2\rho^{B_0})^h-1 .
$$
Indeed each block's sum of $B_0$-th powers has this bound.
Since $B_0/\ln\ln m\to\infty$, inversion gives
$d\Pr(d\mid Z)=1+O_A((\ln m)^{-A})$ for every fixed $A$,
still conditional on the exterior. The **relative** error
allows the following short sieve.

Put $z=m^{C_1}$ for a sufficiently large fixed $C_1$. A prime
$p\mid T$ above $z$ divides $Z$ with probability at most
$2^{-u}$, where $u=\lfloor c_0\ln z\rfloor$ for small
fixed $c_0>0$. Freeze all but $u$ consecutive switches
inside $I$. After removing the common unit multiplier and
the common powers of two and three, the subset sums are
distinct by their first differing bit, and below $z$ by
the gap bound (each exponent is $O(u)$). At most one hits
the required residue. Since $\ln T=O(m(\ln m)^2)$, these
primes together cost $O(m^{-2})$ for large enough $C_1$.

Group the remaining primes of $T$ in
$(z^{2^{-j-1}},z^{2^{-j}}]$, $j\ge0$. Each group has bounded
reciprocal sum, say at most $C_0$, by partial summation of
the prime number bound. Hence each independent survival
factor $V_j=\prod_p(1-1/p)$ within a group is bounded below,
and $V=\prod_j V_j\gg(\ln m)^{-O(1)}$.

For a fixed positive integer $a$, truncate inclusion-exclusion
in group $j$ at even degree $k_j=2(a+j)$ to give $U_j$.
Let $E_j$ be the sum of all products of $k_j+1$ distinct
divisibility indicators there. By Bonferroni the indicator
of avoiding all groups lies between
$$
 \prod_j U_j-\sum_j E_j\prod_{i\ne j}U_i
 \quad\text{and}\quad \prod_j U_j .
$$
Use just the nonempty groups. Both polynomials have
coefficients of magnitude at most one by disjoint degree
patterns, and each monomial tests a divisor at most
$z^{\sum_{j\ge0}(k_j+1)2^{-j}}=z^{4a+6}$.
Thus their expectations differ from the model of independent
divisibility with probabilities $1/p$ by $o(V)$, by summing
the relative errors against $1/d$ up to $z^{4a+6}$,
with total weight at most $1+(4a+6)\ln z$. In that model
$\mathbb E E_j\le C_0^{k_j+1}/(k_j+1)!$ and
$V_j\le\mathbb E U_j\le V_j+\mathbb E E_j$.
The sum of $\mathbb E E_j/V_j$ tends to zero as $a\to\infty$,
so both bounds divided by $V$ tend to one, taking $m\to\infty$
first. Restoring the large primes costs $o(V)$ also in the
product. This proves the local sieve.

**Noise sensitivity.** Let $\mu=\mathbb Ef$ and use the
orthonormal Walsh characters of the fair switches. When
$0<\mu<1$, the fraction of variance below any degree
$k=o(m/(\ln m\,\ln\ln m))$ tends to zero. Indeed for
$F_I=\mathbb E(f\mid\text{off }I)$ we have
$\|F_I-\mu\|_\infty=o(\mu)$ and
$\mathbb E|F_I-\mu|\le2\mu(1-\mu)$. Hence
$$
 \sum_{\varnothing\ne A,\ A\cap I=\varnothing}\widehat f(A)^2
 =\operatorname{Var}(F_I)=o(\operatorname{Var}(f)).
$$
Choose $t$ satisfying the local sieve with $(k+1)t=o(s)$.
Average over disjoint consecutive blocks of this length.
Every set of size at most $k$ misses a $1-o(1)$ fraction
of them. Even if the variance tends to zero through positive
values, independent resampling of each bit
with probability $\epsilon$ gives correlation tending to
zero whenever $\epsilon m/(\ln m\,\ln\ln m)\to\infty$,
by weighting level $j$ by $(1-\epsilon)^j$ and choosing
$k$ as above with $\epsilon k\to\infty$.

**Overlaps at two primes.** By (8) the starting site is
$x=x_0=x_*+\sum_{j=1}^s h_j\eta_j$ with $\eta_j\in\{0,1\}$,
$h_j=H_*2^{a_j}3^{d_j}$ for a common nonzero rational $H_*$.
Indeed if $\eta_j=1$ raises the first entry of the pair in
slots $i_0,i_0+1$, then
$$
 H_*=-\operatorname{sgn}(D)P_*Y^{i_0}X^{b-2-i_0}(X-Y)/R.
$$
For distinct completions let $i,l$ be the first and last
switches on which they differ. The unique smallest valuation
at each prime gives
$$
 v_2(x-x')=v_2(h_i),\qquad v_3(x-x')=v_3(h_l).
$$
Thus at the successive splitting depths, the balls cut out
by $x$ fix a prefix at two and a suffix at three. Both trees
are binary. Write $L_2,L_3$ for the common prefix and suffix
lengths of two independent samples conditioned on $f=1$.
If $s-u-v$ satisfies the local sieve threshold, then
$$
          \Pr(L_2\ge u,L_3\ge v)=(1+o(1))2^{-u-v}.
$$
Indeed Bayes' rule gives every specified exterior string
probability $(1+o(1))2^{-u-v}$ uniformly, so one can sum
the squares. For any fixed number of samples the same
pointwise comparison transfers *every* event on the exterior
strings with relative error $o(1)$, even for rare overlaps.

For example, write $Q_{ab}$ for the indicator that replicas
$a,b$ agree at the first split of either one specified tree.
Its mean tends to $1/2$ and $\mathbb E[Q_{12}Q_{13}]\to1/4$.
Thus this overlap fails the $n=2$ Ghirlanda-Guerra identity,
which would give
$((\mathbb E Q_{12})^2+\mathbb E Q_{12}^2)/2\to3/8$.
Even ultrametricity can fail upon averaging the two first-split
overlaps. Each end independently in the limit selects a unique
agreeing pair among three samples with probability $3/4$,
uniformly among the three pairs. The two ends select different
pairs with limiting probability $(3/4)^2(2/3)=3/8$. Exactly
then the averaged similarities are $1/2,1/2,0$ in some order,
violating the ultrametric inequality.

For a fixed number of independent conditioned samples put
$\sigma_j^a=1-2\eta_j^a$. The vector
$$
 \left(s^{-1/2}\sum_j\sigma_j^a\sigma_j^b\right)_{a<b}
$$
converges to independent standard normals, jointly independent
in the limit of the two trees at any fixed depths. Indeed,
omit a middle interval of $\lfloor m^{1/3}\rfloor$ switches,
costing $o(1)$ after normalization. The remaining joint law
is within $o(1)$ in total variation of fair independent bits.
Discarding any fixed end depths also costs $o(1)$, and the
per-site vector under fair bits is centered with identity
covariance. Apply the multivariate central limit theorem.
Thus the mean spin overlap converges to zero even though
both trees have nontrivial splitting probabilities.

**Conditional information between the ends.** Under the law
$\mathsf P$ of the labelled switches given $f=1$, split the
string into consecutive blocks $A,B,C$, whose lengths $t$ all
satisfy $t/(\ln m\,\ln\ln m)\to\infty$. Write
$d_T=\log_2(T/\varphi(T))$. In bits,
for every permutation $(U,V,W)$ of $(A,B,C)$,
$$
 I(U;W)=o(1),\qquad I(U;W\mid V=v)=d_T+o(1)
$$
uniformly in $v$. In particular $I(A;C\mid B)=d_T+o(1)$.
The two end labels are equivalently the residues of $x$
modulo $2^{v_2(h_{|A|})+1}$ and $3^{v_3(h_{s-|C|+1})+1}$
by the splitting depths above. Analytic changes of coordinate
$y\mapsto uy+g(y)$ on $\mathbb Z_p$ with $u$ a unit and $g$
a restricted power series of Gauss norm at most $1/p$ only
permute these labels. For the disk terminology see Escassut,
*Survey on the Kakutani problem in p-adic analysis I*, §1.
The calculation is direct. Factoring differences of powers
gives $|g(y)-g(z)|_p\le p^{-1}|y-z|_p$, so the map preserves
distances and acts bijectively on each finite residue ring.

For any proper selection $J$ of blocks comprising $n_J$ bits,
put $r_J(z)=2^{n_J}\mathsf P(J=z)$. Leave one omitted block
free, apply the local sieve and average over any other
omitted bits. Bayes' rule gives $r_J=1+o(1)$ uniformly.
Thus every $v$ occurs eventually and the pair likelihood
ratio $r_{UW}/(r_U r_W)$ is $1+o(1)$. Each accepted triple
has mass $2^{-s}/\mu$, so on the support
$$
 \frac{\mathsf P(u,w\mid v)}
      {\mathsf P(u\mid v)\mathsf P(w\mid v)}
 =\frac{r_V(v)}{\mu\,r_{UV}(u,v)r_{VW}(v,w)}
 =\frac{1+o(1)}{\mu}.
$$
Averaging the base-two logarithms proves both claims, since
$-\log_2\mu=d_T+o(1)$. This works even at a single rare $v$.

In terms of total and dual total correlation (Austin,
*Multi-variate correlation and mixtures of product measures*,
§4.1), $H(J)=n_J+o(1)$ for proper selections while
$H(A,B,C)=s+\log_2\mu$. Thus
$$
 \begin{aligned}
 \operatorname{TC}&=\sum_J H(J)-H(A,B,C)=d_T+o(1),\\
 \operatorname{DTC}&=H(A,B,C)-\sum_J H(J\mid J^c)=2d_T+o(1),
 \end{aligned}
$$
where the sums run over single blocks and $J^c$ denotes
the other two. In particular
$$
 \operatorname{DTC}-\operatorname{TC}=I(A;C\mid B)-I(A;C).
$$

The gap is bounded away from zero for either sign. Eventually
$16\mid b$. If $\ell$ is odd, take $p=17$ since $3^8\equiv-1$
and $2^8\equiv1\pmod{17}$. If $\ell$ is even then $m$ is odd
by coprimality. Take $p=5$ since $X\equiv\pm1$ and
$Y\equiv\pm2\pmod5$. In both cases $X,Y$ differ modulo $p$
but their $b$th powers agree. Hence $p\mid P_b=T$ and
$d_T\ge\log_2(p/(p-1))\ge\log_2(17/16)$.

**One residue per block suffices.** Write (8) as
$Z=z_0+S_A+S_B+S_C$ with $S_J$ the integer contribution
of the switches in block $J$. For the prime just found put
$Y_J=S_J\bmod p$. Then
$$
 I(Y_A;Y_C)=o(1),\qquad
 I(Y_A;Y_C\mid Y_B)=\log_2(p/(p-1))+o(1).
$$
Indeed each pair is asymptotically uniform by the proper
marginal bound and Fourier inversion on each fair block.
Freeze $B,C$. Just one value of $Y_A$ makes $p\mid Z$.
For any other value, impose it and sieve the primes of $T$
other than $p$. Each monomial testing $d\mid Z$ now specifies
one class modulo $pd$ by the Chinese remainder theorem.
Since $pd\mid T$ and $p\le17$, the relative Fourier bound,
truncation and large-prime error above still apply. The fair
probability of this value together with $f=1$ is therefore
$$
 (1+o(1))\frac1p\prod_{\substack{r\mid T,\ r\ {\rm prime}\\r\ne p}}
 (1-1/r)=(1+o(1))\frac{\varphi(T)}{T(p-1)}.
$$
Dividing by the local acceptance probability gives
$(1+o(1))/(p-1)$. The forbidden value depends only on
$Y_B,Y_C$, so averaging over the other details of $B,C$
preserves this estimate. Thus revealing $Y_C$ in addition
to $Y_B$ reduces the entropy of $Y_A$ from $\log_2 p+o(1)$
to $\log_2(p-1)+o(1)$.

**Recovering both trees from Walsh levels.** Return to the
fair cube before imposing $f=1$. Put one of the adjustment
entries built from the baseline at index zero and take
$1\le i_0\le b-3$. This is allowed since the entry multipliers
agree modulo $T_1$. The first bit stays one and the last one in
the word contributes the only unit term of $N$ modulo three.
Hence $x$ is a unit at both primes. By (8) all $h_j$ have
$v_2(h_j)\ge2$ and $v_3(h_j)\ge1$.

Write $U_k$ for the sum of squares of the level-$k$ Walsh
coefficients of $1/x$. For $p=2,3$ let $I_{p,k}$ be the
first $k$ switches at two and the last $k$ at three. Then
for $0\le k\le s$,
$$
 v_p(U_k)=2\left(v_p(k!)
   +\sum_{j\in I_{p,k}}(v_p(h_j)-v_p(2))\right).
$$
Thus successive differences of $v_p(U_k)/2$, corrected by
$v_p(2)-v_p(k)$, recover the ordered splitting depths of
both trees.

To prove the formula first take the Walsh coefficient of
$1/x$ on a set $A$ of size $k$. Apply the product of
$(1-e^{h_j\partial})/2$ for $j\in A$ and
$(1+e^{h_j\partial})/2$ otherwise to $1/x$ at $x_*$,
where $\partial$ denotes differentiation. This translation
calculation can be done on Taylor polynomials first since
all arguments lie in the disk $x_*+p\mathbb Z_p$.
Extract $\prod_{j\in A}(-h_j/2)$ and $\partial^k$.
All remaining factors have constant term one and positive
degree coefficients in $p\mathbb Z_p$, since at degree $n\ge1$
they are $h_j^n/(n+1)!$ or $h_j^n/(2n!)$. Use
$v_p(n!)\le(n-1)/(p-1)$ and the step valuations.
After dividing by $k!$, derivatives of orders at least $k$
give integral values at $x_*$, with a unit at order $k$.
Thus the remaining value is a unit, also in the limit of
the Taylor polynomials. The unique set of smallest
valuation is $I_{p,k}$, proving the formula by ultrametricity.

For the complement difference
$g_-(\eta)=1/x(\eta)-1/x(1-\eta)$ the level sums $W_k$
are $4U_k$ for odd $k$ and zero otherwise. Hence its noise
polynomial $P(z)=\sum_k W_k z^k$ satisfies, for $s\ge3$
and $r\ge1$,
$$
 v_p(P(p^r)-pP(p^{r-1}))=3r-2+v_p(W_3).
$$
Indeed the linear term cancels and the term at each odd
$k\ge3$ has valuation $1+(r-1)k+v_p(W_k)$, strictly
increasing in $k$. Also $P(z)/W_1$ is an isometry of
$\mathbb Z_p$ onto itself. Its nonlinear part has Gauss
norm at most $1/p$ and is a strict contraction on the unit
disk. The isometry follows by subtraction and surjectivity
by fixed point iteration.

For $0\le z\le1$ the polynomial is the mean product of
$g_-$ on two copies coupled by retaining each switch with
probability $z$ and redrawing otherwise. The evaluations
at $p^r$ are algebraic. This congruence and the real
noise-sensitivity result concern different observables.

**Finite example.** To check the algebra independently of
the asymptotic choice of periods, take $m=19$, $\ell=12$,
$b=8$, $t_1=3$. Start every cell at `1101101101011011010`.
Exchange $01$ to $10$ at position eight exactly in cells
$j$ divisible by three. For the other positions
$(2,5,10,13,16)$ use the masks
$(1,5,7,a,31-a,17,21,23)$ indexed by $j\bmod 8$,
least significant bit first. All indices start at zero.
For $0\le a<32$ substitution in (8) gives $Z\equiv1$
modulo $T_1=7153$, with $q=R$ in 25 cases. On the full cube
the consecutive valuations of $U_0,\ldots,U_5$ are
$(0,116,240,372,514,658)$ at two and
$(0,72,148,230,316,406)$ at three. They recover the depths
$(59,62,67,70,73)$ from the left and $(36,38,40,43,45)$
from the right.

## The first possible widths

For this section count **all** $q\mid R$ together. Fix
$0<\eta<1$, let $1\le d=o(m/b)$ be integral, and put
$W_d=1+(d-1+\eta)/m$. If $p_v$ is the prime underlying
$v\in\mathcal V$, define for $S\subseteq\mathcal V$
$$
 v_S=\begin{cases}v/p_v&v\in S,\\v&v\notin S,\end{cases}
 \qquad K_S=2+\sum_{v\in\mathcal V}(2^{v_S}-2).
$$
For all sufficiently large $m$ the **exact** count is
$$
 C_{W_d}=\frac1g\sum_{S\subseteq\mathcal V}(-1)^{|S|}
                 (K_S-1)K_S^{d-1}.
 \tag{9}
$$
The first nonzero step is $d=r+1$. In particular
$$
 \min_{\text{primitive},\,q\mid R} W_x=1+r/m+o(1/m).
 \tag{10}
$$
We do not assert that the minimum occurs at $q=R$.

**Resolving one grid step.** Suppose $W_x\le1+d/m$ or
$A_w\le1+d/m$, and rotate to put the minimum discrepancy
at zero. By (5), $A_w\le1+o(1)$. The fractional parts of
$S_i$ in each cell are
$s_i=\lceil\alpha i\rceil-\alpha i$, a permutation of the
grid $0,1/m,\ldots,(m-1)/m$. If $A_w<1$ this already makes
the word $m$-periodic. Otherwise the only choices are to
raise selected heights by one at the first
$h=1+\lfloor m(A_w-1)\rfloor$ grid levels. These positions
are isolated because $h=o(m)$. Each change interchanges
$01$ and $10$, including at the cyclic seam.

Write $H_i=3^{-S_i}x_i$, $\rho=3^\alpha/2$. Then
$$
 H_{i+1}=\rho H_i+f_i,\qquad f_i=w_i3^{-S_{i+1}}/2 .
$$
Here $\rho=1+O(m^{-2})$, $\rho^n=1+o(1)$, and
$\sum_{i<n} f_i\asymp n$. Iterating once around the cycle
shows $\min_i|H_i|\gg m^2$, since $|1-\rho^n|\ll n/m^2$.
Write $\bar f$ for the mean and $D_f$ for the largest absolute
partial sum of $f_i-\bar f$ on a cyclic interval. Then
$$
 \max_i|H_i-\bar H|\ll D_f,\qquad
                  |W_x-A_w|\ll D_f/m^2 .
 \tag{11}
$$
Indeed subtract the mean recursion and iterate. The weighted
sums are $O(D_f)$ by summation by parts against the bounded
monotone powers of $\rho$. Start at a nonpositive centered
value to bound positive ones, and conversely. Taking logarithms
gives the second estimate. Compared with the baseline list,
which is $m$-periodic, at most $2gh$ terms change. Hence
$D_f\ll m+gh$. As $g=o(m)$, (11) implies $h=O(d)$.

**Why the cell periods separate.** Cut in the longest gap
between the $h$ possible exchange positions. The cells have
weight $\ell$, a common initial phase, and a common prefix
of length $l\gg m/d$. Let $z_j$ be their starting sites,
$C_j$ their actual numerators, and $U$ the cyclic shift on
$g$ cells. Define
$$
         L(U)=\prod_{v\in\mathcal V}(U^v-1),\qquad
         YUz=Xz+C .
$$
Modulo one, $Y^{\sum v} L(U)z$ agrees with
$\prod_v(X^v-Y^v)z$. Thus $L(U)z$ is integral, since $q$
is odd and divides $R$. The common prefix gives
$2^l\mid q(z_j-z_i)$ by subtracting the two affine maps.
As $L(1)=0$, all entries of $L(U)z$ are multiples of $2^l$.
On the other hand the starting discrepancies agree exactly,
so (11) gives $|z_j-z_i|\ll D_f\ll n$. Every entry is
$O(2^{r+1}n)=o(2^l)$ since $m/d\gg b\gg\ln n$. Therefore
$$
                         L(U)z=L(U)C=0 .
 \tag{12}
$$

On the cyclic group of order $g$, a frequency surviving (12)
has order dividing some $v\in\mathcal V$. Thus $C$ is a sum
of functions of separate coordinates $j\bmod v$, independent
by coprimality. In particular every mixed second difference
in two coordinates vanishes. Write
$$
 C_j=C_{\rm base}-\sum_i 2^{a_i}3^{d_i}\beta_i(j),
$$
where $\beta_i$ is the binary choice at row $i$ and the pair
starts $a_i$ are separated by at least two. Each mixed second
difference of $\beta_i$ has magnitude at most two. If any
were nonzero, the first such summand in order of $a_i$ would
have strictly lowest binary valuation, an impossibility.
Consequently each $\beta_i$ separately has vanishing mixed
differences. Changing one coordinate at a time expresses it
as a constant plus a sum of functions of single coordinates.
Two nonconstant summands would give at least three values,
so each row depends on at most one coordinate.

The baseline $f_i$ has centered partial sums $o(m)$ over a
period. Indeed it is a bounded piecewise smooth function
of $s_i$ with finitely many breaks tending to the breaks for
slope $\lambda$. Apply the uniform interval averages in (6)
to long prefixes and bound short ones by length. Repetition
keeps the same bound. Each changed row adds fixed increments
at two places per cell with a coefficient periodic in at most
$b$ cells. Its centered partial sums are $O(b)$. We obtain
$$
                  D_f=o(m)+O(hb)=o(m),\qquad
                  |W_x-A_w|=o(1/m).
 \tag{13}
$$
This estimate applies directly as well to any array built
from $d$ such rows. The precision matters because the grid
spacing is $1/m$.

**Counting the arrays.** By (13), only the $d$ rows at
$0,1/m,\ldots,(d-1)/m$ can be raised at width $W_d$.
Conversely choose a binary function of at most one coordinate
at each of these rows. Forbid the constant one at phase zero,
so that the minimum height is zero. The height at the chosen
origin may be one. Consecutive differences plus $\alpha$ give
the bits, since all changes are isolated exchanges. Their
width satisfies the bound by (13). Cutting in a gap and
summing each periodic contribution as in (8) gives $q\mid R$.

Subtracting the minimum recovers the normalized heights from
the bits. Rotations between such arrays shift by a multiple
of $m$, since minima occur only at phase zero. Primitivity
fails precisely when some shift by $g/p_v$ cells fixes the
array. Requiring these symmetries for $v\in S$ reduces each
coordinate period to a divisor of $v_S$. Nonconstant functions
on distinct coordinates give disjoint choices, with the two
constants counted only once. This gives $K_S$ choices per
row, fewer by one at phase zero. Inclusion–exclusion and
division by the $g$ cell shifts of each primitive array give
(9).

Every coordinate must occur with its full period, so at least
$r+1$ rows are necessary. For equality assign one row to each
coordinate and raise it in exactly one residue class of that
coordinate. All these periods are then present. Formula (13)
gives (10). At this first step (9) reduces to
$$
 C_{W_{r+1}}=\frac{(r+1)!}{g}
                  \prod_{v\in\mathcal V}(2^v-2^{v/p_v})
             =2^{b+o(b)} .
$$
Indeed each row must use a separate coordinate with full period.

The single-residue choice realizing (10) also singles out
an **exact** denominator for which both (1) and (10) hold.
Use one exchange per period, and call its denominator $q_*$.
After cutting in a gap, each marker occurs once per period
at a fixed residue. In the geometric sum all terms other
than that marker vanish modulo $P_v$, including the constant
baseline. The surviving term is a unit times $R/F_v$, itself
a unit modulo $P_v$. Thus $\gcd(Z,\prod_v P_v)=1$ and
$q_*=R/G_*$ with $G_*\mid T_1$. This is one of the prescribed
denominators of (1).

## A restriction without a prescribed denominator

For the same $n,k$ and $W_x\le1+d/m$ with $d=o(m/b)$, the long
common prefix of the $g$ cells was obtained before using $q\mid R$.
For any primitive word its distinct starts thus give
$q\gg 2^l/n$, since $2^l\mid q(z_j-z_i)$ and $|z_j-z_i|\ll n$.
Also the order of $X/Y$ modulo $q$ is exactly $g$. If $q\mid F_a$
for $1\le a<g$, the proof of (12) with $U^a-1$ alone would give
$z_{j+a}=z_j$. This rules out bounded denominators on these
narrow laps. The argument needs a long common prefix at the
same phase. It does not exclude wider integer cycles.
