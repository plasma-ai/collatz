---
name: theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_proof
desc: |
  Weight a pair of words by a fractional power of its
  class size. Recover their offset on part of a suffix,
  then bound the cost of further disagreements.
tags: []
sources: []
created: 2026-12-19T03:45:29Z
updated: 2026-12-19T03:45:29Z
---

# theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_proof

[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_index|..]]

***

Use the word and class notation of the card.

Throughout, $\log$ is binary and $\ln$ is natural. All
implicit constants are independent of $p\in I$. A positive
constant $c$ in an error bound may decrease.

## 1. Classes and pairs

Every length-$n$ word occurs on exactly one source residue
modulo $2^n$. After fixing $i$ letters, adding $2^i$ to
the source adds $3^{J_i}$ to the current state. This flips
the next bit and proves the assertion by induction. Varying
the source quotient at length $n$ adds multiples of $3^h$
to the terminal. Thus the possible terminals include every
sufficiently large $y$ with $2^n y\equiv B(w)\pmod{3^h}$.
Every positive $y$ in this class works. In reverse order
the two operations are doubling and $z\mapsto(2z-1)/3$.
Comparison with a large lift gives integrality throughout,
since each one uses one power of three. Both operations
preserve positivity when integral.

At a common terminal, distinct words have distinct sources.
Their differences are those in $C_n$, hence $K_n=|C_n|$
is the class size. If $a$ has length $i$ and $u$ has
$H_u$ ones, then
$$
               B(au)=3^{H_u}B(a)+2^iB(u).
$$
Appending and cancelling a common suffix preserve the
source difference. In particular $C_{n-1}\subseteq C_n$.
Among partners of a given word, exactly $K_{n-1}$ have
the same last bit.

We work with two words. Draw the first from $P=P_p$ and
the second uniformly from its class, then weight this
joint law by $K_n^s/M_n$, where $0<s<1$ and
$M_n=\mathbb E_p K_n^s$. Write $\mathbb P_s$ for this
probability. It is symmetric because each member of a
class $F$ has the same product probability $p_F$. The
normalizers $M_n$ are nondecreasing.

For a suffix $u$ of length $m$ let $k_u(F)$ count the
members ending in $u$, and write $k(F)=|F|$. Appending
$u$ sends distinct prefix classes into distinct final
classes by the displayed identity. Thus
$$
             \sum_F p_F k_u(F)^{1+s}=P(u) M_{n-m}.
$$
For two specified suffixes $u,w$ of length $m$,
$$
 \mathbb P_s(u,w)=
 \frac1{M_n}\sum_F p_F k_u(F)k_w(F) k(F)^{s-1}
             \le\sqrt{P(u)P(w)}.                                \tag{3}
$$
Indeed $k(F)\ge\sqrt{k_u(F)k_w(F)}$. Substitution followed
by Cauchy–Schwarz bounds the numerator by
$\sqrt{P(u)P(w)}M_{n-m}$.

For a set $E$ of suffixes the probability in either
marginal is at most
$$
                      (2^{ms}P(E))^{1/(1+s)}.                  \tag{4}
$$
Apply Hölder to $\sum_F p_F k(F)^s\sum_{u\in E}k_u(F)$,
using
$(\sum_{u\in E}k_u)^{1+s}\le |E|^s\sum_{u\in E} k_u^{1+s}$
and $|E|\le2^m$. These two bounds require no prior estimate
on $M_n$.

The main step is
$$
         \mathbb P_s(\text{last letters differ})
                             \ll\exp(-c\ln^2 n).                \tag{5}
$$
We take $s=10^{-12}$. The proof uses (3) on a single
suffix. Near the start of that suffix the two parity
strings determine a small affine offset. For the rest,
the known offset makes a long description of the
disagreements costly in probability.

## 2. Comparing two words at a known offset

At a cut write the two states as $U,V$, with
$$
                      V=3^d U+D .
$$
Here $d$ is the second prefix count minus the first.
At the start $d=0$ and $D$ is the source difference.
For respective letters $e,f$ update by
$$
           d'=d+f-e,\qquad D'=(3^f D+f-3^{d'}e)/2.
$$
The denominator of $D$ stays odd, since the states are
integers. With $d,D$ given, parity of $D$ specifies
whether the letters differ. Thus either parity string
determines the other. When summing over continuations
we may use all source residues satisfying the relation
modulo the power of two needed for those letters. This
enlarges the set by dropping terminal conditions.
The relation is a bijection on residues, so the sum of
$\sqrt{P(u)P(w)}$ over pairs at any one fixed length
is at most one by Cauchy–Schwarz.

Call this geometric mean the mass of a pair of strings.
It factors over positions. On a match the two choices
sum to one and have ordinary bias $p$. On a mismatch
they have equal mass and sum to
$\rho=2\sqrt{p(1-p)}<.96826$.

Let $g$ count the matches before the next mismatch
and $v_2$ denote the exponent of two, with $v_2(0)=\infty$.
By parity coding $g=v_2(V-U)$. Set
$$
                      a=v_2(3^d-1).
$$
If $v_2(D)<a$, then $g=v_2(D)$ is fixed in advance.
Otherwise, for finite $a$, $g\ge a$ and the mass of
$g\ge a+j$ under the match weights is at most $p^j$.
Indeed this event prescribes $U\bmod 2^j$ and hence
the first $j$ letters. When $d=D=0$ no mismatch is
possible. For odd $d$ we have $a=1$, and for even
nonzero $d$ we have $a=2+v_2(d)$ by successive squaring,
also for negative $d$ by clearing the odd denominator.

We parse pairs ending in a mismatch from left to right.
A piece consists of $g$ matches followed by one mismatch
or by a test of $K$ letters starting with that mismatch.
Assign each description of a piece a positive weight
$2^{-L}$, with $L$ a real charge in bits. We require
two estimates.

* Given either word and incoming $d$, a description
  recovers the other word in this piece. The weights
  of the descriptions sum to at most one.
* Given $d,D$, the actual possible complete pieces obey

$$
 \sum_{(u,w)}\sqrt{P(u)P(w)}\,2^{\beta L}\Phi(d_{\rm end})
                          \le\Phi(d).                           \tag{6}
$$

Here the constants and positive function are
$$
 \beta=.00961,\quad\lambda=.992,\quad
 t=\frac{1-\sqrt{1-\lambda^2}}{\lambda},\qquad
 \Phi(d)=\frac{t^j+t^{32-j}}{1+t^{32}},\quad j=d\bmod32
 \quad(0\le j<32).
$$
The maximum is $\Phi(0)=1$, the minimum is positive, and
$\Phi(1)<.88512$. Off multiples of 32 we have
$\lambda(\Phi(d-1)+\Phi(d+1))/2=\Phi(d)$. Thus the
difference of $\Phi$ and its $\lambda$-weighted neighbor
average on the residues modulo 32 is a positive mass at
zero. Its Fourier transform is constant and positive.
Dividing by $1-\lambda\cos(2\pi j/32)>0$ shows that
$\Phi$ has nonnegative Fourier coefficients, which sum
to one.

## 3. Charges for matching runs

Let $Q(j)=(1-p)p^j$ for $j\ge0$. Then
$$
 \sum_{j\ge0}Q(j)^{1-\beta}
   =\frac{(1-p)^{1-\beta}}{1-p^{1-\beta}}<6^\beta .
$$
The logarithmic derivative has the sign of $p^{-\beta}-1$,
and at $p=.631$ the expression is below $5.99^\beta$.
In the case $g\ge a$ with finite $a$, the tail bound in
section 2 shows that $g-a$ is stochastically dominated
by this geometric law. In particular the expectation
of $Q(g-a)^{-\beta}$ is at most $6^\beta$.

If $32\nmid d$, then $a\le6$. Record $g$ at weight
$1/(a+6)$ per choice below $a$ and $6Q(g-a)/(a+6)$ per
choice at or above $a$. The weights sum to one. Stop
just after the mismatch. By the preceding estimate the
mean of $2^{\beta L}$ before the mismatch is at most
$(a+6)^\beta$. The mismatch multiplies mass by $\rho$ and
averages the final potential to $\Phi(d)/\lambda$.
Thus (6) follows from $\rho\,12^\beta<.992$.

Suppose now $32\mid d$. If $g\ge a$ with finite $a$,
use weight $Q(g-a)/4$ and stop after the mismatch.
The left side of (6) is at most
$\rho\,24^\beta\Phi(1)<.884$. Otherwise $g<a$ is fixed
before drawing any letters of this piece. Write
$r=\min(g,a-g)$, using $r=g$ when $a=\infty$. For
$r<2^{20}$ assign charge $22.5$ and stop after the
mismatch. Here $\rho\,2^{22.5\beta}\Phi(1)<.996$.
For a given relation these alternatives exclude one
another, so the bounds are used separately.

For $r\ge2^{20}$ put
$$
 k=\lfloor\log r\rfloor,\qquad
 l_k=k+6+(k-20)/8,\qquad K=6+\lfloor .91(k-20)\rfloor.
$$
Charge $l_k$ for $g$ and one bit per position to record
the mismatch pattern on the next $K$ letters. This test
includes the first mismatch. Truncate only at the end
of the word, charging for the available test bits.
The estimate (6) for complete tests is proved below.

For each $r$ there are at most two choices of $g<a$.
Summing the description weights at $32\mid d$ therefore
gives at most
$$
 \frac14+2^{21-22.5}+\sum_{k\ge20}2^{k+1-l_k}
     =\frac14+2^{-1.5}+\frac{2^{-5}}{1-2^{-1/8}}<1 .
$$
Given either string these descriptions recover the other
and update $d$ without knowing $D$. All charges are at
least one and at most a constant times the piece length.
A truncated test including its initial run has total charge
$O(\log n)$.

## 4. The long test

Now $32\mid d$, $g<a$ and $r\ge2^{20}$. Since
$K\le 2^k\le r$, we have $a\ge g+K$. The initial
difference is $D\bmod 2^{g+K}$. Across the $g$ matches,
of total mass one, each one multiplies the difference
by three before division by two. Thus the difference
at the test is $D_0 3^J\bmod 2^K$ with $D_0=2^{-g}D$
odd at two and $J$ binomial of parameters $g,p$.

Set
$$
 b=\frac{\sqrt p}{\sqrt p+\sqrt{1-p}},\qquad
 u=-\log((1+\rho)/2),\qquad .02307<u<.0255 .
$$
Draw two independent test words of length $K$ with bias
$b$, independently of $J$. Let $X,Y$ be their respective
input residues modulo $2^K$, and $H_X,H_Y$ their counts.
Their product probability times $(1+\rho)^K$ equals
their mass. At each matching word, varying the initial
source by multiples of $2^g$ varies the source at the
test by multiples of the odd unit $3^J$. Therefore every
test residue $X$ is allowed, with precisely one $Y$
given by the difference. Before multiplying by the
charge factor, the left side of (6) is
$$
 (1+\rho)^K
 \mathbb E\left[\Phi(H_Y-H_X)
       \mathbf1_{Y-X\equiv D_0 3^J\bmod 2^K}\right].            \tag{7}
$$

Multiply the expectation in (7) by $2^K$ and expand
the indicator in multiplicative characters of the odd
residues, extended by zero on even residues. The summand
for $\chi$ is
$$
 2\overline{\chi(D_0)}
 (1-p+p\overline{\chi(3)})^g
          \mathbb E[\Phi(H_Y-H_X)\chi(Y-X)] .
$$
The factor two comes from the group size $2^{K-1}$.
Every character with $\chi(-1)=-1$ contributes zero
by interchanging $X,Y$ and using evenness of $\Phi$.

For the principal character the first letters must
differ. Its contribution is
$$
               4b(1-b)\,\mathbb E\Phi(1+S_{K-1})
                       \le .985\cdot .869 ,
$$
where $S_j$ sums $j$ independent differences of pairs
of bias-$b$ bits. Indeed $4b(1-b)=2\rho/(1+\rho)<.985$.
The Fourier coefficients of $\Phi$ are nonnegative
and the step multipliers $|1-b+b e^{2\pi i j/32}|^2$
belong to $[0,1]$. Dropping the shift and reducing to
five steps bounds the expectation above by
$\mathbb E\Phi(S_5)$. Each multiplier increases with
$b>1/2$. At $p=.631$,
$$
  \sum_{i,j=0}^5\binom5i\binom5j b^{i+j}(1-b)^{10-i-j}
                         \Phi(i-j)<.8687.
$$

For a nonprincipal character of conductor $2^l$, meaning
the least modulus through which it factors, we have
$$
 \left|\mathbb E[\Phi(H_Y-H_X)\chi(Y-X)]\right|
                        \le 2^{-(1/2-u)l}.                      \tag{8}
$$
Expand $\Phi$ in its Fourier series. In each term the
vectors on residues modulo $2^l$ have entries given by
summing word probabilities times phases over all extensions
of the first $l$ bits. Their squared Euclidean norms are
at most $(b^2+(1-b)^2)^l=2^{(-1+u)l}$ by parity coding.
The matrix with kernel $\chi(Y-X)$ on this quotient has
Euclidean operator norm $2^{l/2}$. Indeed its eigenvalues
are the unnormalized additive Fourier sums of $\chi$.
At even frequencies multiplication by $1+2^{l-1}$ fixes
the additive phase and negates the character, by minimality
of $l\ge2$. At odd frequencies all magnitudes coincide
by a change of variable. Parseval gives their common
magnitude. Applying this norm bound to the two vectors
and summing the coefficients of $\Phi$ gives (8).

For $l\ge3$ the units modulo $2^l$ are generated by
$-1$ and $3$. The order of $3$ is $M=2^{l-2}$ by
successive squaring, and $-1$ lies outside its subgroup
already modulo eight. Among the characters with
$\chi(-1)=1$ there is consequently at most one per
value $\chi(3)=e^{2\pi i h/M}$. The principal one has
already been counted. For centered $h\ne0$ the absolute
binomial factor is at most
$\exp(-8p(1-p)g h^2/M^2)$ by
$|\sin(\pi h/M)|\ge2|h|/M$. There is no nonprincipal
even character modulo four. For each $l\ge3$ sum over
all nonzero integers $h$, using
$$
 2\sum_{h\ge1}e^{-A h^2}
       \le2\int_0^\infty e^{-A x^2}\,dx=\sqrt{\pi/A}
                   \qquad(A>0).
$$
Thus the nonprincipal terms in the scaled expectation
total in absolute value at most
$$
 2\sum_{l=3}^K 2^{-(1/2-u)l}2^{l-2}
           \sqrt{\frac{\pi}{8p(1-p)g}}
     \le 2.2\cdot 2^{(1/2+u)K-k/2},
$$
since $g\ge2^k$ and
$\sqrt{\pi/(8p(1-p))}/(2(1-2^{-.52307}))<2.14$.

Multiplying by $2^{-uK}$ recovers (7). With the charge
included, our bound is
$$
 .985\cdot .869\cdot 2^{\beta l_k-(u-\beta)K}
       +2.2\cdot 2^{\beta l_k+(1/2+\beta)K-k/2}<.994 .
$$
To check the inequality use $u>.02307$ and
$K\ge5+.91(k-20)$ in the first term, and
$K\le6+.91(k-20)$ in the second. The resulting exponents
both decrease with $k$, and at $k=20$ the sum is below
$.993$. This proves (6), since $\Phi(d)=1$ here.

All decimal parameters are exact rationals. One way to
check the numerical inequalities in sections 2–4 is to
use $p=.62498$ for the upper bound on $\rho$ and lower
bound on $u$, and $p=.631$ for the upper bounds on $u$,
the geometric moment and the five-step sum. For example,
bound square roots by squaring decimal endpoints at
precision $10^{-12}$ and use $3.14159<\pi<3.14160$.
For logarithms on $[1,2]$ use
$2\sum_{i=0}^{19}z^{2i+1}/(2i+1)$ with $z=(x-1)/(x+1)$
and error bounded by $2z^{41}/(41(1-z^2))$, first
scaling by powers of two as needed. For exponentials on
$[-1,1]$ the Taylor sum through degree 20 has absolute
error below $3/21!$. Larger arguments reduce by halving
and squaring.

## 5. Choosing a suffix

We return to pairs distributed by $\mathbb P_s$ and
ending in a mismatch. Parse from the left, initially at
$d=0$. Spread the charge of each piece uniformly over
all its positions. Write $W(m)$ for the resulting charge
in the last $m$ positions. We keep this original parsing
even when a cut splits a piece. Thus $W(n)=O(n)$.

Take $\epsilon=10^{-6}$. For every $m\ge n^{.0004}$
require that in either word each prefix of the last $m$
letters have count within $\epsilon m$ of its mean under
the product law. At a single $m$ the exceptional product
probability is at most $2m\exp(-2\epsilon^2 m)$ by the
binomial tail bound. Indeed for a Bernoulli letter the
centered log moment generating function is at most
$t^2/8$ since its second derivative is a variance at
most $1/4$. Apply exponential Markov on each prefix.
Since $s\ln 2<\epsilon^2$, (4) and summation show that
the total discarded $\mathbb P_s$ probability is
$O(\exp(-c n^{.0004}))$.

Let $\theta=\log 3$ and fix
$$
 \alpha=.00945,\qquad \alpha'=.00950,\qquad
 (1-p\theta)_++3\epsilon\theta<\alpha<\alpha'
                                    <\frac{\beta}{1+\beta},
$$
where $x_+=\max(0,x)$. Consider the remaining pairs
with different last letters. At the start of any suffix
of length $m\ge n^{.0004}$ let the respective suffix
counts be $H_U,H_V$ and the offsets $B_U,B_V$. Equality
of terminal values and counts gives
$$
 d=H_U-H_V,\qquad D=\frac{B_U-B_V}{3^{H_V}},\qquad
     3^{(-d)_+}D\in\mathbb Z,\qquad
     |3^{(-d)_+}D|<2^{\alpha m-2}.                              \tag{9}
$$
Indeed $V=3^dU+D$ gives integrality. By the count
conditions, $|d|\le2\epsilon m$ and
$B/3^H\le m\,2^{m((1-p\theta)_++\epsilon\theta)}$ on
each suffix. Thus the absolute value is at most
$2m\,2^{m((1-p\theta)_++3\epsilon\theta)}$, giving (9)
for large $n$.

We first show
$$
              W(m)\gg(\ln n)^2\qquad(m\ge n^{.0009}).           \tag{10}
$$
For each power of two $z$ with $n^{.0005}\le z\le m$,
consider positions with between $z/2+1$ and $z$ letters
remaining, including that position. On a run of matches
with $d=0$ inside this block, (9) at its first position
in the block bounds its remaining length by $\alpha z$.
Indeed $D$ is a nonzero integer since the final bits
differ, and a run of $j$ matches requires $2^j\mid D$.
At $d\ne0$ one has $a=O(\log n)$. Hence any such piece
with $g\ge\sqrt z$ uses the geometric weights and has
charge bounded below by a fixed positive constant per
position. If these pieces cover at least $z/10$ positions
of the block, the block has charge $\gg z$.

Otherwise at most two other pieces cross the boundaries
of the block. Their overlap with it is at most
$2\alpha z+O(\sqrt z+\log n)$, since test lengths are
$O(\log n)$. Fully contained pieces therefore cover at
least $z/4$ positions. If one has length $\ge\sqrt z$,
its matches number at least $\sqrt z-O(\log n)$. Either
it pays geometric charge or it has $d=0$ and pays at
least $(\log z)/3$ for its long run. If all are shorter,
at least $\sqrt z/4$ pieces pay a bit each. The block
charge is thus $\gg\log z$ in every case. Summing over
the disjoint blocks proves (10).

Some $n^{.001}\le m\le n$, with $\ell=\lceil\alpha m\rceil$,
satisfies
$$
                 W(m)-W(m-\ell)\le\alpha' W(m).                 \tag{11}
$$
Start at $n$ and replace $m$ by $\lfloor(1-\alpha)m\rfloor$
until just below $n^{.001}$. After $j$ cuts the length
differs from $n(1-\alpha)^j$ by at most $1/\alpha$ by
geometric summation. If (11) failed at every cut, the
charge of the final suffix would be
$$
 O\left(n^{1-.999\ln(1-\alpha')/\ln(1-\alpha)}\right)=o(1)
$$
by $W(n)=O(n)$. Its length exceeds $n^{.0009}$ for large
$n$, contradicting (10).

## 6. Recovering the offset

Split this suffix after its first $\ell$ positions.
Write $A=W(m)-W(m-\ell)$ for the charge in the first
part and $B=W(m-\ell)$ for that in the second. In
this section $B$ denotes a charge, separate from the
word offset $B(w)$.

Fix $m$, the incoming $d$ and the positions and shapes
of the pieces split by either cut, at most two pieces.
Record also the mismatch patterns of their test portions.
There are polynomially many choices in $n$, since
$|d|\le n$ and tests have length $O(\log n)$. A piece
crossing both cuts is specified just once.

For either prescribed string on the first part, the
sum of $2^{-A}$ over the possible other strings and
parses is polynomially bounded. Indeed the split pieces
have known mismatch patterns and we may drop their
nonnegative charges. On complete pieces the description
weights sum to at most one given either string and $d$.
Successive decoding updates $d$. Iterate for each fixed
number of pieces and sum over at most $n+1$ such numbers.
Thus the sum over first-part pairs $u,w$ of
$$
                    \sqrt{P(u)P(w)}\,2^{-A}
$$
is polynomially bounded, by Cauchy–Schwarz applied to
the two directional bounds with the respective string
probabilities.

Both strings on this part determine $U,V\bmod 2^\ell$
by parity coding, hence $3^{(-d)_+}D\bmod 2^\ell$.
By (9) at most one integer in this residue class is
possible. This determines $D$ and, by the updates, the
relation at the start of the second part. No information
about its future letters beyond this relation is required.

For that fixed relation the sum over second-part pairs
of their masses times $2^{\beta B}$ is again polynomially
bounded. Here are the details.

* For complete pieces iterate (6). The end potential
  of one piece is the incoming potential of the next
  and $\min\Phi>0$. Sum over the possible numbers of
  pieces. Any further restrictions on the terminal or
  on the total length can be dropped when taking an
  upper bound.
* A truncated final test with its initial run costs
  $O(\log n)$. At each fixed length the mass with
  relation given is at most one. Sum over its possible
  starting positions.
* If the second part starts inside a piece of charge
  $O(\log n)$, use the same fixed-length mass bound.
  Every other split piece has finite $a=O(\log n)$,
  $g\ge a$ and a single mismatch after its run. If $j$
  matches remain, its remaining charge is at most
  $j\log(1/p)+O(\log n)$ by uniform allocation. Its
  mass is at most $p^{(j-a)_+}$, using the congruence
  at the cut where $d$ is unchanged through the run.
  The product after charging is polynomially bounded
  because $\beta<1$. The relation updates normally at
  the next boundary. This covers a piece crossing both
  cuts as well.

There is no unrecorded run of final matches. Multiply
the first-part and second-part estimates and sum over
the polynomially many cut data. By (3) on the whole
suffix the sum of $\mathbb P_s$ masses on the selected
pairs times $2^{\beta B-A}$ is polynomially bounded.
Indeed each suffix pair probability is bounded by the
geometric mean before factoring that mean at the cut.
No conditional independence of the pair law is assumed.

By (10) and (11),
$$
       \beta B-A\ge (\beta(1-\alpha')-\alpha')W(m)
                        =.000018705\,W(m)\gg(\ln n)^2 .
$$
This absorbs the polynomial factor. Including the
discarded profiles proves (5).

## 7. Every partner

Given the first word the partner is still uniform in its
class under $\mathbb P_s$. Thus
$$
 \begin{aligned}
 M_n-M_{n-1}
   &=\mathbb E_p K_n^s(1-(K_{n-1}/K_n)^s)\\
   &\le\mathbb E_p K_n^s(1-K_{n-1}/K_n)\\
   &= M_n\mathbb P_s(\text{last letters differ})
    \ll e^{-c\ln^2 n} M_n .
 \end{aligned}
$$
The factors $O(e^{-c\ln^2 n})$ are summable. Starting
at a fixed index beyond which each factor is below
$1/2$ proves boundedness of $M_n$ uniformly in $p$.
Monotone convergence yields the moment bound in (1).

If $C_n\ne C_{n-1}$, at least one partner has a different
last letter. On $K_n\le e^{(c/2)\ln^2 n}$ this gives
$K_n^s(1-K_{n-1}/K_n)\ge e^{-(c/2)\ln^2 n}$.
The complementary event costs $O(e^{-(sc/2)\ln^2 n})$
by the moment estimate. Consequently
$$
              P_p(C_n\ne C_{n-1})\ll e^{-c'\ln^2 n}
$$
with a positive uniform $c'$. Summing over $n>m$
proves the second bound in (1).

For the uniform layer of length $n$ condition on
$J_n=h=np$. By the binomial atom estimates from
Stirling's formula the cost for an event on the first
$j\le n/2$ bits is bounded. Indeed the largest atom on
$n-j$ bits is $O(n^{-1/2})$ and the conditioning atom is
$\gg n^{-1/2}$, uniformly on $I$. For $j>n/2$ the cost is
at most $O(\sqrt j)$. Applying these bounds at every
possible time $j>m$ of a change and summing gives the
claimed layer tail.

## 8. Counting the classes

For fixed $m$ and $h/n\to p$ the first $m$ bits on the
layer tend in law to independent letters of bias $p$,
by sampling without replacement. Use the two tail bounds
to let $m$ grow after taking this limit. This gives total
variation convergence of the entire set law. Averaging
$1/K_n$ counts one per class, proving the assertion on
$D(n,h)$. Finiteness gives $c_p>0$. The words $001$ and
$100$ share a class. Either prefix forces $K_n\ge2$ at
all later lengths, so $c_p<1$.

The inequality $h_n(y)\ge h$ holds exactly when a word
of count $h$ is available. From any larger count read the
inverse path through its $h$th one, then finish by doubling.
By section 1 the fraction of such $y$ in a full period
is $D(n,h)/3^h$. Expanding $v^{h_n(y)}$ by successive
differences gives
$$
 \begin{aligned}
 R_n(v)&=3^n+(1-1/v)\sum_{h=1}^n v^h 3^{n-h}D(n,h),\\
 \frac{R_n(v)}{(3+v)^n}
   &=\frac1v\left(\frac3{3+v}\right)^n
       +(1-1/v)\mathbb E_p\frac1{K_n},\qquad p=\frac v{3+v}.
 \end{aligned}
$$
The expectation includes $h=0$, explaining the first
term. Equation (1) proves (2).

## 9. Corollary on prescribed terminal residues

One can retain almost $pn$ low ternary digits in (2)
with an absolute error bound. For $1\le r\le pn-\sqrt n\ln n$
define the measure on residues modulo $3^r$ by
$$
 W_{n,r}(a)=(3+v)^{-n}
     \sum_{\substack{1\le y\le3^n\\y\equiv a\bmod3^r}}
                                  v^{h_n(y)} .
$$
Take independent positive gaps $G_i$ of law
$P(G_i=j)=p(1-p)^{j-1}$ and let $\nu_{p,r}$ be the law of
$$
 \sum_{i=1}^r 3^{i-1}2^{-(G_1+\cdots+G_i)}\pmod{3^r},
$$
using modular inverses. Uniformly under the hypotheses
of (2),
$$
     \sum_{a\bmod3^r}|W_{n,r}(a)-(1-1/v)c_p\nu_{p,r}(a)|
                                  \ll \exp(-c\ln^2 n).           \tag{12}
$$
If $r=o(\ln^2 n)$ the error in each class prime to three
is also $o(1)$ relative to its main term, uniformly in
that class.

To prove this, take a product word $w$ of bias $p$.
Conditional on $w$, choose $Y$ uniformly among the
$3^{n-J_n}$ terminals in $[1,3^n]$ compatible with it.
The counting identity of section 8 with the residue
restriction retained gives exactly
$$
 W_{n,r}(a)=\frac1v\left(\frac3{3+v}\right)^n3^{-r}
   +(1-1/v)\mathbb E_p[K_n^{-1}\mathbf1_{Y\equiv a\bmod 3^r}].
$$
Indeed each class contributes its member probability
times one, after summing $1/K_n$ over its members, and
conditional on that class the terminal is uniform on
all its lifts in the period.

Set $m=\lfloor\sqrt n\rfloor$. Replacing $K_n^{-1}$ by
$K_m^{-1}$ costs $O(\exp(-c\ln^2 n))$ in the sum of
absolute errors by (1). Read the last $n-m$ letters
backwards, extending with fresh independent letters.
The successive waiting times for ones have the gap law
above and are independent of the first $m$ letters.
Except with probability $O(\exp(-c\ln^2 n))$ the suffix
contains at least $r$ ones by the binomial tail bound,
since its mean count exceeds $r$ by at least
$\sqrt n(\ln n-p)$. In this case the formula for
$2^{-n}B(w)\bmod3^r$ gives exactly the displayed gap sum.
On the exceptional event replacing one residue by another
costs at most two in the sum of absolute errors. The
expectation now factors. Applying (1) at $m$ proves (12).

For a target unit first choose $j=1$ or $2$ so that
$2^j a\equiv1\bmod3$. If $2^j a\equiv1\bmod9$, increase
$j$ by two, using any integer lift of $a$ if only one
digit remains. Thus $j\le4$ and the remaining target
$(2^j a-1)/3$ is a unit, now used modulo $3^{r-1}$.
Iterating gives
$\nu_{p,r}(a)\ge[p(1-p)^3]^r$. Also $c_p$ is bounded
below uniformly by (1) and Jensen's inequality applied
to the function $x\mapsto x^{-1/s}$ at $|C_\infty|^s$.
These bounds give the relative assertion.

A one-sided relative estimate holds much further. For
$1\le r\le n/8$, any unit $a$ and any list of $r$
compatible gaps of total duration $t\le n$,
$$
 (1-1/v)c_p p^r(1-p)^{t-r}
 \le W_{n,r}(a)
 \le (1-1/v)c_p\nu_{p,r}(a)(1+O(e^{-c\ln^2 n})).               \tag{13}
$$
To see the lower bound, append the specified gap word
of length $t$ to the prefix classes of length $n-t$.
These classes map injectively by section 1. Their
terminals all have residue $a$. Each resulting class
contributes the probability of one of its words, even
if other suffixes also reach it. Their total contribution is
$p^r(1-p)^{t-r}\mathbb E_p K_{n-t}^{-1}$
in the expectation formula above. The last expectation
is at least $c_p$ by monotonicity.

For the upper bound replace $K_n^{-1}$ by the larger
$K_m^{-1}$ before reading the suffix. Its expected value
is $c_p+O(e^{-c\ln^2 n})$ independently of the gaps.
The probability the last $n-m$ letters contain fewer
than $r$ ones is at most $e^{-.48n}$ for large $n$,
by the bound of section 5 since
$2(.62498-1/8)^2>.48$. This also absorbs the term in
$3^{-r}(3/(3+v))^n$. But $\nu_{p,r}(a)\ge e^{-.45n}$
as $.62498(1-.631)^3>e^{-3.6}$. Thus the discarded
tail fits the relative error in (13). These estimates
retain many positive lifts of the chosen residue.
