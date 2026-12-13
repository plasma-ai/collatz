---
name: theory/models_computation/tao_power_rate/L13823_fourier_entropy_at_every_time/_proof
desc: |
  Split each progression by two and estimate the
  information in the choice of lift. Transport signed
  differences of ternary laws at fixed count. For the
  ordinary entropy keep the time of entry into a fixed
  range and the exact orbit thereafter.
tags: []
sources: []
created: 2026-12-13T05:25:29Z
updated: 2026-12-13T05:25:29Z
---

# theory/models_computation/tao_power_rate/L13823_fourier_entropy_at_every_time/_proof

[[theory/models_computation/tao_power_rate/L13823_fourier_entropy_at_every_time/_index|..]]

***

Use the notation of the statement. Parseval gives
$\sum_a p_a=1$. For orthogonal labels, each value $z$
of $Z_k$ of mass $\lambda_z>0$ contributes the squared
Fourier transform of the indicator of its fiber. This
contribution sums to $\lambda_z$ and each term is at
most $\lambda_z^2$. After division by $\lambda_z$ it
has entropy at least $\log(1/\lambda_z)$. Concavity
gives $H(p)\ge H(Z_k)$.

## 1. Splitting one progression

Write $I_s=[2^s,2^{s+1})$ for real $s$. At time $i$
after $j$ odd departures let $r=k-i\ge0$. In order on
the integers in $I_s$ with $x\equiv a\bmod 3^d$, read
the list of vectors
$$
             v_\ell=F(T^r x,j+J_r(x)),\qquad x=a+3^d\ell.
$$
For signs with possible defects through $x_0$ use $G(x)$
and $r=\infty$. Put $b=\min(r,s_+)$. For a list of length
$n>0$ define, on the probability circle,
$$
 f(\xi)=\frac1n\left\|\sum_\ell v_\ell e^{-2\pi i\ell\xi}\right\|^2,
 \qquad h(f)=-\int f\log f,\qquad E(v)=\log n+h(f).
$$
Since $\int f=1$ and $0\le f\le n$, we have
$0\le E(v)\le\log n$. Use zero on empty lists.
An integer shift of the list does not affect $E$.

For $q=2,3$ let $v_c$ denote the sublist in index
class $c\bmod q$, read on consecutive indices. We claim
$$
 \left|E(v)-q^{-1}\sum_{c\bmod q} E(v_c)\right|
                \ll\min\left(1,\frac{1+d}{\sqrt{1+b}}\right).
                                                               \tag{4}
$$
Constants for the sign case may depend on $x_0$.

Let $\lambda_c$ be the fraction in class $c$ and $f_c$
the density of a nonempty sublist. The image density
of $f$ by $\xi\mapsto q\xi$ is $U=\sum_c\lambda_c f_c$
by orthogonality over the lifts. Hence
$$
 E(v)-\sum_c\lambda_c E(v_c)
   =H(\lambda)-\log q+H(\xi\mid q\xi)+I(c,q\xi).              \tag{5}
$$
Here the third term is the conditional entropy of the
finite choice of lift for $\xi$ of density $f$. Indeed
$h(f)=h(U)-\log q+H(\xi\mid q\xi)$. The last term is the
mutual information for the joint densities $\lambda_c f_c$,
equal to $h(U)-\sum_c\lambda_c h(f_c)$. Both terms are in
$[0,\log q]$. Replacing $\lambda_c$ by $1/q$ on the left
costs $O(\log(2+n)/n)$ for $n>0$. This gives the constant
bound in (4).

We may thus assume $b$ large and $d+1\le\sqrt b$. Then
$n\gg 2^{3s/4}$. In this range $H(\lambda)-\log q=O(1/n)$.
For an index shift by a positive integer $l$, the fraction
of disagreements on the common part, measured relative
to the full length, is at most
$$
                    C\sqrt{(1+d+\log l)/b}.                  \tag{6}
$$
The first $\lfloor b/2\rfloor$ binary digits are uniform
up to total variation $O(2^{b/2}/n)$ because $3^d$ is odd.
They determine the parities bijectively since adding $2^u$
preserves the first $u$ parities and changes the state
then by $3^{J_u}$, which is odd.
Use [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1), Step 3]]
with integer translation $l3^d$. Outside the stated
error the states and counts coincide at that date.
For the sign, both paths stay above $x_0$ up to then,
by the lower bound of half the current state per step.
Thus the labels agree. With $l=1$ the same argument in
any $2^u$ consecutive terms, $1\le u\le b/8$, gives
the bound $C\min(1,\sqrt{(1+d)/u})$ using $\lfloor u/2\rfloor$
bits. The estimate on such an interval counts adjacent
pairs within the list, and incomplete intervals can be
extended to full ones.

The mutual information in (5) is $O(\alpha)$, where
$\alpha=\sqrt{(1+d)/b}$. Indeed $\ln t\le t-1$ gives
$$
 I(c,q\xi)\le\frac1{\ln 2}\sum_c\lambda_c\int(f_c-U)^2/U
       \ll\sum_{c,c'}\int(\sqrt{f_c}-\sqrt{f_{c'}})^2 ,
$$
using convexity and $U\gg f_c+f_{c'}$ with zero on the
common zero set. Align the indices in successive groups
of $q$ terms. Each pair of normalized sublists differs
in squared norm by $O(\alpha+1/n)$ by (6) for $l<q$,
including endpoints and the change in normalization.
Parseval and the reverse triangle inequality give the bound.

## 2. Information in the lift

Extend the list by zero. Write
$w_\ell=(v_\ell-v_{\ell-1})/\sqrt n$. For
$H=2^u$, $1\le u\le b/8$ integral, (6) and its local
version give
$$
 \sum_\ell\|w_\ell\|\ll\sqrt n\,\alpha,\qquad
 \sup_m\sum_{m\le\ell<m+H}\|w_\ell\|
      \ll H\beta_u/\sqrt n,\qquad
 \beta_u=\min(1,\sqrt{(1+d)/u}).
$$
The two boundary terms are absorbed. Every frequency
interval $J$ of length at most $1/H$ therefore satisfies
$$
                  \int_J\|\widehat w\|^2\ll\alpha\beta_u.      \tag{7}
$$
Modulate to move its center to zero and convolve with
the uniform measure on $H$ consecutive indices. The
multiplier has modulus at least $2/\pi$ on the centered
interval by the sine formula. The convolution has
$\ell^\infty$ norm $O(\beta_u/\sqrt n)$ and $\ell^1$
norm $O(\sqrt n\,\alpha)$. Apply Parseval.

Predict the lift nearest zero. On failure,
$\|\xi\|_{\mathbb T}\ge1/(2q)$, so
$f(\xi)\ll\|\widehat w(\xi)\|^2$ by the difference
multiplier. Over $\|q\xi\|_{\mathbb T}\le 2^{-u}$ the
mass of failures is $O(\alpha\beta_u)$ by (7), using
a bounded number of intervals.

Take $u=1,2,4,\ldots$ through the largest power of two
$u_*\le b/8$. For each except the last use the band
$2^{-2u}<\|q\xi\|_{\mathbb T}\le2^{-u}$, and for the
last take everything with $\|q\xi\|_{\mathbb T}\le2^{-u_*}$.
Each band has total mass $O(\alpha\sqrt u)$. This bound
is trivial for the last. Elsewhere on the band
$\|\xi\|_{\mathbb T}>2^{-2u}/q$. Average
$|1-e^{2\pi i l\xi}|^2$ for $1\le l\le 8q 2^{2u}$.
The geometric sum gives a lower bound of one there.
Against $f$, Parseval and (6) give an upper bound
$O(\sqrt{(1+d+u)/b})$ including the end loss $O(l/n)$.
This proves the mass estimate.

On a band of total mass $P$ with failure mass $p$,
the contribution to the lift entropy is at most
$p\log(\exp(1)(q-1)P/p)$, by a flag and concavity.
Use zero if $p=0$. Insert $P\le C\alpha\sqrt u$ and
$p\le C\alpha\beta_u$ with a common sufficiently large
constant, first increasing $P$ and then $p$.
Since $1/\sqrt u\le\beta_u\le\sqrt{(1+d)/u}$, the sum
is at most a constant times
$$
      \frac{1+d}{\sqrt b}
           \sum_{u=1,2,4,\ldots}\frac{1+\log u}{\sqrt u}.
$$
This proves (4).

## 3. The exact change of ternary classes

Use $E_{i,j}(s,d,a)$ for the list above. Splitting by
parity $e=0,1$ gives output class and log length parameter
$$
 f_e(a)=(3^e a+e)/2\bmod 3^{d+e},\qquad s'=s-1+\theta e .
$$
The inputs in that parity correspond exactly, in order,
to the integers in that class in $I_{s'}+e/2$.
The inverse is $(2y-e)/3^e$. On common sites the
labels are those at $i+1,j+e$, with possible exceptions
for the sign at small $s$ depending on $x_0$. Dropping
the interval shift changes at most two end terms. For
a list of length $n$ this costs $O(\log(2+n)/\sqrt{1+n})$
in $E$. Indeed for large $n$ the aligned normalized lists
differ by $O(n^{-1/2})$ in $\ell^2$, so the densities
differ by $O(n^{-1/2})$ in $L^1$ and are bounded by $O(n)$.
Use the modulus of continuity of $z\log z$ after division
by the upper bound, and Jensen. For bounded $n$ the
constant bound suffices.

Thus both differences
$$
 \begin{aligned}
 B_{i,j}(s,d,a)&=E_{i,j}(s,d,a)
     -\tfrac12\sum_{e=0}^1 E_{i+1,j+e}(s-1+\theta e,d+e,f_e(a)),\\
 C_{i,j}(s)&=E_{i,j}(s,0,0)-\tfrac13\sum_{a\bmod3}E_{i,j}(s,1,a)
 \end{aligned}                                                \tag{8}
$$
satisfy (4)'s bound, taking $d=0$ for $C$. For $B$ take
$i<k$ in the finite observation case.

Independently start with uniform ternary digits and
apply $z\mapsto(3^e z+e)/2$ for $i$ independent fair bits.
Let $\mu_{i,j,d}$ be the output law modulo $3^d$ weighted
by the event of $j$ ones. Its mass is
$p_{i,j}=2^{-i}\binom ij$. Write
$$
 D_{i,j,0}=p_{i,j},\qquad
 D_{i,j,d}(a)=\mu_{i,j,d}(a)
          -\tfrac13\mu_{i,j,d-1}(a\bmod3^{d-1})\quad(d>0).
$$
For $d>j$ this difference vanishes by the independent
initial trits. For every $A>0$,
$$
                 \sum_j\|D_{i,j,d}\|_1\ll_A (1+d)^{-A}        \tag{9}
$$
uniformly in $i$. To see this, read the bits from the
right and extend by fresh bits. The one-based positions
$H_l$ of successive ones have independent gaps of
probabilities $2^{-g}$ at $g\ge1$. When $H_d\le i$, the
first $d$ trits are given by
$$
             Y_d=\sum_{l=1}^d 3^{l-1}2^{-H_l}\bmod 3^d .
$$
By [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756 (E2)]]
the joint law of $H_d,Y_d$ differs by $O_A(d^{-A})$
in $\ell^1$ from the law with the last trit made uniform,
for $d\ge2$. Keep $H_d\le i$ and append the count
$j=d+\operatorname{Bin}(i-H_d,1/2)$ independently given
$H_d$. This operation contracts the discrepancy and
gives (9) simultaneously at all counts. For $d=0,1$
the trivial bounds suffice.

Put $L_{i,j}=\sum_d(1+d)\|D_{i,j,d}\|_1/p_{i,j}$ for
$0\le j\le i$. Then $\sum_j p_{i,j} L_{i,j}^2\ll1$.
Each ratio without $1+d$ is at most two, so (9) bounds
its second moment. Sum the weighted norms by the triangle
inequality in $L^2(p_{i,j})$.

## 4. Summing the changes

Set $s_{i,j}=S-i+\theta j$ and
$$
 R_i=\sum_{j,d,a}D_{i,j,d}(a) E_{i,j}(s_{i,j},d,a).
$$
The first value $R_0$ is the energy of the given list.
We have the exact identity
$$
 \begin{aligned}
 R_i-R_{i+1}
   &=\sum_{j,d,a}D_{i,j,d}(a) B_{i,j}(s_{i,j},d,a)\\
   &\quad-\tfrac12\sum_j p_{i,j} C_{i+1,j+1}(s_{i,j}-1+\theta).
 \end{aligned}                                                \tag{10}
$$
Indeed regard each coefficient as multiplying uniform
probability on one class. Their sum at each count is the
whole output measure by telescoping the uniform lifts.
The even map permutes classes at every depth, preserving
sums of zero on each group of three siblings. The odd
map sends each such difference at positive depth to a
difference one depth higher, again with sibling sums
zero. At depth zero the odd map sends uniform probability
to the class two modulo three. Expanding the latter as
uniform probability plus its depth-one difference adds
exactly $C$ to the evaluation at this class. The two
parents of a given child agree in the new height, count
and remaining time. This gives (10) by linearity, without
taking the entropy of any signed measure.

Stop at $m=\min(k,\lfloor S/\gamma\rfloor)$, using just
the second argument for signs. For $i<m$ put $t=S-\gamma i$.
On $s_{i,j}\ge t/2$ the factor in (4) for (8) at the
parent is $O((1+d)/\sqrt{1+m-i})$, since $t\ge\gamma(m-i)$.
The height and remaining time each drop by at most one
at the child, so the same estimate applies to its $C$.
Use the first moment of $L_{i,j}$. On the other counts
use the absolute constant bounds for (8), the second
moment of $L_{i,j}$, Cauchy–Schwarz and the binomial tail.
This yields
$$
       |R_i-R_{i+1}|\ll(1+m-i)^{-1/2}+\exp(-c t^2/S)
$$
for an absolute $c>0$. Summation costs $O(\sqrt S)$.

At time $m$ truncate the signed expansion at depth
$D=\lceil\sqrt S\rceil$, costing $O(1)$ by (9) since
$E\ll 1+S$. Replace each retained energy by the uniform
average of its refinements at depth $D$. Each refinement
step costs $O(1)$ by (4) for $q=3$, even with no steps
left. By (9) the total cost is $O(D)$. The coefficients
now telescope to the nonnegative measure $\mu_{m,j,D}$.
Thus
$$
 R_m\le\sum_j p_{m,j}(s_{m,j})_++O(\sqrt S)
       \le S-\gamma m+O(\sqrt S)
$$
by the mean and variance of the binomial. This also
handles the initial date $k=0$.

To sample at the $N$ frequencies, project inverse
Fourier coefficients to $I_S$, evaluate the resulting
polynomial at $a/N$ and divide by $\sqrt N$. The operator
has $L^2$ to counting $\ell^2$ norm one, with equality
on the normalized polynomial of the list. Its $L^1$ to
$\ell^1$ norm is $O(\sqrt N\log(2N))$ by summing
$\min(N,1/(2\|\xi-a/N\|_{\mathbb T}))$ over $a$ for
the Dirichlet kernel. By Riesz–Thorin, for $1<p<2$
the integral of the $p$th power of the norm increases
by a factor at most $(C\sqrt N\log(2N))^{2-p}$.
For the vector statement precompose with multiplication
by the input unit direction and postcompose with inner
product against the output unit direction, fixed for
the given input and chosen arbitrarily at zeros.
Differentiate at two from below, using equality there.
The densities are bounded for each $N$ and $z^p\log z$
extends to zero. The entropy increase is at most
$\log N+O(\log(2+S))$. The output masses are exactly
$p_a$. This gives (1) and the sign bound.

## 5. Ordinary entropy by replacement of one step

For (2) take independent fair bits with partial counts
$A_n$ and $V_n=S-n+\theta A_n$. At time $n$ with count
$j$ and height $s=S-n+\theta j$, start uniformly on $I_s$.
If $s$ is large and $r=k-n>s/4$, replace the first step
by a fair bit $e$ and a fresh uniform start in
$I_{s-1+\theta e}$. Add $e$ to the count and use the
actual continuation. The change in the final joint law
is $O_a(s^{-a})$ in total variation for every $a>0$.
Indeed use [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, proof §1]]
on $(0,2^{s+1}]$ and $(0,2^s]$ and subtract with weights
two and minus one. The available time exceeds both
coupling delays. Changes of endpoints or rounding in the
mixture proportions cost $O(2^{-s})$. The union of the
two supports has size $O(2^s)$ regardless of $k$.

Fix a large constant $L$. Stop the replacements at the
first $n$ with $V_n\le L$ or $k-n\le V_n/4$. Call these
events at the stop low and high respectively, giving
priority to low. Continue from the fresh integer at the
stop. At a high stop write $s=V_n$ and $r=k-n$. Replace
these last $r$ bits by fresh fair bits. For a word with
$b$ ones, choose the endpoint uniformly on $I_v$ in the
single class
$$
       Y_b\bmod 3^b,\qquad v=s-r+\theta b ,
$$
with $Y_b$ as in §3 for this word, and class zero at
$b=0$. The extra cost in variation is $O(2^{r-s})$.
Indeed the word fixes one residue modulo $2^r$, with
relative error $O(2^{r-s})$ in its probability. Its
images have step $3^b$ in $I_v$ translated by the
unreduced nonnegative sum defining $Y_b$. This sum is
at most $(3/2)^b$ since $H_l\ge l$. The interval contains
$2^{s-r}+O(1)$ class members. These final replacements
also have support size $O(2^s)$.

Write $Z^*$ for the resulting pair. Then
$$
             |H(Z^*)-H(Z_k)|\ll_a L^{-a}(1+\log S)           \tag{11}
$$
for $S$ sufficiently large depending on $L$. To see this,
replace one node at a time in the mixture of final laws,
combining all histories at a node $(n,j)$ before its
replacement. For a node of mass $w$ the two mixtures
can agree except on mass $\delta\ll_a w s^{-a}$, with
the disagreement supported on the union above. A flag
and the support bound cost at most $H_2(\delta)+\delta(s+C)$
bits in either conditional entropy, with $H_2$ binary
entropy.

The expected visits of the fair walk to any unit interval
are bounded absolutely. After first entry, another visit
$i$ steps later requires an increment at least $-1$,
of probability exponentially small in $i$ by negative
drift and the binomial bound. Thus total node mass per
unit interval is bounded. Through $10S$ there are at
most $O(S^2)$ nodes, so $\sum w\log(1/w)\ll1+\log S$
per interval by concavity. Beyond $10S$ the probability
of positive height is exponentially small in $n$ and
there are at most $n+1$ nodes per date. Summing the
flag and support costs over $s>L$, starting with a
sufficiently large exponent, proves (11).

## 6. Entropy on the two stopping events

At a high stop, conditional on the stopping node, the
entropy of the final state given $b$ is $v+O(1)$ in
the mean over $b$. Indeed the class contributes
$s-r+O(1)$ bits within it. The average deficit of the
class entropy from $\theta b$ is bounded absolutely.
For digit $d$ sum over $b\ge d$. The law of the first
$d$ digits with these counts is $\mu_{r,b,d}$ of §3,
since the first $d$ trits are independent of the initial
ternary integer for such counts. Each conditional digit
has entropy deficit from $\theta$ at most a constant
times its $\ell^1$ distance to uniform, by the chi-square
bound for relative entropy. Thus the mean cost for that
digit is at most $C\sum_b\|D_{r,b,d}\|_1$. Sum (9) by the
entropy chain rule. The different classes are disjoint.

Let $D$ denote the high event and $w=\Pr(D)$. On this
event the total count is $A_k$ and $V_k=v>0$ is fixed
by that count. For the final state use the support $I_v$
for an upper bound and condition also on the stopping
node for the lower bound just proved. Hence
$$
 w H(Z^*\mid D)=\mathbb E[{\bf1}_D V_k]
                    +w H(A_k\mid D)+O(1).                    \tag{12}
$$
Terms of zero mass are taken to be zero. The count term
equals $\tfrac w2\log(1+k)+O(1)$. Indeed each binomial
mass is at most $C/\sqrt{1+k}$, giving the lower bound
with a $w\log w$ loss. The conditional second moment
about $k/2$ is at most $k/(4w)$. Add independent uniform
noise on $[0,1]$ and use the Gaussian entropy maximum
for the upper bound. For $k>10S$ the event $V_k>0$ has
exponentially small probability in $k$, so we can
replace $k$ in the logarithm by $\min(k,S)$ at bounded
cost in every case.

On the low event the stop is the first time at or below
$L$, with $L-1<V_n\le L$. Continuing the auxiliary fair
bits gives $\mathbb E[{\bf1}_{D^c}(V_k)_+]=O_L(1)$,
since the independent walk after the stop has negative
drift and the expected positive part of its increments
over any duration is bounded. The actual continuation
from the fresh integer is used in $Z^*$. We claim
$$
             (1-w)H(Z^*\mid D^c)=\tfrac{1-w}2\log S+O_L(1).
                                                               \tag{13}
$$
The unrestricted first time at or below $L$ has second
moment about $(S-L)/\gamma$ bounded by $O(S)$ for
$S>2L$. It has mean $O(S)$ by the exponential tails
beyond $10S$. Apply the second moment identity for
the centered walk stopped there, first truncating and
then using the same tails, with overshoot at most one.
Each possible time $n$ fixes $j=A_n$ since the height
interval has length one and $\theta>1$. Its mass on
the low event is at most $C/\sqrt S$ by the binomial
bound and $n\ge S-L$. These estimates give (13) for
the time by the same entropy argument as in (12).

For the pair, also specifying the fresh integer
$y<2^{L+1}$ gives the upper bound. Conversely, for each
fixed $y$ a pair arises from boundedly many low times.
If its orbit has no repeat then the endpoint determines
$k-n$. Otherwise all repetitions are on its one cycle.
Write $m,b$ for the length and odd count of that cycle.
For the same endpoint two different times must differ
by $q m$, and for the same total count the corresponding
stopping counts must differ by $q b$ in the same direction.
Their heights thus differ in magnitude by $|q|(m-\theta b)$.
Here $m-\theta b>0$ by the strictly positive additive term
on the cycle. Both heights are in a unit interval. This
bounds the multiplicity for that $y$. Take the maximum
over the finitely many $y$, allowing dependence on $L$.
This proves (13) without requiring an effective bound
on the cycles. When the low event has positive mass,
$k\ge S-L$, so we may again use $\log(1+\min(k,S))$.

The entropy cost of the two events is at most one.
Combine (11)–(13), divide the error by $\log S$ and let
first $S$ and then $L$ tend to infinity. This gives (2).

## 7. The nonzero frequencies

Let $\rho$ be the density of visits to one. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] it exists, and the state at the first
minimum of $2^{i/128} T^i x$ has a tight law also on
$[N,2N)$ by subtraction. This date is at most $128(S+1)$.
On each fixed finite set of minimum states the additional
time needed by all visitors is bounded. Thus at
$k=\lceil130 S\rceil$ the probability of being at one
or two tends to $\rho$. By [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]] we have
$\rho>0$, and a single exception would give $\rho<1$,
since an odd return gives an odd exceptional target
prime to three, with positive lower density of visitors.

For the sign in (3), $1-p_0$ tends to $4\rho(1-\rho)$.
By (1) the total of all masses below the threshold in
(3) is at most $H(p)/(\sqrt S\log S)=o(1)$. Hence (3)
is equivalent to $\rho=1$, proving the criterion.
