---
name: theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof
desc: |
  Short observations of low bits have a product law in the
  limit. A pair absorption bound makes the odd counts insensitive
  to most of these observations. This gives the joint law of
  the count and the endpoint past the time predicted by size.
tags: []
sources: []
created: 2026-12-12T11:31:45Z
updated: 2026-12-12T11:31:45Z
---

# theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof

[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|..]]

***

Use the notation of the statement. All logarithms below are
binary. The labels of interest will be tests of the final
count and endpoint, or functions invariant above a cutoff.
We compare these labels by rounding the count at a fixed
number of intermediate times. Two ingredients make this
possible. There is room to read a sparse selection of low
bits almost independently, and absorption of nearby paths
makes such sparse selections suffice for arbitrary tests
of the rounded trajectory.

## 1. Absorption and parameters

We recall precisely what is needed from
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744(b1)]].
Consider two positive integral affine functions of one
integer variable, both with odd integral slopes, whose
slope ratio is $3^d$ for $d\in\mathbb Z$. Write $z_1,z_2$
for their values, $a=3^{\max(d,0)}, b'=3^{\max(-d,0)}$
and $I=b'z_1-az_2$. Thus $I$ is constant. If the variable
is uniform modulo $2^l$, the probability that the two
equalities
$$
     T^l z_1=T^l z_2,\qquad d+J_l(z_1)=J_l(z_2)
$$
do not both hold is at most
$$
 C\left(1+|d|+\sqrt{|I|/(a+b')}\right)/\sqrt l .
$$
This uses the primitive pair starting with count difference
$d$. For $d=0$ we also have the bound
$C\sqrt{(1+\log(1+|I|))/l}$. In fact an odd slope gives
uniform low bits. The parity word of length $l$ is uniform
by successive lifting, since adding $2^i$ toggles parity
at time $i$ while preserving the earlier bits. These bits
drive the pair. The two equalities together depend only
on the low word since, once the counts match as indicated,
the slopes after $l$ steps agree.

Put $D=X/q=2^K$, so $K\ge(1-\beta)N$. For now use an interval
of length comparable to $X$ with lower end at least $cX$
for a fixed $c>0$. Its upper end may be arbitrarily far away.
Write its sample in a prescribed class as $x=q(b+\phi)$,
where $b$ is integral in an interval of length comparable
to $D$ and $0\le\phi<1$.

Use an even terminal time $t_*$ with
$$
          N-\nu t_*=\delta K+o(K),\qquad 0<\delta<1 .
$$
Take $t_0$ earlier by $\epsilon K+O(1)$, with both times
even. Here $\epsilon>0$ can be arbitrarily small. Require
$\epsilon<\delta/128$ and $\nu\epsilon<(1-\delta)/2$.
In the upper bound we will choose $\delta$ close to one.
In the lower bound we use this construction only with
$q=1$. For both applications $t_0,t_*$ are comparable
to $K$. Write
$$
  P_t=q3^{t/2}/2^t,\qquad
  x(t,j)=\lfloor 3^j P_t(b+\phi)\rfloor,\quad j\in\mathbb Z.
$$
For $0\le t\le t_*$ the log scale is
$\log(P_t D)=N-\nu t\ge\delta K-o(K)$.
Use $R=\lceil K^{2/3}\rceil$. At time zero use base
exponent $d_0=0$, at each later observation time $d_t=-R$.
All observation times, including both endpoints of each
cell, are even. The final step count $p$ is unrestricted.
All nonzero observation times below are at least a positive
constant times $K$ for fixed subdivisions. In particular
$t/2+d_t$ is nonnegative at these times.

## 2. A sparse observation lemma

A cell $[t,t+l]$ of even length observes
$$
       W_{t,l}=x(t,d_t)\bmod 2^l .
$$
Use any fixed finite ordered collection of disjoint cells
(touching is allowed) inside $[0,t_0]$. Suppose lengths and
strictly positive separations are proportional to $K$, and
the total length is at most $\nu\epsilon K/32$.
The joint law of the observations is $o(1)$ in total
variation from independent fair words independent also of the
bin containing $b+\phi$ in a partition of the real line into
intervals of length $2^{(1-\delta-\nu\epsilon/4)K}$.
One may retain at the start of each connected run the
fractional part of $3^{d_t}P_t(b+\phi)$ to any partition
into $2^{o(K)}$ intervals. Use an independent uniform real
variable for each noninitial run and zero for the initial
run. The comparison concerns only the cell indices obtained
after partitioning. The partition may depend on the low
word, in which case the resulting index need not be
independent of that word.

Join touching cells into a run, reading the low bits for
the whole run from the first observation. Given its fractional
part these bits map bijectively to the individual observations.
In fact at an interior time $t+u$ the new real argument is
the original one multiplied by $3^{u/2+d_{t+u}-d_t}/2^u$,
with odd numerator. The preceding $u$ bits and fractional
part determine an additive offset. The next bits undergo an
odd permutation. For each fixed low word it suffices to
partition its fractional part at one extra point per
interior observation, since the multiplier is below one.
The resulting cells still have at most $2^{l+o(K)}$
boundaries on the circle for a run of length $l$. Thus
we need only the low bits of the joint runs and these
fractional partitions. If there is an initial run of
length $l_0$, prescribe
$b\bmod 2^{l_0}$, giving all its observations. Its law in
each complete bin is uniformly fair up to $o(1)$ by counting.
Else use $l_0=0$. Incomplete end bins have negligible mass.

For other runs indexed $i$, start $t_i$, length $l_i$,
the arguments on a unit circle are
$3^{-R}P_{t_i}(b+\phi)/2^{l_i}\bmod1$. Inside the bin and
after the initial prescription, $b$ has step $2^{l_0}$, so
the frequencies in that step are
$$
       C_i=q3^{t_i/2-R}/2^{t_i+l_i-l_0}.
$$
Take $\lambda>0$ small enough in terms of the finite collection
that $\lambda K$ is less than half every positive separation,
including the separation from zero if there is no initial run,
and $\sum_i (l_i+2\lambda K)+l_0\le \nu\epsilon K/16$.
Then for any nonzero vector $h$ with
$|h_i|\le 2^{l_i+\lambda K}$, eventually
$$
      \left\|\sum_i h_i C_i\right\|_{\mathbb R/\mathbb Z}
              >2^{-(1-\delta-\nu\epsilon/2)K}.              \tag{2}
$$
Indeed take the nearest integer $m$, omit zero terms and
multiply the terms $h_i C_i,-m$ by the largest denominator
to get an integer vector of height $2^{O(K)}$. No fixed
rational hyperplane contains such vectors infinitely often.
After clearing fixed coefficients, the latest denominator
appearing in the relation gives a strictly smallest valuation
at two, since its distance in exponent from the preceding
denominator exceeds its length plus $\lambda K$ by a positive
multiple of $K$. The term $m$ alone cannot vanish.

Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two, three and all the allowed prime divisors
of $q$. At infinity replace the coordinate of a largest
$|h_i C_i|$ by the sum of all the coordinates. Keep the
coordinate forms at the other places. Pass to a subsequence
with the same support and choice of forms. The product is at most
$$
 \frac{|\sum_i h_i C_i-m|}{\max_i|h_i C_i|}
     \max(1,|m|)\prod_i |h_i| .
$$
Indeed the common multiplier and all factors in $C_i$
cancel by the product formula.
For $m\ne0$ the ratio $|m|/\max_i |h_i C_i|$ is bounded in
terms of the dimension when (2) fails. For $m=0$ use
$C_i\ge2^{-(1-\delta-\nu\epsilon)K-l_i-o(K)}$, since
$t_i\le t_0$. The product on failure is
at most $2^{-c'K}$ for some fixed $c'>0$, since the
sum of the log bounds for $|h_i|$ is at most
$\nu\epsilon K/16$ and $l_i\le\nu\epsilon K/32$.
This is a fixed power saving in height and forces an
infinite subsequence on a fixed rational hyperplane,
a contradiction.
In one dimension the product for a nonzero integer is at least
one. This proves (2).

Add independent circle noise in each coordinate with the
Fejér density of degree $\lfloor2^{l_i+\lambda K}\rfloor-1$.
By (2) and geometric summation each nonconstant Fourier
coefficient is at most
$O(2^{l_0-\nu\epsilon K/4})$. The number of coefficients
is at most $2^{\nu\epsilon K/16}$ for large $K$. Thus the
smoothed law differs uniformly from uniform by $o(1)$.
The noise exceeds $2^{-l_i-\lambda K/2}$ in magnitude with
probability $o(1)$ by the elementary Fejér bound. The smoothed
law is within that distance of the partition boundaries
with probability $o(1)$ since there are $2^{l_i+o(K)}$ of
them. This proves the sparse observation lemma.

Without retaining the bin, the same proof works for cells
of total length at most $\delta K/32$ provided each joined
run starts by $t_*$. Its end may be later.
Use the full interval of length comparable to $2^K$ and
replace $1-\delta-\nu\epsilon/2$ by $1-\delta/2$ in (2),
and $\nu\epsilon$ by $\delta$ in the loss budgets. The
lower bound on $C_i$ now uses $1-\delta$ in place of
$1-\delta-\nu\epsilon$. This version is independent of
the choice of gap.

## 3. Integer-valued maps on cells

For $w$ a word of length $l$ read as a low binary residue, set
$$
 F_{t,l}(j)=j+J_l(3^{j-d_t}w)-l/2,\qquad w=W_{t,l},
 \tag{3}
$$
using any representative. Only $j=0$ is needed at time zero.
At other starts use (3) for $|j|\le R$ and extend by the
identity otherwise. On uniform words each new increment inside
this range has the centered binomial law by parity lifting.

Here are two comparisons with exact integer dynamics. Use
adjacent time intervals $[t,t+l]$ and $[t+l,t+l+r]$,
where $l,r$ are proportional to $K$ and $l+r<\delta K/32$.
We may also use $r$ just as a delay for reading fresh bits.
Suppose $t+l\le t_*$. Read one run of length $l+r$, which
may end after $t_*$. For a deterministic
$|j|=O(\sqrt K)$ (only zero at time zero), take $y=F_{t,l}(j)$ and
$z=x(t,j)$. Then
$$
                   y=j+J_l(z)-l/2
                  \quad\text{except with probability }o(1).
 \tag{4}
$$
Indeed $z=3^{j-d_t}x(t,d_t)+I$ where $0\le I<3^{j-d_t}$.
This offset is known given a partition of the initial
fractional part into $2^{o(K)}$ intervals. Use the no-bin
lemma over $l+r$ bits. On the ideal sample the common
slope is odd, so the displacement estimate in L13744(b1)
costs $O(\sqrt{(1+R)/l})=o(1)$ for the two counts to agree.

Choose $j'$ by rounding $y$ on a fixed grid with
$|j'-y|\le a$ on its covered range $E$, where
$a=O(\sqrt K)$. Alternatively keep $j'=j$ and let $E$ be
the whole space. Put $z'=x(t+l,j')$. Define success by
$$
   T^{l+r}z=T^r z',\qquad
   j+J_{l+r}(z)=l/2+j'+J_r(z').
$$
Then
$$
 \Pr(E,\ \text{failure})\ll
    \frac{1+A}{\sqrt r}+o(1),\qquad
 A=\begin{cases}
   a &\text{for rounding},\\
   \sqrt l &\text{for keeping }j .
 \end{cases}                                                  \tag{5}
$$
Use (4) and retain $|J_l(z)-l/2|\le K^{2/3}$, at
$o(1)$ cost by the same fair word comparison. Write
$\omega$ for the fractional part in $x(t,j)$ and $U$ for
the real offset after $l$ steps from $z$. Then
$$
 T^l z=3^{y-j}P z+U,\qquad
 x(t+l,j')=\lfloor 3^{j'-j}P (z+\omega)\rfloor,\qquad
 P=3^{l/2}2^{-l}.
$$
Conditional on the first $l$ bits of the base and the
fractional part, both are integral affine functions of the
high quotient with odd slopes, whose ratio is $3^{y-j'}$.
In fact the slopes are $3^{j-d_t+J_l(z)}$ and
$3^{l/2+j'-d_t}$. Write $A'=3^{y-j'}$ and let $\psi$
be the fractional part lost in the second floor. The
normalized intercept of Section 1 is bounded by
$$
 \frac{|T^l z-A'z'|}{1+A'}
    =\frac{|U-3^{y-j}P\omega+A'\psi|}{1+A'}\le U+1 ,
$$
since $3^{y-j}P<1$ on the retained counts. This only needs
$2^{o(K)}$ fractional cells for each low word. Indeed after
fixing the first offset $I$, the remaining floor changes
at most once on the retained counts when $|y-j'|=O(\sqrt K)$,
or when $j'=j$. Thus the next $r$ bits are fair and fresh
in the comparison law. Apply L13744(b1), using
$\mathbb E\sqrt U=O(1)$ under the fair law. Each odd
step adds $1/2$, multiplied by the product of all subsequent
slopes. Subadditivity of the square root and independence
of the parity bits give the geometric sum with ratio
$(1+\sqrt3)/(2\sqrt2)<1$.
Transfer the event of absorption of the primitive pair by
the delay, which guarantees matching exponents as well as
matching values. This event uses only the stated bits.
Expectation bounds with unbounded variables here are taken
on the ideal law before transferring the event by total variation.
For $j'=j$ the mean absolute increment on this law is
$O(\sqrt l)$, with no truncation required. This proves (5).
The comparison uses no conditioning on how an input
exponent was selected. We will sum its error over a finite
list of deterministic inputs.

We will use (4) for any deterministic $|j|\le R/2$.
The same proof applies since the displayed bound for the
displacement still holds. We next record a composition rule
which also works for **random** intermediate exponents.

## 4. Composing an interval under the fair law

Fix a short macroscopic interval of length $L<\delta K/64$
proportional to $K$, divided into a fixed number $n$ of cells
of nearly equal even lengths. Its inputs of interest form
any fixed finite list of exponents with $|j|\le R/4$.
For the first interval beginning at zero use only 0.
Under the no-bin lemma, the cell words are jointly fair and
independent up to $o(1)$. The composed maps (3) agree with
the single map (3) of length $L$ at these inputs with
probability $1-o(1)$ for fixed $n$.

To see this use the uniform $L$-bit base of the whole
interval with the independent comparison fractional part
(zero at time zero). Take an arbitrarily large positive
representative above the $L$ bits, and generate all the
later real arguments using the multipliers of Section 2.
Follow the integer trajectory of $x(t,j)$ over the interval. After $u$
steps at a cell boundary, its current exponent is
$j_u=j+J_u(x(t,j))-u/2$. With probability $1-o(1)$ at
all the boundaries, $|j_u|\le R/2$ and the real offset is
at most $K^4$, by the binomial and square-root moment bounds.
Condition on the initial fractional part and the first $u$
base bits. Test the bounds at boundary $u$ alone, which for
fixed $j$ uses only these data. We do not condition on
the bounds at later boundaries.
The actual current state differs from
$$
        3^{j_u-d_{t+u}}x(t+u,d_{t+u})
$$
by an integer of magnitude at most $K^4+1+3^{2R}$.
This follows by comparing both to the unrounded linear
formula, since $3^{J_u}2^{-u}\le1$ at every positive
retained boundary for fixed $n$. At zero use the original
rounding bound. Both have the same slope
$3^{j-d_t+J_u(x(t,j))}$ on the remaining high quotient.
Its next cell's worth of bits is uniform. Therefore
L13744(b1) gives equal counts in the next cell with
probability $1-o(1)$. Take a union of the failure events
at individual boundaries. The assertion follows by
induction and (4) on the full interval.
The argument can first use an exact comparison fractional
part. Returning to the actual law only needs the cell
observations and the whole base word. Their joint law
uses the partitions in the proof of the sparse lemma.

For any consecutive group of cells this construction thus
couples the composition under the product law with the
map of its full length under a uniform base word. In that law at positive starting times two deterministic
initial exponents $j_1,j_2$ with $|j_i|\le R/4$ give equal final exponents
over such a group of length $L'$ except with probability
$$
          O((1+|j_1-j_2|)/\sqrt{L'})+o(1).                    \tag{6}
$$
The intermediate cutoff $R/2$ above retains a margin.
Use the comparison with a single map and then L13744(b1)
for its inputs of ratio $3^{|j_1-j_2|}$ and zero intercept.
Equality after absorption is equality of the cumulative
exponents. All errors are uniform in the restricted inputs
for fixed cell subdivision. This is a marginal statement
about the cell words of that group. It requires no product
assumption between the macroscopic intervals.

## 5. Independence of macroscopic observations

Divide $[0,t_0]$ into a fixed number $m$ of nearly equal
intervals as above, with $m$ chosen independent of the
small gap $\epsilon$. Their lengths are between $c'K$
and $\delta K/128$ with fixed $c'>0$. For each take an
arbitrary test bounded by one of its single map (3)
at a fixed finite list of deterministic inputs of size
$O(\sqrt K)$. Inputs and tests may vary with $K$. Write
$F_i$ for the test in interval $i$, $Z$ for any test
bounded by one of the leading bin. Then
$$
                \mathbb E Z\prod_i F_i
                =(\mathbb E Z)\prod_i\mathbb E F_i+o(1).     \tag{7}
$$
The uniformity is for fixed bounds on list sizes and
the constant in $O(\sqrt K)$.

Subdivide each interval into $n$ cells as above. First fix
$n$ and let $K\to\infty$. Replace each $F_i$ by the test
$G_i$ using the composition of cell maps. The cost is $o(1)$
since all tests are bounded. On the abstract product law
of the $n$ words of one interval, resample the $j$th cell,
keeping all others. For each initial input, the two exponents
after that cell have expected absolute difference
$O(\sqrt{K/n})$ by binomial increments. Each is within
$R/4$ with probability $1-o(1)$ by the same bound over the
fixed number of cells. The remaining independent words
give equal outcomes by (6) except with probability at most
$O((n-j)^{-1/2})+o(1)$ when $j<n$. Charge one at the
last cell. Thus for the test of the finite list,
$$
    \sum_{j=1}^n \mathbb E_{\rm prod}|G_i-G_i^{(j)}|^2
                \le C\sqrt n+o_n(1),                          \tag{8}
$$
where the small error tends to zero with $K$ at fixed $n$
and $C$ is independent of $n$.

Decompose $G_i$ under the product law into orthogonal
components on subsets of words. To get the component on
$S$ apply the product of $I-E_j$ for $j\in S$ and $E_j$
otherwise, with $E_j$ averaging in word $j$. These commute.
The left side of (8) counts the squared norm on $S$ with
weight $2|S|$. Keeping only $|S|\le n^{3/4}$ thus gives
a test $L_i$ of norm at most one with
$$
             \|G_i-L_i\|_{2,\rm prod}
                   \le C' n^{-1/8}+o_n(1).
$$
For fixed $n$ all components are bounded uniformly in $K$
by $2^n$, even though the number of possible word values
grows. The marginal no-bin comparison therefore gives this
error bound also under the sampled integer law.

Now choose $n$ so large that every selection of up to
$2m n^{3/4}$ cells satisfies the sparse length condition
with the bin. Under the actual law,
$\mathbb E|\prod_{i<j} L_i|^2\le1+o_n(1)$ by expanding
the square and applying the observation lemma separately to
each term. The product law gives a product of squared norms,
and at fixed $n$ the total error tends to zero. Replace
$G_i$ by $L_i$ one interval at a time. Cauchy on the
earlier product and the current difference gives cost
at most $C'n^{-1/8}+o_n(1)$ at each step, since the
remaining tests are bounded by one. Expand the resulting
product. The sparse lemma with the bin factors each term.
The mean of each projection is the product-law mean of
$G_i$. Returning to $F_i$ and sending $n$ to infinity
proves (7).

## 6. Selection on a finite grid

For a test $g$ bounded by one of the final pair at a time
$p\ge t_*+r$, attach to $(t,j)$ the label
$$
 g\left(t/2+j+J_{p-t}(x(t,j)),T^{p-t}x(t,j)\right).             \tag{9}
$$
Extend $g$ by zero to any unused arguments. Use an even
delay $r$ of fixed small proportional length less than
$\delta K/128$. At success in (5) the labels at $(t,j)$
and $(t+l,j')$ coincide, since the remaining path from the
common value is identical and the adjusted counts agree.

Alternatively use the label $f(x(t,j))$, where $|f|\le1$
and $f(Tx)=f(x)$ for $x>X^\gamma$. In this application take
$\delta>\gamma/(1-\beta)$. Fix $\kappa>0$ so small that
$\gamma/(1-\beta)+2\kappa<\delta$. Require all interval
lengths, the gap and the delay to be at most $\kappa K$.
Choose $m$ large enough before fixing the meshes below.
For $j=O(\sqrt K)$ every starting value in the comparison
has log size at least $\delta K-o(K)$, and each step loses
at most one bit. Hence all compared paths in (5) stay
above the cutoff until they meet. Success again gives
equality of labels.

For any finite list of terminal exponents $j=O(\sqrt K)$,
the terminal labels depend only on the bin of Section 2
up to changing them on a set of probability $o(1)$. In
fact the relative number of bins intersecting a jump of
the terminal floor is bounded by
$$
 O\left(3^j P_{t_*}2^{(1-\delta-\nu\epsilon/4)K}\right)+o(1)
       =o(1) .
$$
This uses $3^j P_{t_*}=2^{-(1-\delta)K+o(K)}$, uniformly
for each fixed list. Every complete bin has comparable
mass. No regularity of any test is needed.

Fix any accuracy $\zeta>0$. Start with the single exponent
zero. For each of the $m$ intervals in order, prescribe
a finite grid of outputs $j=\lfloor s\sqrt K\rfloor$
covering a sufficiently large bounded range in $s$ with
sufficiently small mesh. At each step round the output of
(3) to a grid exponent, using the nearest endpoint if out
of range. When outside the range charge a failure. Given
the preceding finite grid, the new range can be chosen
so that the total failure probability over **all** preceding
inputs is at most $\zeta/m+o(1)$ by binomial tails. Then
choose the mesh so that the summed cost of (5) on retained
outputs is at most $\zeta/m+o(1)$, using a delay $r$
of fixed small proportional length, independent of the
actual following interval. A delay in (5) certifies equality
of labels at the two starts. It does not consume any of the
next interval. These choices only use $c',m,\zeta$ and
the fixed parameters. In particular they can be made
independently of $\epsilon$. By a union bound the selected
label at $t_0$ agrees with the starting label except on
probability at most $2\zeta+o(1)$. The union over deterministic
inputs avoids any conditioning on how the chosen input was reached.

For the last gap, use (5) with $j'=j$ and the same delay
$r$. Its cost per final grid point is $O(\sqrt\epsilon)+o(1)$.
Take $\epsilon$ small enough that the union cost is below
$\zeta+o(1)$. Thus the initial
label equals the terminal label at the selected exponent
except on a set of probability at most $3\zeta+o(1)$.

For fixed $q$ compare any two initial classes, using the
same meshes and times. For each list of mesh choices the
selection event is a product of indicators, one for each
interval. By (7) the expectation of the selected label is
therefore, up to $o(1)$, a sum over lists of the products
of the individual selection probabilities times the mean
of the corresponding terminal label. In these products
the individual probabilities may be evaluated on uniform
low words by Section 2 without bins. They are then
identical for both classes and the products sum to one.
The terminal label means agree up to $o(1)$ as well.
Indeed use the same $b$ except at boundedly many endpoints.
Changing the phase by less than one changes a terminal
floor at most once per integer crossed, hence on a fraction
$O(3^j P_{t_*}+1/D)=o(1)$. The tests at equal floors
coincide. The number of lists is fixed as $K\to\infty$.

The difference of the original expectations is thus at most
$12\zeta+o(1)$. Send $\zeta$ to zero. Convexity over the
second class compares the first with the unrestricted
sample. All costs are uniform in the tests. In particular,
taking the sign of the mass difference in (9) compares the
two laws in the absolute mass norm.

## 7. Upper bound and odd restriction

Take $\delta$ so close to one that $(1-\delta)/\nu<\eta/3$
and choose $t_*$ even nearest to $(N-\delta K)/\nu$. Then
$$
       t_*=(\log q)/\nu+(1-\delta)K/\nu+O(1).
$$
Choosing $r<\eta K/3$ ensures $t_*+r\le p$ in the upper
range of (1). This proves the first line. The same choice
of $\delta$ can satisfy the extra condition for the
invariance conclusion of Section 6.

For odd starts apply the first odd departure. The images
of the restricted sample form one full class modulo $3q$
on the image interval of length $3X/2$. The images of the
ordinary odd sample form the class $2\bmod3$ there.
Compare both with the unrestricted sample there at time
$p-1$, then add one to the count. One may adjoin three to
the prime set, enlarge $\beta$ slightly below one and
shrink $\eta$ to absorb constants. The same argument
applies to the invariant means by keeping
$\gamma<1-\beta$ with the enlarged $\beta$. The first
departure itself is above the cutoff.

## 8. Separation

Suppose $p\le (\log q)/\nu-\eta N$. Let $H$ be the set
of possible endpoints of the restricted sample, of size
$O(X/q)$. It suffices to show the unrestricted probability
of $H$ tends to zero. This also handles ordinary odd
inputs, whose law is bounded by a constant times that
on all inputs, and either choice of restricted support.

Along any sequence pass to a subsequence with $p/N\to w$,
where $0\le w\le \beta/\nu-\eta$. If $w=0$, at most $2^p$
starts yield any endpoint, so the probability is
$O(2^p/q)=o(1)$. Otherwise choose $0<\xi<w/2$ with
$(1-\nu)\xi<\nu\eta$. Apply the grid construction to the
**unrestricted** experiment. Thus the modulus of Sections
1 to 6 is now one and $K=N$. Take the even $t_*$ nearest
to $p-\xi N$ and a delay $r<\xi N/2$. The limiting
$\delta=1-\nu(w-\xi)$ is strictly between zero and one.

For each fixed last grid choice the largest atom of
$x(t_*,j)$ is at most $2^{-N+\nu t_*+o(N)}$ by counting
the integers giving a single floor value. At most
$|H|2^{p-t_*}$ integers lead to $H$ in the remaining steps.
Thus the probability for this grid choice, without
conditioning on its selection, is at most
$$
      2^{-\log q+\nu p+(1-\nu)\xi N+o(N)}=o(1),
$$
where $q$ again denotes the prescribed modulus. Take a
union over the fixed last grid, using (9) with the indicator
of $H$. Section 6 bounds the unrestricted probability by
$3\zeta+o(1)$. This proves the lower line after sending
$\zeta$ to zero.

To remove the lower bound on the initial interval discard
inputs below $cX$ for a fixed small $c>0$. Their proportion
in any of the samples in (1) or the invariant comparison
is $O(c+X^{\beta-1})$. The remaining interval has length
comparable to $X$. Let $c$ tend to zero. All arguments
allowed arbitrary translations of the initial interval.

## 9. Mixed progressions

It remains to compare the means of a fixed bounded $f$ with
ordinary mean $\mu$ and finitely many exceptions to invariance.
Take $c_1>0$ first. On a class modulo $2^d q\le X^\beta$
the first $d$ steps have a fixed word with $j$ odd steps.
They stay above $c_1 X^{1-\beta}$ up to the last step.
The image is a progression of step $3^j q$ at scale
$Y=3^j2^{-d}X$, with endpoints given by translating
$(c_1Y,c_2Y]$ by the real offset of the word. This offset
is at most $(3^j-1)/4$ by summing the odd-step additions,
so changing back to the unshifted interval costs at most
a bounded number of points. We have
$$
 Y/(3^j q)=X/(2^d q)\ge X^{1-\beta},\qquad
 X^{1-\beta}\le Y\le X^{1+\theta}.
$$
Thus the odd step is below a fixed power less than one of
the sample scale. Adjoin three to the finite prime set.
The invariant comparison above, after rescaling $f$ to be
bounded by one, compares this mean with the ordinary mean
on $(c_1Y,c_2Y]$, which tends to $\mu$. Constant factors
in the interval length are absorbed by slightly increasing
the power below one. The same truncation as in Section 8
handles $c_1=0$. This proves the last assertion.
