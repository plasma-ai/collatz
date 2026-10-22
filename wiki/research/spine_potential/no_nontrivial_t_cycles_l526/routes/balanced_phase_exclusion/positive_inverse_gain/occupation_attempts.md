---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/occupation_attempts
desc: |
  Complete Green occupation retains its terminal weight. Time-charged
  first descents and a full ternary digit potential fail at explicit
  positive integer paths. A polynomially bounded potential passing
  every such test would still have to prove a logarithmic
  stopping-time bound.
tags: []
sources: []
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/occupation_attempts

***

This page develops the occupation alternatives in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|strict
inverse sketch]]. The whole target is L526. The sufficient estimate
being attempted is $T_u^m1(n)\le C(n)e^{-dm}$ for a common
$d>u/600000$, retaining every positive odd root and every depth.
All calculations and obstructions here are Plasma AI author work
at tier 0. They do not prove or refute that estimate.

## The complete occupation quantity

For $s>1$, $r>1$, $u=rs$ and $W=V_s^r$, let
$B(n,z)=T_u(n,z)W(z)/W(n)$ and $\theta(n)=\sum_z B(n,z)$.
[[theory/g0_cycles/L904_powered_green_transient_obstruction/_index|L904]]
proves that these rows converge. Normalize a nonzero row by
$P(n,z)=B(n,z)/\theta(n)$; a zero row is killed. Then exactly

\[
 T_u^m1(n)=W(n)\mathbb E_n\left[
       \frac{\prod_{i=0}^{m-1}\theta(X_i)}{W(X_m)}\right]. \tag{1}
\]

An occupation argument has to bound this entire expression, including
its terminal denominator. The identity alone neither proves the
estimate nor rules out a method for proving it.
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]]
shows the necessary ancestor growth such a method would establish.
It does not make occupation methods unavailable.

The stronger local supplier has a separate consequence:
[[theory/g0_cycles/L936_uniform_green_branch_convergence/_index|L936]]
shows that a uniform branch gap off a finite set would exclude
divergent orbits as well. That consequence belongs to the uniform
supplier, not to (1) with arbitrary root constants.

## Attempt: sum the entropy of the actual Green source law

There is a direct probability representation for (1) that keeps its
terminal factor. At a nonperiodic root $n$, assign to each source $z$
that reaches $n$ the probability

\[
 p_n(z)=\frac{(3^{\tau_n(z)}/2^{A(z)})^s}{V_s(n)}.
\]

The source $n$ itself supplies the empty path. L902's unique-visit
identity makes these probabilities sum to one. On the inverse tree,
continue along a branch with probability
$b_a(x)=(3/2^a)^sV_s(R_a(x))/V_s(x)$, or stop at $x$ with
probability $1/V_s(x)$. The probability of the complete stopped path
is exactly $p_n(z)$, since all Green factors telescope. In particular,

\[
 \frac{T_{rs}^m1(n)}{V_s(n)^r}
 =\sum_{\tau_n(z)=m}p_n(z)^r.                            \tag{10}
\]

Thus the required occupation estimate is an exponential bound on
the power sum in each exact depth layer of this actual source law.
Neither the normalization by $\theta$ nor the terminal denominator
has disappeared.

One possible next step was to obtain that layer bound from a finite
source entropy. This entropy is indeed finite. The literal telescope
gives $p_n(z)\le(n^s/V_s(n))z^{-s}$, and therefore
$\sum_z p_n(z)\ln z<\infty$. Comparison with the normalized
Dirichlet law $q_z=z^{-s}/Z_s$ gives

\[
 H(p_n)\le\ln Z_s+s\sum_z p_n(z)\ln z<\infty.
\]

But finite entropy and this source envelope do not give exponential
depth decay. For an explicit auxiliary probability model, put mass
$p_j=3\cdot4^{-j}$ at distinct odd labels $z_j=2^j+1$ and assign
them depths $j^2$, for $j\ge1$. The masses sum to one, their entropy
is finite, and
$p_j\le(27/4)z_j^{-2}\le(27/4)z_j^{-s}$ for every $1<s\le2$.
Yet the power mass at depth $j^2$ is $3^r4^{-rj}$, exceeding
$Ce^{-dj^2}$ eventually for every finite $C$ and every $d>0$.

This model refutes only the proposed inference from atomicity,
finite entropy and a Dirichlet envelope. It is not a Collatz path
or an integer counterexample. At a periodic root the actual atoms
must instead retain the visit number; their later-return geometric
factor again requires the cycle renewal condition.

**Post-mortem.** The source law was the correct complete law, but
the attempted entropy implication contained no relation between an
integer's label and its exact arrival depth. The model isolates
that missing implication. In the actual problem that relation is
precisely what (AL) or a successful weighted occupation argument
must prove. The next tests below attempt to supply time credit
through records and arithmetic digit structure.

## Attempt: average the complete Green law

The possible chain was: control the full terminal-weighted law in
ternary measure, obtain a uniform branch spread, and then transfer
that spread to positive integer roots.

The exact calculation is
[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|L937]].
For $1<s<2$ its conditional formula sums all later times using
$\gamma_s=3^{s-1}/(2^s-1)<1$. On the cylinders
$-1+3^t\mathbb Z_3$, the Green-weighted mean exponent-one branch
fraction tends to one. At $s=3/2$, a positive-measure set already
violates the adequate threshold when $t=32$. Thus the proposed
uniform Haar spread is false for the complete law, not just for
L903's differently normalized finite-horizon law.

**Post-mortem.** The failure occurs before any integer transfer.
The averaged norm gain bounds a mean Green mass; it does not force
that mass to split among incoming branches. Moreover the Green
extension has dense rational poles in the ternary units, while its
positive integer values are finite. Neither continuity nor a
measure-one assertion provides the pointwise integer estimate.
A replacement must exploit the positive integer addresses directly.
This leaves the integer branch criterion for $1<s<2$ open.

## Attempt: compress to first strict descents

For a positive odd $z>1$, define $\tau(z)$ to be its first time
strictly below $z$, when such a time exists, and put
$D(z)=U^{\tau(z)}(z)$. Let $A(z)$ be the exponent sum on that
actual segment. Consider the inverse first-descent operator

\[
 (\mathcal S_{u,d}G)(n)=
 \sum_{z:D(z)=n} e^{d\tau(z)}
       \left(\frac{3^{\tau(z)}}{2^{A(z)}}\right)^uG(z).
                                                               \tag{2}
\]

The time factor is necessary: a gain per completed descent does
not pay a rate per odd step. Even if a suitable contraction in (2)
were available, a decomposition of all paths would also have to
control the terminal excursion after the last strict record.
At a periodic minimum that excursion contains all later returns.
Its renewal denominator requires $Qe^{d\ell}<1$, where $\ell$
is the odd period and $Q$ its $T_u$ cycle weight. First-arrival or
record decay alone does not establish this condition.

The simple choice $G=1$ fails even before that terminal obligation.
At the root $n=213563$ the two actual first-descent paths have

\[
 \begin{array}{c|c|c|c}
 z&\text{forward exponent word}&\tau&A\\ \hline
 224987&(1,2,1,1,3)&5&8\\
 237023&(1,1,1,1,3,1,1,3,1,3)&10&16 .
 \end{array}
\]

Their squared weights add to

\[
 (243/256)^2+(59049/65536)^2
 =\frac{7356619665}{4294967296}>1.                       \tag{3}
\]

Both weights lie in $(0,1)$, so (3) rules out scalar row
contraction for every $1<u\le2$, even with $d=0$.

There is an all-parameter time obstruction as well. For any length
$m\ge1$ choose cumulative exponents

\[
 A_j=\lfloor j\log_2 3\rfloor\quad(0\le j<m),\qquad
 A_m=\lceil m\log_2 3\rceil,\qquad a_j=A_j-A_{j-1}.       \tag{4}
\]

They are positive integers. Every proper prefix has
$3^j>2^{A_j}$, while the full multiplier
$\lambda_m=3^m/2^{A_m}$ lies in $(1/2,1)$.
For the forward affine word write
$U^m(z)=(3^m z+c)/2^{A_m}$, with $c>0$.
Choose any sufficiently large positive odd integer $n$ satisfying

\[
 2^{A_m}n=c\pmod {3^m},\qquad
 n>\frac{c}{2^{A_m}-3^m}.                               \tag{5}
\]

There are infinitely many such $n$, so they can avoid any fixed
finite exceptional set. Then
$z=(2^{A_m}n-c)/3^m$ is positive and odd,
$n<z<2n$, and the prescribed word is its literal forward word.
Indeed the congruence gives every inverse divisibility condition;
odd endpoints make every displayed valuation exact. Each proper
prefix is strictly above $z$, since its affine coefficient is
greater than one and its constant is positive. Thus the first
strict descent is exactly at time $m$, ending at $n$.

For $G(n)=n^\gamma$, any real $\gamma$, this one summand gives

\[
 \frac{\mathcal S_{u,d}G(n)}{G(n)}
 > e^{dm}2^{-u-|\gamma|}.                               \tag{6}
\]

For each $u>0,d>0$ it is unbounded as $m$ varies and the roots
in (5) vary with it. The same conclusion holds if $G$ is bounded
above and below by positive constant multiples of $n^\gamma$.

The evidence also retains an exact witness at the required time
threshold without using logarithmic rounding: for $m=971$,
$A_m=1539$ and

\[
 1<\frac{2^{1539}}{3^{971}}<1+\frac{971}{600000}
 <\exp(971/600000).                                    \tag{7}
\]

The word (4), the integer lift (5), and every step are checked with
integers. Therefore at this root, for every $u>0$,
$\mathcal S_{u,u/600000}1(n)>1$. Strictly larger time charges
also fail.

**Post-mortem.** Uniform scalar or power-weighted first-descent
contraction loses on actual arbitrarily long blocks, before the
additional terminal renewal problem is reached. Counting records
instead of time omits the factor that (7) detects. The roots vary
with the block, so this does not refute fixed-root estimates.
A replacement needs both a root-dependent control of long record
blocks and the full later-return condition. The latter cannot be
removed by assuming entry into the finite set.

## Attempt: a full ternary digit potential

A possible repair of long exponent-one chains uses every ternary
digit rather than a fixed residue window or a finite list of poles.
Let $d_3(n)$ be the sum of the base-three digits of $n$, and try

\[
 G(n)=\left(\frac32\right)^{d_3(n)},\qquad s=\frac32.      \tag{8}
\]

This is finite and at least one on every positive integer.
Since $d_3(n)\le2(1+\log_3 n)$, it grows at most as a constant
times $n^h$, where $h=2\log_3(3/2)<s$. Hence every complete
$T_sG$ row converges, with its large-exponent tail bounded by a
geometric series. No inverse exponents are discarded.

At $n_t=2\cdot3^t-1$, the exponent-one child loses exactly two
ternary digit units. Its term divided by $G(n_t)$ is
$(3/2)^{s-2}<1$, so (8) does pay the individual long-chain
mechanism that defeats an ordinary power weight.

But another actual positive family defeats it. For even $k\ge2$,
put $n=(3^{k+1}-5)/2$. Then $R_1(n)=3^k-2$,
$d_3(n)=k+1$, and $d_3(R_1(n))=2k-1$.
The one branch ratio is $(3/2)^{s+k-2}$, which is unbounded.
For example $k=12$ gives the off-$F$ root $797159$ and its
child $531439$, with digit increment ten.

Taking any fixed number of steps does not repair the potential.
More generally let $G(n)=n^\gamma\rho^{d_3(n)}$ with $\rho>1$.
Fix a depth $m\ge1$, choose $L$ with $3^L>2^m$, and let
$j$ range over positive even integers. Set

\[
 c_j=\sum_{i=0}^{j-1}3^{Li},\qquad
 n_j=3^m c_j-1,\qquad z_j=2^m c_j-1.
\]

These are positive odd integers, and the all-one inverse word
of length $m$ connects $n_j$ to $z_j$. Separated digit blocks give

\[
 \begin{aligned}
 d_3(n_j)&=j-1+2m,\\
 d_3(z_j)&=(j-1)d_3(2^m)+d_3(2^m-1),\\
 d_3(z_j)-d_3(n_j)
   &=(j-1)(d_3(2^m)-1)+d_3(2^m-1)-2m.
 \end{aligned}                                         \tag{9}
\]

Since $2^m$ is not a power of three, $d_3(2^m)\ge2$.
Thus (9) tends to infinity. The size ratio
$z_j/n_j$ tends to $(2/3)^m>0$, and the word's weight is the
fixed positive number $(3/2)^{sm}$. Consequently
$T_s^mG(n_j)/G(n_j)$ is unbounded, whenever those rows are finite;
if a row is infinite, a finite contraction already fails.
This defeats every fixed block version of this digit-sum ansatz,
outside every fixed finite exceptional set.

**Post-mortem.** The potential rewards the trailing digits that
describe the negative shadow, but multiplication by two can change
an arbitrarily long high-digit prefix in the opposite direction.
A fixed number of full inverse steps retains this defect. A
carry-dependent replacement would have to compensate the families
(9), retain convergence of every large-exponent tail, and still
control the terminal factor in (1). No such replacement or strict
rate is proved here.

## Attempt: adapt the complete Green mean to the integer's size

The exact conditional formula of L937 suggests a concrete replacement
for a mere partial sum. Set $s=3/2$ and

\[
 H_L(n)=\sum_{j<L}T_s^j1(n)+\frac{T_s^L1(n)}{1-\gamma_s},
 \qquad G(n)=H_{L(n)}(n),\quad
 L(n)=\min\{L:n+1\le3^L\}.
\]

This pays the entire Haar time tail at each chosen cylinder, uses the
full positive address, and has a polynomial upper bound of degree
strictly below $s$. Every $T_{rs}(G^r)$ row therefore converges.
The proposed next step was a uniform strict row bound outside $F$,
followed by the finite-exception and repeated-cycle consumer.

[[theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/_index|L938]]
tests that step exactly. At $n=86093441$ and $y=R_1(n)=57395627$,
both adaptive depths are seventeen, and
$(3/2)^sG(y)>G(n)$. Thus every positive power has row ratio above
one. The proof bounds all competing words and exponents. Its only
finite source input is a 500-source classification for the negative
first-arrival series, with an analytic bound on every larger source
and later arrival. It is not an extrapolation of the positive
bounded-height probe.

**Post-mortem.** The child receives an extra terminal step relative
to the parent's recurrence. Its actual terminal residue gives a
gain larger than the entire complementary mass. A common geometric
Haar tail at a size-dependent horizon does not estimate the actual
integer continuation in the direction the supplier needs. For a
fixed positive integer, $H_L(n)$ does tend to $V_s(n)$ as $L$ tends
to infinity, because L902 makes the Green series summable and
$T_s^L1(n)$ tends to zero. No quantitative time-tail bound follows
from that pointwise convergence. The construction therefore returns
to the same unpaid integer time tail; it does not refute $V_s$ or
its powered occupation estimate.

## What these tests leave open

The complete Green branch gap at positive odd integers for $1<s<2$
and the weaker occupation estimate (1) remain open. The actual
off-$F$ certificate in
[[theory/g0_cycles/L935_off_f_green_branch_obstruction/_index|L935]]
rejects $s\ge5/2$ only. The Haar result, the first-descent witnesses,
the digit families, and the adaptive conditional mean do not enlarge
that integer Green counterexample's parameter range.

A future occupation argument must supply an arithmetic estimate
on the exact positive paths with common time credit and arbitrary
finite root constants. It must pay long blocks and every later
return together. Equivalence with ancestor growth is a constraint
on that argument's conclusion, not a reason to skip its construction.

The two potentials for $T_s$ tested here, the digit weight (8) and
the adaptive mean $G$, have values bounded by a power of $n$ of
degree below $s$. Had either satisfied its strict row bound outside $F$, the
finite-exception lemma would have given $T_u^m1(n)\le Cn^ue^{-dm}$
with a polynomial root factor, and
[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_index|L939
turns such a rate into a logarithmic bound on total odd stopping
times on the basin of one]]. So the fences above are not the only
obstacle a polynomially bounded potential faces: one that passed
them all would still have to prove that open bound. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|sketch's
assessment]] records that additional consequence without treating it
as a refutation. The separate
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/adaptive_stopping|adaptive
stopping construction]] asks for one finite policy at each root,
with its entire priced leaf mass retained; it does not claim an
all-time rate. Its complete cycle consumer holds, while its
all-integer supplier and the occupation estimate (1) remain open.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/source_reweighting|source
reweighting tests]] isolate further failures of specific injections
and exponential Green transforms, not a failure of every potential.
