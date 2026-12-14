---
name: theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_proof
desc: |
  Keep low ternary digits of the grid index while
  comparing sparse binary observations to fair words.
  Pair absorption makes these observations suffice to
  round the odd count. The retained digits determine
  the late data at every final grid point.
tags: []
sources: []
created: 2026-12-14T08:49:05Z
updated: 2026-12-14T08:49:05Z
---

# theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_proof

[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_index|..]]

***

Use the notation of (1). We round the count at
a finite list of dates. After each rounding we
allow time for the new trajectory to meet the
old one at equal counts. To compare the choices
at different dates, we adapt the
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|sparse observation and projection argument for integer progressions]].
Here each later coordinate is a residue divided by
a power of three. We separate the frequencies while
keeping enough digits to recover the last such
coordinate exactly. We use the pair bounds of L13744
and the finite-place rational Subspace Theorem below.

## 1. Coordinates and pair estimates

First take $b=a/3^p$ with $p\ge0$, $1\le a\le3^p$
integers. Write $n=3^p v+a$, so $X=n/3^{p+D}$.
All estimates will be uniform in $p,a$. Use
$[z]_q$ for the representative in $\{0,\ldots,q-1\}$
and $\langle z\rangle_q$ for the one in $\{1,\ldots,q\}$.
On the real line $\langle z\rangle=z-\lceil z\rceil+1$.

At even dates $s$ put
$$
 Q_{s,j}=3^{p+D-s/2-j},\qquad
 x(s,j)=\frac{\langle 2^{-s}n\rangle_{Q_{s,j}}}{Q_{s,j}} .
$$
Here $2^{-s}$ in the residue is a modular inverse.
The coordinate corresponds to count $s/2+j$.
Indeed $2^s T^s X=3^{J_s}X+C$ with $C$ an integer
determined by the parities. If $J_s=s/2+j<D$, then
$Q_{s,j}T^s X=(n+Q_{s,j}C)/2^s$ is an integer
by integrality at two. Thus $x(s,j)=\langle T^s X\rangle$.
We also use $x(s,j)$ at counts other than the actual one.
For these positive rational starts odd dates never
run out, since only zero can be halved indefinitely
in $\mathbb Z_2$. At count $p+D$ the affine formula
and integrality at two give an ordinary integer.

Set
$$
 \begin{aligned}
 B&=\lceil D^{2/3}\rceil,\qquad
 d_0=0,\quad d_s=-B\quad(s>0),\qquad Y_s=x(s,d_s),\\
 \kappa&=\min(\epsilon,\eta,1)/40,\qquad
 k=\lfloor K-4\kappa D\rfloor,\quad P=k+B,\quad
 s_*=2(D-k).
 \end{aligned}
$$
At zero use only $j=0$, so $Y_0=X$. At positive
observation dates use $|j|\le B$. Then
$x(s,j)=\langle 3^{j-d_s}Y_s\rangle$ by reduction
of the numerator. Since $k\ge36\kappa D-1$, all
the displayed exponents of three in $Q_{s,j}$ are
positive for $s\le s_*+\kappa D/100$ and large $D$.
At $s_*$ the residue $v\bmod3^P$ fixes every
$x(s_*,j)$, since $Q_{s_*,j}=3^{p+k-j}$.

Leave a final interval of even length $h=\alpha D+O(1)$
with $0<\alpha<\kappa/500$, writing $s_0=s_*-h$.
For the upper bound take an even delay
$r=\kappa D/500+O(1)$. We have $s_*\ge8\kappa D$
and $s_*+r\le t_+$ for large $D$. Use these same
parameters on both samples, including the value of
$K$ from the shorter interval. All nonzero observation
dates, lengths and positive gaps in a fixed subdivision
are proportional to $D$. This means bounded above and
below by positive constants times $D$.

We use
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1), Steps 2 and 3]]
in the following form. Suppose $z_1,z_2\in\mathbb Z_2$
with $z_1$ uniform modulo $2^l$, $l\ge1$, and
$$
 3^{d_-}z_1-3^{d_+}z_2=I,\qquad d_\pm=\max(\pm d,0),
$$
for fixed ordinary integers $d,I$. The probability
that the two equalities
$$
 T^l z_1=T^l z_2,\qquad d+J_l(z_1)=J_l(z_2)
$$
do not both hold is at most
$$
 \frac{C}{\sqrt l}\left(1+|d|+
                 \sqrt{\frac{|I|}{1+3^{|d|}}}\right).
$$
At $d=0$ it is also at most
$C\sqrt{(1+\ln(1+|I|))/l}$.
Indeed the low $l$ bits of either input fix both
parity words. Each word separately is uniform, since
adding $2^i$ preserves the first $i$ parities and
adds the odd number $3^{J_i}$ to the state at $i$.
Once the counts agree with the adjustment, the two
linear parts cancel in the difference of the states.
Hence the joint event uses just these low bits and
the given relation. One may take a sufficiently large
positive integer representative for $z_2$ if $d\ge0$,
or $z_1$ otherwise, and generate the other input by
the relation. This gives the fair pair starting at
$(d,I)$ of the cited proof. At equal slopes interchange
the inputs if needed to use the positive shift bound.

## 2. Sparse observations

For each cell $[s,s+l)$ with even endpoints read
$W_{s,l}=[Y_s]_{2^l}$. Take a fixed finite collection
of disjoint cells, allowing touching. As in §1, all
positive start dates, lengths and positive gaps
are proportional to $D$, with fixed lower bounds
on the ratios. For either sample the following
comparisons hold in total variation up to $o(1)$.

- For cells in $[0,s_0)$ of total length at most
  $\alpha D/100$, the words and $v\bmod3^P$ have
  the law of independent uniforms.
- Without the residue, the words have the law of
  independent uniforms for total length at most
  $\kappa D/100$ and starts at most $s_*$.

We give a version retaining more information. Join
touching cells into runs. At each run start $s$
read the low word for its whole length, and observe
the real position of $Y_s$ through a partition into
$2^{o(D)}$ intervals. A partition may depend on the
word of that run. In the comparison use independent
uniform words and independent real positions, independent
also of the uniform residue when retained. At positive
starts the comparison position is uniform on $(0,1]$.
At zero, for the sample $v_{\min}\le v<v_{\min}+M_0$
with $M_0=M$ or $3^D$, use the uniform real law on
$$
        (v_{\min}/3^D,(v_{\min}+M_0)/3^D].
$$
Increasing its left endpoint by $3^{-D}$ costs
$O(1/M_0)$ in total variation. The comparison concerns
the discrete observations after partitioning.

For an interior cell start $s+u$ let $w=[Y_s]_{2^u}$.
Then
$$
 Y_{s+u}=\left\langle
       3^{u/2+d_{s+u}-d_s}(Y_s-w)/2^u\right\rangle .            \tag{2}
$$
Indeed $Q_{s,d_s}(Y_s-w)$ is an integer divisible
by $2^u$. After division its residue modulo
$Q_{s+u,d_{s+u}}$ is $2^{-s-u}n$, since the new
modulus divides the old one. The exponent in (2)
is nonnegative for large $D$ even at $s=0$. For
fixed $w$ the real reduction changes its integer
correction at most once, since the real multiplier
is less than one. For each run word these corrections
thus need only finitely many extra cuts. Given the
real position and the preceding bits, each next
cell word is an odd affine permutation of the next
bits of the run. Consequently the individual words
are independent uniforms on the comparison law. We
may also keep the whole word together with them,
using (2) for their joint construction.

**The progression in each coordinate.** For this
section take $\sigma=\alpha$ with the residue, and
set $P=0$, $\sigma=\kappa$ without it. Prescribe
$v\bmod3^P$ and the initial run word of length $l_0$,
using $l_0=0$ if absent. The initial binary slope
$3^{-D}$ is a unit at two. Thus these data give
one class of step $3^P2^{l_0}$ in $v$. Put
$H=M_0/(3^P2^{l_0})$. We have $H\ge2^{\sigma D}$
eventually, since $K-P\ge4\kappa D-B$ with the
residue and $K\ge\epsilon D$ without it. Each class
has $H+O(1)$ points. The total variation cost of
making the prescribed data independent uniforms is
$O(1/H)$.

For positive runs in order, with starts $s_i$ and
lengths $l_i$, put
$$
 Q_i=Q_{s_i,d_{s_i}},\qquad
 q_i=3^{D-s_i/2+B-P},\qquad T_i=s_i+l_i-l_0 .
$$
Consider the circle coordinate
$$
 C_i=\frac{[2^{-(s_i+l_i)}n]_{Q_i}}{Q_i}
   \equiv\frac{Y_{s_i}-[Y_{s_i}]_{2^{l_i}}}{2^{l_i}}\pmod1 .
$$
The congruence follows by the same division as in
(2) at unchanged modulus. For each word the real
position ranges over $(0,1]$, giving one arc of
length $2^{-l_i}$. These arcs partition the circle.
Uniform circle measure therefore gives exactly the
desired uniform word and independent real position.
The partitions have $2^{l_i+o(D)}$ boundaries per
circle. In the prescribed class the increment of
$C_i$ is
$$
        \beta_i=\frac{[2^{-T_i}]_{q_i}}{q_i}\pmod1 .
$$
In fact the numerator increment before inversion is
$3^{p+P}2^{l_0}$ and $Q_i=3^{p+P}q_i$. This removes
all dependence on $p$ from the increments. We have
$\log_2 q_i\ge\sigma D/2$ eventually, since
$\log_3 q_i\ge h/2$ with the residue and
$\log_3 q_i\ge k+B$ without it.

**Separation.** If there are positive runs, choose
fixed $\lambda>0$ with $\lambda D$ smaller than
half every positive gap between runs, including
the gap from $l_0$ to the first positive start.
Require also $l_0+\sum_i(l_i+2\lambda D)\le\sigma D/50$.
For all large $D$ and every nonzero integer vector
with $|u_i|\le2^{l_i+\lambda D}$,
$$
   \left\|\sum_i u_i\beta_i\right\|_{\mathbb R/\mathbb Z}
                          >2^{-\sigma D/4}.                    \tag{3}
$$
Suppose there are infinitely many failures. Take a
subsequence with fixed support, omit zero terms and
reindex in order. Let $T_*$ be the last $T_i$.
The first modulus $q_1$ is a multiple of all the
others. Take the least absolute residue $b'$ of
$q_1\sum_i u_i\beta_i$ modulo $q_1$. Clearing the
inverses modulo $q_1$ gives
$$
 \begin{aligned}
 b'2^{T_*}&=\sum_i U_i+V,\qquad |b'|\le q_1 2^{-\sigma D/4},\\
 U_i&=u_i(q_1/q_i)2^{T_*-T_i},\qquad V=cq_1
 \end{aligned}
$$
with $c$ integral. The valuation of $U_i$ at two lies in
$$
       [T_*-T_i,\ T_*-T_i+l_i+\lambda D].
$$
These intervals are mutually separated and below
$T_*$ by positive multiples of $D$. Indeed each
later upper endpoint is below the preceding lower
endpoint by the intervening gap minus $\lambda D$.
The first upper endpoint uses the gap from $l_0$.
Thus the sum of the $U_i$ has valuation less than
$T_*$ and $c\ne0$. Also
$$
 |c|2^{-T_*}\le 2^{-\sigma D/4}
      +\sum_i\frac{|u_i|}{q_i2^{T_i}}\le 2^{-\sigma D/5}.
$$

Apply the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three. Pass to a subsequence on
which $b'$ is always nonzero or always zero. In each
case the forms below are fixed, with determinant one
at each place. The integer vectors have maximum
absolute coordinate at most $2^{O(D)}$ independently
of $p$. The product bounds save a fixed power of
this height, since $\prod_i |u_i|\le2^{\sigma D/50}$.
Thus a fixed nontrivial rational linear relation
must hold on a further infinite subsequence.

If $b'\ne0$, use $(U_i,V)$ and coordinate forms
except for replacing the last form at two by the
sum. The product is at most
$$
             |c|2^{-T_*}\prod_i |u_i| .
$$
The factors at three cancel the powers of three.
At two the sum contributes at most $2^{-T_*}$
and the remaining forms cancel the powers of two
in the $U_i$. In a fixed relation clear denominators
and substitute $V=b'2^{T_*}-\sum_i U_i$. Any nonzero
coefficient of a $U_i$ after substitution would
give a unique term of least valuation at two, since
fixed coefficients change valuations by bounded
amounts. A relation on $b'2^{T_*}$ alone is impossible.

If $b'=0$, use $(U_i)$ with coordinate forms except
for replacing the first form at three by the sum.
Its value is divisible by $q_1$. Since $q_1/q_i=1$
for the replaced coordinate, the product is at most
$q_1^{-1}\prod_i|u_i|$. The same separated valuations
exclude any fixed relation. In dimension one the
product for a nonzero integer is already at least
one. This proves (3).

**From frequencies to words.** In the conditioned
progression restrict the initial real position to
one interval of its partition. Its count differs
from $H$ times its comparison probability by $O(1)$,
since the displacement of the actual initial grid
within a mesh is at most one mesh. For a nonzero
frequency in (3) the unnormalized exponential sum on
this part is $O(2^{\sigma D/4})$ by geometric
summation. Normalize by the size of the **whole**
conditioned progression, even on a short part.

Independently add circle noise with Fejér density
$n_i^{-1}|\sum_{j=0}^{n_i-1}e^{2\pi\mathrm i jx}|^2$,
$n_i=\lfloor2^{l_i+\lambda D}\rfloor$, to coordinate
$i$. The product kernel has at most
$2^{\sigma D/50+o(D)}$ frequencies, each coefficient
bounded by one. For each initial interval the integral
of the absolute error in the smoothed density from
the constant comparison density is at most
$$
     O\big(H^{-1}2^{(1/4+1/50)\sigma D+o(D)}\big).
$$
Summing over $2^{o(D)}$ initial intervals and
averaging over the prescribed data costs $o(1)$.
With no positive runs the initial count alone suffices.

The noise moves coordinate $i$ by more than
$\delta_i=2^{-l_i-\lambda D/2}$ with probability
$O(1/(n_i\delta_i))=o(1)$ by integrating the bound
$1/(4n_i\|x\|_{\mathbb R/\mathbb Z}^2)$. Under
uniform circle measure the boundary strips of width
$\delta_i$ have mass $2^{-\lambda D/2+o(D)}$ at most.
Thus the smoothed law gives them vanishing mass as
well. Outside these errors removal of the noise
preserves all observations, proving both comparisons.

## 3. Transport from a deterministic input

For a cell starting at $s$ put $w=W_{s,l}$ and define
$$
            F_{s,l}(j)=j+J_l(3^{j-d_s}w)-l/2 .                 \tag{4}
$$
Use this for $|j|\le B$ at positive dates, only for
$j=0$ at zero, and extend by the identity otherwise.
On a uniform word each increment in the stated range
has the law of a binomial variable of parameters
$l,1/2$ minus $l/2$, by the parity bijection.

Let $s+l\le s_*$ and $l+r\le\kappa D/100$, with
$l,r$ even and proportional to $D$. Here $r$ may
be any such delay. For each deterministic $|j|\le B/2$
with the same convention at zero, (4) agrees with
$$
           y=j+J_l(x(s,j))-l/2
$$
except with probability $O(\sqrt{(1+B)/l})+o(1)$.
To see this write $e=j-d_s$, $x(s,j)=3^e Y_s-I$
with $I=\lceil3^e Y_s\rceil-1$. Use Section 2 without
the residue on the run of length $l+r$. The real
position needs at most $3^{2B}$ intervals for this
correction. In the comparison take a real position
and a separate uniform binary word, using the same
$I$ from the real position on both sides. Conditional
on that position, $3^e w$ is uniform modulo $2^l$.
Apply the equal-slope estimate of Section 1 to the
shift $I$ and transfer the event by Section 2.

For deterministic $|j|=O(\sqrt D)$ round (4) on a
finite grid to $j'=O(\sqrt D)$. On the covered range
$E$ require $|j'-F_{s,l}(j)|\le a_0$. Alternatively
keep $j'=j$ with $E$ the whole space. Define success by
$$
 \begin{aligned}
 T^{l+r}x(s,j)&=T^r x(s+l,j'),\\
 j+J_{l+r}(x(s,j))&=l/2+j'+J_r(x(s+l,j')) .
 \end{aligned}                                                \tag{5}
$$
On either sample
$$
 \Pr(E,\ \text{failure of (5)})\ll
 \frac{1+A}{\sqrt r}+o(1),\qquad
 A=\begin{cases}
       a_0 &\text{for rounding},\\
       \sqrt l &\text{for keeping }j .
    \end{cases}
$$

The leading constant is absolute. Use the same run
comparison. Write $Y_s=w+2^l Z$
on the binary side. On the real side use the real
position in place of $Y_s$ and take $Z=(Y_s-w)/2^l$
with the same word $w$. Let $a_l,C_l$ be the count
and additive numerator of the $l$ parities determined
by $3^e w-I$. Apply that word to both sides. The
current state $U$ and the new start $V$ at $(s+l,j')$
are given on each side by
$$
 \begin{aligned}
 U&=3^{a_l+e}Z+\frac{3^{a_l}(3^e w-I)+C_l}{2^l},\\
 V&=3^{l/2+j'-d_s}Z-I',\\
 I'&=\left\lceil3^{l/2+j'-d_s}
                (Y_s-w)/2^l\right\rceil-1
                \quad\text{using the real position}.
 \end{aligned}
$$
For the actual sample these are $T^l x(s,j)$ and
$x(s+l,j')$ by (2) with $j'$ in place of $d_{s+l}$.
The constant in $U$ is integral by the prescribed
parities on the integer $3^e w-I$, even if negative.
For fixed $w,j'$ the real correction in $V$ changes
at most once, since $3^{l/2+j'-d_s}/2^l<1$ for
large $D$. The two corrections thus require only
$2^{o(D)}$ real intervals per word and use no bits
of the binary $Z$.

With $y=j+a_l-l/2$ the slope ratio is $3^{y-j'}$.
For $d=y-j'$ the integer $3^{d_-}U-3^{d_+}V$ is
the same on both sides. Dividing its absolute value
by $1+3^{|d|}$ gives at most $U_{\rm real}+1$,
since $0<V_{\rm real}\le1$. Conditional on the
real position the parities defining $U$ are fair
and independent on the comparison law. Starting
at a real value in $(0,1]$, the expected square
root after each step is bounded by the previous
expectation times
$$
               \frac{1+\sqrt3}{2\sqrt2}<1
$$
plus $1/\sqrt2$, by subadditivity of the square root.
Hence $\mathbb E\sqrt{U_{\rm real}}=O(1)$.

Given the real position and $w$, the next $r$ bits
of the binary $Z$ are uniform. The two binary slopes
are odd. Discard the disagreement with (4) first.
On $E$ the remaining $|d|$ is at most $a_0$ for
rounding. When keeping $j$, use
$\mathbb E|a_l-l/2|\le\sqrt l/2$. Section 1 gives
the stated bound after averaging over the comparison
law. Only the bounded event of failure on $E$ is
transferred back, since (5) uses just the corrections
and the $l+r$ bits. This avoids any relative estimate
on $E$ or any moment estimate on the actual sample.

## 4. Composition and projection

Divide $[0,s_0)$ into a fixed number $m$ of nearly
equal intervals of even lengths proportional to $D$
and less than $\kappa D/400$. Choose $m$ independently
of $\alpha$ since $s_0/D$ is bounded above and away
from zero uniformly. On interval $i$ let $f_i$ be a
function of the outputs of its single map (4) on a
fixed finite list of deterministic inputs $O(\sqrt D)$.
Use only zero on the first interval. Let $Z_0$ be
any function of $v\bmod3^P$. Require $|f_i|,|Z_0|\le1$.
Then on either sample
$$
       \mathbb E\,Z_0\prod_{i=1}^m f_i
        =(\mathbb E_{\rm unif} Z_0)
            \prod_{i=1}^m\mathbb E_{\rm fair} f_i+o(1).          \tag{P}
$$
Here the right side uses a uniform residue and one
uniform word per interval. Tests and inputs may vary
with $D$, with fixed bounds on list sizes and on the
constants in $O(\sqrt D)$.

**Composition on one interval.** Subdivide each
interval into $N$ cells of nearly equal even lengths.
Write $o_N(1)$ for an error tending to zero as
$D\to\infty$ for fixed $N$. The words in one interval
have the independent fair law up to $o_N(1)$ by
Section 2 without the residue. For any consecutive
group of its cells of total length $L$, the composition
of their maps agrees with the single map for length
$L$ on any fixed finite list of deterministic inputs
$|j|\le B/4$ except with probability $o_N(1)$.
This holds both on the actual sample and in the
coupling of the fair group word to the product of
fair cell words given by (2).

Indeed generate the words in the latter coupling
using the independent real position at the group
start $s$. Follow the trajectory from $x(s,j)$ in
the two coordinates of Section 3, using the binary
parities to update both. At a cell boundary after
$u$ steps put $j_u=j+J_u-u/2$. At that boundary
$|j_u|\le B/2$ and the real state is at most $D^4$
except on probability $o_N(1)$ by the binomial
tails and the square-root moment bound. These tests
use only the real position and the first $u$ bits.

For $u>0$ the unreduced input to the next cell map
is $3^{j_u-d_{s+u}}Y_{s+u}$. Use the expression for
$V$ in Section 3 with $l=u$, $j'=d_{s+u}$, then
multiply it by $3^{j_u-d_{s+u}}$. Its slope on the
remaining binary quotient equals that of the current
state, namely $3^{j-d_s+J_u}$. Their difference is
an integer, the same as on the real side, of magnitude
at most $D^4+3^{2B}$ on the stated event. At $u=0$
the correction is just $I$ of Section 3. The fresh
bits for the next cell of length $l'$ therefore give
the same count except with probability
$O(\sqrt{(1+B+\ln D)/l'})$ by Section 1. Apply this
at each boundary on its own event, without conditioning
on later bounds. A union bound and induction along the
cells compare the composition with the trajectory.
The same count comparison for the whole group relates
it to (4). Section 2 transfers agreement of the maps
by retaining the whole run word together with its
cell words.

In particular on a group starting at a positive date,
two deterministic inputs $|j_1|,|j_2|\le B/4$ give
the same final exponent under the product law except
with probability at most
$$
           O\left(\frac{1+|j_1-j_2|}{\sqrt L}\right)
                             +o_N(1).                         \tag{6}
$$
For the single map the two inputs to $J_L$ have
slope ratio $3^{j_1-j_2}$ and zero intercept in
Section 1. Agreement of the adjusted counts gives
equality of the output exponents. The leading
constant in (6) is independent of $N$.

**A projection on few cells.** Write $G$ for the
test on one interval using the composition. Under
the product law of its cells, resample just cell $i$
to get $G^{(i)}$. For each initial input the two
exponents just after this cell differ in mean absolute
value by $O(\sqrt{D/N})$, by the centered binomial
increments or the identity outside the range. Both
are within $B/4$ except on probability $o_N(1)$,
by the same increments starting at $O(\sqrt D)$.
For $i<N$ the remaining cells are independent of
these two exponents and have total length
$\gg(N-i)D/N$. Apply (6) conditionally and average.
The probability of a change on the list is
$O((N-i)^{-1/2})+o_N(1)$. Charge one at the last
cell. Thus
$$
       \sum_{i=1}^N\mathbb E_{\rm prod}|G-G^{(i)}|^2
                            \ll \sqrt N+o_N(1).
$$
The implied constant may depend on the list bound
and interval length bounds, independently of $N$.

Let $E_i$ average in cell $i$. For a subset $S$
apply $I-E_i$ for $i\in S$ and $E_i$ otherwise
to $G$. These commuting projections give orthogonal
components $G_S$ summing to $G$. The $i$th resampling
cost is twice $\|(I-E_i)G\|_2^2$, so the sum weights
$\|G_S\|_2^2$ by $2|S|$. Retain only $|S|\le N^{3/4}$
in $H=\sum_{|S|\le N^{3/4}}G_S$. Then
$$
       \|H\|_{2,\rm prod}\le1,\qquad
       \|G-H\|_{2,\rm prod}\ll N^{-1/8}+o_N(1).                \tag{7}
$$
Each component is bounded by $2^N$ in absolute
value. Thus the error bound in (7) holds also on
the actual sample by the comparison on one interval.

**Across intervals.** Choose $N$ so large that any
$2mN^{3/4}$ cells have total length at most
$\alpha D/100$. This is possible since each length
is $O(D/N)$ for large $D$. Write $\mathcal G_i,\mathcal H_i$ for
the corresponding tests on interval $i$. On the
actual sample every preceding product satisfies
$$
   \mathbb E\left|\prod_{i<j}\mathcal H_i\right|^2
        =\prod_{i<j}\|\mathcal H_i\|_{2,\rm prod}^2+o_N(1)
        \le1+o_N(1).
$$
Indeed expand the square. Each term uses at most
the stated number of cells. Apply Section 2 with
the residue term by term. The number of terms and
their bounds are fixed in the limit in $D$.

In (P) first replace the $f_i$ by $\mathcal G_i$ using the
composition comparison. Then replace $\mathcal G_j$ by $\mathcal H_j$
in order. Cauchy–Schwarz on the preceding product
and $\mathcal G_j-\mathcal H_j$ costs $O(N^{-1/8})+o_N(1)$ per
interval since the remaining factors are bounded
by one. Expand the final product, now retaining
$Z_0$. Section 2 factors every term up to $o_N(1)$.
The product-law mean of each $\mathcal H_j$ equals that
of $\mathcal G_j$, which agrees with the fair mean of $f_j$
up to $o_N(1)$. Let $D$ grow at fixed $N$, then
let $N$ grow. This proves (P) using only fixed
dimensions in (3).

## 5. Rounding and the late observations

Attach to $(s,j)$ the trajectory started at date $s$
with state $x(s,j)$ and initial count $s/2+j$. Its
label is $\mathcal Z$ from (1), with dates and
counts in these original units.
Here $s\le s_*$ and the initial count lies between
zero and $D-k+B$. In each comparison below $l+r$
is less than $k-B$. Thus neither trajectory in (5)
can reach count $D$ by $s+l+r$. Success in (5)
gives identical labels since at that date the states
and adjusted counts agree and $s+l+r\le t_+$.
The delay certifies equality of labels. It does
not advance the starting date of the next cell.

Fix $\zeta>0$ and take $m$ as in Section 4 and
$r=\kappa D/500+O(1)$ even. Start at $(0,0)$.
On each of the $m$ intervals apply its single map
(4) and round to the nearest point on a finite grid
of exponents $\lfloor u\sqrt D\rfloor$ with $u$
in a fixed bounded list. Resolve ties deterministically
and use the nearest endpoint outside the covered range,
charging a failure there.

Given the preceding grid, choose the next range large
enough that the sum of the outside probabilities over
**all** preceding inputs is at most $\zeta/m+o(1)$.
This uses the binomial tails for (4) and Section 2
without the residue. Then choose the mesh in $u$
small enough that the corresponding sum of the
failure bounds in (5) on the covered range is at
most $\zeta/m+o(1)$. Indeed $a_0$ is at most the
mesh times $\sqrt D$ plus one. This procedure uses
only uniform length bounds and the preceding list,
so all the grids can be chosen independently of
$\alpha$. Summing over deterministic inputs avoids
conditioning on the choice made by earlier maps.

From $s_0$ to $s_*$ use (5) once with $l=h$ and
$j'=j$. Its cost per final input is
$O(\sqrt{\alpha/\kappa})+o(1)$. Fix $\alpha$ small
enough that the union over the final grid costs at
most $\zeta+o(1)$. All lengths plus delays fit the
bound in Section 3. On either sample, except on
probability at most $3\zeta+o(1)$, the original
label equals the one attached to $(s_*,j)$ for
the selected final exponent $j$.

For each fixed sequence of grid choices, its
selection event is a product of interval indicators.
The final label for that sequence is a function of
$v\bmod3^P$ by Section 1. Apply (P) to the indicators
and any event on that label. The resulting product
is identical for both samples, since the grids,
maps on fair words and label functions of the residue
are the same. There are only finitely many sequences
at fixed $\zeta$. The original event probabilities
therefore differ by at most $6\zeta+o(1)$, uniformly
in the event. Let $\zeta$ tend to zero to obtain
the first line of (1) for rational $b=a/3^p$.

## 6. Separation at earlier dates

For $0\le t\le2(D-K)-\eta D$ we first show on
the full sample, uniformly, that
$$
                  J_t=t/2+o_{\Pr}(D).
$$
Fix arbitrarily small $0<\xi<\kappa/500$. If
$t\le2\xi D$ then $|J_t-t/2|\le\xi D$. Otherwise
let $s$ be the largest even date at most $t-\xi D$.
Divide $[0,s)$ into nearly equal even intervals of
length less than $\kappa D/400$ as before. For
fixed $\xi$ their lengths are proportional to $D$,
since $s\ge\xi D-2$ and $s\le t\le s_*$. Use an
even delay $\xi D/2+O(1)$.

Apply just the successive rounding comparisons of
Section 5, using Section 2 without the residue.
Outside probability $2\zeta+o(1)$ all comparisons
succeed by $t$, so the count at $t$ agrees with
that of a trajectory started at $s$ with count
$s/2+O_{\xi,\zeta}(\sqrt D)$. There are at most
$\xi D+2$ steps left, each changing the deviation
from half the date by at most $1/2$. Taking $\xi$
and $\zeta$ arbitrarily small gives the assertion.

Test membership of $(J_t,T^t X)$ in its support
on the shorter interval. At count $i<D$ the affine
formula of Section 1 shows that equal states require
equal $v$ modulo $3^{D-i}$. Indeed the difference
of $3^i X$ for two such indices must be an integer.
For each $i\le D-K-\eta D/4$ the full probability
of a match with that count is at most
$M3^{i-D}\le3^{-\eta D/4}$. Summing costs at most
$(D+1)3^{-\eta D/4}$. Larger counts have vanishing
probability since $t/2\le D-K-\eta D/2$. Thus the
test has probability one on the shorter sample and
$o(1)$ on the full one.

## 7. Arbitrary binary translations

Given $b\in\mathbb Z_2$, choose $p$ with
$3^p>2^{t_++1}$ and $1\le a\le3^p$ such that
$b'=a/3^p\equiv b\bmod2^{t_++1}$. For each $v$
the start $X'=(v+b')/3^D$ has the same parities
as $X$ through date $t_+$ inclusive. For $0\le t\le t_+$
the exact correction is
$$
        T^t X=T^t X'+2^{-t}3^{J_t-D}(b-b').
$$
At an early date this is a bijection on count and
state, so the distance in the second line of (1)
is unchanged.

For the first line correct the state at $t_+$ using
the recorded count. For $D\le j<J_{t_+}$ keep the
recorded odd date and apply the same formula there
with count $j$. All other requested data are determined
by continuing from the corrected state and count at
$t_+$, including the symbol for any absent odd date.
This deterministic transformation is common to both
laws and cannot increase total variation. Uniformity
in $p,a$ now proves (1).
