---
name: research/g0_cycles/paired_input_cylinders
desc: "Exact integer cylinders, band covers, and first-contraction descent in the whole paired positive-cycle branch."
tags: []
sources: []
created: 2026-10-30T05:20:00Z
updated: 2026-12-17T06:17:52Z
---

# research/g0_cycles/paired_input_cylinders

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/paired_input_cylinders/cancellation_repairs|cancellation_repairs]]: Polynomial rational-height repairs: uniform macro separation, localized rotation differences, and their unclosed arbitrary-word case.

[[research/g0_cycles/paired_input_cylinders/evidence/_index|evidence/]]: Exact finite input minima, native prefix lengths, first-contraction words, and shifted cylinders, with all uniform suppliers unproved.

[[research/g0_cycles/paired_input_cylinders/window_lifts/_index|window_lifts/]]: Exact two-sided window graphs, a tested uniform nilpotence supplier, and the distinction between separate integer windows and one ordinary orbit.

***

The target is to exclude every nonbase positive ordinary cycle whose
cyclic odd-exponent word lies in $(22|122|1122)^*$. This is a branch of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the positive-cycle
exclusion problem L526]]. The whole branch remains open. The arguments
here are author-recorded; the proposed uniform input prices are open,
and no keystone standing is asserted.

## An exact window-graph alternative

[[theory/g0_cycles/L13062_paired_window_lift_graphs/_index|L13062 represents
ordinary paired cycles in a family of exact two-sided window graphs]].
Each edge keeps its actual integer input and output. The lift recurrence
retains the full conductor; uniform absence of nonbase graph cycles is
equivalent to the whole paired branch. The stronger
[[theory/g0_cycles/L13063_paired_window_graph_nilpotence/_index|L13063 walk-bound
supplier]] passes its finite test through depth six and remains open.
The [[research/g0_cycles/paired_input_cylinders/window_lifts/_index|window-lift
sketch records the high-digit induction gap and its exact controls]].
Its conditional whole-branch consumer needs no height or period estimate.

## Exact input and minimum-rooted intervals

For a finite paired factor $w$, let $N$ be its length, $A$ its mass, and
$\rho(we)=3\rho(w)+2^{A(w)}$, with $\rho(\varnothing)=0$. Its literal
ordinary inputs are precisely

$$x\equiv(2^A-\rho)3^{-N}\pmod{2^{A+1}}.$$

Write $M_N$ for the least such positive input greater than one, over all
factor phases. The all-two word has ordinary residue one; its least
nonbase input is $1+2^{2N+1}$. Cylinders nest, so $M_N$ is nondecreasing.
Unboundedness of $M_N$ already excludes every infinite nonbase positive
paired path, hence every paired cycle. A uniform rate is stronger.

The [finite calibration](evidence/_index.md) computes all factor phases
through $N=28$. Its 98289 words at that length have minimum input
7030501611. Direct native inputs reproduce the first twelve minima.
These tests support no extrapolated rate or uniform lower bound.

For a minimum-rooted prefix, every actual $x_j\ge x_0$. Its affine
identity gives the exact extra interval bound

$$x_0\le \frac{\rho_j}{2^{A_j}-3^j}
\quad\hbox{whenever }2^{A_j}>3^j.$$

Intersect these upper bounds with the one input cylinder. This keeps
the original integer and every residue wrap; it does not interpolate
through inputs belonging to other words.

Concatenation also preserves the input explicitly. Let $q_u$ be the
least nonbase input to $u$, with length $n$, mass $A_u$, and endpoint
$E_u$. For a suffix $v$ of mass $A_v$ and least nonbase input $q_v$,

$$q_{uv}=q_u+2^{A_u+1}
\left(\frac{q_v-E_u}{2}\,3^{-n}\bmod 2^{A_v}\right).$$

The divided numerator is an integer because both endpoints are odd;
only the odd unit $3^n$ is inverted. For factors starting inside a
block, the safe mass bound is $A_u\ge3n/2-1$, not $3n/2$.
These facts do not themselves force growth: a residue can remain the
same ordinary integer through many extensions.

## The quantitative consumer

For a positive ordinary cycle with odd period $K$, minimum $m>1$, and
total mass $A$, the exact product gives

$$0<\Lambda=A\log2-K\log3
  =\sum_i\log\left(1+\frac1{3x_i}\right)<\frac K{3m}.$$

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
qualified published-input lower bound]]
$\Lambda>1/(720K^{133/10})$, hence $m<256K^{15}$.
Its accepted derivation consumes Rhin's Proposition as published;
Rhin's proof is not re-derived here.
[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550
supplies the author-recorded ordinary period floor]] $K\ge8192$.
Consequently a uniform bound $M_K>256K^{15}$ would contradict this
cycle. The stronger proposal $M_N>2^{N/2}$ suffices, since
$K/2>8+15\log_2K$ for $K\ge8192$.

**Open link.** Neither uniform input price is proved. Counts of words,
their density among residue classes, and finite minima do not establish
a lower bound on the least ordinary representative.

## Band covers and their first obstruction

[[theory/g0_cycles/L13056_paired_band_dwell/_index|L13056 constructs a
lossless interval/cylinder cover and proves a narrow-band case]]:
every paired ordinary path in a ratio-$5/2$ band has at most forty rows.
This excludes all paired cycles in that band, independently of the
period and minimum bounds above. The same theorem constructs arbitrarily
long finite minimum-rooted integer windows in a ratio-$8/3$ band.
Their inputs grow with their lengths. Thus increasing a fixed-depth
band cover to the wider band cannot give a height-independent dwell cap.

For every fixed $2<R<2048/729$,
[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|L14033]]
bounds the number of consecutive odd states in $[X,RX]$ by
$X^{a(R)+o(1)}$ with $a(R)<1/11$, assuming Wu and Wang's
linear form estimate. This also applies to the finite windows
at $R=8/3$. The exponent controls the duration of a stay.
A paired trajectory can leave the band and return.

[[theory/g0_cycles/L13057_paired_subcritical_height/_index|L13057 supplies
an analytic height bound for every fixed cycle band below 8/3]]. In
$u=(x+1)/2$, a complete block is
$u\mapsto(9/16)(3/2)^i u+7/16$. Its homogeneous factors, modulo
multiplication by $3/2$, form one irrational rotation independent of
the block choices. A finite circular-gap cover, with the positive
forcing paid explicitly, bounds the minimum of any cycle in the band.
An exact integer check then excludes every paired cycle with
maximum/minimum at most $5333/2000$. This consumer needs neither L328
nor L12550. The remaining branch has larger oscillation.

The rotation bound requires $R<8/3$: its denominator is
$24-9R\Gamma$ with $\Gamma\ge1$. At the critical width it gives
no height bound. A positive rational cycle with minimum greater than
765 and ratio less than $2.578$ is retained with L13057; thus even
subcritical geometry cannot replace the ordinary integer check.

[[theory/g0_cycles/L13058_paired_cycle_prefix_count/_index|L13058 uses integer prefix separation to cross the rotation cutoff]]:
every nonbase paired cycle has maximum/minimum greater than $14/5$,
consuming L328's qualified height bound and L12550's author-recorded
period floor. Distinct integer cycle states have distinct stopping
prefixes once their dyadic modulus exceeds the cycle's height range.
An exact count at mass 264, followed by a fixed-mass decomposition,
then bounds all larger masses. The same separation gives
$\Delta_z\ge B^{\log(2)/\log(5/4)}/64$ for $B$ block states.
Certified continued fractions turn that into a growing oscillation
lower bound over their specified finite range. A wide-cycle return
estimate remains missing.

For bands of growing width, the dependence on the input height
is still needed. A proposed climbing price
$\log_2q_u\ge\theta\max_j\log_2(3^j/2^{A_j})-c$ controls homogeneous
multipliers only. The actual values also contain

$$x_j=P_j\left(x_0+\frac13\sum_{i<j}P_i^{-1}\right),
\qquad P_j=3^j/2^{A_j}.$$

The wider-band construction keeps $P_j$ bounded while that positive sum
grows with length. Therefore a proof must account for accumulated forcing.
Nor does a bound $T\le c(B)h$ in a band of logarithmic width $B$
give $T=O(h)$ when the available width itself grows with $h$; the
dependence of $c(B)$ must be proved and paid.

The [direct-input calibration](evidence/_index.md) checks the climbing
parameters $\theta=6,c=5$ exactly for all admitted prefixes from odd
inputs at most $2^{22}$; no uniform climbing estimate follows. There
is an elementary upper limit on a possible parameter: the least input
of $(1122)^r$ is below $2^{6r+1}$, while its full homogeneous gain
is $r\log_2(81/64)$. A uniform climbing price must therefore satisfy
$\theta\le6/\log_2(81/64)<18$. The last inequality is equivalent
to $3^{12}>2^{19}$.

## A first-contraction replacement

A sufficient condition tailored to cycles is: whenever a paired word
first has $3^n<2^{A_n}$, its least nonbase ordinary input $q$ satisfies

$$q(2^{A_n}-3^n)>\rho_n.\tag{FC}$$

For all earlier prefixes the homogeneous multiplier is at least one,
so positivity forces actual values above the start. At the terminal
prefix, (FC) says exactly that its least input descends; every larger
input in that cylinder also descends because the terminal multiplier
is below one. A cycle rooted at its minimum must encounter such a
prefix by its full period, giving a contradiction.

This is a restricted coefficient-stopping-time supplier. It is related
to [[../library/terras_1976_stopping_time_problem/_index|Terras's stopping-time
framework]], whose Conjecture 2.9 is not an available theorem.
The scope here is an odd-row paired restriction, with the final oddness
bit retained. No claim of novelty for the general supplier is made.

The [local evidence](evidence/_index.md) checks all 1531 terminal words
through length 40 and finds no failure of (FC). This is calibration,
not a proof for arbitrary length. On a terminal word, putting
$D=2^{A_n}-3^n>0$ gives the
explicit non-descent interval $1<x\le\rho_n/D$. Since every earlier
prefix satisfies $2^{A_i}\le3^i$,

$$\rho_n\le n3^{n-1},\qquad
0\le S^n(x)-x<n/3\quad\hbox{if non-descent occurs}.$$

The resulting nonnegative even displacement is small, but eliminating
all such integer interval/cylinder intersections is still open. This
replacement avoids the extra obligation to exclude an infinite paired
path whose homogeneous multiplier never contracts.

There is an additional exact cyclic restriction. Every block boundary
has $x=18z+1$, and the three block maps become

$$z\mapsto9z/16,\qquad
z\mapsto(27z+1)/32,\qquad
z\mapsto(81z+5)/64.$$

Their ordinary domains are respectively $z=0\pmod{16}$,
$z=13\pmod{32}$, and $z=11\pmod{64}$. A nonbase cycle's minimum
starts the expanding third block, so it is $199\pmod{1152}$.
Using this cyclic lattice in the minimum-rooted interval cover is
available; its uniform closing argument has not been proved.

## Continuing from a small displacement

For a first contraction of $b$ complete blocks, every preceding
boundary multiplier is at least one. In the $z$ coordinate the
inverse-weighted forcing increments are $0$, $1/27$, and $5/81$,
divided by those preceding multipliers. The terminal multiplier is
below one. Hence a nonnegative endpoint displacement is an integer

$$0\le\delta<5b/81.$$

If $\delta<(5z-1)/27$, a next block of label 0 or 1 would drop
$z+\delta$ below the cycle minimum $z$. Both states must then start
label 2, so $\delta$ is divisible by 64. This uses the actual minimum
and exact integer domains, not merely a bound on homogeneous factors.

If this prefix occurs on a cycle, both $z$ and $z+\delta$ must
continue in the paired block grammar. For a block word $w$ write
$F_w(z)=(3^{K_w}z+\tau_w)/2^{A_w}$. Its exact cylinder is
$z\equiv r_w=-\tau_w3^{-K_w}\pmod{2^{A_w}}$.
Two words $v,w$ can start at integer distance $\delta$ exactly when

$$r_v+\delta-r_w\equiv0\pmod{2^{\min(A_v,A_w)}}.$$

The [finite evidence](evidence/_index.md) closes this two-cylinder
tree within six blocks for every $1\le\delta\le128$ and every
$\delta=64t$ with $1\le t\le64$. This is an all-height exclusion
for those specified shifts, not a height census. Native replay retains
a compatible shift-13 pair at four blocks, while zero shift survives.

**Open link.** No uniform termination proof for all nonzero integer
shifts is known here. Such a theorem would exclude every nonzero
ordinary integer with an infinite paired block path: pair that integer
with the infinite base path $z=0$. It would therefore exclude cycles
too, while taking on an additional infinite-path obligation. No
strictness against L526 is asserted.

The bounded shift test used only on the first-contraction displacement
has a separate limitation. It does not remove $\delta=0$, which can
be the return after the full primitive period. That local use of
positive-displacement separation cannot complete (FC); the uniform
all-shift theorem would instead bypass the zero-return case by pairing
with the base.

## Scope of the remaining attack

[[theory/g0_cycles/L13059_paired_aggregate_run_budget/_index|L13059 states a return-specific aggregate expansion budget]],
which remains open. In $y=17z+5$, an expanding label-two run of
length $r$ requires $64^r\mid y$, whereas the two descending maps
add 35 or 42 before division. If a minimum-rooted ordinary first
return, including equality, always satisfied

$$2^{r_{\rm total}}\le(17z_0+5)^2,$$

then the cycle product gives $B<3r_{\rm total}$, and the qualified
height and period-floor bounds give
$B<228+90\log_2B<B$. This would exclude the entire paired branch.
The exact first-return cover retains the root residue, every lift,
and every strict prefix minimum inequality. Its 327813 return words
beginning with an expansion, through eighteen blocks, pass the finite
test at all integer heights;
that finite result does not imply the uniform budget.

The local run prices alone imply that a hypothetical cycle has at
least fourteen expanding runs under the same qualified height and
period-floor inputs. They do not bound the total count above. An
explicit rational zero-return cycle passes all local real run prices
and dyadic divisibilities while violating the aggregate estimate.
The exact remaining input is an ordinary bound on the valuations
regenerated across arbitrarily many mixed resets, with the original
root and the terminal interval kept together.

[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061
rules out a uniform rational-height substitute for this ordinary input]].
Even primitive rational paired cycles with minimum above eleven can have
more expanding blocks than any fixed power of the logarithm of their
reduced rational height. Equal-multiplier macros permit disjoint
short-period translation patterns to add, giving a product period but
only a sum-sized logarithmic denominator. Primitivity does not exclude
this cancellation. For a word with reduced fixed point $a/d$ and modulus
$P$, an ordinary return has $dz-a=jP$ with $j\ge0$. When $d>1$,
this forces $j\ge1$ and $z\ge P/d$; the rational counterexamples
therefore have expensive ordinary lifts. When $d=1$, $j=0$ remains
the exact periodic endpoint. The rational construction does not settle it.

The [polynomial cancellation repair](cancellation_repairs.md) instead asks
for $17a_{\min}+5d\ge B^{20}$ on primitive guarded rational cycles with
$B\ge2048$. This is open and has a complete conditional ordinary consumer.
Arbitrary mixtures of L13061's two guarded macros pay it by exact prefix
separation. A localized rotation difference also pays it, with L328's
qualification, when its disagreement fits within three quarters of the
period. Neither a small fixed macro alphabet nor that localization is
available for arbitrary paired words; exact guarded controls expose both
scope limits. The whole-branch supplier remains unproved.

[[theory/g0_cycles/L13060_paired_digit_hulls/_index|L13060 identifies a limitation of a digit-invariance repair]].
The forward binary and backward ternary paired attractors have sparse
rooted prefixes, but their digit-shift hulls are the full ambient
p-adic spaces. Neither attractor has a finite single-digit graph
presentation. Thus replacing them by thin digit-invariant hulls does
not supply an integer intersection theorem. The result leaves open
height-dependent covers with growing states and the return-specific
integer estimate above. The ordinary finite prefixes of its rational
hull construction retain an explicit, growing input-height charge.

The original input floor and the first-contraction supplier remain
live, unproved alternatives. The interval and rotation covers exclude
their stated bands, and the integer counting argument excludes the
larger band through $14/5$. The remaining cycles have greater
oscillation. Their exact return, including zero displacement, has
not been paid by the prefix count or its finite-range tallness bound.
The next useful step is an induction on the terminal ordinary
interval/cylinder intersection, or a returning-window height price
with an explicit rate that closes the whole-branch consumer.
A larger unconstrained census alone would not supply either implication.
