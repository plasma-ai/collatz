---
name: theory/wall/wallb/d2_d3/L14374_delayed_rank_descent/_proof
desc: |
  Join expanding parity blocks and nearly balanced final blocks
  with common boundary residues. Sample every label in a fixed
  prefix and use a spacing estimate modulo powers of two to
  realize small positive starts. Two explicit families handle
  the logarithmic coefficient in the one-hop score.
tags: []
sources: []
created: 2026-12-23T00:36:34Z
updated: 2026-12-23T00:38:58Z
---

# theory/wall/wallb/d2_d3/L14374_delayed_rank_descent/_proof

***

Use the notation of
[[theory/wall/wallb/d2_d3/L14374_delayed_rank_descent/_index|L14374]].
The proof uses binary parity coding, interpolation, finite Fourier
inversion and a second moment estimate. First fix $c,\epsilon$.
We may decrease $\epsilon$ so that $0<\epsilon<H$.

## 1. Words and their boundary residues

For a binary word $w$ let $|w|$ be its length and $k(w)$ its
number of ones. Its shortcut steps in order, starting at index
zero and using one for an odd departure, give the affine formula
$$
 A_w(x)=\frac{3^{k(w)}x+B_w}{2^{|w|}},\qquad
 B_w=\sum_{i:w_i=1}2^i 3^{\#\{j>i:w_j=1\}} .
$$
In particular
$$
 B_{uv}=3^{k(v)}B_u+2^{|u|}B_v,\qquad
 0\le B_w\le3^{|w|}-2^{|w|}.
$$
The upper bound follows by changing every zero to one.
For any rational $x$ with odd denominator, the output has odd
denominator exactly when the parities are correct throughout.
Indeed, divisibility of the numerator by $2^{|w|}$ first forces
$x\equiv w_0\bmod2$. Remove that step and repeat. Thus each word
gives a single starting class modulo $2^{|w|}$, distinct for
different words of the same length. At fixed length and weight the
$B_w$ are therefore distinct even modulo $2^{|w|}$.

For a nonempty word the rational fixed point is
$$
                   r_w=\frac{B_w}{2^{|w|}-3^{k(w)}}.
$$
It has odd denominator and follows the word. Its successive sites
are the fixed points of the cyclic rotations, since the rotated
word returns each such site to itself and has a unique fixed point.
These rationals will specify congruences for actual positive starts.

We construct two finite sets $\mathcal A,\mathcal D$ of words
of the same length $\ell$ and respective fixed weights $k_A,k_D$.
The first will provide expansion and the second a choice of small
representatives. We need
$$
 g=3^{k_A}/2^\ell>1,\qquad k_A\ \text{even},\qquad
 \frac{\log|\mathcal A|}{\ell}>H-\frac{\epsilon}{2},\qquad
 d_*=\frac{\log|\mathcal D|}{\ell}>2c .                        \tag{3}
$$
The fixed points must have common initial residues modulo an odd
integer $M$ and modulo $2^b$. At every phase these moduli together
must determine the exact label. We next prove that these requirements
are compatible.

## 2. Bounding the number of forbidden classes

Add $2,3$ and the prime divisors of $q$ to the chosen primes.
Computing extra valuations only refines the labels.
Take $P$ a common multiple of $2$ and all $p-1$ for the chosen
$p>3$. Fix $a<\theta<1$ close enough to $a$ that
$H_2(\theta)>H-\epsilon/4$. Let $\ell$ tend to infinity through
$1\bmod P$ and round $\theta\ell,\ell/2$ to the nearest
multiples of $P$ for $k_A,k_D$. For both weights $k$, the
denominator $2^\ell-3^k$ is prime to six for large $\ell$ and
is $1\bmod p$ for every chosen $p>3$.

Set $d=\lceil C_0\log\ell\rceil$ for a sufficiently large fixed
$C_0$. For each chosen prime take $e_p$ least with $p^{e_p}>9^d$.
Take $h_p$ least with $h_p\ge e_p$, $h_p\ge v_p(q)$ and
$$
               h_p>v_p(A)+D e_p
$$
for every listed polynomial $F$ of degree $D$ and leading
coefficient $A$. Thus $h_p=O(\log\ell)$. Put
$$
 b=h_2,\qquad m=\prod_{p>3}p^{h_p},\qquad M=3^{h_3}m ,
$$
with the product over the chosen primes.

For each $p,F$, at most $D$ classes modulo $p^{e_p}$ contain a
rational $u$ with denominator prime to $p$ and $v_p(F(u))\ge h_p$,
counting a zero as valuation $+\infty$. Otherwise choose
$u_0,\ldots,u_D$ in distinct such classes. Interpolation gives
$$
                  A=\sum_{j=0}^D
                   \frac{F(u_j)}{\prod_{i\ne j}(u_j-u_i)} .
$$
Each difference in a denominator has valuation less than $e_p$,
so every summand has valuation greater than $v_p(A)$, impossible.
Outside these forbidden classes all selected values are nonzero
and every valuation is determined by the argument modulo $p^{h_p}$.

## 3. Avoiding the classes at every phase

For each weight $k$ draw a random word as follows.

* Choose the first $b$ and last $2h_3$ letters by independent fair
  bits, conditioning the last $2h_3$ to have at least $h_3$ ones.
  This event has probability at least $1/2$.
* Near each of $\ell/3$ and $2\ell/3$ reserve a stretch of
  $R=\lceil(\log\ell)^3\rceil$ consecutive pairs. Independently
  choose $10$ or $01$ with equal probabilities in every pair.
* Fill the remaining positions uniformly to attain weight $k$.
  Only $o(\ell)$ places have been assigned. For large $\ell$ the
  stretches are disjoint from each other and the ends, and the
  fraction of ones needed in the fill stays away from zero and one.

**At two and three.** Fix a rotation and a prescribed class modulo
$p^{e_p}$. For $p=2$ inspect the first $d$ rotated letters and for
$p=3$ the last $d$. There are a bounded number of boundaries between
the two ends, the pair stretches and the fill. Thus we can select
a contiguous stretch of one type of length $s\gg d$, discarding
at most two letters to use whole pairs if needed.

Given all letters outside this stretch its weight is fixed. Its
numerator enters the rotated numerator with coefficient
$2^i3^j$, where $i$ counts preceding letters and $j$ counts
subsequent ones. At two we have $i\le d$ and at three $j\le d$.
The denominator of the fixed point is a unit at $p$, so the
prescribed class fixes the stretch numerator modulo a power of
$p$ greater than $9^d/p^d\ge3^d$. The possible numerators are
distinct and smaller than $3^d$. At most one arrangement works.

For whole pairs the conditional probability is at most $2^{-s/2}$,
since the fill law is independent of the pair orientations.
For a fair stretch ignore the end conditioning first. Given the
other reserved letters and the count $j$ in the stretch, the fill
law is independent of its arrangement. At most one of
$\binom{s}{j}$ arrangements succeeds for each fill. Averaging over
$j$ gives at most $(s+1)2^{-s}$ before the conditioning, which
costs a factor at most two.

For a stretch in the fill let $F_0$ be the number of fill positions
and $K_0$ the required number of ones there, given the reserved
letters. Counting possible outside assignments gives an upper bound
$$
              \sum_{j=0}^s
              \binom{F_0-s}{K_0-j}\bigg/\binom{F_0}{K_0}.
$$
Each ratio is the probability of a specified arrangement on the
stretch. In $s=O(\log\ell)$ draws without replacement the conditional
chance of either bit stays bounded away from one. Thus at each of
the two primes the bound for any one class is
$O((d+1)\rho^d)$ for some $\rho<1$. The constant $\rho$ can be
chosen independently of $C_0$ since the number of boundaries is
bounded and the limiting fill fractions are $\theta$ and $1/2$.

**At the other primes.** Skip this step if $m=1$. For every
rotation at least one stretch of pairs remains uncut. Condition on
all letters outside it. The fixed point modulo $m$ is a constant
plus
$$
                  u\sum_{j=0}^{R-1}\xi_j(4/3)^j\pmod m
$$
for a unit $u$ and independent fair bits $\xi_j$. In fact the
pair numerators are $1,2$ and successive coefficients gain two
powers of two and lose one power of three.

At any nonzero frequency modulo $m$ the absolute Fourier coefficient
is a product of $|\cos(\pi z_j/m)|$, where the centered residues
$z_j$ are nonzero and $3z_{j+1}\equiv4z_j\pmod m$. This holds also
at nonunit frequencies since $4/3$ is invertible. If two successive
magnitudes are below $m/8$ then
$|3z_{j+1}-4z_j|<7m/8$, forcing equality of the two integer
products. Magnitudes grow by $4/3$ on any such run. Starting at
magnitude at least one, this is impossible for a run longer than
$1+\log_{4/3}m$. Thus each group of $\lceil 2+\log_{4/3}m\rceil$
factors contains one at most $\cos(\pi/8)$. The product is at most
$\exp(-c_1 R/\log(2m))$ for some absolute $c_1>0$ and large
$\ell$. As $m$ grows at most polynomially in $\ell$, summing over
nonzero frequencies gives $o(1)$. Fourier inversion gives point
probabilities $(1+o(1))/m$, uniformly even with the outside fixed.

In particular a forbidden class for $p>3$ costs at most
$(1+o(1))/p^{e_p}$. Each prime has only a bounded number of
forbidden classes. Choosing $C_0$ large enough in the bounds above
and summing over $\ell$ rotations shows that the probability of
any forbidden phase is $o(1)$ for either weight.

## 4. Joining the words

Record the two end patterns and the unrotated fixed point modulo
$m$. For the two weights these data have distributions within
$o(1)$ in total variation of the same distribution, the common
end law times uniform residue. This follows from the conditional
estimate in Section 3. Discarding words with a forbidden phase
removes $o(1)$ mass from each law. The sum over data of the smaller
of the two remaining masses is therefore $1-o(1)$. There are at most
$2^{b+2h_3}m$ data values, polynomially many. Some single value has
at least inverse polynomial mass for each weight.

Keep the good words with that value in $\mathcal A,\mathcal D$
respectively. Each individual word has probability at most
$$
 \binom{F_0}{K_0}^{-1}=2^{-\ell H_2(k/\ell)+o(\ell)}
$$
by the binomial estimate, uniformly in the reserved letters.
Since $H_2(1/2)=1>2c$ and $\theta>a$, (3) holds for large
$\ell$. Fix these sets and $\ell$ from now on.

The common first $b$ bits fix the initial binary class $z_2$
modulo $2^b$. The final $2h_3$ bits fix the output modulo $3^{h_3}$,
since the coefficient of their input vanishes there. On a fixed
point this is also the initial residue. Together with the common
residue modulo $m$ it gives one initial class $z\bmod M$.

Consider a positive integer following any concatenation of the
chosen blocks, starting in $z\bmod M$ and ending in $z_2\bmod2^b$.
Every block returns the odd residue $z$, because its affine map
fixes that class. At each departure the residue modulo $M$ agrees
with the corresponding rational phase, by following the same steps.
The next $b$ parities determine the binary residue. If these cross
a boundary, the next block begins with the same $b$ bits as a
cyclic continuation. The imposed final residue supplies those
bits at the last boundary too. Section 2 now gives exactly the
label of the rational phase at every departure.

## 5. Choosing a multiplier modulo a power of two

Let $Q=2^s$, take $1\le A\le s$ and fix an odd $u_0$. Let
$E$ be a set of $m_0\ge1$ residues modulo $Q$. Suppose $b_0$
is a positive integer with $2b_0<Q$ and
$$
       \delta=b_0/Q,\qquad
       \delta^2>\frac{1+2^{A-1}s}{m_0}.                        \tag{4}
$$
Then some $u\equiv u_0\bmod 2^A$ makes $uE$ meet every circular
interval of $2b_0$ consecutive residues.

Choose $u$ uniformly from the indicated class modulo $Q$ and
independently translate $uE$ by a uniform residue $v$. Let $Z$
be the fraction of its points in $[0,b_0)$. Each translated
point is uniform, so $\mathbb E Z=\delta$. Conditioning on the
location of one point leaves $u$ uniform in its class. If the
original difference to a second point has valuation $j$, then for
$j+A\le s$ the second location is uniform in one class modulo
$2^{j+A}$. Indeed the difference is $2^j$ times an odd number,
and $u$ varies in steps of $2^A$. The probability that both points
are in the interval is at most
$\delta(\delta+2^{j+A}/Q)$, also valid trivially for $j+A>s$.
For each first point there are at most $Q/2^{j+1}$ partners at
valuation $j$. Including the diagonal gives
$$
 \operatorname{Var} Z
 \le \frac{\delta}{m_0}
      \left(1+\sum_{j=0}^{s-1}
       \frac{Q}{2^{j+1}}\frac{2^{j+A}}Q\right)
 =\frac{\delta(1+2^{A-1}s)}{m_0}.
$$
If every multiplier left an empty interval of $2b_0$ residues,
at least $b_0$ translations for each would give $Z=0$. The variance
would be at least $\delta^3$, contradicting (4).

## 6. Sampling the labels and moving the start

Form a fixed prefix by listing every word of both sets once,
then appending a fixed number of copies of one word of $\mathcal A$.
Let $J$ be the resulting number of blocks. After the prefix take
$n-J-r$ arbitrary blocks from $\mathcal A$, followed by
$r=O(\log n)$ blocks from $\mathcal D$. Here $n$ tends to infinity.
We first compare ranks assuming the two boundary congruences in
Section 4 and a sufficiently large positive input $x$.

The initial list samples every label that can occur later. Each
sample lies between fixed positive multiples of $x$ by its affine
formula. Only finitely many labels occur, so the sample sizes
eventually exceed their respective thresholds. Each full block
from $\mathcal A$ increases size by a factor at least $g>1$,
and no site inside a block is below $2^{-\ell}$ times the block
input. Choose the number of appended copies so that even this
last factor leaves every subsequent $\mathcal A$ site larger than
every sample times its required factor $C_l$. This choice is
independent of $n,x$ and of the subsequent blocks. In the final
$r$ blocks, the size relative to the site just after the prefix
is at least
$$
                     g^{n-J-r}2^{-r\ell}\longrightarrow\infty .
$$
Consequently each departure after the prefix has rank at least
that of a sample with the same label. Every departure in the
whole word has size at least a fixed positive multiple of $x$.

Let $y=T^j x$ be the first site of minimum rank among the
**departures** of the prefix. We have $y\asymp x$ and
$0\le j\le J\ell-1$. Through departure $n\ell-1$ no later site
has smaller rank, so there are at least $(n-J)\ell$ consecutive
comparisons after $y$. The last output itself need not be compared.

## 7. Fitting the input below the deadline

Represent $z$ by an integer in $[0,M)$ and write $x=z+Mt$.
For a full word $w$ of weight $K$ the congruence
$$
        3^K(z+Mt)+B_w\equiv 2^{n\ell}z_2\pmod{2^{n\ell+b}}      \tag{5}
$$
selects one $t$ modulo $2^{n\ell+b}$. By Section 1 it enforces
all the parities and the last binary residue. Fix the part before
the final $r$ blocks and a reference tail $v_0$ of those blocks.
Changing $v_0$ to $v$ changes $t$ by
$$
       2^{(n-r)\ell}3^{-K}(B_{v_0}-B_v)M^{-1}
                             \pmod{2^{n\ell+b}},
$$
since the tail weight is fixed. All inverses here are binary
modular inverses. Put $s=r\ell+b$ and $Q=2^s$. The set
$$
 E=\{(B_{v_0}-B_v)M^{-1}\bmod Q:
                 v\text{ is a concatenation of }r
                 \text{ blocks from }\mathcal D\}
$$
has $m_0=|\mathcal D|^r$ elements by distinctness already modulo
$2^{r\ell}$. It is independent of the preceding word. The low
$(n-r)\ell$ bits of $t$ are unchanged, and its high $s$ bits
range over a translate of $3^{-K}E$.

For the given $X$ take
$$
 n_0=\lfloor\log X/\ell\rfloor,\qquad
 r=\left\lfloor
 \frac{\log n_0-2\log\log n_0-b}{\ell}\right\rfloor .
$$
Thus $r\ell\sim\log n_0$ and $Q\asymp n_0/(\log n_0)^2=o(n_0)$.
Allow $n_0-Q<n\le n_0$. At fixed $n$ all words have the same
$K$, and increasing $n$ by one increases $K$ by $k_A$. For
$A=v_2(3^{k_A}-1)\ge3$ and $s>A$, the order of $3^{k_A}$
modulo $2^s$ is $2^{s-A}$. Indeed every squaring of a number
congruent to $1\bmod 8$ raises the valuation of its difference
from one by exactly one. Hence the powers exhaust the subgroup
of residues $1\bmod 2^A$. As $n$ runs over the $Q$ choices,
the multipliers $3^{-K}$ therefore cover a whole odd class
modulo $2^A$.

Apply Section 5 with
$$
 b_0=\left\lceil Q\sqrt{\frac{2+2^A s}{m_0}}\right\rceil .
$$
We have (4) and
$\delta=b_0/Q=n_0^{-d_*/2+o(1)}$ since
$\log m_0=d_*r\ell$ and $m_0\le Q$. In particular $4b_0<Q$
eventually. Choose one $n$ giving the multiplier from Section 5.
For **every** preceding word, its translate meets $[2b_0,4b_0)$.
Choosing a tail accordingly gives a positive representative with
$$
                 2\delta\,2^{n\ell+b}\le t<4\delta\,2^{n\ell+b}.
$$
As $M,b,J$ are fixed, Section 6 now gives uniformly
$$
              \log y=n\ell-(d_*/2+o(1))\log n_0 .
$$
In particular $x$ tends to infinity uniformly and $4\le y\le X$
for large $X$. Since $n/n_0\to1$, the excess of the available
comparisons over the desired deadline is at least
$$
 (n-J)\ell-\log y-c\log\log y
           =(d_*/2-c+o(1))\log n_0-J\ell\longrightarrow\infty
$$
by (3). This proves (1) for every selected $y$.

Different choices of the $n-J-r$ free expanding blocks give
different $x$ by parity coding. At each of the $J\ell$ possible
restart dates the map from $x$ to that site is one fixed affine
map of positive slope. Thus the number of distinct $y$ is at least
$$
               \frac{|\mathcal A|^{n-J-r}}{J\ell}
                         \ge X^{H-\epsilon}
$$
eventually, by (3) and $n\ell/\log X\to1$. Starting with
$\epsilon/2$ in place of $\epsilon$, partition the selected starts
by their finitely many initial labels. Some label gives the stated
bound along an unbounded sequence of $X$.

## 8. Sharpness for size

Take $V(y)=y$ and $h=\lfloor\log y\rfloor$. A start counted in
(1) stays at least $y$ for $h$ steps. If $j$ of the first $h$
departures are odd, multiplying the actual step ratios gives
$$
 1\le\frac{T^h y}{y}
       \le\frac{3^j}{2^h}\left(1+\frac1{3y}\right)^h .
$$
Hence $j\ge ah-O(h2^{-h})$. In $[2^h,2^{h+1})$ each length-$h$
word occurs once. Since $a>1/2$, the binomial tail above this
cut contains at most $2^{Hh+o(h)}$ words. Summing over
$h\le\log X$ gives the matching upper exponent.

## 9. The exact one-hop score

Suppose $R(h(x))<R(x)$ for every sufficiently large input with
$h(x)\ge2$. We derive the two slope tests of L558 directly. Use
the order of the five forms in $U$ on the card.

First let $t\equiv3\pmod4$, $t\ge3$, and $x=2(2^t-1)$. Then
$\lfloor\log x\rfloor=t$. Halving once and taking $t-1$ odd
steps gives $h(x)=2\cdot3^{t-1}-1$, since an odd step multiplies
the site plus one by $3/2$. The initial valuation vector is
$(1,0,0,0,0)$. As $3^{t-1}\equiv9\pmod{16}$, the final vector
is $(0,1,4,2,2)$. The fixed table contributes a bounded difference
for any $m$, so
$$
                 R(h(x))-R(x)=\alpha(\log 3-1)t+O(1).
$$
This forces $\alpha\le0$.

For odd $t\ge3$ take $z=(2^{t+1}-1)/3$ and $x=2z$. Here $z$
is an odd integer and $2^t<x<2^{t+1}$. The first two steps
give $z,2^t$ and the remaining $t-2$ halvings give $h(x)=4$.
The vector changes from $(1,0,0,0,0)$ to $(2,0,0,0,0)$.
The endpoint is in the domain even when the input threshold
exceeds four. Thus
$$
                 R(h(x))-R(x)=-\alpha t+O(1),
$$
forcing $\alpha\ge0$. Neither slope test requires a uniform
amount of decrease.

We are left with $\alpha=0$. The score is now constant on each
label formed from $q=2^m$, the prime two and the five polynomials
in $U$. Hence it satisfies the rank hypothesis. Equation (1)
gives arbitrarily large inputs with defined scores and no decrease
at any of the indicated dates, in particular at $\lfloor\log x\rfloor$.
This contradiction proves (2) without an assumption about chains.
