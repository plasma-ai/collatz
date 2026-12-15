---
name: theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date/_proof
desc: |
  Stop the walk with its odd count retained. Group
  starts by duration and endpoint. A determinant with
  five columns controls large square divisors in each
  progression. For the short prime range translate the
  start and keep the duration and endpoint fixed.
tags: []
sources: []
created: 2026-12-15T12:45:48Z
updated: 2026-12-15T12:45:48Z
---

# theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date/_proof

[[theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date/_index|..]]

***

Use the notation of the statement. We use a product
bound on distinct odd departures, a stopped coupling,
the density law for invariant sets and a meeting
estimate for pairs. We prove the square divisor and
prime counting estimates below.

## 1. A pointwise certificate

Write $Sx$ for the odd part of $3x+1$ at odd $x$.
Iteration of $2^{g_j}x_{j+1}=3x_j+1$ gives
$$
 2^{G_i}x_i=3^i x+C_i
           =x\prod_{j<i}(3+1/x_j).
$$
This gives both formulas for $D_i(a)$. Only the
first summand of $C_i$ is odd. At $a=x_i$ the
difference is $-3^i x$, so every prime is excluded.

If $x_i=1$ then $P_i(1)=1<(9/20)3^i x$. If $x_i>1$,
all earlier odd sites exceed one since $S1=1$.
Suppose the departures $x_0,\ldots,x_{i-1}$ are
distinct. These are exactly the odd inputs to the
first $G_i$ shortcuts. By
[[theory/g0_cycles/L13889_distinct_odd_product/_index|the product estimate of L13889]],
$$
 1\le U_i:=\prod_{j<i}(1+1/(3x_j))<29/20 .
$$
Since $x_i\ge3$,
$$
 -1/3\le \frac{D_i(1)}{3^i x}
           =(1-1/x_i)U_i-1<9/20.
$$
Thus $P_i(1)\le |D_i(1)|<(9/20)3^i x$. Reaching the
threshold requires a repeated odd departure with
$x_i>1$. From the repetition onwards the path is
cyclic and misses one. This proves (1).

## 2. The common odd index

First take $x$ uniform among all integers in $[1,X]$.
Let $J_t$ count odd departures in the first $t$
shortcuts. For independent fair bits with partial sums
$H'_t$, put
$$
 V_t=b-t+\theta H'_t,\qquad \tau=\min\{t:V_t\le R\},
$$
with $R$ large and fixed, $b>R$. By
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 2, equation (3)]]
there is a coupling with a positive integer $Y\le2^R$
such that at $t_0=\tau+\lceil C R^{1/8}\rceil$ for
an absolute $C$,
$$
 T^{t_0}x=T^{t_0-\tau}Y,\qquad
 J_{t_0}(x)=H'_\tau+J_{t_0-\tau}(Y)                          \tag{6}
$$
except with probability $O(R^{-1})$ uniformly in $b$.
Also $R-1<V_\tau\le R$.

With probability tending to one at fixed $R$,
$$
 \tau=2b/\beta+O_R(b^{3/5}),\qquad
 H'_\tau=b/\beta+O_R(b^{3/5}).                               \tag{7}
$$
Indeed $B_t=2H'_t-t$ stays within $b^{3/5}$ of zero
through $m=\lceil4b/\beta\rceil$ except with probability
at most $m/b^{6/5}$. To see this, stop at the first
exit or $m$. Sum the identity
$\mathbb E[B_{t+1}^2-B_t^2\mid B_0,\ldots,B_t]=1$
over steps before stopping. The expected square of
the stopped sum equals the expected stopping time.
On this event of no exit use
$V_t=b-\beta t/2+(\theta/2)(2H'_t-t)$.
Then $V_m<R$ for large $b$, and substitution at
$\tau$ gives (7).

Now condition on odd $x$. This at most doubles the
two failure probabilities. On success, $T^{t_0}x$
ranges over a finite set depending only on $R$.
Halve it to the first odd site at or after $t_0$.
If $j=J_{t_0}(x)$, this site is $z=x_j$ since
the extra halvings add no odd departure. Hence
$$
 \begin{aligned}
 j&=H'_\tau+O_R(1),\qquad G_j=\tau+O_R(1),\\
 G_j-b-\theta j&=O_R(1),\qquad
 q:=n-j=b^{2/3}+O_R(b^{3/5}).
 \end{aligned}                                               \tag{8}
$$
The last $q$ returns give
$$
             2^{G_n-G_j}x_n\le z4^q .                       \tag{9}
$$
For all large $b$ at fixed $R$ this gives
$|G_n-2n|,\log_2 x_n\le5b^{2/3}$. If $x$ visits one,
then $z$ visits one. The finitely many such $z$ have
a bounded remaining number of returns to one, so
$x_n=1$. The converse always holds. First let $b$
tend to infinity and then $R$ tend to infinity.
This proves the first two lines of (2), with fixed
deterministic bounds for the first line.

## 3. Large squares in a progression

Fix $3<\lambda<4$. Suppose that
$$
 Q=3^\ell=X^{\lambda+o(1)},\quad
 B=X^{1+\lambda+o(1)},\quad M\in\mathbb Z,\quad 3\nmid M .
$$
The estimates below are uniform in $M$ and for given
deterministic bounds on both errors. For some
$\eta=\eta(\lambda)>0$ there are $O(X^{1-\eta})$
pairs of positive integers $t,v$ satisfying
$$
            vt^2\equiv M\pmod Q,\qquad
            vt^2\le B,\qquad t\ge X^{3/4}.                   \tag{10}
$$

### Reduction to a curve

Use boxes $U\le t<2U$, $V\le v<2V$ with $U,V$
powers of two. There are $O((\log X)^2)$ boxes
to consider, each with $U^2V\le B$. Both $t<Q$
and $v<Q$ for large $X$ since $t\le\sqrt B$ and
$v\le BX^{-3/2}$. Thus $t$ determines $v$.

Choose $(\lambda+2)/6<\kappa<1$ and
$s=\lfloor\kappa\log_3 X\rfloor$. Work in one box
and one class of $t$ modulo $3^s$. For two distinct
points, $t_i,t_j,t_i+t_j$ are units at three. Since
$v_i\equiv M/t_i^2\bmod Q$ and $\nu_3(t_i-t_j)<\ell$,
$$
 \nu_3(v_i-v_j)=\nu_3(t_i-t_j)
        \le\log_3\min(U,V)\le\tfrac13\log_3 B .              \tag{11}
$$
Here $\nu_3$ denotes the valuation, extended to rationals
by subtraction and with value $+\infty$ at zero.

Form the determinant of any five rows
$(1,t,t^2,v,tv)$. Its absolute value is
$O(U^4 V^2)=O(B^2)$. Multiplying each row by $t^2$
preserves the valuation and gives
$$
             (t^2,t^3,t^4,M+Qw,Mt+Qtw)
$$
for an integer $w$ depending on the row. Expand
in the last two columns. Each term using $j=0,1,2$
columns carrying $Q$ has valuation at least
$$
                 j\ell+\binom{5-j}{2}s.
$$
Indeed, expand along those $j$ columns. Each remaining
minor is an alternating polynomial in the other
$5-j$ arguments, divisible over the integers by
the product of their pairwise differences.

In units of $\log_3 X$, these three bounds are
$10\kappa,\lambda+6\kappa,2\lambda+3\kappa$ up to
$o(1)$. At $\kappa=(\lambda+2)/6$ their differences
from $2+2\lambda$ are $(4-\lambda)/3,0,(\lambda-2)/2$.
Our strict choice makes all three positive. Therefore
the determinant vanishes.

All points of this box and class satisfy a common
nonzero relation
$$
              L(t)v=F_0(t),\qquad
              \deg L\le1,\quad\deg F_0\le2                   \tag{12}
$$
with integer coefficients bounded by $X^{O(1)}$.
Indeed take $r\le4$ independent rows spanning the rows,
choose $r$ independent columns on them and adjoin one
more column. Their signed maximal minors give the
relation. Empty classes need no argument.

If $L=0$ there are at most two arguments. If $L=at+c$
with $a\ne0$ and $L$ does not divide $F_0$ over the
rationals, $L(t)$ divides the nonzero integer
$a^2 F_0(-c/a)$ by (12). This gives $X^{o(1)}$
arguments. Indeed for any fixed $\epsilon>0$ a
positive integer $m$ has $O_\epsilon(m^\epsilon)$
divisors. Each prime power $p^h$ contributes
$h+1\le 2^h\le p^{\epsilon h}$ for large primes,
and the supremum of $(h+1)p^{-\epsilon h}$ is finite
at each remaining prime.

In all other cases, apart from at most one zero of
$L$, we have a rational polynomial graph $v=F(t)$
of degree at most two. Its coefficients have a common
denominator bounded by $X^{O(1)}$ by division in (12).

### Points on a polynomial graph

Assume there are at least three points. For $k=2,3$
and any $k+1$ distinct graph arguments the divided
difference is
$$
                  \sum_i\frac{v_i}{\prod_{j\ne i}(t_i-t_j)} .
$$
It is the coefficient of degree $k$ in $F$ by
polynomial interpolation. Replacing $v_i$ by $M/t_i^2$
introduces an error of valuation at least
$\ell-k\max_{i\ne j}\nu_3(t_i-t_j)$. The substituted
sum equals
$$
               \frac{(-1)^k M}{\prod_i t_i}\sum_i\frac1{t_i},
$$
by differentiating the partial fractions of
$1/\prod_i(z-t_i)$ at zero.

For $k=2$ the error valuation tends to infinity by
(11), since $\lambda>2(1+\lambda)/3$. The three
reciprocals agree modulo nine for large $X$. Their
sum has valuation one. Thus the quadratic coefficient
is nonzero of valuation one. A two-point slope is a
unit by (11). Subtracting the contribution from the
quadratic term shows the linear coefficient is
integral at three, and substitution at one point
gives the same for the constant.

For $k=3$ the substituted sum is a unit at three,
whereas the original difference vanishes. Write
$r=\lfloor\ell/3\rfloor$. Four distinct classes
modulo $3^r$ would give error valuation at least
$\ell-3(r-1)>0$. Thus at most three such classes
occur. In a class with at least two points we have
$U\ge3^r$, whence
$$
             V\le B3^{-2r}=o(3^{2r})                         \tag{13}
$$
since $1+\lambda<4\lambda/3$.

Write $F(t)=(At^2+Et+C)/D$ with integers of common
gcd one and $D>0$. We have $3\nmid D$ and
$D\le X^{O(1)}$. For each $p^h\parallel D$, fix
one graph argument $z$. All others satisfy
$$
                  p^h\mid(t-z)(A(t+z)+E).
$$
If $p\nmid A$, one of the factors vanishes modulo
$p^{\lceil h/2\rceil}$, giving at most two possible
classes. If $p\mid A$, then $p\nmid E$ since otherwise
the root $z$ would force $p\mid C$, contrary to
primitivity. Then the second factor is a unit.
The Chinese remainder theorem therefore gives at
most $X^{o(1)}$ classes modulo
$D_0=\prod_{p^h\parallel D}p^{\lceil h/2\rceil}$,
since the number of classes is at most the divisor
count of $D$.

Within each class modulo $D_0$ and $3^r$ the spacing
is at least $3^r\sqrt D$ by coprimality. Three points
would have real second divided difference
$O(V/(3^{2r}D))=o(1/D)$ by (13), whereas
$|A/D|\ge1/D$. Thus each refined class has at most
two points. This proves the bound $X^{o(1)}$ in each
original class and box. Summing gives
$X^{\kappa+o(1)}$ as an upper bound in (10), as required.

## 4. The loss to repeated primes

Take $\lambda=\theta/\beta$, so $1+\lambda=2/\beta$
and $3<\lambda<4$ by $2^3<3^2$ and $3^5<2^8$.
Fix values $G=G_n$, $y=x_n$ within the deterministic
bounds of Section 2 and $|a|\le H$ with $a\ne y$.
There are $X^{o(1)}$ such triples. Set
$$
 d=\nu_3(y-a),\quad M=2^G(y-a)/3^d,\quad
 Q=3^{n-d},\quad Z=M-Qx .
$$
Then $d=o(b)$, $3\nmid M$ and $Q=X^{\lambda+o(1)}$.
On the original starts $D_n(a)=3^dZ$. Count instead
on the whole progression $1\le x\le X$. Throughout
it $3\nmid Z$ and
$$
     |Z|\le |M|+QX\le B=X^{1+\lambda+o(1)}
$$
for a common deterministic $B$, since
$2^G=X^{2/\beta+o(1)}$ and $|y-a|=X^{o(1)}$.

Write $W$ for the product of the full powers
$p^e\parallel Z$ with $e\ge2$. For $2\le L\le X^{1/4}$
the number of indices with $W>L^3$ is
$$
          O(X^{1-\eta}+X^{3/4}+X/L+L^2).                    \tag{14}
$$
Indeed a square $t^2\mid Z$ with $t\ge X^{3/4}$ gives
(10) with $v=|Z|/t^2$ and either $M$ or $-M$.
The pair and the sign determine $x$. A prime
$L<p<X^{3/4}$ with $p^2\mid Z$ costs at most
$X/p^2+1$ indices, since $p\ne3$ and $Q$ is a unit
modulo $p^2$. Summing costs $O(X/L+X^{3/4})$.
For the remaining indices all repeated primes are
at most $L$. If $W>L^3$ then
$$
              \prod_{p^e\parallel Z,\ e\ge2}
                     p^{\lfloor e/2\rfloor}\ge W^{1/3}>L .
$$
Multiply these factors one prime at a time until
first reaching $L$. The resulting $m\in[L,L^2]$
satisfies $m^2\mid Z$, $3\nmid m$. Summing $X/m^2+1$
over these possible integers costs $O(X/L+L^2)$.

On odd inputs the simple primes lost through $x$
have product dividing $\gcd(x,Z)=\gcd(x,M)$, hence
at most $|y-a|$. The power $3^d$ is excluded. Thus
on the actual starts with these labels,
$$
             \frac{|Z|}{W|y-a|}\le P_n(a)\le |Z|.             \tag{15}
$$
For fixed $0<\epsilon<1$ the spacing $Q$ bounds the
number of indices with $|Z|\le X^{1+\lambda-\epsilon}$
by $O(1+X^{1-\epsilon+o(1)})$. Take $L=X^{\epsilon/4}$
in (14). Both exceptional counts save a fixed power
of $X$, even after summing over the triples. Thus,
apart from $o(X)$ starts, simultaneously over the
indicated shifts,
$$
 X^{1+\lambda-2\epsilon}\le P_n(a)
                         \le X^{1+\lambda+\epsilon}
$$
for large $b$. Letting $\epsilon$ decrease to zero
sufficiently slowly proves (2). For example take
$\epsilon=1/j$ for $j\ge2$ in successive ranges of
$b$, beginning each only when the excluded fraction
is at most $1/j$ for every subsequent $b$ with
that fixed $\epsilon$.

## 5. Three outcomes

On visits (2) gives $P=1$ with vanishing error. A
nonrepeating orbit leaves every finite set and escapes.
On escape (1) gives $P<3^n x$, and (2) gives $P>X$
with vanishing error.

For a cycle missing one, return to (8) with $R$ fixed.
There are only finitely many possible $z$. Among
those leading to such cycles the initial segments
before cycling have bounded length, and $y=x_n$
is on the cycle for large $b$. Write $s$ for its
mean number of shortcuts per odd return. Multiplying
over one lap of the odd sites gives
$$
               s=\operatorname{mean}_{u}\log_2(3+1/u)>\theta .
$$
Thus $G_n=G_j+sq+O_R(1)$ by periodicity, and
$$
          G_n-b-\theta n=(s-\theta)q+O_R(1)
                                  \ge c_R b^{2/3}
$$
for large $b$, with $c_R>0$ uniform over these finitely
many tails if any occur. Since $y\ge3$,
$$
          D_n(1)=2^{G_n}(y-1)-3^n x\ge 2^{G_n}.
$$
In (14) use $L=b^{10}$ and $a=1$. There are only
$O_R(1)$ possible $y$ and $O(b)$ possible durations
in the bounds of Section 2. The sum of the exceptions
is $o_R(X)$ at fixed $R$. Thus $W\le b^{30}$ on
the remainder, and $3^d|y-1|$ is bounded in terms
of $R$. By (15),
$$
   \frac{P}{3^n X}\gg_R b^{-30}2^{G_n-b-\theta n}
                     \ge b^{-30}2^{c_R b^{2/3}}\longrightarrow\infty .
$$
In particular $P>3^n x$ for all sufficiently large $b$.
Sending $b$ and then $R$ to infinity proves the
agreements in (3).

Each outcome is invariant under $T$ in both directions.
By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778, parts (a) and (b)]]
each has a natural density given by a probability
measure positive at every odd $u$ prime to three
which minimizes $2^{h/128}T^h u$ at $h=0$ over
integers $h\ge0$. Any nonempty outcome contains such
a site. Start in it, halve to an odd site and take
one odd return. All later sites including that return
are prime to three. Their least value $u$ is odd
since halving decreases an even value. Its entire
future stays at least $u$, proving the minimum property.
Thus zero density excludes the outcome entirely.

The even starts through $X$ in an outcome correspond
exactly to all starts in it through $X/2$. Subtraction
gives the same limiting proportions among odd starts.
This proves the limits in (3). On a visit the product
is one with vanishing error. On a miss $x_n\ne1$,
so (2) gives the full exponent with vanishing error.
This proves the first limits in (4) and (5).

## 6. A short range of primes

For the second limit in (4) we use only the timing,
density and pair estimates. Draw an independent
uniform integer $0\le r<H_0=2^{\lfloor\sqrt b\rfloor}$
and put $x'=x+2r$. Its law differs from that of $x$
in total variation by $O(H_0/X)$ by translation.

For each fixed $r>0$, apply
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744, part (b1)]]
at distance $2r$ and $k=\lfloor b/2\rfloor$ shortcuts.
The interval $[1,X]$ consists of complete periods of
$2^k$ integers. Conditioning on odd starts costs at
most a factor two. Thus the probability of failure
to meet at equal time and equal odd count by $k$ is
$$
         O\left(\sqrt{(1+\ln(1+2r))/k}\right)=O(b^{-1/4}).
$$
This also bounds the failure averaged over $r$, with
zero failure for $r=0$. Upon meeting, the labels
$(G_n,x_n)$ agree for both starts since the number
of departures so far is at most $k<n$.

Freeze $G=G_n$ and $y=x_n$ at the base $x$. Count
primes in $(b,b^2]$ dividing
$$
                2^G(y-1)-3^n(x+2r)
$$
exactly once and not dividing $3(x+2r)$. Denote this
count by $K$. On meeting it is the actual count at
$x'$ with the same $b,n$. Consequently the laws of
$K$ and $K_b$ differ in total variation by $o(1)$.
We compute moments only for $K$, with $r$ unrestricted
over its whole range at each fixed base.

If $y=1$ then $K=0$. Otherwise primes dividing $y-1$
cannot contribute for large $b$, since divisibility
would require $p\mid x'$. Their reciprocal sum in the
range is $O(1/\ln b)$ uniformly. Indeed $y\le X4^n$
by the product identity, so $y-1$ has at most
$O(b/\ln b)$ distinct prime divisors above $b$.
At each remaining prime the form vanishes on one
class of $r$ modulo $p$ with $x'\ne0\bmod p$.
Exactly one lift modulo $p^2$ is excluded by square
divisibility. Thus the fraction of allowed residues is
$$
                   q_p=(p-1)/p^2 .
$$

Over the remaining primes $\sum q_p^2=o(1)$ and
$\sum q_p=\ln 2+o(1)$ uniformly. To verify the latter,
first $\sum_{p\le t}\ln p=O(t)$ by summing over
dyadic intervals, since the product of primes in
$(m,2m]$ divides $\binom{2m}m\le4^m$. In the prime
power expansion of $\ln\lfloor t\rfloor!$, rounding
the first powers costs $O(t)$ by this bound. The
higher powers cost at most
$t\sum_p(\ln p)/(p(p-1))=O(t)$. Integral comparison
gives $\ln\lfloor t\rfloor!=t\ln t+O(t)$, whence
$$
             \sum_{p\le t}\frac{\ln p}p=\ln t+O(1).
$$
Partial summation with $1/\ln t$ on $(b,b^2]$ gives
$\sum_{b<p\le b^2}1/p=\ln 2+O(1/\ln b)$.

For each fixed $j\ge1$, sum over ordered lists of
$j$ distinct remaining primes. The Chinese remainder
theorem gives the product of the $q_p$ for a uniform
residue modulo the product of their squares. Replacing
the $r$ interval by uniform residues in each summand
costs at most $b^{4j}/H_0$, hence at most $b^{6j}/H_0$
in all. The terms with a repeated index in
$(\sum q_p)^j$ contribute $o(1)$ by $\sum q_p^2=o(1)$.
It follows that uniformly in bases with $y\ne1$,
$$
             \mathbb E_r\binom Kj\longrightarrow
                               \frac{(\ln 2)^j}{j!}.
$$
For fixed $m\ge0$ the sums
$$
       \sum_{j=0}^J(-1)^j\binom{m+j}m
                               \mathbb E_r\binom K{m+j}
$$
bound $\Pr_r(K=m)$ from above for even $J$ and below
for odd $J$. Indeed at $K\ge m$ the integrand equals
$\binom Km\sum_{j=0}^J(-1)^j\binom{K-m}j$ and at
$K<m$ it vanishes. First let $b$ tend to infinity
and then $J$ tend to infinity. Both bounds tend to
$e^{-\ln 2}(\ln 2)^m/m!$. These probabilities sum
to one, giving the Poisson law.

The bases with $y=1$ have limiting proportion $\rho$
by Section 2 and the density calculation. Averaging
over the bases and transferring the point probabilities
proves (4). Since $e^{-\ln 2}=1/2$, this gives the
remaining limit in (5). By positivity for every
nonempty outcome, $\rho=1$ holds exactly when every
positive integer reaches one. This proves both tests.
