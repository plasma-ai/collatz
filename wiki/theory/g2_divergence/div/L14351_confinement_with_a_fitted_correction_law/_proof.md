---
name: theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_proof
desc: |
  Freeze the corrections in short observations. The remaining
  choices swap disjoint parity pairs. Compare signed residue
  differences at selected slots, then bound the entropy by
  repeatedly matching slots. Rounding a rotation gives long
  approximate laps.
tags: []
sources: []
created: 2026-12-23T00:47:29Z
updated: 2026-12-23T00:47:29Z
---

# theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_proof

***

Use the [statement's notation](_index.md) and binary logarithms
unless a base is shown. The only Diophantine input is the
finite-place rational Subspace Theorem in Section 3. The
construction in Section 6 is elementary.

## 1. Observations with a common correction schedule

Suppose (1) fails for fixed $R,\varepsilon$. Let both the proposed
constant and the onset tend to infinity. This gives a sequence
with $M\to\infty$, $N>M^{a+\varepsilon}$ and $D+E=o(N)$.
All little-oh estimates below refer to this sequence.

Set $s=1000$, $n=17s$. Fix $0<\lambda<1/4$ so that
$(1+\lambda)a<a+\varepsilon$. Use $n$ slots of $B$ consecutive
steps each, where
$$
 B=\left\lceil\frac{(1+\lambda)m}{s}\right\rceil,\qquad
 L=nB .
$$
At each start with $L$ steps available observe these steps
and all $L+1$ sites. Retain only starts in the band. This
loses at most $D+L=o(N)$ starts. The sum over observations
of the outside count plus the correction cost is at most
$(L+1)(D+E)$. Put $\tau=\sqrt{(D+E)/N}$. Retain observations
of cost at most $\tau m$, including the outside count. For
$\tau>0$ this discards at most $(L+1)\tau N/m=o(N)$ more.
For $\tau=0$ all costs vanish.

Write $y_j$ for each observed site at local date $j$, $c_j$
for its local correction on departure, $e_j=y_j\bmod2$ and
$J_t=\sum_{j<t}e_j$. Group observations by the outside dates
and the support of their corrections. Choosing $o(m)$ positions
in $O(m)$ places costs $o(m)$ bits by the binomial bound.
For all large $m$ no retained correction reaches its cap.
On a given support every retained schedule satisfies
$$
                    \prod_{j:c_j\ne0}p(c_j)\ge2^{-\tau m}.
$$
The products sum to one over all assignments on this support,
including for a countable alphabet. Thus there are at most
$2^{\tau m}$ distinct retained schedules. This uses the same
$p$ for the whole list, however it was selected. Refine the
groups to fix the schedule itself.

Mark a step if its correction is nonzero or either endpoint
is outside the band. At most $2\tau m$ steps are marked.
Fix $J_t$ at all slot boundaries and at both ends of every
marked step. At $h=o(m)$ given dates the nondecreasing counts
have at most $\binom{L+h}{h}=2^{o(m)}$ choices. This also
fixes the parity of every marked step.

Cut each slot into marked steps and runs of consecutive
unmarked steps. There are at most $h'=n+2\tau m=o(m)$ nonempty
runs in all. At the start $b$ of each run fix a bin of width
$\eta$ for $\log_3(y_b/M)$, where
$\log(1/\eta)=\sqrt{m/(1+h')}$. The range is bounded and
$\eta\to0$. The extra number of bits is
$O_R(h'+\sqrt{mh'})=o(m)$. The resulting groups number
$2^{o(m)}$ in total.

## 2. Disjoint choices and signed differences

Put $\alpha=\log_3 2$. Within a run starting at $b$,
$$
 \log_3(y_t/M)=\log_3(y_b/M)+J_t-J_b-\alpha(t-b)+O_R(m/M).
 \tag{2}
$$
Indeed each odd departure contributes an extra
$\log_3(1+1/(3y_j))$. The left side belongs to $[0,1+\delta]$.
Since $J_b$ is fixed, the possible $J_t$ lie in intervals of
length $1+\delta+o(1)$ whose left endpoints advance by
$\alpha$ at each step. Use a common enlargement for the bin
width and the error throughout the run.

Two integers fit only when the left endpoint modulo one is
in an arc of length $\delta+o(1)$. Such dates cannot be
consecutive, since $3<R<4$ gives
$\delta<1-\alpha<\alpha$. For each $\gamma>0$ a run of $l$
dates has at most $(\delta+\gamma)l+O_\gamma(1)$ such dates
for large $m$, uniformly in the phase. In fact $\alpha$ is
irrational by unique factorization. For each fixed nonzero
integer $k$ the exponential sum of frequency $k$ is bounded
by $2/|1-\exp(2\pi i k\alpha)|$. Cover the arcs from outside
on a fixed fine grid. Majorize the finitely many grid arcs by
continuous functions of arbitrarily small excess integral and
approximate those uniformly by trigonometric polynomials.
This gives the bound, including arc endpoints. Summing in
each slot over $o(m)$ runs, dividing by $B\asymp m$ and
then letting $\gamma$ decrease shows that slot $i$ has
$$
                    d_i\le(\delta+o(1))B                       \tag{3}
$$
interior dates at which two values of $J_t$ occur in the group.

Both neighbors of a varying count are fixed, including at run
boundaries. Since each increment is zero or one, the choice
swaps $01$ and $10$ at departures $t-1,t$. These pairs are
disjoint. Record one bit per pair, allowing the set of realized
vectors to be a proper subset of the resulting cube.

On a slot beginning at $r$, iterate $2y_{j+1}=3^{e_j}y_j+e_j+2c_j$
and reduce modulo $2^B$ with odd denominators. This gives
$$
 y_r\equiv-\sum_{j=r}^{r+B-1}2^{j-r}3^{J_r-J_{j+1}}(e_j+2c_j)
                   \pmod {2^B}.                               \tag{4}
$$
The correction terms are common since $J_{j+1}$ is fixed at
each such step. The odd departure in a swap keeps its rank
$J_{t-1}+1$. Moving it one place changes the sum by a fixed
coefficient of two-adic valuation $t-1-r$. All these valuations
are at most $B-2$ and successive ones differ by at least two.

Thus the residue difference between two members determines
their signed bit difference in the slot. If two signed vectors
differ, their first discrepancy multiplies the coefficient by
$\pm1$ or $\pm2$. Its valuation stays below $B$ and strictly
below every later contribution. Also equal signed vectors give
equal residue differences by (4).

## 3. Recovering members and differences from any thousand slots

Write $A_t=3^{J_t}2^{-t}$. On an unmarked run (2) bounds
the ratio of multipliers at any two dates in both directions
by a constant depending on $R$. Each marked step multiplies
$A_t$ by $1/2$ or $3/2$. The total number of runs and marked
steps is $o(m)$, so $\max_t|\log A_t|=o(m)$. The exact normalized
increments give
$$
 \frac{y_t}{A_t}-\sum_{j<t}\frac{c_j}{A_{j+1}}
      =y_0+\sum_{j<t}\frac{e_j}{3A_j}.                         \tag{5}
$$
The subtracted sum is common at every date. The last sum is
bounded by $L2^{o(m)}=2^{o(m)}$.

Fix any $s$ observed slots. Compare two members agreeing on
those slots, or two realized signed differences agreeing there,
choosing one pair of members to represent each difference.
For each slot start $r$ let $U_r$ be the state difference or
difference of differences, respectively. Define
$X_r=2^r3^{-J_r}U_r$, using the common boundary count.
Equation (4) gives $2^B\mid U_r$ on each observed slot.
At all slot starts (5) gives
$$
          |X_r|\le2^{m+o(m)},\qquad |X_r-X_t|\le2^{o(m)}.       \tag{6}
$$
The large corrections cancel before either estimate. Only the
initial sites need individual height bounds.

We claim that some observed $X_r$ vanishes for all sufficiently
large $m$. Suppose there is a sequence with all these coordinates
nonzero. At two and three take the coordinate forms. At infinity
take successive differences in observed order followed by the
last coordinate. Each system is linearly independent. Normalize
$|p|_p=p^{-1}$. For each observed $r$,
$$
       |X_r|_2\le2^{-r-B},\qquad
       |X_r|_3\le3^{J_r}=2^{r+o(m)} .
$$
By (6) the product of the real forms is at most $2^{m+o(m)}$.
The product at all three places is therefore at most
$2^{m-sB+o(m)}\le2^{-\lambda m+o(m)}$. Multiplying the vector
by $3^L$ clears all denominators without changing this product.
The resulting integer vector has maximum norm at most $2^{O_n(m)}$.

In each fixed dimension at least two, the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
puts nonzero integer vectors with the product at most a fixed
negative power of their maximum norm in finitely many proper
rational subspaces. The strict margin just obtained gives such
a power. On a subsequence we have a fixed nonzero rational
relation, also valid before clearing denominators.

To repeat the argument, partition the observed dates in their
order into consecutive groups, initially singletons. Represent
a group from $r$ to $t$ by $X_t$ with bounds
$$
           |X_t|_2\le2^{-t-B},\qquad |X_t|_3\le2^{r+o(m)} .
$$
Take the last group participating in the relation. There is
an earlier participant since no representative vanishes.
Solve for the last participant using the earlier ones.
The ultrametric inequality bounds its absolute value at three
by $2^{r'+o(m)}$, where $r'$ is the first date of the immediately
preceding group. The coefficients are fixed, and all earlier
groups start no later than $r'$. Merge the preceding group into
the last participant even when the preceding group has coefficient
zero. The bound at two for the representative is unchanged.

For a group of $k$ observed dates the finite-place product now
costs at most $2^{r-t-B+o(m)}\le2^{-kB+o(m)}$ since successive
observed starts are at least $B$ apart. The real estimates (6)
persist on each sublist. Thus the same margin holds at each
of finitely many eliminations, using fixed forms in each new
dimension. In dimension one the product would be below one for
a nonzero integer after clearing denominators. This contradicts
the product formula. The claim is uniform since a sequence of
failures would allow exactly this argument.

One zero and (6) imply $|U_r|\le2^{o(m)}$ at every slot start.
Fix a reference completion on the observed slots. For members
the initial integer then has only $2^{o(m)}$ choices, and the
initial integers are distinct. For differences the whole list of
integer discrepancies from the reference has $2^{o(m)}$ choices
since $n$ is fixed. Adding these to the reference residue
differences determines all signed bits by (4).

Let $S$ be the set of distinct bit vectors in the group.
Projection onto any $s$ slots has fibers of size at most
$P=2^{o(m)}$ on both $S$ and $S-S$. The latter counts signed
vectors once, irrespective of representation multiplicity.
Each vector of $S$ also occurs at most $P$ times among the
observations. We can use one such bound uniformly over groups.

## 4. Entropy of the realized choices

The following finite argument uses only the projection bounds.
For a nonempty $S\subseteq\prod_{i=1}^n\{0,1\}^{d_i}$ write
$\bar d=\sum_i d_i/n$. With $s=1000$ and the function $F$
defined below, we prove for $n\ge(j+1)s$ that
$$
 \log |S|\le L_j s\bar d+(2-2^{-j})\log P,\qquad
 L_0=1,\qquad L_{j+1}=F(L_j).                                  \tag{7}
$$
For $j=0$ project onto the $s$ smallest slots. The case
$\bar d=0$ is immediate.

We may pass to a subset, discard whole slots and remove bits
that are constant on that subset in the remaining slots. Keep
any empty slots. The two projection bounds still hold with the
same $P$. Indeed any restriction to $s$ surviving slots lifts
on these slots by filling constants for members and zeros for
differences. Each reduced completion comes from an original
completion. Also, if at least $s$ slots survive, a reduced
member has at most $P$ original lifts in the subset, by fixing
any $s$ of those slots.

For the step from $j$ to $j+1$ take $n\ge(j+2)s$. Let $X$ be
uniform on $S$ and let $Z$ be an independent uniform $k$-subset
of the slots, $k<s$. Given $Z,X_Z$ draw $Y$ independently from
the same conditional law as $X$. Put $W=Y-X$, $\beta=1-k/s$,
and use entropies in bits. Define
$$
 h_k=\frac{H(X_Z\mid Z)}{s\bar d},\qquad
 z_k=\frac{\mathbb E[\#\text{ zero bits of }W\text{ outside }Z]}
                 {(n-k)\bar d}.
$$
The denominator of $z_k$ is the expected number of outside bits.
A bit whose conditional probability of one given $Z,X_Z$ is $q$
agrees with probability $z(q)=q^2+(1-q)^2$. Thus
$1/2\le z_k\le1$. Conditional independence and the chain rule give
$$
 2\log|S|-s\bar d h_k
    =H(X,Y\mid Z)=H(W\mid Z)+H(X\mid W,Z).
$$

Given $Z$, choose $s-k$ additional slots uniformly outside $Z$,
independently of the pair. Their entries of $W$, together with
$W_Z=0$, leave at most $P$ choices for $W$. A ternary digit with
probability $z$ of zero has entropy at most
$g(z)=H_2(z)+1-z$, where $H_2$ is binary entropy. Use the
probability given $Z$ alone in this estimate. Each outside bit
has sampling probability $(s-k)/(n-k)$. Subadditivity and
concavity of $g$, averaging over all occurrences of individual
bits, give
$$
             H(W\mid Z)\le(s-k)\bar d\,g(z_k)+\log P .
$$

Fix $W,Z$ of positive probability. Each nonzero entry of $W$
fixes the corresponding bit of $X$. Delete $Z$ and those fixed
bits. The remaining $n-k\ge(j+1)s$ slots meet the induction
hypothesis. Bound the conditional entropy by log support size
using (7) for the reduced support and $\log P$ for its lifts.
The average remaining dimension per slot has expectation
$z_k\bar d$. Together these estimates give
$$
 2\log |S|\le s\bar d\,[h_k+\beta g(z_k)+L_j z_k]
                     +(4-2^{-j})\log P.                         \tag{8}
$$

For $k'>k$ extend $Z$ uniformly by $k'-k$ slots independently
of $X$ given $Z$. The union is uniform and the split is
independent of $X$. The chain rule gives $s\bar d(h_{k'}-h_k)$
as the conditional entropy of the added bits given the selected
slots and $X_Z$. Now use the individual probabilities given
$Z,X_Z$. Since $H_2''(q)\le-4/\ln 2$ in the interior,
$$
 H_2(q)\le1-\frac{z(q)-1/2}{\ln 2}.
$$
Writing $K=1.442<1/\ln 2$, the same averaging over bits gives
$$
 h_k\le k/s,\qquad
 h_{k'}\le h_k+\frac{k'-k}{s}(1+K/2-Kz_k).
$$
The first bound just counts the expected number of selected bits.

Take $k_i=625+i$ for $0\le i\le210$. Use weights $a_i=1/280$
for $i<210$ and $a_{210}=70/280$. Put $\beta_i=1-k_i/s$,
$t_i=(279-i)/1000$ for $i<210$ and $t_{210}=0$. Average (8)
with these weights. Bound each $h_{k_i}$ starting at
$h_{625}\le625/s$ and summing the preceding increment bounds.
Increment $i$ has coefficient $\sum_{l>i}a_l/s=a_it_i$.
The maximum of $g(z)+uz$ on $[0,1]$ is $\log(2+2^u)$, attained
at $z=2^u/(2+2^u)$ by differentiation. Maximizing separately
for each $i$ and dividing (8) by two yields (7) with
$$
 F(L)=\tfrac12\left[\frac{625}{1000}+
 \sum_{i=0}^{210}a_i\left\{
 t_i(1+K/2)+\beta_i\log(2+2^{(L-Kt_i)/\beta_i})\right\}\right].
 \tag{9}
$$

## 5. The coefficient and the residence bound

The [rational calculation](evidence/_index.md) gives
$$
                    F(0.7937)\le\frac{793620884129}{10^{12}}.
$$
Here are the bounds used to reproduce it. For $1\le y\le2$
set $v=(y-1)/(y+1)$. The power series and $0\le v\le1/3$ give
$$
 2\sum_{l=0}^9\frac{v^{2l+1}}{2l+1}
 \le\ln y\le 2\sum_{l=0}^9\frac{v^{2l+1}}{2l+1}+3v^{21}.
$$
At $y=2$ this gives $0.693147<\ln 2<0.693148$.
For each $u=(0.7937-Kt_i)/\beta_i$ set $x=0.693148u$.
We have $0\le x\le4$, so
$$
              2^u\le\sum_{l=0}^{20}x^l/l!+2x^{21}/21!
$$
by bounding the successive tail ratios by $4/22$.
Round the upper bound up to a multiple of $10^{-12}$, add two
and divide by a power of two into $[1,2)$. Apply the upper
logarithm bound there, divide it by $0.693147$ and restore the
integer shift. Round each expression in braces in (9) upwards
to the same mesh, then weight, sum and round the final bound
upwards.

The derivative of $F$ lies between zero and $1/2$. On
$0.7936\le L\le0.7937$ each $(L-Kt_i)/\beta_i$ is at least one
since $Kt_i+\beta_i\le1.442(0.279)+0.375<0.7936$. The derivative
of each term $\beta_i\log(2+2^{(L-Kt_i)/\beta_i})$ is then
at least $1/2$. Thus $F'(L)\ge1/4$ on that interval and
$F(0.7936)\le F(0.7937)-0.000025<0.7936$. Iterating from
$0.7936$ therefore stays below its first image after the first
step. The contraction bound gives
$$
 L_{16}=F^{16}(1)
 \le F(0.7937)-0.000025+(1-0.7936)2^{-16}<0.7936.
$$

Now $n=17s$, so (7) applies at $j=16$. Using (3), restoring
the $2^{o(m)}$ groups and allowing the original multiplicities,
we obtain
$$
 \log((1-o(1))N)\le
       \big(0.7936\,\delta(1+\lambda)+o(1)\big)m.
$$
This contradicts $N>M^{a+\varepsilon}$ by the choice of
$\lambda$, proving (1). For $R=3.01$ the integer comparison
$301^{198400}<3^{601}300^{198400}$ gives
$0.7936\log_3(301/300)<0.002404$.

## 6. Approximate laps with every error at most two

Put $\theta=\log_3(3/2)=1-\log_3 2$. Take coprime integers
$0<r<q$ with $q$ arbitrarily large and $|r/q-\theta|<1/q^2$.
Place $0,\theta,\ldots,H\theta$ modulo one in $H$ equal
intervals. Subtracting two points in the same interval gives
an approximation with error below $1/(Hd)$ at some denominator
$d\le H$. Reduce the fraction. The reduced denominators are
unbounded by irrationality, and the required bounds follow.

Follow the single cycle $j\mapsto j'=(j+r)\bmod q$ of the
indices $0,\ldots,q-1$. Set $e_j=1$ when $j+r<q$ and zero
otherwise. Define $y_j=4q\,3^{j/q}$ and choose the integer
$X_j$ of parity $e_j$ with $X_j+1$ nearest to $y_j$, taking
the larger in a tie. Then $y_j-2\le X_j\le y_j$. Consecutive
targets in increasing index order differ by at least
$4\ln 3>4$, so the $X_j$ are distinct and in $[4q-2,12q)$.

We have
$$
 y_{j'}=\frac{3^{e_j}}{2}\,3^{r/q-\theta} y_j
       =\frac{3^{e_j}}{2}y_j+O(1/q).
$$
For odd $X_j$ the shifted output $T(X_j)+1$ is
$3(X_j+1)/2$. For even $X_j$ it is $(X_j+1)/2+1/2$.
The rounding error in the shifted coordinates is at most one.
Thus $|X_{j'}-T(X_j)|$ is at most $5/2+O(1/q)$ on odd steps
and $2+O(1/q)$ on even steps. Each error is integral and hence
at most two in absolute value for large $q$.

In $b$ steps from $j$ the number of wraps is
$\lfloor(j+br)/q\rfloor$. The odd count is $b$ minus this
number, so it differs from $b\log_3 2$ by less than
$1+b/q^2<2$ for $1\le b\le q$ and $q>1$. This includes
segments crossing the closing step.
