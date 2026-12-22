---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset10
title: Reaching 1 at modulus 10
desc: |
  One map gives complete reachability of 1 and complete divergence
  even on powers of 2 alone or powers of 5 alone. Nine rules strictly
  increase their inputs. The last resets to 1.
tags: []
sources: []
created: 2026-12-17T20:40:35Z
updated: 2026-12-17T20:40:35Z
---

# Reaching 1 at modulus 10

[[theory/models_computation/L14001_small_universal_maps/derivation/_index|..]]

[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers|powers]]: Powers of 5 enter the first increment loop. Powers of 2 enter at the
end of division by five. The two progressions of possible entries
force both primes for the full sets.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|rows]]: The same multiplication returns from both floor operations. The
narrow branch uses it once and the wide branch twice. Only exact
exhaustion on the narrow branch reaches the reset.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|word]]: A marked digit selects one of three operations. Preceding digits set
the jump length. Two missing increments and one extra increment
repair the failed second test.

***

**Theorem.** There is a fixed, effectively specified map
$f:\mathbb N_{>0}\to\mathbb N_{>0}$, rational affine on each residue modulo 10,
satisfying
$$
 f(n)=1\quad(n\equiv1\pmod {10}),\qquad
 f(n)>n\quad(n\not\equiv1\pmod {10}),
$$
whose inputs reaching 1 form a computably enumerable complete set under many-one
reductions. Its inputs diverging to infinity form the complement. Both questions
remain undecidable
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers|on powers of 2 alone and on powers of 5 alone]],
for the same map.

The fixed point 1 is the only cycle. Each orbit missing it increases through
distinct positive integers and tends to infinity. Thus the divergence set is
$\Pi^0_1$-complete.

The proof has three parts.

* The
  [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|ten-row construction]]
  implements three operations on a register $X$. One is division by five. Each
  of the other two uses a single floor. One multiplication serves both returns,
  applied once on one operation and twice on the other.
* The
  [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|arithmetic program]]
  uses a cyclic word of base-five digits. Each ordinary digit 1 that rotates
  also increases a counter. This saves a separate rotation rule. A single floor
  gives two different jumps according to digits in the preceding block, and a
  third jump when a counter test fails.
* Below we place a universal finite program on that word. The main issue is that
  ordinary 1s increase the counter even when the computation merely passes
  through an unrelated part of the word. We prescribe their total count on each
  interval between labels. By scaling the two counters differently, we make the
  number of long jumps on an edge independent of which counter is being
  increased.

The first two linked notes give the formulas and their local proofs. All
constants below concern the arithmetic program until the last section. They are
independent of the input to the universal machine.

## 1. The two counters

Use the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|virtual program]]
with two nonnegative counters $(a,b)$ and two moves
$$
 A=(-1,3),\qquad B=(1,-1).
$$
A first test requests A and takes B if $a=0$. A second test requests B and takes
A if $b=0$. Each has a specified successor for either outcome. A designated
failed second test halts. The letters A and B here denote the two counter moves.
In the scalar table in Section 8 the same letters denote floor operations, which
we call J and C in the word.

We recall the features needed for the placement. Here $H$ counts groups in one
pass and is local to this section. A pass starts at $(dH,0)$ and repeats
$A^{d-1}(BA)^k A$, with $d\ge2$ if $k>0$. Each group spends $d$ and creates
$3d+2k$ in the other counter. After $H$ groups the next A fails, taking B and
starting a drain of the second counter. The failed B ending that drain supplies
the first A of the following pass. Thus the only first test with $b=0$ needed is
the very first instruction, which can have a separate label with no incoming
edges. Every second test has $a>0$. The paired requests are safe even in the
final group since the first $d-1$ As leave at least one unit and have supplied
three or more units to $b$ when a pair is needed. At least one counter is
positive.

For completeness, at a guard the first counter is twice a positive register $r$.
The pass with $d=1,k=0$ triples it, and counting the $2r$ groups modulo an odd
prime tests divisibility by that prime. To update $r$ by $x/y$ with $y\mid r$,
choose a power of two $c$ with $cx\ge9y$, and write $cx/(3y)=u_0/v_0$ in lowest
terms. The next pass uses $d=2v_0$, $k=u_0-3v_0$, giving first counter $2cxr/y$.
The extraneous power of two is harmless for registers representing finitely many
counters by valuations at distinct odd primes. Increments and conditional
decrements on those counters suffice to simulate a fixed universal machine, for
example by coding its two tape halves as stacks and using a scratch counter for
push and pop. Use the universal interpreter of the
[[theory/models_computation/L14001_small_universal_maps/_proof|proof of L14001]].
Encode a paired unary input $i$ by starting the virtual register at $7^i$,
assigning prime 7 to the input and distinct odd primes other than 7 to the other
counters. The initial pair is $(2\cdot7^i,0)$. The finite control can direct all
halts through a single final drain, so just one second-test label has a halting
outcome.

## 2. The arithmetic at marked positions

Use $P,Q,z,K,D,W,t=26,\beta,\rho$ from
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|the local calculation]].
Write
$$
 \kappa=\rho+1/K=\frac{W+(P+Q)/(2K)}D.
$$
For clarity, the cyclic word $V$ of length $m$ has digits 0 and 1. Put
$M=5^m-1$, $h=M/(5^K-1)$. At a marked position the low end of $V$ is at that
position, and
$$
 X=Mw5^u t^v+V+h .
$$
Here $w\equiv-1\bmod25$ and $w\equiv1\bmod t^W$ are fixed by CRT. The three
register operations on residues $0,1,2$ modulo 5 respectively are
$$
 X/5,\qquad X+M+25M\lfloor X/M\rfloor,\qquad
 X+h(5^P-1)+h(5^z-1)\lfloor\beta X/M\rfloor .
$$
We use the exact stop on the third operation. No other residues occur on the
simulations. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|switch calculation]]
gives the following rules in units of digit rotations.

* A marked 0 is neutral and moves forward $K$. A marked 1 initiates a jump.
  Short and long jumps move $P$ and $Q$ respectively. Use the prescribed
  preceding fields, and digit zero immediately after every jump site.
* A first test is a marked 0 with the short field. At $u=0$ it makes a short
  jump instead.
* A second test is a marked 1 with the short field and an extra 1 two positions
  after it. It makes a short jump for $v\ge W$. For $v=1$ it makes an
  exceptional jump of length $2Q-P$, provided $5^u\equiv1\bmod t^W$. On this
  route use neutral sites until distance $D$, put an unmarked 0 at that
  distance, and require exactly $W$ background ones plus subsequent marked
  visits in $[0,D)$, **counting the two quantities together** and excluding the
  initial visit from the second quantity.
* Each ordinary jump needs $u\ge2$, $v\ge W$ before it. The switch exceptions
  are given above. For rotations between jumps we must keep $u$ positive until
  the rotation is performed.

If an edge of length $L$ has $j$ jumps, $n$ neutral visits, $F$ background ones
in its half-open interval, and $e=0$ or 1 failed second tests, then
$$
 \Delta u=Dj-L,\qquad \Delta v=F+n-Wj-e .                 \tag{1}
$$
This includes the repair at distance $D$. Indeed the failure skips two ordinary
increments and makes one extra increment there. In particular no condition on
the word is imposed by an ordinary **unmarked** 1 apart from its contribution to
$F$.

## 3. Sizes and exact counts

Take $N\ge100$ larger than the number of labels and the number of edges
combined, including both copies described below. Choose coprime $p>100N$, $q>3p$
and take
$$
 P=10p,\quad Q=10q,\quad z=Q-P,\quad K=2PQz.
$$
Write $F_0=100K$, $B_0=20NF_0$. Take $D,W$ as in the local calculation, with $D$
as large as needed after these constants have been fixed. In particular
$0.48<\rho<0.50$ and $0.48<\kappa<0.51$. Only finitely many lower bounds on $D$
depending on the already chosen constants will be used. The irrationality of
$\log_5 26$ permits arbitrarily large choices with the required congruence and
open interval for $\beta$.

Write $T=F_0D$, $B_*=200NT$. Give label $i$ offset $l_i=10iT$, starting at
$i=1$. Choose a very large integer $H$ and put
$$
 H'=\left(\frac{\kappa}{2}-\frac z{4KD}\right)H,
 \qquad
 M_0=\left(\frac{D K\kappa}{z}-\frac12\right)H+2D B_0 .
$$
Take $H$ a sufficiently divisible multiple of the order of 5 modulo $26^W$, so
that $H'$ is integral and $H,M_0$ are multiples of $2KD$. This is possible since
the coefficients are rational and $K\mid B_0$. Take $H$ as large as necessary
after $D,W$ are fixed. We have $H'>H/5$. Indeed the coefficient of $H$ in $H'$
tends to $\kappa/2$ up to an error $z/(4KD)$ that tends to zero, and
$\kappa>0.48$.

Use a circle of length $m=2M_0$ with copies of label $i$ at $l_i,M_0+l_i$. Every
continuing edge runs to the opposite layer. The input layer is zero with $a$
even, so the layer records $a\bmod 2$. The terminal failed second test has $a$
even at the end of its drain. Hence it suffices to place its halt in layer zero.
We need no outgoing route for the impossible failure in layer one.

Encode the counters at a label by
$$
 u=Ha,\qquad v=1+H'b.
$$
For an edge from $i$ to $j_{\rm dest}$ let $L=M_0+l_{j_{\rm dest}}-l_i$. The
requested changes are $(-H,3H')$ on an A edge or $(H,-H')$ on a B edge. We will
put exactly $F=\rho L$ ones in this interval. It is an integer since
$2KD\mid L$. Let $j_1,j_2,e$ be the counts of short, long and exceptional jumps,
so $j=j_1+j_2+e$. The necessary counts are
$$
 \begin{aligned}
 j&=(L+\Delta u)/D,\\
 j_2&=j/2-\frac Kz(\Delta v+\kappa\Delta u+e)-2e,\\
 j_1&=j-j_2-e .
 \end{aligned}                                                    \tag{2}
$$
Indeed the total length of the jumps is $Pj+z(j_2+2e)$, leaving
$n=(L-Pj-z(j_2+2e))/K$ neutral visits. Substituting this expression in (1) gives
(2).

The point of the two scales is that **on both kinds of edge** substitution gives
$$
 j_2=B_0+\frac{l_{j_{\rm dest}}-l_i}{2D}-(K/z+2)e.                \tag{3}
$$
These are positive integers between $10NF_0$ and $26NF_0$. The short count grows
without bound as $H$ grows. The total length of the jumps is a multiple of $K$
by (1)–(2), since $F,\Delta v,Wj,e$ are integers. It is less than $L$ for large
$D,H$.

## 4. Addressing the word

All marked visits are at multiples of 10. Describe a position by two horizontal
coordinates, modulo $q,p$ respectively, via
$$
 \text{position}\equiv Px+Qy\pmod {10pq}.
$$
These coordinates are unique by coprimality. Short and long jumps increase $x$
and $y$ respectively by one. The exceptional jump adds $(-1,2)$. A neutral visit
does not change either coordinate.

We keep track of the **full** phase modulo $K$ when choosing times. The
horizontal coordinates are used to exclude conflicts. A jump at position $r$ of
length $d$ allows the following jump at any $r+d+nK$, $n\ge0$, by filling in
neutral visits. Thus in an interval of length at least $K$ we can choose a time
of the required phase whenever there is adequate distance from the last jump.
The same holds backwards. A join across a long gap uses only neutral visits if
the phases agree. In the construction there is one such join per route, and they
agree by the total jump length modulo $K$.

Assign each directed continuing edge in each layer its own integer $c$ between
10 and $20N$, separated from the others by at least 5. Its private position is
$(-c,c)$. Its long middle part uses only short jumps along $y=c$. Distinct edges
therefore have distinct lines. During a portion using only long jumps at $x=-c$
the extra preceding 1 at distance $z$ is at horizontal coordinate $(1-c,y-1)$.
The other preceding 1 at distance $z-2$ is off the multiples of 10. The same
applies to the extra 1 at distance 2 after a second test and the halt field at
distance $Q-1$. They cannot act as unwanted marked requests.

We reserve windows of radius $B_*$ around 0 and $M_0$. Departures use the part
after the center of their window and arrivals use times near their target, which
is also after that center. Routes from the preceding layer wait at their private
positions from the **beginning** of the window until called for their arrival.
Inside the window the individual intervals $[l_i-T,l_i+T]$ are disjoint,
measured relative to the window center. In that interval finish incoming routes
and begin outgoing ones. Other routes are stationary at distinct private
positions. After all the departures, put a correction interval $[100NT,101NT]$
for extra long jumps of the outgoing routes. They then wait for the end of the
window. All waits use neutral visits.

## 5. Placing the jumps

The following fixed-length lists can be placed in intervals shorter than $D/4$.
The bounds on their sizes depend only on $N,p,q,K,F_0$. Increase $D$
sufficiently for all the lists, including the sum over all edges, to fit with
gaps of at least $4K$ between distinct jump sites. Indeed an assigned jump of
specified phase can be put into a slot of length $K$, so $6K$ per site suffices.
In particular, choose slots at least $4K$ away from the label on either side.
The only intended exception to the gap bound is the final long jump exactly $Q$
before a second test. There the fields are explicitly compatible. Define $R_0$
as the least multiple of $q$ at least $5000NF_0$.

### Departures

Use time relative to the source label. At a first test the A route stays at
$(0,0)$ while B jumps to $(1,0)$. At a second test B jumps to $(1,0)$ while A
jumps to $(-1,2)$. These are the only shared departure decisions.

* On the B route, in $(0,D/4)$ make one long jump from $(1,0)$ to $(1,1)$. Make
  between $R_0$ and $R_0+q-1$ short jumps on $y=1$ to reach $x=-c$. Then make
  $c-1$ long jumps there to reach $y=c$.
* On A wait at $(0,0)$ or $(-1,2)$ until time $T/2$. After a failed second test
  this includes the special repair at $D$, strictly between marked visits since
  $D\not\equiv2Q-P\bmod K$. In $(T/2,T/2+D/4)$ use fewer than $q$ short jumps
  along the original line to reach $x=-c$, then fewer than $p$ long jumps there
  to reach $y=c$. For the actual halting branch simply place the exact stop at
  the waiting position at a marked visit in that time interval. Use this one
  orientation in the definition of the halt bias.
* Hold each continuing route at $(-c,c)$ up to the correction interval.

The first long jump of the B route has its preceding horizontal signal at
$(2,-1)$. Both that signal and the line $y=1$ miss the waiting A route. All
subsequent vertical motions here are at their own $x=-c$, with preceding signals
at $x=1-c$. They miss the other private positions by the spacing of the $c$'s.
The early short runs on $y=0,1,2$ miss them as well.

### Arrivals

Use time relative to the destination. Reserve the last long jump from $(0,-1)$
at time $-Q$ for a second-test destination. For a first-test destination put it
at $-Q-T/2$ and finish with $T/(2K)$ neutral visits on $(0,0)$. Thus every
first-test destination allows a long final interval without boosts, and a
second-test destination can have final $v=1$. A first test with no incoming
edges needs no arrival.

Before the final jump, place the common final run of short jumps along $y=-1$.
From $x=-c$ an arriving edge uses the last $c$ of these. More explicitly the
$j$th jump counted backwards from the final long jump is $j(P+4K)$ earlier, and
is at $(-j,-1)$ for $1\le j\le\max c$ over incoming edges. These jumps give
identical suffixes for all edges that share them. Before joining this run, each
edge uses $p-1-c$ long jumps at $x=-c$ from $y=c$ to $y=-1$. Before that, for a
second-test destination only, use $R_0$ short jumps on $y=c$, ending at $x=-c$.
The start of this run also has $x=-c$ by the choice of $R_0$.

All these arrival motions fit in $D/4$ before the final jump. Schedule all the
incoming private short runs first, in separate intervals, then the vertical
approaches, also in separate intervals, and finally the common horizontal run.
Choose times backwards in the slots of the required phases. A route joining the
horizontal run can wait at $(-c,-1)$ until its departure. The run uses fewer
than $q$ positions, so it cannot visit $(-c,-1)$ any earlier. During the
vertical approaches different $x$ coordinates and the gaps between them protect
both the jumps and their preceding fields. The private short runs occur while
all other incoming edges are still on their own private horizontal lines. The
field of the final long jump has horizontal signal $(1,-2)$, away from all
private positions. At a second-test arrival its own 1 at $-Q$ is the allowed
preceding pulse of that test. Set every other digit strictly between that last
jump and the test to 0.

### The correction interval and the middle

Deduct all long jumps already prescribed on each edge from $j_2$. The remainder
is positive by (3), and a multiple of $p$. Indeed the departure reaches $y=c$,
the arrival starts at $y=c$, and (2) gives the correct total change modulo $p$,
including the exceptional displacement. Use exactly this many long jumps at
$x=-c$ during the correction interval, returning to $y=c$. The number is at most
$26NF_0$ per edge. Use separate time slots as before. Since all other tracks are
at private positions these motions and their signals are disjoint from them.

From the end of the source window to the beginning of the target window there
are $L_*=M_0-2B_*$ positions. All remaining jumps are short. Their number $r$
tends to infinity with $H$, and $rD/L_*\to 1\pm z/(DK\kappa-z/2)$, where the
sign corresponds to the change in $u$. This follows by subtracting the bounded
number of endpoint jumps from (2). In particular $D/2<L_*/r<2D$ for sufficiently
large $D,H$.

Place these jumps at the midpoints of $r$ equal subintervals, allowing
displacements at most $20NK$ to respect phases and separate different edges. To
justify this, schedule one edge at a time. In each tolerance interval the phase
is already determined by the source and all the jump lengths so far. Each
previously placed edge excludes at most one interval of radius $4K$ there, since
$D$ is sufficiently large compared with $NK$. More than $40N-2$ positions have
the required phase and each exclusion removes at most nine. Thus each choice is
possible. These jumps are all on the private lines $y=c$, so even neutral visits
from other edges cannot interfere. At the end the phase agrees with the
backwards placement of the arrival by (2). Fill all remaining gaps by neutral
visits. The long gap across the join contains no unintended jump.

This constructs every marked itinerary over both layers. The only repeated sites
required by different active itineraries are common label decisions and
identical arrival suffixes. A site at which several routes merely wait has the
same zero assignment for all of them. The off-site 1s in the jump fields were
checked above. In particular the path through a vertical strip is never run
concurrently with another moving horizontal path through that strip.

## 6. Filling the background word

Prescribe the fields of
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|the local rules]]
at the scheduled locations. Use no optional preceding pulse on a short jump
except the one at a second-test arrival. Use a zero at distance $D$ after each
second test. This position is outside every jump field by the departure
schedule. Reserve all multiples of 10 as zeros except for prescribed ones. This
protects every neutral visit. Between jump sites at least $4K$ apart the fields
cannot overlap. For the exceptional pair of sites at distance $Q$, the long gate
uses preceding pulses at distances $z,z-2$ from its own site and these are more
than 4 positions before it. Its 1 is the only pulse inside the short gate's
preceding field. The assignments therefore agree.

Arrange background counts as follows. At the labels, at the window centers and
at the ends of the word prescribe cumulative counts $\rho l$ at position $l$,
integers by divisibility. At distance $D$ after a second test prescribe the
increase in count since the test to be $W$ minus the number of marked visits
strictly between those positions on the exceptional route. That number is
$D/K+O(1)$ since the marked visits are $2Q-P+jK$ for $j\ge0$. Thus the
prescribed count differs from $\rho l$ by a bounded amount. These cuts have gaps
at least $D$.

Subdivide the gaps into intervals of integer lengths between
$\lfloor\sqrt D\rfloor$ and $2\lfloor\sqrt D\rfloor+1$, prescribing the nearest
integer to $\rho l$ at the new cuts. In each interval the number of forced
entries beyond the reserved multiples of 10 is bounded independently of $D,H$.
In the windows there are only boundedly many prescribed fields, since all the
bounds on the lists were fixed before $D$. In the middle, successive jumps on
each edge are separated by at least $D/3$. The fields have bounded lengths.
Therefore, for large enough $D$, there are enough free digits to realize each
required count, since $0.48<\rho<0.50$. Fill arbitrarily with that number of
ones. The result satisfies the exact repair conditions and exact label-to-label
counts, as well as
$$
 \bigl|F(I)-\rho\,|I|\bigr|=O(\sqrt D)
$$
for any interval $I$ of rotations, including intervals crossing the end of the
word. Here $F(I)$ counts its background ones. This follows by using the adjacent
cuts at its two ends.

## 7. Checking both budgets throughout

For an ordinary portion with $r$ jumps and length $l$ between marked visits,
write $d_i$ for the jump lengths. By (1),
$$
 \Delta u=Dr-l,\qquad
 \Delta v=\kappa l-Wr-\sum_i d_i/K+O(\sqrt D),
 \tag{4}
$$
with an extra $-1$ for a completed exceptional repair. The error is uniform in
the length, by the background count. For cuts between marked visits the same
estimate holds with an additional bounded error in $v$ from the two partial
visit intervals. One can count the boost and the cost of a jump at its starting
position. Between rotations $u$ decreases by one per rotation and $v$ can only
increase outside the jumps and the prescribed repair.

Here are detailed margins. All counts can first be computed formally by the
planned itinerary. We show that it can in fact be followed. The incoming
endpoint values follow formally from (1)–(3), so it is legitimate to verify the
last part backwards.

**Departures.** An A route starts with $u\ge H$. This covers the entire source
window. On a failed second test $v=1$ and the first $D$ rotations have the
explicit repair of the local calculation. At its end the data are $w5^u$ with
the original $u$, and the next rotation is funded. In the other A case the first
marked visit is neutral. No ordinary jump is needed before $T/2$. At that time
there have been at least $.48 T/2-O(\sqrt D)$ background ones, more than
sufficient for the initial list of at most $p+q$ jumps, even allowing the
initial cost $W+1$ on a repaired branch. This also funds the halt if taken.

A B route starts with $v\ge H'+1$. All its costs in the source window are
bounded independently of $H$. Its immediate short jump, including the switch if
$u=0$, supplies $D$ units. These suffice for the entire first burst in $D/4$,
after which at least $R_0D$ additional units have been provided. Thus the time
to the end of the source window, at most $200NT$, is covered with ample reserve.

For the A routes the correction interval starts at least $90NT$ after the label.
By then there have been at least $.48\cdot90NT-O(\sqrt D)$ background ones, with
earlier costs of at most $(p+q+2)D$. Its cost is at most $26NF_0 W<14NT$, easily
covered even if all of its jumps are consecutive. In particular at the beginning
of the middle part both $u$ and $v$ are greater than $10NT$ on both kinds of
route.

**Arrivals.** At every first-test destination having incoming edges,
$v\ge H'+1$. It can cover every possible loss backwards within the target window
since $H$ was chosen last. The suffix of at most $p+20N$ jumps ends at least
$T/2$ before the destination. Thus the backwards value of $u$ before this suffix
is at least $T/2-(p+20N)D$, even with zero terminal $u$. The final neutral
visits spend the available $u$ up to the label, never exhausting it early.

At a second-test destination $u\ge H$, enough for the entire window in either
direction. All the arrival jumps are compressed into less than $D/4+Q$ time
before the destination. The last long jump contributes only its bare pulse after
paying $W$. Thus $v$ immediately before it is $v_{\rm dest}+W-1\ge W$. Moving
back from any jump to the preceding one in this list, at most $D/4+Q$ increments
could have occurred, and $W>.47D$. Hence $v$ immediately before each preceding
jump increases by more than $.2D$ in this backwards calculation for large $D$.
This includes $R_0$ private short jumps. Waiting earlier in the window costs at
most $210NT$ in the backwards direction, much less than $.2DR_0$. Consequently
on entry to the target window both budgets again exceed $10NT$ at either kind of
destination. For the first-test case the long neutral wait back to the beginning
of the window supplies the stated margin in $u$.

**Middle.** At any distance $l$ into the middle, the number of short jumps taken
differs from $lr/L_*$ by at most two by the midpoint placement. All jump lengths
equal $P$. Thus (4) gives each budget by linear interpolation of its endpoint
values with an error at most $3D+O(\sqrt D)$. Both stay more than sufficient for
every required rotation and jump. These bounds prove legality, including the
extra precision $u\ge2$ at ordinary jump digits. No other counter tests can
occur.

All largeness choices can also be made by finite search. After fixing the
virtual program and the horizontal coordinates, enumerate $D,W$ satisfying the
local numerical constraints and then the divisible scales $H$. The field, count
and budget conditions are finite tests on the finitely many planned edges. At
each source use the least allowed value of each positive virtual counter for
that branch, respecting the destination conditions. Larger values only raise the
budgets, and the required residues at zero tests follow from $H$ and $w$. The
estimates prove that sufficiently large choices succeed. Equivalently one can
dovetail the searches. This establishes effectivity without the need to
calculate a quantitative bound for rational approximation of $\log_5 26$.

## 8. Compiling the program

Initialize at the first label with the given virtual input, using
$X=Mw5^{Ha}26^{1+H'b}+V+h$ in its initial orientation. The preceding placement
and the local arithmetic prove by induction that the exact stop occurs precisely
on the halting computations. All other computations continue with legal inputs
forever.

Apply
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|the three-operation compiler]]
with its passive offset zero, its A equal to our jump operation J, and its B
equal to the increment operation C. The register residues are
$r_H=0,r_A=2,r_B=1$. Every jump input is $2\bmod25$, including both switches and
halt, and $(r_B-r_A)/(r_H-r_A)=3\bmod5$. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|depth estimates]]
put the continuing J depths below $k=51UM/100$ and the C depths strictly between
$k$ and $2k$. The only exact J is the halt. These are precisely the hypotheses
of the compiler. Its letters $k,K,D$ are new scalar parameters, independent of
those used in the word construction.

For reference the resulting ten classes in the scalar coordinate $y$ before
translation are as follows. The projection parameter $t$ in the compiler is 2
modulo 5.

| $y\bmod2$ versus $y\bmod5$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| even | normalize | enter H | J loop | enter C | transfer |
| odd | shared helper | C loop | reset | enter J | H loop |

The normalization divides by $10/I$ for a suitable integer $I>10$. The helper
multiplies by a fixed integer. The other nonreset rows are the padded integer
affine formulas specified in the compiler. The J return uses the helper once and
the C return uses it twice. The H exit goes straight to transfer. The reset is 7
modulo 10 before translation. Translating by a sufficiently large integer
congruent to 6 modulo 10 sends this class to 1 modulo 10 and makes all nine
other formulas strictly increase their positive inputs.

Only the starting integer depends on the input of the universal machine. It can
be computed by the two unit conditions in the compiler (oddness and the marker
modulo a power of 5). Each simulated instruction takes finitely many scalar
steps. Halting gives a reset to 1, while every continuing orbit of the
simulation strictly increases without bound. On the entire domain every orbit
either reaches the fixed point 1 or tends to infinity. Enumeration by iteration
and the reduction prove the theorem.

For any affine modulus the class of 1 intersects the reset class infinitely
often, so its formula is constant 1. It must be contained in the reset class,
proving divisibility by 10. Replacing reset by the identity preserves divergence
and gives the same least modulus since the identity is the only rule of slope
one. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers|two power entries]]
give a stronger lower bound for realizing the full sets of seeds.

## 9. Reading the stopped output

Keep the translation of the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers|power construction]].
For the output encoding start instead at the decision point in the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|scalar table]],
with paired input $i$ as in Section 1. Choose a fixed prime $p$ outside 2, 5 and
the prime factors of the numerators and denominators of all nine nonreset
slopes. In addition to the marker conditions impose $\mu\equiv p^i\bmod p^{i+1}$
on the positive integer lift. The Chinese remainder theorem permits this extra
condition.

Apply the successive affine formulas of the actual orbit also to the decision
center $C$, without using that second value to select rows. Each step multiplies
the difference by a unit at $p$. The entry formulas take the projected center to
the loop center after the padding is removed. On a return the helper and
transfer identities give $C$ again. At the exact A stop the depth is zero, so
the center is $o_A$. As a result, if $z$ is the positive integer on first entry
to the reset class,
$$
 v_p(z+J-o_A)=v_p(2^{a+UX}\mu)=i.
$$
Here $J$ denotes the translation. Restore $z$ by adding one to the nonnegative
stopped value. Simulate the counter interpreter on the recovered code for at
most $z$ instructions. This bound suffices since each instruction required at
least one scalar iteration and every step strictly increased the positive input
up to the stop. Return zero on timeout or if the valuation argument is
nonpositive. This decoder is total and the stopped computation on an undefined
input runs forever.

The
[[theory/models_computation/L14001_small_universal_maps/evidence/_index|finite checks]]
exercise the switches and the ten residues separately. The construction of one
word carrying all paths uses the estimates above.
