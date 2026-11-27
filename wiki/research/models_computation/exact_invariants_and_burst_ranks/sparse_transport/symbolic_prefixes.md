---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_prefixes
title: "Compatible prefixes and the original-source selection gap"
desc: "Paid negative-cycle heads, mixed-prime prefix compression and complete finite exclusions; transient shadows and the positive residual estimate remain open."
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:30:00Z
---

# Compatible prefixes and the original-source selection gap

***

The target is the all-source occupation estimate in the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|complete transport sketch]],
or an actual smaller-source producer that proves termination by induction.
The construction keeps each original atom a(j,v)=2^-j v^-2 and record
R=2^j v, even while its actual state grows or merges with another label.
All claims below are author-recorded. Finite exclusions concern the stated
grammar, meeting window or height bound; they are not nonterminating orbits.

## The links and their standing

The exact quotient, positive core reduction and labelled correction
interface are proved in L5150, L5157 and L5162. A literal merger gives
delta_z-delta_p=(I-L)k. If it pays its original record, its full-vector
occupation correction is summable over every primitive unit and every
valuation tail. The constructions below add possible mergers and remove
arbitrary prefix cutoffs. They still leave two alternative target gaps:

1. **Production, open:** force each nonabsorbing original source to have
   an actual smaller canonical partner, with a proof covering its own
   parameters. Qualitative unrestricted production is convergence-equivalent.
   A prescribed quantitative payment is an additional supplier condition.
2. **Residual occupation, open:** for the complete positive process f_t,
   prove ||sum_(t<N)f_t||_2^2=o(N). Each label has finitely many paid
   resets and then follows an actual tail. The signed correction bound
   leaves this positive tail uncontrolled.

Under termination of every smaller state, a nonabsorbing x has a smaller
merger partner if and only if H(x) has ordinary descent, if and only if
x terminates. Forward descent gives a smaller odd part and canonical
state; a merger with a terminating smaller state gives termination and
eventually a visit to 1. The absorber is the separate base case. This
equivalence does not preclude proving production constructively.

## A paid head that preserves the low-secondary condition

[[theory/models_computation/sparse_transport/L5164_negative_seventeen_cycle_heads/_index|L5164]]
uses the native 3x-1 cycle through 17 as a source of literal 3x+1 words.
For any odd phase c in {17,25,37,55,41,61,91}, k>=1 and positive
odd n with 3^(7k) dividing n+c, put

\[
p=2^{11k}\frac{n+c}{3^{7k}}-c.
\tag{1}
\]

Then T^(11k)p=n and Q^(2k)pi(p)=pi(n). Its coefficient
rho=(2048/2187)^k pays the eighth-power charge 2k because
2^82<3^52. On an excursion rung n_i=1+4^i3^(d-i)u the combined
charge is i+2k, with sufficient guard

\[
2^{82k+13i}\le3^{52k+6i}.
\tag{2}
\]

For the coupled class

\[
H(z)=2^{16}(28223+2^{60}81z)-1,
\quad u(z)=22834846+2^{76}z,
\tag{3}
\]

the exact condition 1+8u=0 mod 3^117 permits i=2,c=17,k=17,
with charge 36 and 2^1420<3^896. It preserves the first excursion
depth d=4 and the secondary depth s=v3(1+128u)=1. Thus that
low-secondary type is not by itself an obstruction to paid composition.
The least residue is reconstructed in L5164; it is not z=0.

The complete finite test considers every evolved Q state before its
first canonical rank below the original R. At each state it takes every
excursion rung, every root of its finite pi-fiber, all seven odd phases,
and every k allowed by v3(n+c)//7. No arbitrary head-depth cap is used.

| Original state | Q roots | Eligible composed heads | Partner below original R |
| --- | ---: | ---: | ---: |
| (16,28223) | 21 | 0 | 0 |
| (55,1) | 19 | 0 | 0 |
| (163,1) | 110 | 21 | 0 |
| (487,1) | 341 | 25 | 0 |
| (1459,1) | 1099 | 55 | 0 |
| (24,1104508127) | 22 | 0 | 0 |
| (19,1) | 14 | 0 | 0 |
| The class (3) at z=1 | 18 | 0 | 0 |
| The class (3) at z=2 | 17 | 0 | 0 |

This refutes completeness of this grammar in these windows. Increasing k
cannot repair a root whose relevant valuations are all below seven.
Choosing a successful residue of (3) does not transport the atom at z=0.

## Mixed-prime prefix compression and exact realization

[[theory/models_computation/sparse_transport/L5165_mixed_cycle_prefix_compressor/_index|L5165]]
replaces a bounded offset panel by an exact family. For H=2^jv-1,
take a positive odd integer

\[
y=2^{j-k}v/3^i-c_0,\quad 1\le k\le j,\ i\ge0,
\tag{4}
\]

where the positive shadow c0 has power-of-three denominator. Its first
L=j-k letters follow the native 3x-1 shadow. If that shadow ends at
integer c after q odd letters, literal integrality forces q>=i. Put
q0=q-i. The aligned actual pair, at clocks j and L, is

\[
X=3^jv-1,\quad Y=3^{q_0}v-c,\qquad
A=3^{j-q_0},\quad B=Ac-1,
\quad X=AY+B.
\tag{5}
\]

For c in the fifteen phases of the cycles through 1,5,17, there are
at most 15j residual pairs. The free list is only a relaxation.
For each selected pair, exact positive inverse words of length j-k
and q0+i odd letters recover every realization for
k+i<=j-q0. They also reconstruct c0 and its exact denominator 3^i.
Thus both prime conditions survive, with no imposed offset or i cap.

The pair evolves by its actual parity bits:

\[
A'=3^{e_X-e_Y}A,\qquad
B'=\frac{3^{e_X}B+e_X-A'e_Y}{2}.
\tag{6}
\]

A slope-matched class merger has A=1,B=0. It cannot occur before
the alignment in (5). Testing these pair trajectories at every evolved
Q source, stopping before the first smaller quotient state of the
**original** source, gives the following complete finite grammar scope.

| Original | Q sources | Residual pairs tested | Class-merger phases | Compatible mixed prefixes | Partners below original R |
| --- | ---: | ---: | ---: | ---: | ---: |
| (16,28223) | 21 | 1005 | 68 | 37 | 0 |
| (24,1104508127) | 22 | 1380 | 97 | 48 | 0 |

Prefix counts count certificates, not distinct partners. The k=1,i=0
subfamily gives 23 and 28 prefixes respectively. This class-merger
test does not exclude isolated numerical meetings with A unequal to one,
other clock lags, shadows not captured by the fifteen phases, or later
meetings. The bounded-height closure below has a different, stronger
scope within its own finite height envelope.

An explicit positive subfamily takes odd d<j,
c0=(2^d+1)/3 and beta_d=(2^(d+1)-1)/3. Then y=(H-beta_d)/2 has
prefix O E^(d-1) O^(j-1-d), ending at 3^(j-d)v-1. At (55,1),
d=3 gives quotient clocks (7,8), and d=5 gives (7,10); both pay the
original record. The latter partner has canonical rank below 2R/9.

There is also a full class identity

\[
H=2^{55}-1+3\cdot2^{81}z,\quad y=(H-5)/2,
\qquad T^{81}H=T^{80}y\quad(z\ge0).
\tag{7}
\]

The base words each have 63 odd letters; their affine slopes and
intercepts agree after substituting y. The binary increment preserves
their complete words. The factor three keeps both representatives
canonical. Counting their even runs bounds the total quotient-prefix
length by 15, and rank(y)<R/2 pays that charge. A new endpoint binary
digit can change the individual quotient clocks: the H-side clock is
six at some lifts, so fixed clocks (7,8) are not a whole-class assertion.

## Complete incoming bounds and the unchanged source

[[theory/models_computation/sparse_transport/L5166_bounded_height_inverse_closure/_index|L5166]]
proves a bound on every incoming halving tail. For source-rank bound B,
put J=floor(log2 B), V_B=floor(B3^J/2^J) and F(B)=floor((V_B+1)/2).
Every source of rank at most B has next rank at most F(B). For a target
fiber m_i, enumerate all ell>=1 with 2^ell m_i+1<=V_B and filter
the resulting source by its exact rank. Two iterations give every
two-head partner of rank at most B without a guessed intermediate bound.

| Original | Pre-descent targets | Complete incoming trials | Smaller two-head partners |
| --- | ---: | ---: | ---: |
| (16,28223) | 21 | 5445 | 0 |
| (55,1) | 19 | 20137 | 0 |
| (24,1104508127) | 22 | 21379 | 0 |
| (19,1) | 14 | 1488 | 0 |

At (16,28223), repeatedly adding all incoming states of rank at most
B=14979412324540, from all 21 targets, exhausts a closure of 32868
states after 1487799 incoming trials. None is below original rank
1849622528. Any smaller partner meeting one of these targets must
therefore exceed this height envelope somewhere along its Q path.
This covers arbitrary inverse depth inside the envelope.

A capped search is not such a certificate. The known (55,1), d=3
partner has a maximum rank of 87224605504560089535585254 on its
two quotient prefixes, below the envelope 174449211009120179071170508.
A height-priority enumeration can miss it while still having a nonempty
queue. Only the exhausted principal closure supports a negative conclusion.

## Exact boundaries and failed global inferences

A principal-source candidate p=1647545611 has
T^95(1849622527)=T^14 p. Its quotient clocks are (21,6), at
(1,164940595), exactly the original's first canonical descent. Ordinary
descent already occurs at clock 94. This is a valid merger, but not a
strictly earlier shortcut. It also fails charge 27 and has
(p+1)/1849622528>8/9. The finite tests stop as soon as the odd part
of the H-side value has smaller canonical rank, including at the
beginning of the final even run; an interior meeting in that run is
not counted as an earlier quotient meeting.

A universal strictly-early partner is false even without a grammar
restriction: H=7 has pre-descent quotient states (3,1),(1,7).
Every smaller state, (1,1) or (2,1), maps to (1,1), so cannot meet
either. The target allows later meetings and is not refuted.

An unqualified ban on ternary sideways partners is also false:
283=6*47+1 and T^26(47)=283, a meeting at H-side clock zero.
Here (d,s)=(1,3), outside a low-secondary s<=1 restriction, and
the meeting is not slope-matched. Sampled zeros do not prove either
of those narrower restrictions universally.

The full summable ancestor mass cannot by itself contradict a least
nonabsorbing component. For M>=2,

\[
\sum_{2^jv\ge M}2^{-j}v^{-2}\le\frac{2\ln M+6}{M}.
\tag{8}
\]

For v<M/2 the j-tail is at most 2v/M; for v>=M/2 use its full
sum one and the square-summable v-tail at most 4/M. The harmonic
bound proves (8). A surviving component can have finite positive mass
including its least atom. Only that least label is forced to reject
every smaller-rank reset; larger labels in the same component may reset.
The component's linear ray energy or quadratic cycle energy then remains
consistent with all correction bounds. A larger ancestor census alone
does not repair this failure.

A finite fixed-word catalogue misses the mixed-prime balls of
[[theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay/_index|L5152]],
with H=-1 mod 2^D and H=1 mod 3^D. The relevant limiting pair is
(-1,1). The obstruction allows unbounded parameter macros and changing
actual roots. Compactness also leaves finite size-threshold exceptions
to be covered explicitly. High dimension does not imply that an integer
exclusion theorem is impossible: fixing binary digits at positions
100r+99 to one gives a closed set of dimension 99/100 containing no
nonnegative ordinary integer. This countermodel is not a Collatz theorem.

Successive sparse states satisfy the exact four-term identity
3^jv+2^e=2^(e+k)3^s v'+1. Finiteness with two fixed unit values,
even if separately proved, would not control a surviving source moving
through growing units. Its weight remains its original a, not a evaluated
at the current large state. No S-unit theorem is a premise here.

## Cost repair and the remaining transition

[[theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport/_index|L5167]]
allows a constant decrease R_new<=(8/9)R_old with local correction
norm at most c ln R_old+d. The finite whole-source moment
sum a(1+ln R)^2<=66 pays the total correction, together with the
old charge-paid rules. A long literal macro need not fail solely
because it cannot pay its full length under the eighth-power rule.
Its own logarithmic cost and original-record contraction must be proved.
This repair still supplies no bound on the positive residual occupation.

Two exact local phases remain available for a different continuation.
For X=2Y+c on a known negative-cycle phase, equal actual parities keep
A=2 and evolve c by S. If Y=2^(Lr)z-c with z positive odd and Y>0,
each complete cycle consumes L binary digits of Y+c. At its first
mismatch the pair becomes (A',B')=(6,(3c+1)/2) for odd c, or
(2/3,c/2-1/3) for even c. For the other phase X=3^h2^r z-1,
Y=2^r z, the next r mismatches have carry -1 and grow h to h+r;
their exit is given in L5165. Both compress arbitrarily long runs
using a finite fuel belonging to the current positive pair.

What is missing is a bound or selection rule across repeated re-entry,
with the unchanged original label and both prime guards. The first
phases themselves are tested; no global decrease has been found.
Alternatively a supplier must handle transient shadows at the end
of the binary reserve or genuinely later compatible meetings.
Adding more repetitions of the same captured-cycle grammar, relaxing
its realization conditions, or replacing the original record by the
larger current rank does not address this link.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/prefixes/_index|retained executable evidence]]
states exactly which finite assertions it checks. Native 3x-1 cycles
5 and 17,41, and native 5x+1 cycles 13 and 17,27 retain quadratic
positive energy; the infinite ray retains linear energy. The new
literal words fail on these maps. No control, positive integer, or
unequal-time collision is removed from the unresolved target estimate.
