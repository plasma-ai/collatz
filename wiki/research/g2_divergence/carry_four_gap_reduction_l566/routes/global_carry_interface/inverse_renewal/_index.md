---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal
desc: |
  Killed inverse renewal gives a bounded comparison principle, but its
  positive support is exactly the smaller-start forward shadow. Arithmetic
  progression barriers fail. An explicit unbounded barrier retains a
  growing terminal mass; bounded Green subtraction leaves source positivity open.
tags: []
sources: []
created: 2026-10-21T19:19:44Z
updated: 2026-10-21T19:19:44Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/evidence/_index|evidence/]]: Exact finite absorption shadows, literal progression collisions, six
infinite-tail residue formulas, source-spine injection and differing
inverse weight laws. The universal support and terminal arguments have
separate proofs; these controls assert no divergent test orbit.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/forward_shadow|forward_shadow]]: A finite union of positive forward orbits cannot contain a tail of any
odd arithmetic progression. Literal merging pairs produce infinitely
many branching targets, while finitely many deterministic paths have
only finitely many. No convergence hypothesis is used.

***

**Target and deciding test.** The attempted theorem is exclusion of the
fixed `Div/H2_V/NT/DEEP` class in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY sketch]]. The proposed construction is a bounded nonnegative
inverse subsolution, positive at an actual endpoint of the least member
of that class. Its inequality must hold at every positive integer state,
and its terminal term must vanish. Positivity outside the smaller-start
forward shadow, or a surviving terminal term, defeats the construction.
The deciding test concerns the proposed infinite function, not a finite
ancestor census.

All proofs below are Plasma AI author work without independent review.
They construct the comparison interface and reject specified suppliers;
they do not exclude this DEEP class. The final source-positivity demand
has no slack: relative to the least member of this class, it is the
smaller-coalescent demand itself. Neither SAT nor the conditional CT
composition is changed.

## Exact boundary and bounded comparison

Use the accelerated odd map `U(x)=(3x+1)/2^(v_2(3x+1))`. Fix an odd
integer `n>=3` and the state space of odd `y>=n`. For `a>=1` put

\[
 I_a(y)=\frac{2^a y-1}{3},\qquad w_a=2^{-a}.
 \tag{1}
\]

A branch is legal when `I_a(y)` is integral; it is then positive and
odd. Illegal branches are killed. A legal value below `n` is absorbed,
and a legal value at least `n` continues. Define

\[
 b_n(y)=\sum_{0<I_a(y)<n}w_a,\qquad
 (K_nf)(y)=\sum_{I_a(y)\ge n}w_a f(I_a(y)),
 \tag{2}
\]

where both sums retain legality. These are defined artificial weights,
not a probabilistic assertion about the forward orbit.

For `a>=2`, `(2^a y-1)/3>= (4n-1)/3>n`. Thus the whole absorption
boundary is the finite set

\[
 E_n=\{y\text{ odd}: n\le y,\ 2y<3n+1,\ y\equiv2\pmod3\},
 \qquad b_n=\tfrac12\mathbf1_{E_n}.                 \tag{3}
\]

The legal total weight is respectively `0,1/3,2/3` at residues
`0,1,2 modulo 3`. In particular `||K_n||_infinity<=2/3`. Nonnegative
path expansion defines

\[
 h_n=\sum_{r\ge0}K_n^r b_n,\qquad 0\le h_n\le1,
 \qquad h_n=b_n+K_nh_n.                            \tag{4}
\]

For the upper bound, `b_n+K_n1<=1`; iterate this inequality. After
`R` summands the remaining first-absorption mass is `K_n^R h_n`,
at most `(2/3)^R`. In particular the construction includes its whole
infinite exponent tail.

If bounded `g>=0` satisfies `g<=b_n+K_ng`, iteration gives

\[
 g\le\sum_{r<R}K_n^r b_n+K_n^R g
   \le\sum_{r<R}K_n^r b_n+(2/3)^R\|g\|_\infty.
 \tag{5}
\]

Hence `g<=h_n`. Positive `h_n(y)` is equivalent to a finite legal
inverse path from `y` to an odd positive integer below `n`: a positive
nonnegative series has a positive finite summand. A finite successful
path is therefore enough, but (4) does not force one.

The same weights give a first-return matrix to any finite set with
row sums at most `2/3`. Its first-return cylinders are disjoint and
all survive the first legal step. Consequently its spectral radius is
already below one. This conclusion says nothing about reachability of
that finite set from a particular state.

## The support test rejects finite congruence barriers

Let `S_n` be the union of the complete forward odd orbits of the finitely
many positive odd starts below `n`. Then

\[
       \{y\ge n:h_n(y)>0\}=S_n\cap\{y\text{ odd}:y\ge n\}.
 \tag{6}
\]

An absorbed inverse path reverses to such a forward path. Conversely,
if a smaller start reaches `y`, cut at its last value below `n` before
that visit. The reversed remaining segment is a first-absorption path.
No assumption that these smaller trajectories converge is used.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/forward_shadow|finite-shadow
branching argument]] proves more than finiteness in the convergent case:
the union of finitely many positive forward orbits omits arbitrarily
large elements of **every** arithmetic progression containing odd
integers. Its proof constructs, in each progression, pairs whose
images are distinct odd predecessors of the same value. Finitely many
forward paths can have only finitely many such branching targets.

It follows that no bounded nonnegative subsolution of (5) can be
strictly positive on an entire tail of one such progression. This
rejects, for example, a proposed nonzero profile

\[
      g(y)=c_{y\bmod M}(y+1)^{-s},\qquad s\ge0,
 \tag{7}
\]

on all sufficiently large odd integers, when its coefficients are
nonnegative and some accessible coefficient is positive. The same
obstruction applies to any other bounded profile with that positivity
property, regardless of its numerical values. Its modulus and
coefficients may depend on the fixed source. It does not cover an
arithmetic function whose positive set is more selective than every
fixed congruence class.

In particular, a nonzero nonnegative function continuous in a fixed
`p`-adic topology cannot itself be such a bounded subsolution: positivity
at one odd integer supplies an entire sufficiently small congruence
neighborhood of positive integers. The same applies after multiplying
a positive continuous congruence factor by an everywhere positive
height factor, when the product is bounded. A real height cutoff or
another support restriction is an additional ingredient, not covered
by this consequence.

**Post-mortem.** The failed bounded-barrier construction discards literal
support when it replaces the function by a positive height envelope or
finite congruence profile. Neither a finer fixed modulus nor knowledge
that some smaller trajectories diverge repairs this failure. A surviving
construction must preserve an arithmetically sparse positive set.
This is an obstruction to that construction, not to a source-specific
subsolution on the hypothetical DEEP orbit.

## A power barrier exists, but its terminal term grows

The replacement allows the height factor to grow. Put

\[
 q=\frac{15}{16},\qquad s=\log_2(15/8)\in(0,1),\qquad
 G(y)=y^s\mathbf1_{\{3\nmid y\}}.
 \tag{8}
\]

For **every** odd floor `n>=3`, this explicit function has finite
`K_nG` and satisfies the stronger inequality

\[
 K_nG\ge\gamma G,\qquad
 \gamma=\frac{11}{36}\frac{q^5+q^7}{1-q^6}
        =\frac{446428125}{344741824}>1.              \tag{9}
\]

Here is the complete tail estimate. Restrict to legal `a>=2` whose
outputs are units modulo three. All these outputs stay above the floor.
For each unit `y modulo 9`, exactly two of the three legal exponent
classes modulo six have unit outputs. Starting at `a>=2`, the least
sum of `q^a` is attained by the classes starting at `5,7`. Thus

\[
 \sum_{\substack{a\ge2\text{ legal}\\3\nmid I_a(y)}}q^a
       \ge\frac{q^5+q^7}{1-q^6}.                   \tag{10}
\]

Since `y>=3`, `a>=2` and `0<s<1`,

\[
 \left(1-\frac1{2^ay}\right)^s
       \ge1-\frac1{2^ay}\ge\frac{11}{12},
 \qquad 3^{-s}>\frac13.
\]

Substitution in `2^(-a)I_a(y)^s` gives (9). At three-multiples both
sides are zero. The upper bound
`K_nG(y)<=3^(-s)y^s sum_(a>=1)q^a` proves finiteness. It also shows
that all finite iterates are finite: extend the bound to `y^s` and
iterate. Positivity then gives

\[
                  K_n^R G\ge\gamma^R G.             \tag{11}
\]

The desired comparison (5) fails at precisely its terminal limit.
For example, `E_3` is empty, so `h_3` is identically zero, whereas
`G(5)>0` and (9) still holds. This is a convergent control, not an
example satisfying the divergent-source hypotheses.

Clipping does not fix it. For any `M>0`, choose a unit odd `y` outside
the finite band with `G(y)>=M`. Then `G_M=min(G,M)` satisfies
`G_M(y)=M` but `b_n(y)+K_nG_M(y)<=2M/3`. Every such clipped function
fails the pointwise inequality. A bounded taper positive on a full
unit residue tail instead fails (6)--(7).

**Post-mortem.** The local inequality is not the missing theorem.
Allowing growth constructs it even at floors with zero absorption
everywhere. Mass carried to large inverse values survives and grows;
discarding it would prove a false conclusion on the displayed control.
No estimate using only (9) can make that same terminal mass vanish.
Reopening requires a different source-dependent cancellation or
bounded construction, not a better truncation of this power.

## Whole-future conditioning does not repair that terminal

The source-dependent replacement tries to retain only inverse paths
whose full positive forward orbit satisfies the same `Div/H2_V/NT/DEEP`
conditions, then use the cofinal shallow anchors to control the terminal.
That restriction removes no positive inverse branch at an actual source
endpoint.

Indeed each of these four predicates is invariant under adding or
deleting a finite positive prefix. Div and unbounded odd depth are
unchanged by finitely many values. A pd predicate at a time after the
merge reads only the common future, so cofinal bounded-depth pd times
transfer with the **same** `V`. For NT, deleting a prefix multiplies
the relevant odd-count ratio by a fixed positive factor; this merely
shifts its arbitrary real threshold. The all-tail definition then
transfers in both directions.

Consequently, if `chi_V` is the indicator of this exact class, every
legal inverse satisfies `chi_V(I_a(y))=chi_V(y)`. Multiplication by
this indicator commutes with the actual inverse kernel:

\[
             K_n(\chi_V f)=\chi_V K_nf.              \tag{C1}
\]

This identity also holds for nonnegative unbounded functions when the
sums are interpreted monotonically. At a least class member's floor,
every inverse ancestor of an endpoint in the class is already at least
`n`; minimality, rather than a new inverse restriction, supplies that
fact. Every sufficiently late odd endpoint is a unit modulo three,
since an odd forward successor cannot be divisible by three.

Thus the conditioned power `G_V=chi_V G` satisfies, at every such
endpoint and for all `R>=0`,

\[
                   K_n^R G_V\ge\gamma^R G_V>0.       \tag{C2}
\]

Its finite iterates are bounded above by those of `G`, so no divergent
sum is used to obtain this lower bound. Even the full hypothetical
source predicates cannot make this terminal tend to zero. A bound on
all earlier depths would instead remove branches, but it is a different
hypothesis from H2 and is not available on DEEP.

**Post-mortem.** A cofinal constraint on the common future cannot act
as a sieve on its arbitrary finite inverse histories. This kills the
specific attempted repair of (11) by whole-future conditioning. It does
not say that H2, NT or DEEP can never control another quantity: an
estimate using the numerical values or positions in that future is
additional arithmetic, and has not been constructed here.

## Bounded Green subtraction and the remaining positivity question

There is also a genuinely bounded construction that does not begin
with a known successful path. Let `K` be the unrestricted legal inverse
kernel on all positive odd integers and set

\[
 V=\sum_{r\ge0}K^r1,\qquad
 V_n=\sum_{r\ge0}K_n^r1,\qquad 1\le V,V_n\le3.
 \tag{12}
\]

Restriction to `y>=n` and subtraction of their equations gives

\[
 D_n=V|_{[n,\infty)}-V_n=a_n+K_nD_n,\qquad
 a_n(y)=\tfrac12 V((2y-1)/3)\mathbf1_{E_n}(y).
 \tag{13}
\]

The unrestricted path set contains the restricted one, so `D_n>=0`.
As `b_n<=a_n<=3b_n`, the same resolvent yields

\[
                   h_n\le D_n\le3h_n.               \tag{14}
\]

Thus `D_n/3` is a bounded subsolution of (5), and its positivity is
**exactly** that of `h_n`. Both Green sums have uniform geometric
truncation errors. This makes positive lower certificates computable
when a finite gap is present; it supplies no theorem making the gap
positive at a specified moving endpoint. At `n=3` it is zero everywhere.

The attempted use of boundedness and strict inclusion of the two
state spaces breaks at pointwise strictness in (13). A state can
have no inverse path to the removed states, so removing them does not
change its Green value. No H2/NT/DEEP estimate establishing strictness
at an actual endpoint is proved. The replacement is a valid bounded
object, but not a reduced or easier forcing premise.

## The literal source does not supply the missing injection

Suppose the exact fixed-`V` class is nonempty and `n` is its least
positive member. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/_index|shared-tail
consumer]] shows that `n` is odd, every later value is at least `n`,
and any smaller coalescent would belong to the same class. Write its
distinct accelerated odd values as `x_0=n,x_1,...`, with exponents
`a_i` from `x_(i-1)` to `x_i`, and `A_k=sum_(i=1)^k a_i`.
The exact source-spine function

\[
 u(x_k)=2^{-A_k},\qquad u(y)=0\text{ off this spine}
\]

is bounded and positive on the actual source. Nevertheless

\[
                      u-K_nu=\mathbf1_{\{n\}}.      \tag{15}
\]

At `x_k`, `k>=1`, its only inverse predecessor on the spine is
`x_(k-1)`, and its contribution is exactly `2^(-A_k)`. At `n`
there is no such predecessor; otherwise the source repeats. Off the
spine an inverse predecessor on the spine would force membership in
the spine as well.

For a least member, `b_n` is zero on the whole spine: a positive
boundary value already gives a smaller coalescent. Equation (15)
therefore fails the required inequality at `n`. More generally, no
nonnegative function supported only on this spine can fix it. The
inequality first forces `g(n)=0`, then successively `g(x_k)=0`.
Forward NT gain, deep runs and pd clearance have not supplied an
extra positive inverse branch with the needed boundary connection.

**Post-mortem.** Conditioning on the exact source repairs the support
error, but it leaves an uncancelled initial injection. Moving that
injection to later points of the same source only repeats the problem.
The power construction can patch inequalities using an unbounded
inverse tail, whose terminal term cannot be dropped. Green subtraction
patches them with the smaller-start boundary, whose connection to the
source is the original unresolved demand. No construction here removes
that last gap. The hardest infinite DEEP link has not moved.

## Weight and literature boundaries

The geometric law `3p(1-p)^(a-1)` used in a fixed-endpoint cycle
transfer is not (1). Algebraically its specialization at `p=1/2`
is three times the present weight **at each step**. This is a weight
identity, not an application of a theorem restricted to `p>1/2`.
The two actual inverse words `(2)` and `(4,1,1,1,1)` from
`y=91 modulo 243`, `y>200000`, have total discounted weight
`65/256`. Under the distinct weights `(3/2^a)^2` their sum is
`95913/65536>1`. A return obstruction for the latter weights neither
refutes (5) nor supplies its positive absorption floor. No cycle-side
strict estimate is assumed here.

The held [[../library/applegate_lagarias_1995_density_bounds_1/theorem_1_2|Applegate--Lagarias
Theorem 1.2]] starts its predecessor lower bound at `X>=|y|`, with a
target-dependent positive constant. The held
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Krasikov--Lagarias
Theorem 6.1]] has an unspecified target-dependent threshold. Neither
statement supplies a predecessor below the fixed `n` at an arbitrarily
large actual endpoint `y`. Their extracted statements were read;
their original proofs and computational certificates are not consumed.

## Evidence and surviving sketch

The exact controls replay the `111` source, the `103` inverse path to
`319` of weight `2^(-19)`, and the zero masses at the five half-neighbors
`159,239,359,539,809`. They compute the complete first-absorption shadow
at this floor and check its full Bellman equation, not just a truncated
inverse search. The six residue tails in (10), progression collisions,
weight-law distinction and source injection are checked separately.
All universal results above rest on their mathematical arguments.

The surviving implication is: a bounded subsolution positive at one
actual endpoint supplies a smaller coalescent and excludes the least
fixed-`V` DEEP member. The displayed bounded candidate leaves positivity
equivalent to that coalescence; no easier sufficient premise is claimed.
Finite congruence envelopes, the unbounded power with its terminal
discarded, clipping, and the source spine alone are rejected at their
specified scope. No current construction supplies a positive value from
the actual H2/NT/DEEP hypotheses. The mechanical inventory/lift/window
joint and the separate all-depth SAT exclusion remain open.
