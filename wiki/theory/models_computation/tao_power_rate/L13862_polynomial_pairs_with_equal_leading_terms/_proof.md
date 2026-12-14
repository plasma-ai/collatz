---
name: theory/models_computation/tao_power_rate/L13862_polynomial_pairs_with_equal_leading_terms/_proof
desc: |
  Read two words at each early date. If the leading
  frequencies cancel, use the polynomial difference.
  Across a short gap keep the two count corrections
  fixed. After the gap both paths can use the same
  floors, each with its own count correction.
tags: []
sources: []
created: 2026-12-14T08:49:05Z
updated: 2026-12-14T08:49:05Z
---

# theory/models_computation/tao_power_rate/L13862_polynomial_pairs_with_equal_leading_terms/_proof

[[theory/models_computation/tao_power_rate/L13862_polynomial_pairs_with_equal_leading_terms/_index|..]]

***

Use the notation of the statement. Write $(Z_1,Z_2)$
for either $(P(n),Q(n))$ or $(X,X+V)$. We adapt
[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof|L13861 §§1–7]]
to these two samples. In both, $|Z_2-Z_1|\ll W^m$.
We read separate words up to a little before
$mK/\gamma$. A little after that date the difference
changes each floor at a given exponent by at most
one. We use
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1)]]
to absorb that change.

## 1. Dates and words

Round the following dates to even integers, rounding
$s$ up. Take small positive constants satisfying
$$
 \sigma<1/4,\qquad \gamma\mu<1/4,\qquad
 0<\gamma\epsilon<\delta<\gamma\mu/10 .
$$
Set
$$
 \begin{aligned}
 s&=\sigma K+O(1),&
 s_\pm&=(m/\gamma\pm\mu)K+O(1),\\
 t_*&=(d-\delta)K/\gamma+O(1),&
 t_0&=t_*-\epsilon K+O(1).
 \end{aligned}
$$
Thus $s<s_-<s_+<t_0<t_*$ for large $K$.
Retain the bin of $n$ or $u$ in one partition
into intervals of length $W^\ell$, cut at the
two outer endpoints, where
$\ell=1-\delta-\gamma\epsilon/4$. In particular
$$
                    1-\ell<\gamma\mu/8 .
$$
The order of choices will matter. We fix the early
grids before $\mu$ and the late grids before $\epsilon$.

For an even date $v$ and an integer $j$ write
$$
 \begin{aligned}
 R&=\lceil K^{2/3}\rceil,\qquad
 x_Z(v,j)=\lfloor 3^{v/2+j}2^{-v} Z\rfloor,\\
 w_Z(v,l)&=x_Z(v,-R)\bmod 2^l .
 \end{aligned}
$$
A cell $[v,v+l)$ with even endpoints reads the
$l$-bit word $w_Z(v,l)$. In $[s,s_-)$ use cells
for both $Z_1,Z_2$ on identical subdivisions.
In $[s_+,t_0)$ use cells only for $Z_1$.

## 2. A sparse selection with the bin

Select cells on these subdivisions. At each selected
early location include both words, then join touching
cells into runs. The early runs now have identical
dates on the two inputs. Fix the subdivision, with
lengths and positive gaps proportional to $K$. Put
$$
 \Delta=\min(\ell,\gamma\epsilon,\gamma\sigma)/200,
 \qquad 0<c<2^{-d-15}\Delta .
$$
Suppose the total selected length, counting both
copies of every early run, is at most $cK$.

We claim that in each sample the selected words are
within $o(1)$ in total variation of independent fair
words independent of the retained bin, which keeps
its actual law. We can use the fractional partitions
of L13861 §1 at the start of each run. In that
comparison take a separate independent uniform
fraction for each copy of a run before partitioning.

Index runs by location $s_i$ and length $l_i$. For
the two circle coordinates at an early run, and the
single one at a late run, the arguments are $C_i Z$
modulo one, where
$$
 C_i=3^{s_i/2-R}2^{-s_i-l_i},\qquad
 \alpha=\sum_i h_i C_i,\qquad \beta=\sum_i k_i C_i .
$$
Take a nonzero integer frequency vector $(h,k)$,
setting $k_i=0$ at late locations. Use
$|h_i|,|k_i|\le 2^{l_i+\lambda K}$. Choose $\lambda>0$
so small that $2\lambda K$ is below half every
positive gap and the sum of $2\lambda K$ over
all copies is at most $cK/2$. This allows even
$|h_i+k_i|\le 2^{l_i+2\lambda K}$ for large $K$.
There are at most $W^{2c}$ frequency vectors.

Let $B$ be any complex weight of modulus at most one
constant on each bin. Write $e(z)=\exp(2\pi i z)$.
We show in both samples that
$$
         |\mathbb E B e(\alpha Z_1+\beta Z_2)|
                         \ll W^{-\Delta/2^d}.                \tag{3}
$$

**Some $h_i+k_i$ is nonzero.** Use L13861 §2
on this combined list with degree $D=d$,
$U=d-\delta-\gamma\epsilon$ and
$\omega=\gamma\epsilon$. Indeed
$\gamma s_i\le UK+O(1)$ and
$U=d-1+\ell-3\omega/4$. Thus
$$
 W^{-d+1-\ell+10\Delta}<|\alpha+\beta|<W^{-50\Delta}.
$$
In the discrete sample the phase is
$$
           (\alpha+\beta)P(n)+\beta(Q-P)(n).
$$
Only the first term enters the leading coefficient.
L13861 §3 gives (3) with arbitrary lower coefficients.
In the other sample condition on $V$. The term
$\beta V$ is constant. Removing the floor from
$(\alpha+\beta)X$ costs $O(|\alpha+\beta|)$, and
integration over the bins as in that section gives (3).

**Every $h_i+k_i$ vanishes.** No late frequencies
remain and $k$ is nonzero. Now use L13861 §2 at
$D=m$, $U=m-\gamma\mu$, $\omega=\gamma\mu$.
The last start is at most $s_-$, and
$U\le m-1+\ell-3\omega/4$ by §1. This gives
$$
 W^{-50\Delta}>|\beta|>W^{-m+\gamma\mu/2}
                           >W^{-m+1-\ell+10\Delta}.
$$
The discrete phase is $\beta(Q-P)(n)$. Apply
L13861 §3 at degree $m$ with the fixed nonzero
leading coefficient of $Q-P$ of either sign.
At $m=1$ geometric summation over the bins costs
$O(W^{-\ell}/|\beta|)$ in the mean. In the other
sample the phase is just $\beta V$. Independence
and geometric summation give a bound
$O(W^{-m}/|\beta|)=O(W^{-\gamma\mu/2})$. This
uses only that the allowed integers form an interval
of size comparable to $W^m$.

In both uses of separation the dimension is fixed.
The product estimate in the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
uses the places infinity, two and three. Combining
the two early coefficients costs at most one bit
per location. In a fixed rational relation on the
nonzero terms the latest participating denominator
still gives the uniquely smallest valuation at two.
Its loss in valuation is at most $l_i+2\lambda K+O(1)$,
less than the difference of denominator exponents.

Taking the supremum over $B$ in (3) sums absolute
Fourier errors over bins, with their probability
weights. The sum over frequencies tends to zero
since $2c<\Delta/2^d$. As in L13861 §3 smooth each
coordinate by a Fejér kernel of order
$\lfloor 2^{l_i+\lambda K}\rfloor$. This gives the
product comparison in first norm. The noise exceeds
$2^{-l_i-\lambda K/2}$ with probability $o(1)$, and
the smoothed point lies within that distance of the
$2^{l_i+o(K)}$ partition boundaries with probability
$o(1)$. Thus the comparison holds for the unsmoothed
readings. For a fixed fraction the passage from the
run word to its cell words is triangular with odd
slopes by L13861 §1. This gives independent fair
cell words and we may drop the extra early readings.
The assertion concerns each sparse selection.

## 3. Marginal comparisons and the first omission

Fix an accuracy $\zeta>0$. For $t\ge dK/\gamma$
attach to each grid input $(v,j)$ the exact label
$$
 \mathcal A_Z(v,j)=
 \left(v/2+j+J_{t-v}(x_Z(v,j)),\ T^{t-v}x_Z(v,j)\right).
                                                               \tag{4}
$$
We use $0\le v\le t_*$ and $j=O(\sqrt K)$.
All the floors are positive for large $K$, since
$Z\asymp W^d$ and $2^{-\gamma t_*}Z\asymp W^\delta$.
In particular $\mathcal A_Z(0,0)=L_t(Z)$. Agreement
in state and cumulative count at any date through $t$
implies equality of the two resulting labels.

Take an even delay $r_0=K/8+O(1)$. We start both
grids at exponent zero at $s$. By L13861 §4 we may
choose $\sigma$ small enough that for either sample
$$
 \Pr\{\mathcal A_Z(s,0)\ne L_t(Z)
              \text{ for some } Z=Z_1,Z_2\}\le\zeta+o(1).
$$
Indeed the comparison at $s+r_0<s_-$ uses only
$s+r_0<K/2$ low bits. Once the counts agree, adding
a multiple of $2^{s+r_0}$ to the start changes both
states at that date by the same amount. Under fair
bits the failure probability is
$O((1+\sqrt s)/\sqrt{r_0})+o(1)$. For $P(n),Q(n)$
use (4) of L13861 with the exceptional mass chosen
small first and the larger of the two density bounds.
Both $X$ and $X+V$ have point masses $O(W^{-d})$
on a range of size $O(W^d)$, by the derivative bound
for $P$ and independence of $V$. Their low bits at
this length have bounded density relative to fair bits.
These are separate comparisons before any selection.

For each of $Z_1,Z_2$ we can use the single run
estimate without a bin from L13861 §§1–3 up to
length $c_e K$, for starts between $s$ and $s_+$.
Here $c_e>0$ can be fixed independently of
$\mu,\delta,\epsilon$. In fact
$\gamma s_+\le (d-1/2)K+O(1)$, so use the version
there with $\delta$ set to $1/2$. For $X+V$ condition
on $V$ in the continuous estimate, which changes
the phase by a constant. For $Z_1$ alone up to
start date $t_*$ use an allowance $c_l K$ depending
on $\delta$ but independent of $\epsilon$. In each
case the run may extend past the last start date.

Apply L13861 §5 to these single runs.
On an interval $[v,v+l)$ take the map
$$
 j\longmapsto j+J_l(3^{j+R}w_Z(v,l))-l/2                    \tag{5}
$$
for $|j|\le R$, using a positive representative
of the word and the identity outside this range.
Fix an incoming $j=O(\sqrt K)$. The increment in
(5) has the centered binomial law up to $o(1)$.
Round the output on a finite grid to within $z$
on its covered range, with result $j'$. Suppose
$l$ and the delay $r$ are proportional to $K$,
$l+r$ is within the applicable allowance,
$v+l\le t_*$ and $v+l+r\le t$. By (7) of L13861,
the probability that the output is covered and
the labels in (4) at $(v,j)$ and $(v+l,j')$ differ
is at most
$$
                     O((1+z)/\sqrt r)+o(1).                  \tag{6}
$$
For keeping $j'=j$ unconditionally one can take
$z=\sqrt l$. These estimates need just the one
run at $v$ of length $l+r$ with its fractional
partition, so apply to every marginal above.
The delay certifies equality of labels. It may
overlap subsequent intervals.

## 4. Keeping the exponents across the middle gap

Choose an even $r$ with $r/K$ a fixed positive
fraction up to rounding, below both $c_e/4$ and
$1/(4\gamma)$. Thus $s_+ + r<t_*$ for all the allowed
parameters. Divide $[s,s_-)$ into a fixed number of
nearly equal intervals of even lengths below $c_e K/4$.
Their lengths have a positive proportional lower
bound uniform for small $\mu$.

Use the grids of L13861 §7. For each interval
choose finitely many outputs $\lfloor q\sqrt K\rfloor$
with $q$ on a bounded real grid. Round to a nearest
output, resolving ties the same way in both samples.
First choose the range large enough by the binomial
tails in (5). Then choose the mesh small enough
for (6), with
$z$ at most the mesh times $\sqrt K$ plus one.
Sum both costs over all deterministic inputs from
the preceding grid and both coordinates. Choose
the grids in time order so that the total cost
over the intervals is at most $\zeta+o(1)$ in
each sample. Count outputs of (5) outside the
range as failures even though we round them. The
same choices work for both samples and can be made
before fixing $\mu$. The bounds on the lengths,
the number of intervals and $r/K$ suffice for
the choices. The $o(1)$ terms need only tend to
zero at each fixed $\mu$.

Keep each exponent unchanged from $s_-$ to $s_+$.
For each possible input this costs
$$
               O(\sqrt{\mu K/r})+o(1)
$$
by (6). Choose $\mu$ now so that $s_+-s_-+r<c_e K$
and the sum over both last grids costs at most
$\zeta+o(1)$. No estimate here conditions on which
input was selected.

At $s_+$ replace $\mathcal A_{Z_2}(s_+,j)$ by
$\mathcal A_{Z_1}(s_+,j)$ at the **second** exponent
$j$. For each such deterministic grid value the
two real arguments of the floors differ by at most
$$
         3^j 2^{-\gamma s_+}|Z_2-Z_1|
                     \ll 3^j W^{-\gamma\mu}=o(1).
$$
Thus the floors differ by $0,1$ or $-1$. To cover
the nonzero cases put $A=3^{j+R}$ and let $\phi$
be the fractional part of $3^{s_+/2-R}2^{-s_+}Z_1$.
Then
$$
 x_{Z_1}(s_+,j)\equiv
       A w_{Z_1}(s_+,r)+\lfloor A\phi\rfloor\pmod {2^r}.
$$
Partition the fraction into $A=2^{o(K)}$ equal pieces.
The single run estimate gives a uniform residue up
to $o(1)$ in total variation, since $A$ is odd and
the comparison word is uniform given the piece.

For each fixed sign compare this floor and its
translate by that sign. Failure to agree in count
and state after $r$ more steps depends only on the
residue, by cancellation of slopes when counts agree.
By L13744 (b1) at displacement one its probability
is $O(r^{-1/2})+o(1)$. Take the union over both
signs and all grid inputs before using the actual
difference. This gives the replacement at cost $o(1)$.
It leaves two possibly different exponents for the
family of floors based on $Z_1$.

## 5. Common words and terminal floors

Now fix $\delta$. Take a new even delay $r'$ of
fixed positive proportional length below $c_l K/4$
and $\delta K/(2\gamma)$. In particular $t_*+r'\le t$.
Divide $[s_+,t_0)$ into a fixed number of nearly
equal intervals of even lengths below $c_l K/4$,
bounded below by a positive multiple of $K$ uniformly
for small $\epsilon$. In each interval use (5) with
the same word from $Z_1$ at both incoming exponents.
Round both outputs. Starting with the two grids
carried across the gap, choose the ranges and meshes
successively as in §4, charging at most $\zeta+o(1)$
over all intervals by (6) with delay $r'$.

Keep the two last exponents unchanged from $t_0$
to $t_*$. Take $\epsilon$ small enough now that
$t_*-t_0+r'<c_l K$ and the cost
$O(\sqrt{\epsilon K/r'})+o(1)$ from (6) summed over
the final grids is at most $\zeta+o(1)$. By transitivity
of label equality, except on probability at most
$5\zeta+o(1)$ the pair being tested is
$$
       \big(\mathcal A_{Z_1}(t_*,j_1),
                   \mathcal A_{Z_1}(t_*,j_2)\big),            \tag{7}
$$
where $j_1,j_2$ are the selected final exponents.

For every deterministic final choice the pair in (7)
is given by the same function of the bin in both
samples, apart from probability $o(1)$. Indeed for
each final $j$ the real function
$$
                y\longmapsto 3^j2^{-\gamma t_*}P(y)
$$
has range of length $O(W^{\delta+o(1)})$, with
derivative between $W^{\delta-1-o(1)}$ and
$W^{\delta-1+o(1)}$ on the interval. Taking the
inner floor in $X$ reduces the real value by at
most $W^{-d+\delta+o(1)}$. By the derivative lower
bound this can move a crossing by at most
$W^{1-d+o(1)}$. Mark the end bins and all bins
containing integer crossings. Outside these bins
and their neighbors the output floor is constant
on each bin and agrees in both samples. The discarded
bins cost
$O(W^{\delta+\ell-1+o(1)})=o(1)$ since each has
mass $O(W^{\ell-1})$. The bin laws themselves are
within $o(1)$ in total variation by counting integers
in each bin. This proves the assertion because the
two terminal floors and their carried counts determine
the entire pair in (7) for any remaining time.

## 6. Joint selection and the final test

Fix one history of grid choices for both paths.
Its event is a product of indicators, one for each
input on each early interval, and one for each late
interval testing both inputs together. Each indicator
tests the map (5) at a fixed list of at most two
deterministic exponents. The gaps require no tests.
We show that for these indicators $F_1,\ldots,F_M$
and any bin test $B$ of modulus at most one,
$$
       \mathbb E B\prod_{i=1}^M F_i
        =(\mathbb E B)\prod_{i=1}^M\mathbb E_{\rm fair}F_i
                                   +o(1).                    \tag{8}
$$
Here each fair expectation uses one uniform word
for the entire interval of that indicator, shared
between the two inputs of a late test.

We detail the projection of L13861 §6 in this setting.
Subdivide each interval into $N$ nearly equal cells
with even endpoints, using identical boundaries on
the two early copies. Let $o_N(1)$ tend to zero as
$K\to\infty$ at fixed $N$. Replace each map by the
composition of its cell maps and call the new test
$G_i$. For each interval separately the estimate
without a bin applies to the whole run, including
the word of the interval and its cell words. By the
composition comparison the cost is $o_N(1)$ per
test. This comparison also gives
$\mathbb E_{\rm prod}G_i=\mathbb E_{\rm fair}F_i+o_N(1)$
under the law of independent fair cell words.

On this product law resample just cell $h$, writing
$G_i^{(h)}$ for the resulting test. For a late test
use the same redraw at both inputs. For either input
the mean absolute change of exponent at that cell
is $O(\sqrt{K/N})$. Both the original and redrawn
exponents lie within $R/4$ except on probability
$o_N(1)$ by the binomial increments. For $h<N$
the remaining words are independent of these
exponents and have length $L\gg(N-h)K/N$ in total.
By (9) of L13861 the chance that the two outputs
for this input differ is at most
$$
  O((1+\sqrt{K/N})/\sqrt L)+o_N(1)
       = O((N-h)^{-1/2})+o_N(1).
$$
Charge one at $h=N$. A late test can change only
if one of its two outputs changes.
Thus for every test
$$
        \sum_{h=1}^N
        \mathbb E_{\rm prod}|G_i-G_i^{(h)}|^2
                                \ll \sqrt N+o_N(1).
$$
Project onto the orthogonal components supported
on at most $N^{3/4}$ cells, calling the result $H_i$.
The sum weights the squared norm of each component
by twice its support size. Consequently
$$
 \|H_i\|_{2,\rm prod}\le1,\qquad
 \|G_i-H_i\|_{2,\rm prod}\ll N^{-1/8}+o_N(1).
$$
Each component is bounded by $2^N$ by expanding
the differences from averaging over individual cells.
Thus the error bound also holds in second norm on
the actual sample by the single interval comparison.

In expanding a product of projections or the square
of a partial product, each term uses at most
$2M N^{3/4}$ cells. Including both early copies
where needed costs at most twice this length.
The total length in a term is $O_M(KN^{-1/4})$
for large $K$ at fixed $N$. Choose $N$ sufficiently
large after all the grids and $\epsilon$ so this
fits §2. The number and bounds of the terms are
fixed as $K\to\infty$. The sparse comparison gives
$$
 \mathbb E\left|\prod_{i<j} H_i\right|^2
     =\prod_{i<j}\|H_i\|_{2,\rm prod}^2+o_N(1)
     \le 1+o_N(1),
$$
since distinct tests use disjoint sets of words
in the product law, even at coincident early dates.
Replace $G_j$ by $H_j$ in order. Cauchy–Schwarz
on the preceding product and the current difference
costs $O(N^{-1/8})+o_N(1)$ each time. In the full
projected product with $B$, §2 again factors every
term. Each projection preserves the product mean.
This proves (8) by taking $K\to\infty$ first and
then $N\to\infty$.

For any event in the two labels, use its indicator
on (7) at the fixed history as the bin test, with
the exceptional bins treated as in §5. Both samples
have the same fair expectations in (8) and their
bin means agree up to $o(1)$. Sum over the fixed
finite list of histories. This compares the selected
labels without ever conditioning on a selection.
Restoring the original labels costs at most
$10\zeta+o(1)$ in the difference of probabilities.
The bound holds uniformly in the event and in $t$.
Let $\zeta$ tend to zero to prove (1).

Apply $f$ to the first terminal state and $g$ to
the second. Invariance gives exactly the marks at
the two starts. Taking the image of both laws under
this map cannot increase total variation, giving (2).
