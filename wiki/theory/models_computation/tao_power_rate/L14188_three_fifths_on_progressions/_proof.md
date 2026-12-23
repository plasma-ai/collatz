---
name: theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/_proof
desc: |
  Separate block sums in two groups. For the upper bound choose
  biases to control two linear expressions at once. For the lower
  bound match the high bits in seven stages while retaining a
  surplus of odd departures at every prefix.
tags: []
sources: []
created: 2026-12-22T21:31:49Z
updated: 2026-12-22T21:38:44Z
---

***

We prove (1) of [[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/_index|L14188]]
by bounding the final count from above and the count at all
prefixes from below. Use $T(2v)=v$, $T(2v+1)=3v+2$ and let
$J_i$ count the odd departures before time $i$. Set
$$
 \theta=\log_2 3,\quad p=3/5,\quad q_*=1/\theta,\quad d_0=1-\theta p,
 \qquad I(t)=1+t\log_2t+(1-t)\log_2(1-t).
$$
The target is $\log_2 A=m-I(p)N+o_C(m)$ for each count of
indices $0\le u<2^m$ with $x=x_0+3^K u$, $x_0\ge1$,
$0\le K\le Cm$ and $0\le N\le50m/27$. Here $m,x_0,K,N$ are
integers with $m\ge1$ and $C\ge0$ is fixed. The two size
conditions require $x_0\ge2^m$.

The paper labels below refer to
`paper/parts/p03_long_parity_words/stopping_times_rates.tex`.
We use the ternary estimate of `lem_hypercontractive_digits` for
the upper bound. We give the binary arguments, including the lower
estimate of `lem_rate_reverse`. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enters in the separation step for both bounds. The proof uses
the actual gaps between selected blocks, keeps the whole binary
support interval when replacing a block and uses seven matches
in place of the two in `lem_rate_match`.

## From words to two groups

Let $e_i=T^i x\bmod2$ for $0\le i<N$, so
$J_i=\sum_{r<i}e_r$.
The affine iteration identity gives the index of the word $e$
$$
 u(e)\equiv-3^{-K}x_0-\sum_{i<N}e_i2^i3^{-K-J_{i+1}}\pmod{2^N}.      \tag{2}
$$
Indeed $2^NT^Nx=3^{J_N}x+\sum_{i<N}e_i2^i3^{J_N-J_{i+1}}$.
Adding $2^i$ to $u$ preserves the first $i$ letters and changes
$T^i x$ by $3^{K+J_i}$. This proves bijectivity of the code modulo
$2^N$, one bit at a time.

The case $N=0$ is immediate. For $1\le N\le m$ every word occurs
$2^{m-N}$ times. In the slice of count $\lceil pN\rceil$, rotate a
word after a minimum of its prefix sums centered at its own mean.
Every resulting prefix reaches the line of slope $p$, and at most
$N$ words rotate to one word. The final count test admits at most
$N+1$ times as many words as this slice, by monotonicity of the
binomial coefficients above the midpoint. The estimate
$$
 \log_2\binom{N}{\lceil pN\rceil}=N(1-I(p))+O(\log_2(N+1))
$$
gives (1) for the two count tests.
If $B=N-m>0$ and $B=o(m)$, require $\lceil pN\rceil$ ones at
$m$ and use the same rotation for the lower bound. Every extension
passes. For the upper bound at least $pN-B$ ones are necessary at
$m$. Both cutoffs divided by $m$ tend to $p$, so the two
log counts are $m(1-I(p))+o(m)=m-NI(p)+o(m)$.

It remains to treat sequences with $B\ge c_0m$ for fixed
$c_0>0$.
Each eligible word contributes one index exactly when the high $B$
bits of (2) vanish. At precision $0\le H\le B$ use modulus
$Q=2^{m+H}$ and cells of width $D=2^m$. The cell label is
$\lfloor[z]_Q/D\rfloor$, using the least nonnegative representative.
The blocks used at precision $H$ end by date $m+H$.

Fix the counts in the blocks of a partition. As in
`lem_rate_blocks`, the contribution of $[l,r)$ of length $d$ with
$k$ ones at local positions $s_1<\cdots<s_k$ is
$$
 c_{l,r}P,\qquad c_{l,r}=-2^l3^{-K-J_r},\qquad
 P=\sum_{j=1}^k2^{s_j}3^{k-j}.
$$
Let $E$ bound the maximum absolute difference of local prefix
counts from their chord of slope $k/d$. Using $j\ge ks_j/d-E$
in each term bounds $s_j+\theta(k-j)$ by
$(s_j/d)d+(1-s_j/d)\theta k+\theta E$. Alternatively move
the $k$ ones as far right as possible. Thus
$$
 P<2^{\max(d,\theta k)+\theta E+\log_2(d+1)},\qquad
 P\le 2^{d-k}(3^k-2^k)<3^d.                                        \tag{3}
$$
Throughout, a restriction keeps the original mass of every
retained word. In particular a fixed count incurs no normalization.

### Replacing a single block

For bias $q$, each letter independently has probability $q$ of being
one. Write $\mu$ for the resulting measure of $P$ restricted to the
count $k$ and any further block conditions. Let $U_M$ be uniform
on the integers in $[0,M)$, and write $c\mu$ for the image under
multiplication by $c=c_{l,r}$ in $\mathbb Z/Q\mathbb Z$.
Use counting norms for measures, so that a uniform law on
$M$ points has two-norm $M^{-1/2}$. For any nonnegative
measure $f$ on the group we need
$$
 \|f*(c\mu)\|_2\ll 2^F\|f\|_2^{1-\alpha}
                         \|f*(cU_M)\|_2^\alpha.                    \tag{4}
$$
We apply this only to blocks with $d\to\infty$ and $c$ of
additive order at least $2^{2d-O(1)}$. When $\alpha=1$ omit
the first norm on the right.

**Binary replacement.** Put
$$
 a_q=\frac{2q(1-q)}{1+(2q-1)^2},\quad R=2^d,\quad
 \log_2 M=\left\lceil\min\{\theta d,\,
       \max(d,\theta k)+\theta E+\log_2(d+1)\}\right\rceil .
$$
Use $\alpha=2a_q$ and $F=a_q\log_2(M/R)$. By (3) the support
lies in $[0,M)$. We have $R\mid M$, and $M$ divides the order
of $c$ for large $m$ since $\theta<2$. Reducing $P$ modulo
$R$ gives $-3^k$ times the initial residue of its local parity word.
As in `lem_rate_block_laws`, keep that odd multiplier fixed
and extend the law of the initial residue to all words of
length $d$. This dominates the restricted reduction. By binary
lifting, and since the fixed odd multiplier preserves the
two lifts in either order, each digit given the lower ones
has probabilities $q,1-q$ in some order.

For such a law $Z$ on $\mathbb Z/R\mathbb Z$,
$\|f*Z\|_2\le\|f\|_r$ in uniform probability norms, where
$r=1+(2q-1)^2$. The binary proof of `lem_hypercontractive_digits`
works also at $q=1/3$, outside the paper's stated range.
On two uniform points write $f=a+g$ with $a$ its mean. For
$a>0$, $r>1$, $0\le t<1$ and $w=a+tg>0$, differentiating
and applying Hölder gives
$$
 \frac{d^2}{dt^2}\|w\|_r^2\ge
 2(r-1)(\mathbb E w^r)^{2/r-1}\mathbb E(w^{r-2}g^2)
 \ge 2(r-1)\|g\|_r^2.
$$
The derivative at zero vanishes and $\|g\|_r=\|g\|_2$ on two
points. Integration and continuity give
$\|f\|_r^2\ge a^2+(2q-1)^2\|g\|_2^2$. Convolution multiplies
$g$ by $\pm(2q-1)$. Zero input and uniform noise are immediate.
At greater lengths fixing the lowest input and output bits
fixes the noise bit and carry. The higher noise bits still
obey the digit rule. By induction and the triangle inequality,
the two norms over the higher output bits are bounded by the one-bit
convolution of the two input section $r$-norms. Apply the
one-bit estimate to that pair.

To keep the full interval in (3), order each coset of
$\langle c\rangle$ by successive additions of $c$. Split the input
on this coset into consecutive pieces $f_j$ of length $M$.
For each piece form the list of two-norms on the fibers
of the position modulo $R$. Each increment maps an input
fiber bijectively to one output fiber. By the triangle inequality the list of
output norms is bounded by convolution of the input list with the
dominating digit law. The list has input one-norm at most
$\|f_j\|_1$ and two-norm $\|f_j\|_2$. Converting the probability
estimate to counting norms and interpolating gives
$$
 \|f_j*(c\mu)\|_2\le R^{-a_q}\|f_j\|_2^{1-2a_q}\|f_j\|_1^{2a_q}.
$$
Here $1/r=1/2+a_q$. At most two pieces contribute to each output
since each displacement is in $[0,M)$ in this order. Each
piece convolved with $cU_M$ occupies at most $2M$ points.
Positivity therefore gives
$\sum_j\|f_j\|_1^2\le2M\|f*(cU_M)\|_2^2$. Summing the squared
bounds by Hölder gives
$$
 \|f*(c\mu)\|_2^2\le
 2 R^{-2a_q}\left(\sum_j\|f_j\|_2^2\right)^{1-2a_q}
              \left(\sum_j\|f_j\|_1^2\right)^{2a_q}.
$$
Taking square roots proves (4) with cost $(M/R)^{a_q}$.
This keeps the width $\log_2 M$ even when $\theta k>d$.

**Ternary replacement.** Set $q=q_*$, $M=3^k$,
$h=9/28$, $\alpha=2h$ and $F=(d-\theta k)_++\theta E+\log_2(d+1)$.
Reading from the right, let $g_j$ count the letters through the next
one and $G_j=\sum_{i\le j}g_i$. This one has position $d-G_j$
and weight $3^{j-1}$ in $P$. Modulo $M$ the restricted measure
is dominated by the law of
$$
  2^d\sum_{j=1}^k3^{j-1}2^{-G_j},
  \qquad \Pr(g_j=n)=q_*(1-q_*)^{n-1}\quad(n\ge1)
$$
with independent gaps. Indeed the first $k$ gaps determine the
word. Their probability $q_*^k(1-q_*)^{G_k-k}$ dominates
$q_*^k(1-q_*)^{d-k}$ because $G_k\le d$, with $G_0=0$.
For this law `lem_hypercontractive_digits` gives convolution from
probability $L^{174/143}$ to $L^2$ with absolute constant
$3^{10(143/174-1/2)}$. Thus $r=28/23>174/143$ also works by
monotonicity, with $2/r-1=9/14$. Use `lem_rate_replace` with
this $r$ in its proof, splitting the support in (3) into at most
$\lceil 2^F\rceil$ intervals of length $M$. For each interval
positivity permits replacing the restriction by the dominating
law on $[0,M)$ translated by a multiple of $M$. Split the
input on each coset into pieces of length $M$, allowing a short
last piece. On one such piece unwrap the convolution on the
integers. By positivity folding it modulo $M$ only increases its
two-norm. The digit bound and interpolation give at most
$$
 O\big(M^{-h}\|f_j\|_2^{1-2h}\|f_j\|_1^{2h}\big).
$$
Returning the unwrapped output to the coset costs at most
$\sqrt 2$ because its length is at most $2M$ and the order is
at least $M$. Different input pieces give bounded overlap.
Sum the squares as above, then sum over the support intervals of
$\mu$. This gives (4) without requiring the order to be divisible
by $3^k$.

### Spacing and the norm of one group

Consider a bounded number $L$ of disjoint selected blocks in forward
order. Write $[l_i,r_i)$ for block $i$ and
$c_i=-2^{l_i}3^{-b_i}$ for its coefficient, with
$b_i=K+J_{r_i}$, $b_0=0$ and $l_{L+1}=m+H$.
Allow the log width
$$
 w_i=\min\{\log_2 M_i,\ l_{i+1}-l_i,\ \theta(b_i-b_{i-1})\}.         \tag{5}
$$
In particular the binary spacing ends at the next selected
**start**, and the ternary spacing starts at the preceding selected
**end**. Deleting blocks only increases the two gaps.

Here is the argument of `lem_rate_separation` for these widths.
Take integer intervals of lengths $R_i\ge2$ with
$\log_2 R_i\le w_i-\varepsilon m$ and
$\sum_i\log_2 R_i\le H-\eta m$ for fixed $\varepsilon,\eta>0$.
Distinct tuples $(n_i)$ from these intervals give sums
$\sum_i c_i n_i$ with circular separation greater than $D$
modulo $Q$ for all large $m$. Otherwise keep the nonzero
differences $\Delta_i$ and renumber. Choose an integer $z_0$
representing the difference of the two sums with $|z_0|\le D$.
Using the rational representatives $c_i$ above, set
$z_j=z_0-\sum_{i\le j}c_i\Delta_i$. The last remainder has
binary valuation at least $m+H$. It is nonzero because the last
term has uniquely least ternary valuation. Indeed
$v_3(\Delta_i)<b_i-b_{i-1}$ by $0<|\Delta_i|<R_i$ and (5).
Reading backwards from $v_2(z_i)\ge l_{i+1}$ gives
$$
 l_i\le v_2(z_{i-1})=l_i+v_2(\Delta_i)<l_{i+1}-\varepsilon m.
$$
In particular $z_0,\ldots,z_L$ are all nonzero, with valuations
at two separated by at least $\varepsilon m$ (here $L$ denotes
the number left). Use coordinate forms at two and three, and
$z_0$ followed by successive differences at infinity. These are
fixed rational bases in each dimension. Since $v_3(z_i)\ge-b_i$,
the product of their absolute values is at most
$$
 D\prod_i(2^{l_i}3^{-b_i}R_i)\,
  2^{-m-H-\sum_i l_i}3^{\sum_i b_i}
 =2^{-H}\prod_i R_i\le2^{-\eta m}.
$$
Clearing denominators by $3^{b_L}$ preserves the product since
$3^{b_L}|3^{b_L}|_2|3^{b_L}|_3=1$. The integer vectors have
maximum norm at most $2^{O_C(m)}$, since $K\le Cm$, $N\le50m/27$
and all translations, even an unbounded $x_0$, have canceled.

If collisions occurred along a sequence $m\to\infty$, pass to
a fixed dimension on a subsequence. For a sufficiently small
fixed $\delta>0$ the product is at most the maximum norm to
the power $-\delta$. By the stated Subspace Theorem, which needs
no primitivity, these vectors lie in finitely many proper rational
subspaces. This forces a fixed nonzero rational relation among the
$z_i$ infinitely often. Its nonzero terms eventually have a unique
least binary valuation because the gaps grow and the coefficients
are fixed. That term cannot cancel. This proves the separation
uniformly for the given bounds.

Let $\mu$ now be the group sum law, a convolution of the block
images in (4), up to translation. If $v$ is its vector of cell
masses, then
$$
 \log_2\|v\|_2\le
 -\tfrac12\min\left(H,\sum_i\alpha_i w_i\right)+\sum_i F_i
 +O\left((L\varepsilon+\eta)m+\sqrt{\sum_i d_i^2}+L\right).         \tag{6}
$$
A zero measure needs no estimate. To see (6), smooth by $U_D$.
Each cell's mass spreads over at most $2D$ points. By
Cauchy–Schwarz on each cell and positivity of cross terms,
$\|v\|_2\le\sqrt{2D}\|\mu*U_D\|_2$. As in `prop_rate_group`,
iteration of (4) in logarithms costs $\sum_i F_i+O(L)$ plus the
expected log norm after replacing each block independently by
$c_iU_{M_i}$ with probability $\alpha_i$, deleting it otherwise.

In each retained block round $(w_i-\varepsilon m)_+$ down to a
multiple of $\log_2\beta_i$, where $\beta_i=2$ or $3$ is its base.
This gives a log length whose corresponding interval length divides
$M_i$. Split the uniform into a mixture of translates of these
shorter uniforms. The triangle inequality allows fixed translates.
The sum of retained log lengths has mean
$\sum_i\alpha_i w_i+O(L\varepsilon m+L)$ and standard deviation
$O(\sqrt{\sum_i d_i^2}+L)$ since $\log_2 M_i\le\theta d_i+1$.
Ignore singleton intervals. Stop before the first excess over
$H-\eta m$, using no blocks if the cutoff is negative.
The shortfall from the smaller of $H$
and the retained sum is at most $\eta m+\max_i\log_2 M_i$.
The minimum with $H$ is Lipschitz with constant one. At selected
log length $s$, separation makes the $2^s$ translates of $[0,D)$
disjoint, giving norm $(2^sD)^{-1/2}$ after smoothing. Additional
averaging cannot increase it. Taking expectations proves (6).
Independent omitted blocks of total mass at most one can always
be fixed and then averaged. Further restrictions within a group
can only decrease its cell masses.

## Upper bound from the final count

Use $H=B$, $b=23/50$, so $B/N\le b$. Fix a small $\epsilon>0$
and a large integer $L$, now counting block pairs per piece.
By `lem_rate_partition` every word admits a partition into a
bounded number of nearly equal pieces of length at most
$\epsilon N+1$, with sum of absolute chord deviations at most
$\epsilon N$ using one maximum per piece. Start with
$\lceil1/\epsilon\rceil$ pieces and repeatedly multiply their
number by a fixed integer $R>4/\epsilon$, always rounding the
cuts down. These partitions are nested. The length-weighted mean square
of the piece slopes increases by the mean square of their changes,
since those changes have mean zero in every old piece. This
quantity is at most one. Among the first $\lfloor4/\epsilon^2\rfloor+1$
refinements one increase is at most $\epsilon^2/4$. At that step each old
piece's maximum deviation at new boundaries is bounded by the
sum over its positions of the absolute
slope changes. These maxima sum to at most $\epsilon N/2$
by Cauchy–Schwarz. Between boundaries add at most one new
piece length per old piece, totaling at most $N/R$ plus the
bounded number of old pieces.

Split each piece into $2L$ nearly equal blocks. List all partition
sizes, piece counts, rounded-up deviation bounds and block counts
obeying the total bound up to rounding. At fixed $\epsilon,L$
there are polynomially many lists. A word may belong to more than
one. Use only lists with total count at least $pN$.
A list fixes the count at every block boundary. Each deviation
test is therefore a separate condition within a block. For a
piece of slope $t$ and deviation bound $E'$ each block satisfies
$|k-td|\le2E'$ and its own deviation is at most $2E'$ by linear
interpolation of the two endpoint errors.

Omit the first and last two blocks of each piece and alternate the
rest between two groups. Fix the omitted blocks, then sum with
their fair weights. From a retained start to the next start of
the same group, or to $N$, there are at least
two blocks in the current piece. From the previous end of that
group, or from zero, to the current end we count at least the
current block and its immediate predecessor. Thus the two
gaps in (5) are at least $2d-O(1)$ and $2\theta td-O(E'+1)$
respectively, even at the piece boundaries. The order
$2^{m+H-l_i}$ therefore suffices in (4).

Put $y=\theta t-1$ and
$A_q(t)=1+t\log_2 q+(1-t)\log_2(1-q)$. Replacing fair block mass
by mass at bias $q$ contributes a factor $2^{-d A_q(k/d)}$ when
restoring the fair weights. The following table gives the net saving
$S$ after the costs in (4) over **both** groups, and the width
$W$ in **each** group before the minimum in (6), per original
letter. The estimates below account for rounding and variation
within pieces.

| Piece range | Choice | $S$ | $W$ |
| --- | --- | --- | --- |
| $-1\le y<-1/2$ | Binary $q=1/3$ | $\log_2(4/3)-t$ | $4(1+y)/5$ |
| $-1/2\le y\le0$ | Binary $1/2\le q\le q_*$ | $A_q(t)$ | $a_q$ |
| $0\le y\le\theta-1$ | Binary $q=q_*$ or $59/100$ | $A_q(t)-a_q y$ | $a_q(1+y)$ |
| $0\le y\le\theta-1$ | Ternary $q=q_*$ | $A_{q_*}(t)$ | $h(1+y)$ |

Indeed for the binary rows at $y\le0$ the available width per
selected letter is $\min(1,2\theta t)$, and $a_{1/3}=2/5$.
For $y\ge0$ both gaps accommodate $\theta t$. For binary
replacement,
$$
 \log_2 M=d+(\theta k-d)_++O(E'+\log_2(d+1)).
$$
In particular $F$ in (4) is $a_q y d$ up to the indicated error.
For ternary replacement in this range $(d-\theta k)_+=O(E')$.
Thus errors from the count, chord, support and clipping at
an actual spacing cost
$O(E'+\log_2(d+1))$ per block, including at row boundaries.
Each group contains half the paired blocks, accounting for the
factor of two between $\alpha$ and the coefficients in $W$.

Write bars for piece-length averages, allowing mixtures of rows
within a piece. Put the translation in one group. The two low
parts modulo $D$ give carry $\kappa=0$ or $1$. A match in cell
zero pairs a label $y_1$ with $-y_1-\kappa\bmod 2^B$. For each
carry the sum of the products of the paired masses is at most
the product of the two norms by Cauchy–Schwarz. Using (6) twice,
restoring the fair weights and multiplying by $2^N$, we bound
the log count for the list by
$$
 N-N\bar S-\min(B,N\bar W)+o(m)
 \le m-N\min(\bar S,\bar S+\bar W-b)+o(m).                          \tag{7}
$$
It suffices to mix at most three assignments of one row and bias
per piece, as shown below. Round the proportions to whole pairs
of blocks in each piece, with one block in each group. This
implements the mixture on actual disjoint blocks before using
(6). Rounding and omissions cost
$O(N/L)+o(m)$ for fixed parameters. The total chord cost is
$O(L\epsilon N)+o(m)$, and the square root in (6) costs
$O(\sqrt\epsilon N)+o(m)$. To make the normalized loss arbitrarily
small, first choose $L$ large, then $\epsilon$ small, then the
spacing margins in (6) small for the resulting bounded number of
blocks. Finally take $m$ large. This order keeps all dimensions
fixed. Summing over the polynomially many lists changes the
logarithm by $o(m)$.

### Choosing rows for both entries of the minimum

For every $z\in[0,1]$ we show there is a common $\sigma\ge0$ such
that for each piece there is a row satisfying
$$
 S+z(W-b)\ge I(p)+\sigma(y+d_0).                                    \tag{8}
$$
Since $\bar y+d_0=\theta(J_N/N-p)\ge0$, this suffices. Each
piece has a compact set of choices, and a list has finitely
many pieces. The compact convex hull of attainable pairs
$(\bar S,\bar S+\bar W-b)$ must meet $[I(p),\infty)^2$.
Otherwise strict separation gives a nonnegative normal which can
be normalized to $(1-z,z)$, contradicting (8) after averaging.
For more than three points, vary their convex weights along an
affine dependence until one weight is zero. This leaves at most
three assignments after iteration. Thus (8) implies that (7) is
at most $m-NI(p)+o(m)$.

For $0\le z\le.022$ take $\sigma=\log_3(3/2)$.
Else use $\sigma=v-u'z$ from the table. Either adjoining row
works at a shared endpoint. All finite decimals in these
comparisons are exact.

| From | To | $v$ | $u'$ |
| --- | --- | --- | --- |
| .022 | .03 | .369 | .55 |
| .03 | .06 | .402 | 1.4 |
| .06 | .08 | .383 | 1.1 |
| .08 | .10 | .370 | .92 |
| .10 | .11 | .360 | .817 |
| .11 | .125 | .349 | .717 |
| .125 | .15 | .335 | .6 |
| .15 | .20 | .309 | .43 |
| .20 | .32 | .274 | .27 |
| .32 | .50 | .17 | 0 |
| .50 | .60 | .12 | 0 |
| .60 | 1 | .10 | 0 |

The range is $.1\le\sigma\le.369071$. For $y<-1/2$ the first
binary row's difference in (8) is bounded below by taking
$z=1$ and $\sigma=.1$, since $W\le.4$ and $y+d_0<0$.
Check $y=-1,-1/2$ by affinity.

For $-1/2\le y\le0$ use $q=3^\sigma/(1+3^\sigma)$, between $1/2$
and $p$. The difference in (8) becomes $G(\sigma)+z(R(\sigma)-b)$,
where
$$
 G(\sigma)=1+\theta p\sigma-\log_2(1+3^\sigma)-I(p),\qquad
 R(\sigma)=\frac1{2\cosh(\sigma\ln3)} .
$$
Initially $G=0$ and $R=6/13=b+1/650$. On each remaining
interval both functions are concave and $|R'|<1$. Indeed
$G''=-\theta\ln(3)q(1-q)$ and the sign of $R''$ is that of
$2\tanh^2(\sigma\ln3)-1$, negative since $\sigma\ln3<1/2$.
Use 32 equal subintervals of width $w$ in each remaining row. Replacing
$G,R$ by their lower chords and multiplying the latter by $z$
loses at most $u'w^2/4$ relative to interpolation of the two
endpoint differences. Indeed if a point lies a fraction $v_1$
across the interval, the discrepancy is
$-v_1(1-v_1)w(R_{\rm right}-R_{\rm left})$. The derivative bound
gives $|R_{\rm right}-R_{\rm left}|\le u'w$. After this loss
the endpoint lower bounds exceed $4\cdot10^{-6}$.

For $y\ge0$ write $a=a_{q_*}$,
$\chi=\log_3(q_* /(1-q_*))$ and
$A_{q_*}(t)=I(q_*)+\chi y$. For $z\le.6$ use the better of the two
$q_*$ rows. The ternary difference increases in $y$ since
$\chi>\sigma$. The binary difference minus the ternary one
is $z(a-h)(1+y)-ay$. Thus the two lines cross at
$y=kz/(1-kz)$ for $k=1-h/a$. Check the binary line at zero and
the ternary line at the crossing. Affinity covers the interval
between. A lower bound on $a$ decreases the crossing abscissa,
so suffices for the second check. Put
$$
 T_0=1.58496250,\quad d=1-pT_0,\quad
 U=.05004446-.029049406,\quad a_0=.43582977,\quad k_0=1-h/a_0 .
$$
Using $T_0<\theta$, $U<I(q_*)-I(p)$, $a_0<a$ and
$.48807710<\chi$, the two sufficient tests are
$$
 \begin{aligned}
 U-\sigma d+z(a_0-b)&>0,\\
 (1-k_0z)(U-\sigma d+z(h-b))+k_0 z(.48807710-\sigma+zh)&>0 .
 \end{aligned}
$$
The first is affine. The second is quadratic with positive
leading coefficient. Evaluate at the clipped vertex on each
interval, rounding the initial $\sigma$ up to $.369071$ only
for these high-slope tests. For $.6\le z\le1$ with the
last choice of $\sigma$ use the binary row
$q=.59$ and $\sigma=.1$. Its difference increases in $z$ and
$y$ because $a_q>b$ and $\log_3(q/(1-q))-.4a_q>.1$.
Already $A_q(q_*)>I(p)+.1d_0$. This proves (8) with the finite
comparisons specified below.

## Lower bound with all prefixes

Give the letters bias $p$ and prescribe $u_0=\lceil\xi m\rceil$
initial ones, where $0<\xi\le.001$. Temporarily omit their weight.
The next $m-u_0$ letters form the base. Write $a=a_p=6/13$.
Divide the remaining $B$ letters by the precisions
$$
 s_j=\left\lfloor B\,\frac{1-a^j}{1-a^7}\right\rfloor
 \quad(0\le j\le7).
$$
Each increment has length comparable to $m$ along the sequences
under consideration. For $s=s_j$, $H=s_{j+1}$ the margin satisfies
$$
 a(m-u_0+s)-H
 \ge \left(.999a-\frac{23(1-a)}{27(1-a^7)}\right)m-O(1)
 >.00033m-O(1).                                                     \tag{9}
$$
Indeed $B\le23m/27$ and
$s_{j+1}-a s_j=B(1-a)/(1-a^7)+O(1)$ for $0\le j<7$.

### Mass before a match

In each section, meaning the base or one increment, partition into
$2L'$ nearly equal blocks for a large fixed $L'$ which may depend
on the section. Use alternating groups and omit two blocks at
either end when estimating norms. Assign omitted contributions,
the constant in (2) and the initial run to group one.
Fix the block counts in completed sections. Restrict further
only within groups, retaining the original masses.

In the base require deviations from the $p$ line within each block
at most $m^{2/3}$. The mass tends to one before fixing counts.
One list of counts retains $2^{-o(m)}$ mass since the number of
lists is polynomial. For each subsequent section first require
absolute prefix deviation from its own $p$ line at most $\gamma m$
with a small fixed $\gamma>0$. The discarded probability under
fresh independent letters is at most $2^{-\beta m}$ for some
fixed $\beta>0$. Both bounds follow by summing
$2\exp(-2t^2/n)$ over lengths $n$ at threshold $t$. For instance,
the second derivative of the natural log of the moment generating
function of one centered letter is a Bernoulli variance, at most
$1/4$. Exponential Markov bounds give the stated tail.
After choosing one list of block counts, enlarge the latter
section to separate within-block bounds $2\gamma m$ from the
$p$ line. Every accepted word remains and the enlargement
factorizes. At each block boundary the section counts are still
fixed, so the whole section's prefix error is at most $3\gamma m$.

At precision $H$ let $v_i^{(H)}$ be the label masses of group $i$
using only the base and increments already completed through $s$.
For each prescribed small $\omega>0$ these measures satisfy
$$
          \sum_y v_i^{(H)}(y)^2\le2^{-H+\omega m}
          \qquad(i=1,2).                                           \tag{10}
$$
Indeed use the binary estimate (6) at bias $p$ before further
restrictions within either group. The deviations within a
completed increment give $|k-pd|\le2\gamma m$ and $E\le4\gamma m$
in (3). In the base both errors are $O(m^{2/3})$.
The ideal log width per retained block
is its length $d$ since $\theta p<1<2\theta p$, with the same
two-block spacings as in the upper bound, including at the
boundaries of completed sections. Thus the ideal width per group
before omissions is $a(m-u_0+s)$. Each completed section loses
at most $O(((L')^{-1/2}+L'\gamma)m)+o(m)$ in the norm estimate,
with $\gamma=0$ for the base, apart from the adjustable spacing
margins. This covers omitted lengths, fluctuations, count and
chord errors. Use (9), choosing $L'$ large, then $\gamma$ and
the margins small. Further deletions within one group preserve
(10) by positivity.

Write each group sum as $F_i+DY_i$ with $0\le F_i<D$. In the base
take medians of $F_i$ under the two normalized laws. If their sum
is less than $D$, retain both lower halves, including ties.
Otherwise retain both upper halves, including ties. This retains
at least one quarter of the base product mass and fixes
$\kappa=\lfloor(F_1+F_2)/D\rfloor$. All later increments are
multiples of $D$ in each group. To match at precision $s$ we need
$$
                 Y_1+Y_2+\kappa\equiv0\pmod{2^s}.                   \tag{11}
$$
Each label at precision $s$ has a unique compatible partner.

### A binary lower bound before imposing counts

The binary case of `lem_rate_reverse` states that for independent
residues $H_1,H_2,U$ modulo $2^t$, if each $H_i$ has density at
most $D_i$ relative to uniform and each bit of $U$ given lower
bits takes either value with probability at least $2/5$, then
$$
 \Pr(H_1+H_2+U=y)\ge2^{-t}(D_1D_2)^{-c'}
$$
for every $y$, with fixed $c'>0$. To see this take $X$ uniform
independent of $U$ and $Y=y-X-U$. For the densities $f,g$
of $H_1,H_2$ we have
$$
 \mathbb E f(X)g(Y)=2^t\Pr(H_1+H_2+U=y).
$$
The lower bits of $X,Y$ and those of $X,U$ determine one
another. Given them the next pair of bits of $X,Y$ has uniform
marginals, fixed borrow and every atom at least $1/5$.

For one such pair $(X',Y')$ and any nonnegative functions
$f',g'$ we have, for a common $0<\nu<1$,
$$
 \mathbb E f'(X')g'(Y')\ge
 (\mathbb E f'(X')^\nu)^{1/\nu}(\mathbb E g'(Y')^\nu)^{1/\nu}.
$$
Normalize the means to one, with a zero mean trivial. Put
$V=\operatorname{Var}(f')+\operatorname{Var}(g')$. Subtracting
$4/5$ times the uniform product law leaves mass $1/5$ with
uniform marginals after normalization. Cauchy–Schwarz on this
remainder gives a lower bound $1-V/10$ for the left side.
For any fixed $\nu<4/5$ the right side is
$1-(1-\nu)V/2+O(V^{3/2})$, so the inequality holds near the
constant pair. Away from it, the limit at $\nu=0$ on the right
is the product of the geometric means. It is strictly smaller
than the left side by full support and strict Jensen, including
the case of a zero entry by positivity of the left side.
The remaining normalized functions and pair laws form a compact
set. Take a finite cover by neighborhoods of strict inequality at
positive exponents, then use the smallest exponent by monotonicity
of power means.

Apply this inequality first to the highest bits given all lower
bits. Each resulting power mean depends only on its own lower
bits since each conditional marginal is uniform. Iterate down
to the lowest bit. As $f^\nu\ge fD_1^{\nu-1}$ and likewise for
$g$, the claimed estimate follows with $c'=1/\nu-1$.
It will be used before restricting the new section.

### Matching all seven sections

Suppose at precision $s$ the total mass of pairs satisfying (11)
is at least $2^{-s-em}$ and each group's largest label mass is
at most $2^{-s+em}$, for a small $e>0$. This holds at $s=0$
for every fixed $e>0$ and large $m$. Put $t=H-s$.

1. Discard in each group labels at precision $H$ of mass greater
   than $2^{-H+E_1m}$. By (10) their mass per group is at most
   $2^{(\omega-E_1)m}$. Using the compatible partner maximum at
   $s$, the loss on matches is at most
   $2\cdot2^{-s+(e+\omega-E_1)m}$. Next discard low labels of
   remaining mass below $2^{-s-2em}$. This costs at most
   $2\cdot2^{-s-2em}$ on matches since the partner masses sum to at
   most one. Require $E_1-\omega>3e$. Both losses are negligible.
2. Within each surviving compatible pair normalize each group
   separately. The next $t$ bits of the two labels are independent
   and each density relative to uniform is at most
   $2^{(E_1+2e)m}$. Their required sum including the new section
   is fixed by the two low labels and $\kappa$. The section
   contribution divided by $2^{m+s}$ modulo $2^t$ is its inverse
   parity residue times $3^{-K-J_{m+s}}$, by (2). The multiplier
   is fixed by the old counts. With unrestricted bias $p$ its
   digits satisfy the required $2/5$ bound by binary lifting.
   Thus success has probability at least
   $2^{-t-2c'(E_1+2e)m}$ in this pair.
3. Removing exceptional section prefixes costs at most
   $2^{-t+(E_1+2e-\beta)m}$ in this probability. Indeed, fixing
   the section and one old high label determines the other.
   Require $(1+2c')(E_1+2e)<\beta$. Sum over **all** compatible
   pairs with their remaining product masses. Choose one global
   list of new block counts, losing at most a polynomial factor
   in this sum. Enlarge to the separate block restrictions above
   and assign the contributions to the groups. Keep all previous
   separate cuts. Each new group increment is divisible by
   $2^{m+s}$, so (11) at $H$ implies (11) at $s$.
4. The largest mass in each group at $H$ is still at most
   $2^{-H+E_1m}$. At fixed new counts, convolution with the new
   independent submeasure only averages translates. The matched
   mass is at least $2^{-H-(e+2c'(E_1+2e))m-o(m)}$.
   Thus any outgoing loss larger than
   $\max\{E_1,e+2c'(E_1+2e)\}$ suffices.

Only separate restrictions are imposed on the groups before
testing (11). Conditioning their joint law on a previous success
would not justify step 2.

Choose the parameters backwards. Prescribe the final loss.
For each new section, its block number and then its prefix
tolerance are chosen to supply the already required accuracies
in all later applications of (10). This fixes its $\beta$.
Choose $E_1$ small for that $\beta$ and the outgoing loss,
then $\omega,e$ small enough for both inequalities and the
outgoing loss. This specifies the needed earlier norm accuracy
and incoming loss. Finally choose the base subdivision and
spacing margins. There are only seven steps. The tolerances can
also satisfy $\sum 3\gamma<(1-p)\xi/3$, leaving room for all
base errors so the total prefix error after the run is below
$(1-p)u_0/2$ for large $m$.

The initial run thus covers all prefix deficits. Restoring its
weight $p^{u_0}$ leaves mass at least
$2^{-B-O(\xi m)-e_{\rm final}m}$ at precision $B$ with total
count $pN+O(\xi m)$ up to rounding. A word of count $J_N$
has mass
$$
 2^{-N(1-I(p))}\left(\frac{p}{1-p}\right)^{J_N-pN}
 \le 2^{-N(1-I(p))+O(\xi m)}.
$$
The cell condition gives a different eligible index for each word,
so the lower log count is
at least $m-I(p)N-O(\xi m)-e_{\rm final}m-O(1)$.
Let the fixed losses tend to zero. Any sequence contradicting
uniformity has a subsequence in one of the three cases for
$N-m$ treated above. This proves the two count assertions.

## Size conditions

At every positive date $i\le N$ the prefix count condition gives
$3^{J_i}2^{-i}\ge 2^{-d_0 i}$. The first letter is one, so the
affine offset is positive, giving strict size excess.
Conversely, on the weak size test with $x_0\ge2^m$, every state
before $N$ is at least $2^{m-d_0N}$, whose exponent is bounded
below by $(1-50d_0/27)m>0$. Hence for $N>0$
$$
 \log_2(T^Nx/x)=\theta J_N-N+
 \sum_{\substack{0\le j<N\\ T^jx\ {\rm odd}}}
       \log_2(1+1/(3T^jx))
 =\theta J_N-N+o(1).
$$
The final weak inequality forces $J_N\ge pN$, since a shortfall
would be at least $1/5$. Both size counts lie between the two
proved counts, giving (1).

## Finite comparisons

The [evidence entry](evidence/main.py) runs
`paper/checks/check_rates.py` for the ternary input and checks
the scalar tests above in rational arithmetic.
In `stopping_times_rates_certificate`
the eleven-gap law is conditioned on the two low ternary digits.
For each unit residue modulo nine let $\nu$ be the resulting law
of the top nine digits and put $D_8=3^8$. For differences
$h\bmod 3D_8$ put $C_h=\sum_x\nu(x)\nu(x+h)$ with cyclic indices.
The chapter takes
$$
 O_h=|C_h+\omega C_{h+D_8}+\omega^2C_{h+2D_8}|,\qquad
 0\le h<D_8,\qquad \omega=\exp(2\pi i/3).
$$
The program constructs lower masses at scale $10^{24}$
using gaps through 64 and rounding down. At depth eleven the
total deficit in these units is $\Delta=174347953838$.
For each of the six residues, normalizing the lower masses to
a probability gives $D_8^{9/14}\|O\|_{14/5}<.20225$ in counting
norm. If $B_y$ is the unnormalized mass in the residue, restoring
the deficit changes the law in one-norm by at most $2\Delta/B_y$.
Autocorrelation costs at most a factor two in this error. Thus
even using $D_8$ for the scaling factor the change is at most
$4D_8\Delta/B_y<10^{-6}$. This gives the bound $.2023$ used in
the proof of the chapter's digit lemma.

For the scalar tests take $r=(x-1)/(x+1)$ for $1\le x\le3$.
The first 24 terms $2r^{2j+1}/(2j+1)$, starting at $j=0$, give
$\ln x$ from below with error at most $2r^{49}/(49(1-r^2))$.
They give $T_0<\theta<T_0+10^{-8}$,
$I(p)<.029049406$, $I(q_*)>.05004446$ and the bounds on $a,\chi$
above, using that $I$ increases and $a_q$ decreases for $q>1/2$.
To bound $3^\sigma$ use the upper endpoint of $\sigma\ln3$ in
the exponential series through degree 16, add
$2(1/2)^{17}/17!$ and round up to a multiple of $10^{-14}$.
The resulting upper bound $v$ gives lower bounds for both $G$
and $R$, since $v/(1+v^2)$ decreases for $v\ge1$.
These computations cover the 13 intervals in (8), the terminal
exponent and the margin in (9). They supply no finite test of
the uniform asymptotic or of the Subspace Theorem.
