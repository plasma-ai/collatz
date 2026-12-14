---
name: theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof
desc: |
  Remove an arbitrary weight on short intervals by one
  short difference. The remaining differences on the full
  interval give a product law for sparse observations.
  Compare the initial segment separately, then round the
  count on a finite grid to recover the exact late data.
tags: []
sources: []
created: 2026-12-14T08:49:05Z
updated: 2026-12-14T08:49:05Z
---

# theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof

[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_index|..]]

***

Use the notation of the statement and binary logarithms.
We adapt the
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|proof of L13794 for progressions]].
The low bits of $P(n)$ need not be fair, so we begin
the sparse observations at a positive date. We compare
the omitted part by the pair bounds of L13744. For the
remaining part we keep the interval containing the
parameter while estimating the polynomial phases.

## 1. Sparse observations

Fix $0<\delta<1$, a small $\sigma>0$ and a sufficiently
small $\epsilon>0$. Take even dates $t_*,t_0$ with
$$
 \gamma t_*=(d-\delta)K+O(1),\qquad
 t_0=t_*-\epsilon K+O(1).
$$
For either start $Z=X,Y$ put
$$
 x_Z(s,j)=\lfloor 3^{s/2+j}2^{-s}Z\rfloor,\qquad
 R=\lceil K^{2/3}\rceil .
$$
Write $x(s,j)=x_Z(s,j)$ when the start is understood.
At an even date $s$ the exponent $j$ represents a
cumulative count $s/2+j$. At positive dates used below
$s\ge\sigma K$, so $s/2-R\ge0$ eventually.

A cell $[s,s+l)$ with even endpoints reads the word
$W_{s,l}=x(s,-R)\bmod 2^l$. Take any fixed finite list
of disjoint cells beginning at or after $\sigma K$.
Join touching cells into runs with starts $s_i$ and
lengths $l_i$. Lengths and strictly positive gaps are
proportional to $K$, with constants allowed to depend
on the fixed subdivision. We use two versions.

- **With the bin.** All runs end by $t_0$. Keep the
  bin of $n$ or $u$ in a partition into intervals of
  length $W^\ell$, cut at the two outer endpoints.
  Take $\ell=1-\delta-\gamma\epsilon/4>0$ and
  $\omega=\gamma\epsilon$.
- **Without the bin.** Each run starts by $t_*$ and
  may end later. Take $\ell=1$ and $\omega=\delta$.

Use constants
$$
 0<\Delta\le\min(\ell,\omega,\gamma\sigma)/100,\qquad
 0<c<\Delta/2^{d+10},\qquad \sum_i l_i\le cK .
$$
The allowance $c$ without the bin is independent of
$\epsilon$. In either version the cell words have,
up to $o(1)$ in total variation, the law of independent
uniform binary words, independent also of the bin when
kept. The comparison uses the sample's own bin law.

More precisely, for a run of length $l$ starting at
$s$, keep the word $W_{s,l}$ and the fractional part
of $3^{s/2-R}2^{-s}Z$ observed through a partition into
$2^{o(K)}$ intervals. The partition may depend on this
word. Compare to independent uniform run words and
independent uniform fractions in $[0,1)$, applying
the same partitions. The comparison keeps the words
and the partition indices. A uniform fraction here
is independent of the word before the index is read.

These observations also give the individual cell
words after refining the partitions. Write the real
argument at the start of the run as $w+2^l v+\phi$,
where $w=W_{s,l}$ and $0\le\phi<1$. At an interior
cell start after $u'$ steps multiply this by
$3^{u'/2}2^{-u'}$. For fixed $w$ the floor changes
at most once as $\phi$ varies. The $v$ term has no
effect modulo $2^{l-u'}$.
Given $\phi$ and the preceding $u'$ bits, the next
cell word is an affine permutation of the next bits
with odd slope $3^{u'/2}$. This proves independence
of the individual words in the comparison. We prove
the run assertion in Sections 2 and 3.

## 2. Separation of frequencies

The circle coordinates for the runs are $C_i Z\bmod1$
where
$$
 C_i=3^{s_i/2-R}2^{-s_i-l_i},\qquad
 \alpha=\sum_i h_i C_i .
$$
Choose fixed $0<\lambda<c$ with $\lambda K$ less
than half each positive gap and
$\sum_i(l_i+\lambda K)\le2cK$. Take a nonzero
integer vector with $|h_i|\le 2^{l_i+\lambda K}$.
A fixed factor in these bounds is harmless.

We give the estimate also for a shorter range of
dates. Suppose $1\le D\le d$ is an integer and
$$
 \gamma s_i\le UK+O(1),\qquad
 U\le D-1+\ell-3\omega/4 .
$$
For the two versions above use $D=d$, with
$U=d-\delta-\gamma\epsilon$ and $U=d-\delta$
respectively. Then for large $K$
$$
 W^{-(D-1+\ell)+10\Delta}
    <W^{-U-\omega/4}<|\alpha|<W^{-50\Delta}.                  \tag{2}
$$
Indeed $|h_i C_i|\ll W^{-\gamma\sigma+\lambda}$,
giving the upper bound. A largest term has magnitude
at least $W^{-U-c-o(1)}$ since $R=o(K)$.

Suppose $|\alpha|\le W^{-U-\omega/4}$ infinitely often.
Pass to a subsequence with fixed support and a fixed
index of a largest term. Omit zero terms. Multiply
the terms $h_i C_i$ by the same power $2^M$, with
$M=\max_i(s_i+l_i)$, to form a nonzero integer vector
of height at most $W^{O(1)}$. At infinity replace the
coordinate form for a largest term by the sum of all
coordinates. At two and three use the coordinate forms.
These systems are independent at each place. In the
product of absolute values the powers of two and three
cancel, giving an upper bound
$$
 \frac{|\alpha|}{\max_i|h_i C_i|}\prod_i|h_i|
       \le W^{-\omega/4+3c+o(1)}\le W^{-20\Delta}.
$$
In dimension one this is impossible since the product
for a nonzero integer is at least one. Otherwise the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
gives a fixed nontrivial rational linear relation
along a further infinite subsequence. Indeed the
product saves a fixed power of the maximum height,
and the dimension, places and forms are fixed.

Clear the coefficients of this relation to integers.
Let $i$ be the last participating run. Its term has
valuation at two at most $M-s_i+\lambda K+O(1)$,
using $v_2(h_i)\le l_i+\lambda K+O(1)$. Every
earlier participating run $j$ has valuation at least
$M-s_j-l_j$. The gap gives a unique least valuation,
contradicting the relation. This proves (2), with
the saving independent of the fixed number of runs.
The threshold for $K$ can depend on the subdivision.

## 3. A short difference and the full interval

Put $e(v)=\exp(2\pi i v)$. For any complex weight
$B$ of modulus at most one constant on each bin
(constant everywhere without the bin), we have
$$
 \left|\mathbb E_n B(n)e(F(n))\right|
                          \ll W^{-\Delta/2^d}                 \tag{3}
$$
if $F$ is a real polynomial of degree $D$ with
leading coefficient $A\alpha$, where $A$ is fixed
and nonzero and $\alpha$ satisfies the outer bounds
of (2). The lower coefficients are arbitrary.
At $D=1$, summing a geometric progression in each
bin costs in total
$O(W^{-\ell}/|\alpha|)$ after normalization, since
$|A\alpha|<1/2$ eventually.

Take $D\ge2$ and $H=\lfloor W^{\ell-3\Delta}\rfloor$.
Replace $e(F(n))$ by its mean at $n+j$, $1\le j\le H$.
Keeping $B(n)$ in place costs $O(W^{-3\Delta})$
by counting points within $H$ of the $O(W^{1-\ell})$
bin and interval ends. Write $S$ for the shifted
weighted mean. By Cauchy–Schwarz,
$$
 |S|^2\le H^{-2}\sum_{1\le j,k\le H}
           \left|\mathbb E_n e(F(n+j)-F(n+k))\right| .
$$
The weight has disappeared. Raise to $2^{D-2}$ by
Jensen and charge $1/H$ for $j=k$. For $j\ne k$ take
$D-2$ further differences over the original interval
of $M\asymp W$ integers. At each squaring use
$$
 \left|M^{-1}\sum_{n\in I}e(G(n))\right|^2
   \le M^{-1}\sum_{|r|<M}
    \left|M^{-1}\sum_{n\in I\cap(I-r)}
                      e(G(n+r)-G(n))\right|
$$
and Jensen for any remaining powers, at a constant
cost. The intersections are intervals, always with
the original divisor $M$. Zero shifts cost $O(1/W)$.
The last phase is linear with coefficient
$D!A\alpha(j-k)r_1\cdots r_{D-2}$. For $D=2$ it is
already linear after the short difference.

Let $\theta=D!A\alpha$ and $L=HM^{D-2}$. Each
$j-k$ has multiplicity at most $H$. The number of
factorizations of a positive $v\le L$ into $D-1$
positive factors is $W^{o(1)}$. Indeed each prime
power $p^a$ contributes $\binom{a+D-2}{D-2}$,
bounded by $p^{\xi a}$ for all large primes for
any $\xi>0$, and by a constant times that bound
for each remaining prime. Signs cost a fixed factor.
Thus geometric summation gives
$$
 |S|^{2^{D-1}}\ll H^{-1}+W^{-1}+
 \frac{W^{o(1)}}{L}\sum_{v=1}^L
             \min\big(1,(W\|\theta v\|)^{-1}\big)
$$
with $\|\cdot\|$ the distance to the nearest integer,
using one at zero.

Put $Q=L W^{1-3\Delta}\asymp W^{D-1+\ell-6\Delta}$.
By the pigeonhole principle on multiples of $\theta$
take a reduced $p/q$ with $1\le q\le Q$ and
$|q\theta-p|\le2/Q$. Since $Q|\theta|\gg W^{4\Delta}$
we have $p\ne0$, and $|\theta|\ll W^{-50\Delta}$
forces $q\ge W^{40\Delta}$. In each successive block
of $\lfloor q/4\rfloor$ indices the arguments modulo
one are separated by at least $1/(2q)$. In fact the
rational multiples are separated by $1/q$ and each
difference changes by at most $1/(2Q)$. Summing by
distance to zero bounds the average over $v$ by
$$
 \ll (1/q+1/L)(1+q\log(2q)/W)
                         \ll W^{-3\Delta+o(1)} .
$$
Here $L\gg W^{\ell-3\Delta}$ and $q\le Q$.
Taking the root and including the shift error gives (3).

For $X$ use $F=\alpha P$. For $Y$ replacing
$e(\alpha\lfloor P(u)\rfloor)$ by $e(\alpha P(u))$
costs $O(|\alpha|)$. On the whole interval $P'$ is
eventually increasing and comparable to $W^{d-1}$.
Integration by parts on each bin costs at most
$O(1/(|\alpha|W^{d-1}))$ before normalization, so
the total normalized cost is
$O(W^{-(d-1+\ell)}/|\alpha|)$. Thus (3) also holds
for the required continuous average.

**From phases to observations.** For each nonzero
frequency, choosing the phase of $B$ separately in
each bin bounds
$$
   \sum_{\text{bins }I}
       \left|\mathbb E\big[\mathbf1_I e(\alpha Z)\big]\right|
                       \ll W^{-\Delta/2^d},
$$
where $\mathbf1_I$ refers to the sampled parameter.
Smooth each circle coordinate independently with the
Fejér density $m_i^{-1}|\sum_{j=0}^{m_i-1}e(jv)|^2$,
$m_i=\lfloor2^{l_i+\lambda K}\rfloor$. The product has
at most $W^{2c+o(1)}$ Fourier terms, all coefficients
of modulus at most one. The constant terms give the
bin probabilities. Summing the other bounds gives
$o(1)$ in first norm over bins and circle coordinates
since $2c<\Delta/2^d$.

The chance of a shift larger than
$b_i=2^{-l_i-\lambda K/2}$ is $O(1/(m_i b_i))$
by the bound $1/(4m_i\|v\|^2)$ on the kernel.
The uniform circle law gives the word by the first
$l_i$ bits and the fraction by the remaining bits.
The $b_i$ neighborhoods of the $2^{l_i+o(K)}$
partition boundaries have vanishing measure under
this law, hence also under the smoothed law.
Outside these errors removing the shifts leaves
the observations unchanged, even for samples with
atoms on a boundary. This proves Section 1.

## 4. Omitting the initial interval

We first record the estimates used to compare two
integer paths. Take integral affine functions $z_1,z_2$
of a common variable whose slopes are positive odd
integers with ratio $3^h$, $h\in\mathbb Z$. Take
representatives large enough for positive starts. Write
$$
 B_*=\frac{|z_1-3^h z_2|}{1+3^h}.
$$
This is constant. Take $r\ge1$ and the variable
uniform modulo $2^r$. The probability that
$$
          T^r z_1=T^r z_2,\qquad
          h+J_r(z_1)=J_r(z_2)
$$
do not both hold is
$O((1+|h|+\sqrt{B_*})/\sqrt r)$. At $h=0$ it is also
$O(\sqrt{(1+\log(1+|z_1-z_2|))/r})$.
These are the two bounds of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1), Steps 2 and 3]],
with integer intercept
$3^{\max(-h,0)}z_1-3^{\max(h,0)}z_2$.
Indeed adding $2^r v$ to a start preserves the first
$r$ parities and adds $3^{J_r}v$ to its endpoint by
induction. Thus each parity word separately is uniform,
since the two lifts of each class have opposite next
parities. The intercept and the first word determine the
pair process. Once the counts match with the adjustment,
the slopes on the remaining high quotient agree. The
joint event therefore uses only the low $r$ bits.

For a fair parity word let $U_l$ be the additive term in
$T^l z=3^{J_l(z)}2^{-l}z+U_l$. Then
$\mathbb E\sqrt{U_l}=O(1)$ uniformly in $l$.
The next bit multiplies $U_l$ by $1/2$ or $3/2$ and
adds at most $1/2$. Subadditivity gives a geometric
bound with ratio $(1+\sqrt3)/(2\sqrt2)<1$.

**Low residues of the two samples.** For every $\xi>0$
there is $C_\xi<\infty$ such that for $r\le K/2$
and any subset $A$ of the residues modulo $2^r$,
with $p=|A|2^{-r}$, both samples satisfy
$$
             \Pr(Z\bmod 2^r\in A)\le C_\xi p+\xi+o(1).        \tag{4}
$$
For $Y$ each point has mass $O(W^{-d})$ by the
derivative bound on $P$, and the range has length
$O(W^d)$. Counting points in each residue proves (4).

For $X$ replace $n\bmod2^r$ by the low bits of a
uniform $2$-adic integer $V$, at total variation cost
$O(2^r/W)$. The nonzero polynomial $P'$ has finitely
many roots in $\mathbb Z_2$, each of Haar measure zero.
Choose an integer $h_0>0$ so that
$\Pr(v_2(P'(V))\ge h_0)<\xi$. In each remaining class
$v_0+2^{h_0}\mathbb Z_2$ with $v_0$ integral the
valuation is a constant $h<h_0$. The polynomial
$$
        \frac{P(v_0+2^{h_0}z)-P(v_0)}{2^{h_0+h}}
$$
has odd linear coefficient and even integral higher
coefficients. It preserves the valuation of every
difference, so it permutes the residues at each depth.
The conditional image is uniform on a class modulo
$2^{h_0+h}$ and has density at most $2^{2h_0}$ against
Haar. Averaging gives (4).

**The first comparison.** Take $s=\sigma K+O(1)$
even, rounded up, and use exponent zero at $s$ for
the entire sample. For a delay $r_0$ proportional to
$K$ with $s+r_0\le K/2$ we compare
$$
 \big(J_{s+r_0}(Z),T^{s+r_0}Z\big),\qquad
 \big(s/2+J_{r_0}(x(s,0)),T^{r_0}x(s,0)\big).
$$
Write $Z=w+2^s v$ with $0\le w<2^s$. Given $w$ the
starts $T^s Z,x(s,0)$ are affine in $v$ with slopes
$3^{J_s(Z)},3^{s/2}$. Thus $h=J_s(Z)-s/2$ and
$B_*\le U_s+1$ by the floor error. Their comparison
uses only $s+r_0$ bits of $Z$. On fair bits
$v\bmod 2^{r_0}$ is fresh, $\mathbb E|h|\le\sqrt s/2$ and
the moment estimate applies. The probability of
disagreement is $O((1+\sqrt s)/\sqrt{r_0})$.

Now use (4) on this single failure event. For any
prescribed tolerance first fix $r_0/K$ at a sufficiently
small positive constant up to rounding. Then choose
$\xi$ small and $\sigma$ small enough in terms of
$C_\xi$ and $r_0/K$. This makes the failure probability
on both samples less than the tolerance for large $K$.
No conditioning on a bin or later observation is used.

## 5. Interval maps and a delay

Use $c_0$ for the allowance $c$ without the bin.
Take even $s'\ge\sigma K$, and even $l,r$ proportional
to $K$, with $s'+l\le t_*$ and $l+r\le c_0K$.
Use the map
$$
 F_{s',l}(j)=j+J_l(3^{j+R}W_{s',l})-l/2,\qquad |j|\le R,
$$
extended by the identity outside this range. Take
any positive representative of the word. On a uniform
word the increment in the indicated range has the
centered binomial law with parameters $l,1/2$.
The following comparisons require only the law of
one run of length $l+r$ without a bin.

For each deterministic $|j|\le R/2$, putting $z=x(s',j)$,
$$
       F_{s',l}(j)=j+J_l(z)-l/2
               \quad\text{except with probability }o(1).      \tag{5}
$$
In fact write $b_0=x(s',-R)$ and $\phi$ for its discarded
fraction. Then $z=3^{j+R}b_0+I$ with
$I=\lfloor3^{j+R}\phi\rfloor$. This needs at most
$3^{2R}=2^{o(K)}$ fractional intervals. On the comparison
law, given $\phi$, the first $l$ bits of $b_0$ are fair.
The equal-slope bound of Section 4 costs
$O(\sqrt{(1+R)/l})=o(1)$. Section 1 transfers the event.
The same argument gives uniform low bits of $z$ up to
$o(1)$ in total variation for any single allowed run.

For deterministic $j=O(\sqrt K)$ round $F_{s',l}(j)$
to a grid value $j'=O(\sqrt K)$, within $a_0$ on
the covered range $E$. Alternatively set $j'=j$
and take $E$ to be the whole space. Put $z'=x(s'+l,j')$.
Call the comparison successful if
$$
 \begin{aligned}
 T^{l+r}z&=T^r z',\\
 j+J_{l+r}(z)&=l/2+j'+J_r(z').
 \end{aligned}                                                \tag{6}
$$
Then
$$
 \Pr(E,\ \text{failure of (6)})\ll
     \frac{1+A_0}{\sqrt r}+o(1),\qquad
 A_0=\begin{cases}
       a_0&\text{for rounding},\\
       \sqrt l&\text{for keeping }j .
     \end{cases}                                             \tag{7}
$$

To see this write $b_0=w+2^l v$ with $w=W_{s',l}$
and let $\psi$ be the fraction discarded in $z$.
Given $w,\phi$, the count $p=J_l(z)$ and $j'$ are
fixed. The two states
$$
       T^l z=3^p2^{-l}z+U_l,\qquad
       z'=\lfloor3^{l/2+j'-j}2^{-l}(z+\psi)\rfloor
$$
are integral affine functions of $v$ with odd slopes
$3^{p+j+R}$ and $3^{l/2+j'+R}$. For fixed $w$ the
second floor needs at most one further cut in $\phi$,
since its coefficient there is $3^{l/2+j'+R}2^{-l}<1$
eventually. Both state corrections therefore use only
$2^{o(K)}$ fractional intervals per word.

Put $h=p-l/2+j-j'$. The slope ratio is $3^h$.
Writing $\psi'$ for the fraction discarded in $z'$,
$$
   T^l z-3^h z'=U_l+
         3^h\big(\psi'-3^{l/2+j'-j}2^{-l}\psi\big).
$$
The multiplier of $\psi$ inside the parentheses is
less than one for large $K$, so $B_*\le U_l+1$.
On the comparison law the next $r$ bits of $v$ are
uniform given $w,\phi$. Conditional on $\phi$ alone
the first $l$ parities from $z$ are fair. Thus
$\mathbb E\sqrt{U_l}=O(1)$. For rounding, outside
the error in (5) and on $E$, $|h|\le a_0$. When
keeping $j$ use $\mathbb E|h|\le\sqrt l/2$.
Applying Section 4 and averaging proves (7) on the
comparison law. Transfer only the bounded event by
Section 1. In particular we need no estimate for an
unbounded moment on a polynomial sample.

## 6. Projecting tests of the interval maps

Take a fixed number $m$ of disjoint intervals between
$s$ and $t_0$ of even lengths proportional to $K$
and below $c_0K/4$. Use even endpoints and gaps
either zero or proportional to $K$. Let $f_i$ be
a function of the outputs of the single map of
interval $i$ on a fixed finite list of deterministic
inputs $O(\sqrt K)$. Assume $|f_i|\le1$. For any bin
test $B$ bounded by one, on either sample,
$$
       \mathbb E B\prod_{i=1}^m f_i
          =(\mathbb E B)\prod_{i=1}^m\mathbb E_{\rm fair}f_i
                          +o(1),                             \tag{8}
$$
where each fair mean uses a single uniform word of
the interval length. Tests and inputs may depend on
$K$, with fixed bounds on list sizes and the constants
in $O(\sqrt K)$.

**Composition.** Subdivide each interval into $N$
cells of nearly equal even lengths. Write $o_N(1)$
for errors tending to zero as $K\to\infty$ at fixed
$N$. For a consecutive group of cells of total length
$L$ in one interval use the fair coupling of Section 1
between one run word and all its cell words. We use
the composition estimates of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794 §4, including (6) there]].
The map of the whole group agrees with the composition
of the cell maps on any fixed finite list of inputs
$|j|\le R/4$ except with probability $o_N(1)$.
Also for any two such inputs $j_1,j_2$, the probability
that their outputs under the composition differ is
$$
             O((1+|j_1-j_2|)/\sqrt L)+o_N(1).                \tag{9}
$$

Here all starts are positive dates, the base exponent
is $-R$ throughout, the multipliers are $3^{u'/2}2^{-u'}$
and the map is exactly (3) of that proof. Its fair
coupling requires no progression of actual starts.
For clarity, from a fair run word and an independent
fraction form the real argument at the group start
using an arbitrarily large positive high quotient.
For each initial $j$ follow the actual integer path
from its floor $z$. At a cell boundary after $u'$
steps put $j_{u'}=j+J_{u'}(z)-u'/2$. Except on
probability $o_N(1)$ the bounds
$$
             |j_{u'}|\le R/2,\qquad U_{u'}\le K^4
$$
hold by the binomial and square-root estimates.
At that boundary the true state and $3^{j_{u'}+R}$
times the new base floor have the same odd slope
on the remaining high quotient. Their difference
is at most $K^4+1+3^{2R}$ in absolute value, by the
two floor errors and the additive term. Indeed
$3^{J_{u'}(z)}2^{-u'}\le1$ on this range for large
$K$ at every positive boundary since $u'$ is then
proportional to $K$.

Condition only on the initial fraction and the first
$u'$ bits, testing the bounds at this boundary alone.
The next cell's bits are fresh, so the equal-slope
estimate costs $o_N(1)$ for the counts to agree in
that cell. A union bound and induction compare the
composition with the path, and (5) on the whole
group gives the single map. For that map two inputs
give slope ratio $3^{j_1-j_2}$ and zero intercept
on the fair word, giving (9) by Section 4. These
estimates are uniform on the indicated inputs.
The joint law of the group word and all its cell
words transfers to either sample by Section 1 without
the bin, using just one run.

**Resampling.** For one interval let $G$ be its test
using the composition, evaluated on independent fair
cell words. Let $G^{(i)}$ resample only cell $i$.
For each starting input the exponents just after
that cell differ by $O(\sqrt{K/N})$ in mean, by the
binomial increments. Both are within $R/4$ except
on probability $o_N(1)$ by those increments over
the fixed number of cells, starting at $O(\sqrt K)$.
The remaining cells are independent of both exponents.
For $i<N$ their total length is $\gg(N-i)K/N$, so
(9) bounds the probability of different outputs by
$O((N-i)^{-1/2})+o_N(1)$ after averaging. Charge
one at $i=N$. Summing over the finite list gives
$$
       \sum_{i=1}^N\mathbb E_{\rm prod}|G-G^{(i)}|^2
                         \le C\sqrt N+o_N(1)
$$
with $C$ independent of $N$.

Let $E_i$ average in cell $i$. For $S\subseteq\{1,\ldots,N\}$
apply $I-E_i$ for $i\in S$ and $E_i$ otherwise
to form $G_S$. These commuting projections give an
orthogonal sum $G=\sum_S G_S$. The resampling sum
counts $\|G_S\|_{2,\rm prod}^2$ with weight $2|S|$
by conditional variance. Keeping $|S|\le N^{3/4}$
gives a sum $H$ with
$$
       \|H\|_{2,\rm prod}\le1,\qquad
       \|G-H\|_{2,\rm prod}\ll N^{-1/8}+o_N(1).
$$
Each component is bounded by $2^N$. The second
estimate thus holds also in the sample norm by
Section 1 without the bin on this interval.

**Products.** Write $G_i,H_i$ for the corresponding
tests of interval $i$. After fixing $\epsilon$ take
$N$ so large that every selection of at most $2mN^{3/4}$
cells fits the allowance with the bin. This is possible
since their total length is $O_m(KN^{-1/4})$ for
large $K$. Expand a squared partial product. Each
term uses at most this many cells, and both the
number of terms and their bounds are fixed in the
limit in $K$. Section 1 gives
$$
    \mathbb E\left|\prod_{i<j}H_i\right|^2
        =\prod_{i<j}\|H_i\|_{2,\rm prod}^2+o_N(1)
        \le1+o_N(1).
$$
First replace the $f_i$ by the $G_i$ using composition.
Then replace $G_j$ by $H_j$ successively. Cauchy–Schwarz
on the preceding product and $G_j-H_j$ costs
$O(N^{-1/8})+o_N(1)$ each time, since $B$ and the
later $G_i$ are bounded by one. Expand the last product
with $B$ retained. Section 1 factors each term up to
$o_N(1)$. The product-law mean of $H_i$ is that of
$G_i$, equal to the fair mean of $f_i$ up to $o_N(1)$.
Take $K$ to infinity first and then $N$ to infinity.
This proves (8) without a growing dimension in Section 2.

## 7. Finite grids and the terminal bins

For the upper range of (1) take $\delta<1$ so close
to one that $(1-\delta)/\gamma<\eta/3$. For the
invariance assertion also take $\delta>\tau$.
To $(v,j)$ with $v$ even and $0\le v\le t_*$ attach the
label
$$
 g\big(v/2+j+J_{t-v}(x(v,j)),\ T^{t-v}x(v,j)\big)             \tag{10}
$$
for any test $|g|\le1$ of the final pair. At $(0,0)$
this is $g(L_t(Z))$. Alternatively attach $f(x(v,j))$
for the invariance assertion. Use only $j=O(\sqrt K)$
and only zero at date zero. Every such starting value
has log size at least $\delta K-o(K)$ since $Z\asymp W^d$.

Fix a tolerance $\zeta>0$. Choose the initial delay
and $\sigma$ as in Section 4 for cost at most $\zeta$,
with $s+r_0<t_*$ and $s+r_0<K/2$. Now fix $c_0$.
Take an even delay $r$ of positive proportional
length below $c_0K/4$ and $\eta K/3$, so $t_*+r\le t$
for large $K$. Divide $[s,t_0)$ into a fixed number
$m$ of nearly equal intervals with even endpoints
and lengths below $c_0K/4$. Their lengths have a
positive proportional lower bound uniform for all
sufficiently small $\epsilon$. Require $t_*-t_0<c_0K/4$
as well. For invariant labels keep each length plus
its delay, including $s+r_0$ and $t_*-t_0+r$, below
$(\delta-\tau)K/2$ by taking the delays and lengths
small enough at their respective choices.

Success of the initial comparison or (6) gives equality
of (10) at the two corresponding dates and exponents.
The counts agree with the adjustment and the future
path is identical from the common state. For $f$ the
same conclusion follows since one step loses at most
one bit of log size, so the paths stay above $W^\tau$
up to agreement. A delay certifies equality of labels.
It can overlap later intervals.

At $s$ start with exponent zero. For each interval
in order round its map output to the nearest point
in a finite grid $\lfloor q\sqrt K\rfloor$ with $q$
on a bounded real grid, resolving ties consistently.
Use the nearest extreme point also outside its range,
charging this as a failure. Given the preceding grid,
first choose a range large enough that the sum of
the tail probabilities over all its deterministic
inputs is at most $\zeta/m+o(1)$, by the binomial
law and Section 1 without the bin. Then choose a
mesh so fine that the sum of (7) over the same
inputs is at most $\zeta/m+o(1)$. Indeed $a_0$ is
at most the mesh times $\sqrt K$ plus one.
These choices work for both samples and are independent
of sufficiently small $\epsilon$.

Across $[t_0,t_*)$ keep the last exponent unchanged.
By (7) the cost is $O(\sqrt{\epsilon K/r})+o(1)$
per last grid point. Now take $\epsilon$ small enough
for the total of these costs to be at most $\zeta+o(1)$.
By a union bound the original and selected terminal
labels agree except on probability $4\zeta+o(1)$
at most. None of the estimates conditions on the
selection of an exponent.

For a fixed last exponent $j$ consider the real function
$$
           A(v)=3^{t_*/2+j}2^{-t_*}P(v),\qquad aW<v\le bW .
$$
Its range has length $O(W^{\delta+o(1)})$ and its
derivative is $W^{\delta-1+o(1)}$ uniformly, with
both upper and lower bounds. The inner floor in $Y$
changes the argument of the outer floor by at most
$W^{-d+\delta+o(1)}$. This can affect the floor only
within $W^{1-d+o(1)}$ of an integer crossing of $A$
or an outer endpoint. Discard the bins containing
these crossings and endpoints and their neighbors.
Each bin costs $O(W^{\ell-1})$ under either sample.
The total cost for the fixed grid is
$O(W^{\ell-1+\delta+o(1)})=o(1)$. On every remaining
bin the terminal floor and hence the label for that
exponent are constant and the same for both samples.
The two bin laws differ in total variation by
$O(W^{-\ell})$ by counting integers.

For each list of grid choices the event of selecting
it is a product of interval tests at deterministic
inputs. Use (8) with the corresponding terminal bin
label, set to zero on discarded bins. The fair means
of the tests are the same for both samples. There are
only finitely many lists at fixed tolerance. Summing
and then sending $\zeta$ to zero proves the uniform
comparison of expectations. Taking indicators in
(10) gives the upper range of (1), including the
endpoint alone.

## 8. Separation before the cutoff

Let $\mathcal H$ be the support of $T^t X$. Its size
is $O(W)$. By the point mass bound in Section 4 the
law of $Y$ is dominated by a fixed constant times
the uniform law on an integer interval
$(c_1 W^d,c_2 W^d]$ with fixed $0<c_1<c_2$ covering
its range. Write $Z'$ for a start under this uniform
law. It suffices to show $\Pr(T^t Z'\in\mathcal H)=o(1)$.

Along any sequence in the lower range pass to a
subsequence with $t/K\to w\le(d-1)/\gamma-\eta$.
Each site has at most two predecessors. If $w=0$
the probability is $O(W^{1-d}2^t)=o(1)$. Otherwise
take $0<\zeta<w/2$ with $(1-\gamma)\zeta<\gamma\eta$.
Use the unrestricted construction in
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794 §§6 and 8]]
with modulus one, log interval length $dK+O(1)$,
even terminal date $t'=t-\zeta K+O(1)$ and delay
below $\zeta K/2$ of positive proportional length.
The terminal log fraction there tends to
$1-\gamma(w-\zeta)/d\in(0,1)$.

Specifically, for any fixed tolerance the endpoint
label at $t$ agrees, up to that failure probability
plus $o(1)$, with the label obtained by continuing
from one of finitely many floors
$$
       \lfloor 3^{t'/2+j}2^{-t'} Z'\rfloor,\qquad
                      j=O(\sqrt K),
$$
at $t'$. Use the indicator of $\mathcal H$ for this
label. For each deterministic grid choice the largest
floor mass is $O(W^{-d+o(1)}2^{\gamma t'})$ by counting
integers. At most $|\mathcal H|2^{t-t'}$ sites can
reach $\mathcal H$ in the remaining time. The probability
for this choice, without conditioning on its selection,
is at most
$$
       W^{1-d+o(1)}2^{\gamma t'+t-t'}
          \le W^{-\gamma\eta+(1-\gamma)\zeta+o(1)}=o(1).
$$
Take the union over the fixed final grid, then let
the tolerance go to zero. This proves the assertion
along every such subsequence, hence uniformly. The
event of membership in $\mathcal H$ separates the
two endpoint laws and therefore the pair laws.

## 9. Component densities

Let $f$ be fixed and bounded with ordinary mean $\mu$.
The real variable $P(u)$ has density
$$
     \frac{1}{(b-a)W P'(P^{-1}(x))}
$$
on $(P(aW),P(bW)]$ using the increasing branch.
This density is decreasing and $O(W^{-d})$ for
large $W$. The integral of $f(\lfloor x\rfloor)-\mu$
from the lower endpoint to any point in this interval
is $o(W^d)$ uniformly, by the ordinary mean and the
bounded end errors. Integration by parts thus gives
$\mathbb E f(Y)\to\mu$. For finitely many exceptions
to invariance, rescale $f$ and apply Section 7 with
any fixed $0<\tau<1$ to obtain $\mathbb E f(X)\to\mu$.
Set $b=1$, $W=N$ and let $a$ decrease to zero after
the limit in $N$. The omitted initial portion costs
$O(a)$ in the full average.

For any invariant $E$ the indicator has an ordinary
mean by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]].
If $E$ is nonempty, start at any member, remove
factors of two and take one odd return. The resulting
odd integer $z$ is prime to three and belongs to $E$.
All starts reaching it lie in $E$. By
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782 at ternary precision zero]]
these starts have positive lower density, since an
odd return follows the shortcut orbit. This proves
positivity and the asserted equality of densities.
Every weak component is invariant, as is the set
missing one since $1$ lies on the cycle $1,2$.
