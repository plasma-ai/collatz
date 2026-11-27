---
name: research/g0_cycles/nonaffine_words/source_coupling/native_excursions
desc: "Native half-source counterexamples force period-first rank and permit long transients; finite expression graphs do not cover them."
tags: []
sources: []
created: 2026-10-29T03:56:06Z
updated: 2026-10-29T03:56:06Z
---

# research/g0_cycles/nonaffine_words/source_coupling/native_excursions

***

**Standing.** Author-recorded exact finite tests; all sources here have conductor greater than one. [[theory/g0_cycles/L11644_native_pair_excursions/_index|The two complete native counterexamples]] delimit the strengthened pair suppliers. They do not refute ordinary coverage.

## Height trapping and maximum-first rank

Every original pair seed z=oddpart(x_i+x_j), i<j, satisfies 0<z<M.
The height-trapping repair asks for a nontrivial return whose *entire forward
trajectory* remains below M. Such a return would allow a maximum-first
well-order instead of relying on unknown period control.

| Source records | Success below M | All seeds exit or reach x=d |
| --- | ---: | ---: |
| Retained 164 | 163 | 1 |
| Generated 5313 | 5272 | 41 |

There were no time-guard failures in this test. On the 42 failing records,
remove the height restriction and follow **every** original pair seed to
its first actual cycle. All close; none reaches the step or height guard.
Thirty-seven of these records then have a nontrivial eventual target with
maximum below M. Thus a temporary excursion is already necessary for that
repair. On five records **no** pair seed reaches such a target, even after
arbitrary transients, because every seed's actual eventual cycle is known.
All 42 retain an original (K,M) descent. In particular a switch to
maximum-first rank is not a repair on the tested native domain.

[[theory/g0_cycles/L11644_native_pair_excursions/_proof|The complete maximum-control witness]]
has d=q=24917, counts (40,64), minimum 95915>3d and maximum 6942865.
Its 768 distinct pair seeds all close: 16 reach x=d, 13 reach period-20
cycles, 14 reach period-40 cycles, and 725 reach a period-2937 cycle.
Every nontrivial target maximum is at least the source maximum. The
smallest successful target maximum is 7077541, reached for example from
seed 149753 after transient 49. A faster successful seed 179075 has
transient 17 and target maximum 10401157. No original pair seed starts
on a lower-rank target cycle. The proof retains the complete word, all
outcome counts, full conductor checks and literal replay.

**Additional finite coverage check.** To test whether this thin successful
basin marked an imminent failure of the original supplier, exhaust the
specific native cell (d,K,A)=(24917,40,64) with minimum at least 3d. The
exact inequality (3*32+1)^40 < 2^64*32^40 bounds every such cycle minimum
below 32d. Enumerate odd minima in [3d,32d), discard multiples of 3 and
nonunits modulo d, follow at most 40 rows, and require primitive closure,
clock 64, full conductor d and a plus-linked equal half. There are 16 such
sources, with minima

    77003,88267,95915,117707,119863,122971,125047,129259,
    132779,147059,165979,168379,169435,172147,179371,210227.

Every one has an original-pair lower-rank witness. This is completeness
only for this specified native cell and minimum range. It is neither
ordinary coverage nor a census over all positive forcing or all clocks.

**Standing and post-mortem.** The two proposed height/maximum assertions
are false on the native half domain. The example forces retention of
period-first rank there and permits large upward excursions. Positivity of
the starting pair is proved; a forward height trap is not. The native
failure does not supply an ordinary counterexample, since its full
conductor is 24917. An ordinary-specific height theorem using both
cancellations is still unknown, not excluded by this example.

## Finite source-expression graph

To avoid merely hoping that a seed closes, construct all short-rank cycles
in a finite graph of source expressions, checking the *actual* literal edge
at every state. The graph is built from the source and its forcing before
any target word is supplied. Its soundness is elementary; coverage is the
missing assertion.

First obtain a safe height ceiling B for every positive cycle of period
k<=K. Let m be 3 or 5, u=|d| and choose b at least the least integer for
each 1<=k<=K satisfying

    (mb+1)^k < 2^ceil(k log2 m) b^k          if d>0,
    (mb-1)^k > 2^floor(k log2 m) b^k         if d<0.

No logarithm is evaluated approximately: the exponent is the bit length
of m^k, or one less. Multiplication of the literal rows proves min(x)<ub.
For a positive row, x_next+u <= (m/2)(x+u). Consequently

    B=floor(u(b+1)(m/2)^K)+1

is a safe bound for the maximum of every desired cycle of period at most
K. Thus this height cutoff does not discard a lower-rank target. It does
not assert that a transient remains below B.

For offsets c in a prescribed finite set, form positive states

    z=oddpart(2^r x_i+x_j+c d),  r>=0,

and then the signed repair

    z=oddpart(abs(s*2^r x_i+x_j+c d)), s in {-1,1}, r>=0,

omitting zero numerators and restricting z<=B. All i,j are allowed. These
are complete all-exponent banks, not an arbitrary cutoff on r. Indeed, if
b0=x_j+c d is nonzero and r>v2(b0), the denominator of the odd part is
exactly 2^v2(b0). Once the leading term has its eventual sign and z>B,
all later r are outside. When b0=0, every r gives x_i. This proves finite
enumeration of the stated class.

Put an edge z->T_(m,d)(z) exactly when its literal positive output is also
in the bank. A nonpositive numerator has no positive edge. Every graph
cycle gives its positive integer phases and their exact valuation word;
the independent word reconstruction checks full determinant admission,
primitive closure and the original rank. Each phase keeps its expression
witness (i,j,r,s,c,h,sign). This proves sound forward output on any found
cycle. It does **not** give an inverse desubstitution without additional
source decoration; retaining the entire source word only recovers a source
already supplied. No new inverse or coverage theorem is claimed.

Run the positive graph and its signed repair for c in {0}, {-1,0,1}, and
{-2,-1,0,1,2}. On the difficult forcing-24917 source, b=387 and
B=106900033183055. The largest positive bank has 199521 states; its signed
repair has 395462. Both have exactly two cycles: the original source and
x=d. Neither has a nontrivial lower-rank output. The full signed bank with
c=0 already has these two cycles. This is a finite exact failure on the
correct native half domain despite the 13 successful freely iterated pair
seeds in the height-trapping example.

The same first test included the 186793 pair-terminal source, the forcing-13
trace failure, the prime-44835377399 source, and the required sign/multiplier
controls. With signed pairs and offsets -2..2:

| Source | States | Nontrivial lower-rank graph outputs (K,M) |
| --- | ---: | --- |
| d=24917, K=40 | 395462 | none |
| d=2428309 pair terminal | 20139 | none |
| d=44835377399, K=41 | 412250 | none |
| d=13 trace failure | 10329 | (1,1), (5,557), (5,653), (5,665), (5,761), (5,797), (5,905), (5,1121) |
| 3x-1 through 17 | 316 | (2,7) |
| 3x-1 through 5 | 8 | none |
| 5x+1 through 13 | 170 | (2,3), (3,43) |
| 5x+1 through 17 | 176 | (2,3) |
| 5x+1 through 1 | 10 | none |

The signed c=0 graph already finds the genuine 3x-1 17-to-5 descent;
the positive graph first finds it after permitting forcing offsets.
The original primitive periods and forcing values are retained. Reflection
x->-x identifies these positive 3x-1 controls with the corresponding
negative unit 3x+1 cycles. Nothing here excludes those cycles. The d=13
fixed output 1 has unit rational value 1/13 and is not an ordinary unit
target. For 3x+d with d>0, the distinguished native fixed point x=d is
always rejected.

**Standing and post-mortem.** The finite graph is a sound conditional
constructor and its all-exponent bound is proved. Its claimed native
coverage is false, even with signed pairs and the tested forcing offsets.
It requires *every target phase* to have a bank expression. The original
supplier requires this only of its initial seed, so the graph failure does
not refute that supplier. Unbounded offsets would change the class, and at
d=1 arbitrary integer offsets make the expression constraint vacuous;
no coverage argument is gained just by taking that limit. Ordinary-specific
graph coverage and an effective inverse remain unproved here.

## One source period of free iteration

The time-bound repair permits phases outside the expression bank: follow each
original pair seed for one source period K, accepting a first repeat only
if it certifies a nontrivial lower-rank actual cycle. This is a concrete
time-expanded construction, not an assertion that the target was already
in the bank.

It succeeds on 161/164 retained records and 5181/5313 generated records.
All 135 failures were then searched beyond K. Every one has a successful
original-pair descent. The least successful first-repeat time was obtained
by shrinking the cap once a witness was found: any seed unfinished at that
cap cannot improve that witness, so no unclosed seed is misclassified as
nonclosing. Every reported least time is exhaustive over that source's
complete finite pair bank.

[[theory/g0_cycles/L11644_native_pair_excursions/_proof|The complete long-transient control]]
has d=q=14303, counts (34,54), minimum 635969 and maximum 18212155.
All 552 distinct pair seeds are exhausted through step 168. None certifies
a successful first repeat before that time, which exceeds four whole
source periods. Seed 1655723 has transient 151 and a period-17 target
of clock 27, maximum 6435619 and full conductor 14303. The proof gives
both words and the finite computation-to-claim argument.

The source has a successful descent; a one-lap or four-lap search does not
find it. This is an actual transient obstruction, not a failed local
valuation or an unresolved numerical orbit. The largest observed least
time is 168; all the tested records pass five source periods, but there
is no structural argument for that constant and no uniform five-period
claim is made.

**Standing and post-mortem.** The one-source-period supplier is false on
the native plus-linked domain. Allowing an unfixed transient repairs all
these finite cases, but this is the original live supplier, whose uniform
closure remains open. Replacing K by a fitted constant multiple is not a
coverage proof. An argument that identifies a smaller period with a short
certificate from an arbitrary source pair needs a new bound or a different
selection mechanism.
