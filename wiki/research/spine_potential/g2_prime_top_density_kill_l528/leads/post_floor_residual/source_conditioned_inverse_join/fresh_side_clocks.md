---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/fresh_side_clocks
desc: |
  All-count inverse clocks give a subcritical fresh-side upper budget.
  Full-conductor early-head joins and exact finite failures isolate the
  missing lower arrival estimate on one actual integer orbit.
tags: []
sources: []
created: 2026-10-26T10:34:14Z
updated: 2026-10-26T14:13:10Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/fresh_side_clocks

The upper estimate
[[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_index|L6009]]
allows all inverse counts and lengths and proves that fresh-side clocks
have finite total mass on any nonrepeating positive integer orbit.
The missing step is a lower arrival estimate: bounded physical source
height does not yet produce a competing source, or enough new entrances.
All statements here are author-recorded. No smaller-source JOIN
construction, no-divergence proof, cycle exclusion, or signed annular
energy bound is claimed.

## The argument and its open links

Use the shortcut map, \(x_s=T^s(n)\), \(A_s=3^{O_s}/2^s\), and
\(L_s=x_s/A_s\). The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|literal survival-transport route]]
retains its original interval, starts, weights, and stopping convention.
Its uniform signed estimate CUT remains open.

An alternative whole-conjecture supplier is JOIN: for each \(n>1\),
some point of its orbit also lies on the orbit of a positive integer
\(y<n\). Strong induction proves that this implies convergence, and
convergence supplies a join at 1. This equivalence is not a weaker
intermediate target.

For the divergent-orbit part, the present argument has these links.

1. A divergent positive orbit is nonrepeating.
   [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 gives finite real completion]]
   \(L(n)=\lim L_s>n\), and \(A_s\to\infty\).
2. The [minimum-completion normalization](inverse_efficiency.md)
   chooses a seed \(n_*\) in its tail class minimizing \(L(n_*)\).
   This minimum exists since every seed with completion at most
   \(L(n)\) is a positive integer smaller than \(L(n)\).
3. At a common endpoint \(x_N=T^M(y)\), with candidate clock
   \(c=3^P/2^M\), put \(\Theta=c/A_N\). Then
   \(L(y)=L(n_*)/\Theta\). A strict gain \(\Theta>1\) contradicts
   minimality. Equivalently, \(\kappa(x_s)=A_s\) at all times.
4. [[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 gives attained inverse maxima and an exact side recurrence]].
   [[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_index|L6009 gives their subcritical upper distribution and finite total mass]].
   These are upper constraints, not a supplier.
5. **[GAP ARRIVAL]** Construct full-guard integer words forcing a strict
   gain, or a lower fresh-side arrival budget incompatible with L6009.
   The required lower input is unknown. Finite predecessor counts do
   not separate old entrances from new ones.
6. Even exclusion of divergent orbits would leave the cycle part of C.
   [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 identifies nonexistence of coefficient-noncontracting integers with no divergence]];
   it does not identify that statement alone with the whole conjecture.
   **[GAP C]** The whole-C construction or consumer is not supplied here.

For an arbitrary divergent seed, the same normalization shows that
\(M_s=\kappa(x_s)/A_s\) eventually becomes constant. It starts at least
one, and every larger value comes from a source \(y\leq L(n)\).
There are only finitely many such positive integers; after a source's
first join, its relative clock is constant. This is a finiteness
observation, not a construction of a new source.

## The full guard and an actual early-head repair

A word \(v\) of length \(M\), odd count \(P\), and carry \(C_v\)
reaches a prescribed positive integer endpoint \(x_N\) exactly when

\[
 3^P\mid 2^M x_N-C_v,\qquad
 y=(2^M x_N-C_v)/3^P.                                  \tag{G}
\]

The full divisibility condition forces all intermediate integer
predecessors and their required parities. They are positive: nonpositive
integers are forward invariant. The endpoint identity yields

\[
 \Theta y=L_N-\frac{C_v}{2^M A_N}\leq L_N\leq L.         \tag{W}
\]

For a head \(a\) of length \(h\), count \(Q\), and carry \(C_a\),
followed by \(v\), the full guard is

\[
 3^{P+Q}\mid 2^{h+M}x-3^P C_a-2^h C_v.                \tag{GH}
\]

Even if the local source \(z=(2^M x-C_v)/3^P\) is integral, the
head still needs \(3^Q\mid2^h z-C_a\). Changing counts changes this
conductor; it does not remove it.

The source 19 illustrates both the obstruction and a legitimate repair.
The word 11001 takes 19 to 17. After the initial head 1, the local
source is 29 with word 1001. Locally, source 7 with word 11 reaches
the same endpoint, and the local carry difference is \(11-4\cdot5=-9\).
Retaining the original head would require \((2\cdot7-1)/3=13/3\).
The full count-three carry difference is \(31-4\cdot19=-45\), which
is not divisible by 27. Dropping that head gives a valid repair:
source 7 reaches 17 in two steps and two odd inputs, against five steps
and three odd inputs from 19. Its relative clock is \(8/3\).
This is an unequal-count, unequal-length example, not a universal recipe.

If \(2^h>L\), distinct competitors \(1\leq y<L\) cannot share the
first \(h\) bits with \(n<L\), because the parity bijection would give
\(y\equiv n\pmod{2^h}\). Any improvement must change one of those
early source bits. Enumerating those heads enumerates a finite source
set; it does not bound the sources' eventual hitting times.

## Why the simple run suppliers stop short

The exact one-run family is \(1^j0^i\), with
\(y=c2^j-1\) and endpoint \((c3^j-1)/2^i\), always subject to its
actual parities. The complete family within the physical source cap
has no strict gain at any of the 39 retained test endpoints.
Their actual joining words are replayed by the
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence/_index|integer-source evidence]].
Exactly 23 retained owners have the form \(1^j01\), whose endpoint
is \((c3^{j+1}-1)/4\). The other 16 need 9 to 37 symbols after the
initial odd and even runs; some use seven odd runs. These numbers
describe these witnesses, not optimal run counts or all joins.

There is an exact guarded family with a changed early head. For \(k\geq2\),
positive odd \(c\), and \(c\equiv(-1)^k\pmod4\), take

\[
 n=c2^k-1,\quad y=c2^{k-1}-1,\quad
 w=1^k00,\quad v=1^{k-1}01.
\]

Both paths reach \((c3^k-1)/4\), with odd count \(k\) and lengths
\(k+2\) and \(k+1\), so \(\Theta=2\).
Indeed, after the shorter initial odd run its value
\(V=c3^{k-1}-1\) is 2 modulo 4; its last two steps give
\((3V+2)/4\). The longer path's last two steps are even by the
same congruence. The family has no exhaustive stem assertion.
It misses 27, whose \(k=2,c=7\) fails the congruence.

No fixed number of odd runs reaches arbitrarily large endpoints from
a bounded positive source pool. Put \(b=\log_2 3\) and \(h=x+1\).
An odd run has length at most \(\log_2 h\) and multiplies \(h\)
by \((3/2)^j\), so takes \(h\) to at most \(h^b\).
Even steps replace \(h\) by \((h+1)/2\leq h\). Hence a word with
at most \(r\) odd runs starting at \(y\leq L\) satisfies

\[
 \text{endpoint}+1\leq(L+1)^{b^r}.                    \tag{RH}
\]

This excludes only a bounded-run supplier at arbitrarily large heights.
It permits an earlier join and permits unboundedly many runs.
The unbounded-run repair still owes (GH) on one fixed integer; later
run lengths are not free choices after the source has been chosen.

## Finite tests of lower clock bounds

For \(x_s=T^s(27)\), complete candidate-source orbits show
\(\kappa(x_s)=A_s\) for \(0\leq s\leq58\). The bound \(L_s<30\)
excludes every potentially improving source above 29, so this covers
every inverse length. The first strict gain is

\[
 x_{59}=23=T(15),\qquad \Theta=2^{58}/3^{36}.
\]

Visits to 31, 47, and 251 at times 3, 4, and 27 are allowed and
are not improving empty-word joins. At \(s=58\), the state 46 is
4 modulo 6 and \(A_{58}<3\), so its side source 15 supplies the
strict gain \(3/A_{58}\) without assuming a prior descent.
This strengthens the time-59 calibration in
[[theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/_index|L6006]]
to a weighted maximum over all inverse words.

At \(s=44\), however,

\[
 x_{44}=3077,\quad \kappa(3077)=3^{32}/2^{44},\quad
 z_{44}=9232,\quad \kappa(9232)=1.
\]

Thus the pointwise proposal
\(\kappa(3x+1)\geq\kappa(x)/100\) is false. Also
\(\beta_{44}=2^{44}/3^{33}<1/45\), refuting
\(\beta_s\geq1/(s+1)\) at constant one even at an existing odd side.
Completing all positive source orbits through 9232 proves these
maxima for every inverse length; larger sources cannot have clock
greater than one at those side endpoints.

For a window repair, let \(t>s\) be the first time
\(A_t\geq2A_s\). At \(s=43,t=45\), the ratio is \(9/4\).
The side endpoints 6154 and 9232 both have maximum clock one, and

\[
 \beta_{43}+\beta_{44}
 =\frac{43980465111040}{5559060566555523}<\frac1{100}.
\]

This refutes uniform payments \(1/4\) and \(1/100\) in every such
window with the original clock normalization. It does not refute
every positive constant, an eventual bound on a divergent orbit, or
an adaptive longer-window construction.

## The remaining lower input

L6009 proves, with \(\alpha=999/1000\),

\[
 N(\epsilon)\leq32(L/\epsilon)^\alpha,\qquad
 \sum_s\beta_s\leq32000L,\qquad
 \sum_s\beta_s^{1999/2000}\leq63968L^{1999/2000}.
\]

Therefore nonvanishing individual clocks are unnecessary for a
contradiction. It would suffice to force a divergent sum of the clocks
or their displayed subcritical powers.

There is a corresponding formulation in actual source heights.
Let \(K=8/(1-2^{-1/40})\) be L6000's reciprocal constant and
\(B=\exp(K/3)\). Any divergent source \(y\) has \(y<L(y)\leq By\).
If it enters the backbone through side \(s\), then

\[
 \frac{L(n)}{By}\leq
 \Theta_s(y)=\frac{L(n)}{L(y)}
 \leq\frac{L(n)}y,\qquad \beta_s\geq\Theta_s(y).          \tag{FP}
\]

A growing pool \(y\leq DS\), occupying more than
\(32(BDS)^\alpha\) distinct side basins, would therefore contradict
L6009. Equally, a positive proportion of times with
\(\beta_s\geq c/(s+1)\) would contradict its level-set bound.
Both are unproved lower suppliers, not consequences of (FP).

The missing extraction is **first-entry dispersion**. Sources that
already enter at the initial state remain predecessors of every later
endpoint and create no fresh side arrivals. For example, all
\(2^j27\) enter the 27 backbone at 27. Among sources through 64,
the first side entries on its prefix through time 59 occur only at
time 4 from 55, time 10 from 63, and time 59 from 15, 30, and 60.
The last three sources occupy one side basin, not three.
A predecessor count or word count cannot replace an occupied-basin count.

The full-conductor residual class at moving endpoints has not been
shown to contain enough small positive sources, nor to distribute them
over enough new entrances. Increasing the permitted inverse length or
window size alone supplies neither fact. This is the exact open link.

At a fixed endpoint there is a further restriction: for any
inverse-cost cap \(2^M/3^P\leq C\), only finitely many legal positive
words exist. Their sources satisfy \(y\leq Cx\); repeat visits multiply
the inverse cost by the reciprocal of a positive-cycle multiplier,
which is greater than one. Letting the count tend to infinity at a
fixed endpoint cannot manufacture bounded-cost positivity.
This does not restrict an unbounded moving-endpoint construction.

## Controls, source guards, and original weights

The exact 39-symbol example is

~~~text
w = 110110110110110110110110101010110110101
v = 1111111111111111111101011000100100
n = 1065252552699
y = 33289142271
endpoint = 1641776823974
~~~

Here both odd counts are 25, the lengths are 39 and 34,
\(y=(n-27)/32\), and \(C_w-32C_v=-27\cdot3^{25}\).
The gain is 32. There is no one-run source within \(L_{39}\) at this
endpoint. This replay does not re-prove the existing length-minimality
result in [inverse efficiency](inverse_efficiency.md).

For the formal periodic controls \((1^d0)^j\), \(d\geq2\), put
\(a=3^d-2^d\), \(b=3^d-2^{d+1}>0\), \(N=(d+1)j\), \(O=dj\).
Their negative fixed point is \(-a/b\), and the normalized ternary
carry is \(q=-a/b\bmod3^O\).
Since \(bq+a\) is a positive multiple of \(3^O\),
\(q\geq3^O/(2b)\) once \(3^O\geq2a\). Thus their physical heights
\(2^Nq/3^O\geq2^N/(2b)\) diverge. The zero-saving word controls
do not meet the bounded physical-height hypothesis; no positive
integer source is obtained by passing to their formal limit.

The original survival-model tests remain independent constraints.
The full-annulus
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/literal_survival/_index|literal-survival evidence]]
retains the counts 115 and 57 at horizons 231 and 259. The
conditional fair-word mean \(115P(259)/P(231)\) fails the
constant-three prediction, while the height-conditioned mean
\(1645913899/33554432\) passes that particular test. At \(N=16\),
the exact removal values are \(Z(29)=241/32\), \(Z(30)=363/32\),
prior removal credit \(81/32\), and deficit \(41/32\).
No new inverse-clock quantity repairs that gap by itself.

For \(3x-1\), the \(5,7,10\) cycle makes inverse clocks unbounded
and has stopped \(Z_4(H)/H^2\to1/36\). For \(5x+1\), the rare-head
count used by L6009 fails, and the original control has
\(\liminf Z_8(H)/H^2\geq1/9800\).
The finite orbit of 7 has 3,001 distinct states through time 3,000,
strict coefficient expansion throughout, and \(L_{3000}<1879/250<8\).
Completed orbits of 1 through 6 miss that prefix, so its backbone
clocks are maximal against every inverse length over that finite range.
This asserts neither infinite divergence nor finite global completion.
For multiplier five, the one-run formula is
\([5^j(3y+1)-2^j]/[3\cdot2^{j+i}]\); replacing 3 by 5 in the
plus-three formula would be an invalid control.

The argument uses one fixed positive source at (G), distinct positive
integer sources in L6009's binary-residue count, and distinct states
of that one source in its state count. It does not replace sources
27 or 31 by a formal word family, a new CRT lift at each horizon,
a 2-adic realizer, or a density.

## Post-mortem and next test

The one-run supplier fails on its complete finite first test; allowing
a later odd step repairs some witnesses but fixed-run height bounds
prevent an all-height supplier of that form. Full early-head changes
can succeed, as 19 and the guarded family show, but their conductor
does not reduce to a local residue check.

The subcritical upper budget changes the required lower target:
source heights may grow, provided enough distinct first entrances
appear. The next useful test is a full-conductor first-entry packing
construction with a proved source-height/count tradeoff, or a direct
consumer that bounds the original signed energy by this side budget.
Its first finite screen must distinguish the inherited sources
\(2^j27\) from the three occupied side basins through time 59,
and survive the exact time-43-to-45 window failure. A mere increase
in inverse depth, a generic predecessor-density citation, or another
same-count census does not establish that missing implication.

The [inverse-clock model comparison](inverse_clock_models.md) supplies
an exact Haar upper tail but shows why it does not construct a source
in the bounded positive lift. The [fractional-carry construction](fractional_carry.md)
keeps the complete conductor while allowing long extra-count heads.
It proves actual families through 81-to-71 and 511-to-447, applies
L6011's guarded composition and periodic limitation, and isolates
the remaining nonperiodic branch-choice input. Its exact losing-branch
certificates distinguish that input from merely choosing a legal odd
inverse or attaining negative carry. The arrival and whole-C gaps
above remain open.
