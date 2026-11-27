---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/attempts
title: "Native response construction and its exact failures"
desc: "Full guard and price arguments separate exact obstructions from finite multi-block and independent-clock tests."
tags: []
sources: []
created: "2026-10-30T14:04:58Z"
updated: "2026-10-30T14:04:58Z"
---

# Native response construction and its exact failures

***

[[theory/models_computation/source_elimination/L13145_finite_affine_simulation_obstruction/_index|The exact-mode theorem]] and [[theory/models_computation/source_elimination/L13146_adjacent_one_block_minimum/_index|the same-original one-block theorem]] are the proved obstructions. All other finite panels below keep their declared bounds. GAP4 denotes universal original-price acquisition; GAP5 denotes the arbitrary-original bridge. The adjacent witness has x=(2^26X-131171006)/3^12 and y=x+1, with the exact input X defined below.

## Fixed input

Write

    P = 243*2^3940, H = 2^3501,
    u0 = 3^2479*((3^P-1)/2^3942) mod H,
    r = (-3+2^3500)*u0^(-1) mod H,  0<=r<H,
    t = r+H*((8-r)*H^(-1) mod9),
    N = 527+P*t, X = 2^N,
    n = (512X-1129)/729.

This defines one finite positive ordinary t, odd and 8 mod9; N has 7451
binary digits. Modular powering evaluates every needed residue without
materializing X or 3^N. Every quotient below retains its whole divisor.
This is neither the paid t*=7429+2^2048 nor a small reference specialization.

The native forward word OOOOEOOOEE, then N-1 odd steps, reaches
S_N=3^N-1 at clock N+9. The least compatible fractional-reference entry
gives the actual ordinary state

    y0 = (16384X-29567)/6561

at inverse clock N+14 from S_N. For inverse maps

    E(z)=2z,
    O(z)=(2z-1)/3, legal exactly at z=2 mod3,

a native word w from y0 ending at 0<q<n pays the original by

    T^(N+9)(n)=T^(N+14+length(w))(q).

A cut12 state from y0 lies at inverse clock N+26. All 35 states of this
complete layer are above n. Eleven are multiples of3 and cannot have any
later O step, even after any number of E steps. The remaining 24 are the
states used in the response tests. Omitting an already unpaid multiple of3
uses that elementary fact, not a speculative selector.

Represent an actual state by (A,B,k), meaning (A*X+B)/3^k. An E step sends
it to (2A,2B,k); a native O step sends it to (2A,2B-3^k,k+1). Every cut12
leading numerator is 2^26. To compute the state modulo3^d, first compute
its numerator modulo3^(k+d), check divisibility by3^k, and only then divide.
The evidence uses exactly this operation. No adic or reference state is
substituted for the ordinary original.

## Complete one-block response repair

Instead of demanding return to a fixed affine equality, first ask whether
a smaller left state can answer a right block by a no-larger endpoint.
Let a_v(z) be the least nonnegative a satisfying

    2^a*z = -1 mod3^v.

For a ternary unit z this exists uniquely modulo p_v=2*3^(v-1).
The order of2 modulo3^v is p_v: modulo3 it has order2, and recursively
v3(4^(3^j)-1)=j+1. The elementary binomial expansion at each step gives
this valuation. Consequently each root lifts by exactly one digit

    a_(v+1)=a_v+j*p_v,  j in {0,1,2}.

The least roots are nondecreasing. All admitted waits at fixed v are
exactly a_v+k*p_v, k>=0, and their endpoints strictly increase with k.
The whole block is native exactly when its full divisor holds, and then

    E^a O^v(z)+1 = 2^v*(2^a*z+1)/3^v.

The positive integral quotient proves positivity of all its prefixes.

For each ordered pair x<y, compare the least-wait blocks of equal odd
count v. All276 pairs fail this proposed order simulation. Each has a
first failure by v14; the evidence computed roots through96, without
interpreting a finite survivor as a proof. The maximum right wait among
the selected failing challenges is M=654100.

The repair then allows every odd depth and every initial E wait on the
left, not only the right block's odd count. This one-block minimization
is complete, by the following ordinary bounds. Every tested starting
state lies strictly between 2^(N-8) and 2^(N+16). Every selected right
challenge q satisfies q+1<2^(N+M+17). A no-larger positive integral left
endpoint has

    2^v <= E^a O^v(x)+1 <= q+1,
    E^a O^v(x)+1 > 2^(a+N-8-v).

Thus v<N+M+18 and a<v+M+26, hence a<N+2M+44. Once the least root
reaches N+2M+64, every later odd count is excluded by monotonicity.
This cutoff is actually reached for every state, at depth4702 to4704;
the capacity4800 is never mistaken for a proof of exhaustion. Before
the cutoff it suffices to test roots with a_v-v<M+26. All larger
representatives have still larger endpoints. Include the empty word.
The same envelope includes every potential improvement over x itself,
so this calculation gives the global one-block minimum, not merely a
minimum below one arbitrary depth.

There are257 repaired endpoint comparisons and19 unrepaired ones.
A repaired endpoint comparison is neither a closed simulation nor an
original-price payer; some best endpoints are unpaid multiples of3.
The remaining19 exact comparisons involve9 left states.

For reproducibility, comparison of block endpoints uses their exact
leading coefficient and constant. Write a block endpoint as C*X+D,
where

    C=2^(a+v+26)/3^(k+v),
    D=C*B/2^26+(2/3)^v-1.

Here k<=13, |B|<2^27 and v<=4800. Thus |D|<2*C+1 and C>2^-8000.
For distinct coefficients their ratio is 2^d*3^e with |e|<=4813.
If that ratio is between1/2 and2, then |d|<8000; clearing denominators
gives distance from1 greater than2^-20000. Outside that interval the
larger coefficient exceeds the smaller by at least half itself. Since
N>100000, the leading difference dominates both constants in either
case. Equal coefficients imply a+v=b+w and k+v=l+w; the exact constant
comparison reduces to the sign of

    (B_x-B_y)*2^(a+v)+2^v*3^k-2^w*3^l.

No enormous power of2 is materialized unnecessarily. The finite arithmetic
was independently calibrated against2304 exact rational specializations;
those specializations do not replace actual native guards.

## Multi-block and paid-companion repairs

The9 left states behind the19 unresolved challenges were tested with
all words E^a O^v E^b O^w having0<=a,b<=128, v,w>=1 and every native
odd interruption. The panel also includes the empty response and every
first-block interruption. No beam pruning or guessed odd cap is used;
160 retained ternary digits suffice only because every odd run actually
ends before that precision, with a failure if precision were exhausted.

The panel contains55377 native second-block word endings (not asserted
distinct). None beats its selected
right challenge. Consequently there is also no no-larger response in
this panel that restores congruence modulo3^D, for any tested D=1,2,3,4.
The best endpoints remain above n. This is a finite panel: E waits above128
and arbitrary changing words remain open. The original exact guard loss
is not repaired merely by retaining a few more digits.

A useful infinite-parameter repair would have to supply native responses
with a proved terminal-price invariant and total admission at every
reachable parameter, not just an unbounded list of possible modes. The
existing L13122 coordinate describes the joint guards but does not bound
ordinary heights as the target suffix changes. Its falling roots across
changed targets invalidate fixed-suffix monotonicity as a global argument.
These tests leave that specific constructive obligation unresolved.

## Distinct route: a paid companion at independent forward clocks

This route bypasses the chosen inverse entry. The ordinary donor

    p=2^(N-1)-1

is already smaller than n, since

    n-p=(295*2^(N-1)-400)/729>0.

It reaches3^(N-1)-1 at clock N-1, while n reaches3^N-1 at clock N+9.
Fresh literal calculations show that the anchors3^527-1 and3^526-1
both reach1 after3942 forward letters, with1952 and1961 odd letters.
Put Delta=N-527 and

    v=3^2479*(3^Delta-1)/2^3942.

The complete binary divisor is valid: Delta=243*2^3940*t with t odd,
and v2(3^Delta-1)=3942. The same3942-letter anchor words are therefore
native at the actual large inputs, giving the ordinary pair

    source=1+v at full clock N+3951,
    paid companion=1+6561*v at full clock N+3941.

The same hard t gives v=-3+2^3500 mod2^3501. The companion stays paid
by p<n, not by replacing n with its much larger current value.

### Exact coefficient-prescribed common-center return test

Let native forward prefixes be

    F(z)=(A*z+C)/2^L,
    G(z)=(B*z+D)/2^M,

where A,B are powers of3 and C,D are their exact integer word constants.
Define

    r_F=(2^L-A-C)/A,
    r_G=(2^M-B-D)/(6561*B).

An exact affine return to common center1 with the slope-prescribed ratio
requires and, as a formal identity, is supplied by r_F=r_G. It gives

    u'=(A/2^L)*(v-r_F),
    lambda'=6561*(B/2^M)/(A/2^L),
    F(1+v)=1+u', G(1+6561*v)=1+lambda'*u'.

This is an identity-based return template. At a single numerical pair one
could define a new ratio from its two values without r_F=r_G; doing that
would require a different rank and transition argument. This test does
not discard such numerical possibilities by definition.

If a matched return has A<2^L, its source displacement decreases on this
actual input once the finite offset is priced. Here v>2^(N-5000), while
all constants at the tested clocks are finite of size exponential in the
clock bound. The ordinary size bound therefore decides that comparison.
A local decrease of this enormous current displacement is nevertheless
not automatically a decrease below the original n and not total macro
admission.

The test recomputes v modulo2^16384 using modular powering before division
by the full2^3942. It follows every native prefix through16384 on each
track and compares reduced rational signatures exactly. Hashing by the
signature covers the complete independent-clock rectangle without a
quadratic scan. There are no nonempty common signatures, no return of
this prescribed form and no chain of those returns in that rectangle.
The source word has9935 odd letters and the companion word8542. The
first source slope contraction alone occurs at clock1, but it supplies
no shared return. Both exact native words are saved with the result.

The result is finite. It does not exclude later returns, a different
ordinary companion, numerical rather than symbolic equality, or an
alternate rank. In particular it is not an all-clock exclusion inferred
from32768 or16384 matched clocks.

### Repair by transporting the center, and its integer cost

Allow the virtual center to follow the same source word: c_L=F(1).
This always gives the exact identity

    F(1+v)-F(1)=3^o*v/2^L,

where o is the odd count. Because the actual v is odd, this positive
rational has reduced denominator exactly2^L and numerator exactly3^o*v.
Thus a proposed ordinary integer rank obtained by clearing its dyadic
denominator is nondecreasing, and strictly increases at every odd step.
The moving rational displacement may contract while this integer charge
does not. Dropping that denominator is not a justified well-founded rank.

This blocks the specific denominator-cleared moving-center repair. It does
not prove that every rank using a moving center fails. A different positive
integer charge must account for the center and ordinary price explicitly.
The same identity for general odd multiplier m and offset c has numerator
m^o*v; it holds equally for3x-1 and5x+1, so it cannot by itself prove
Collatz convergence.

## Controls and ordinary integrality

Literal checks retain the3x-1 cycles through5 and17 and the5x+1 cycles
through13 and17. Under both controls the forward orbit of original5 is
disjoint from every future of1,2,3,4. Universal smaller-original
acquisition therefore fails there. The conditional merger consumer remains
valid, as it should; the missing supplier cannot be smuggled into it.

The finite affine-mode obstruction, continuation-contract soundness and
moving-center identity hold on these controls too. They are conditional
lemmas or method obstructions, not sign-separating convergence arguments.
The adjacent block calculation concerns the stated3x+1 input and makes
no universal acquisition assertion. The ordinary checks, together with
18 moving-center cases through80 letters each, made4326 explicit checks.

Ordinary integrality is used in five essential places: the one fixed
positive n; all native whole inverse divisors; the positive integral
quotient in the global block bound; the actually cheaper ordinary donor p;
and the unchanged strict inequality q<n in strong induction. The ordinary
integer N bounds the necessary block exponents even though it is huge.
A coherent adic lift, a rational affine identity, a family of admissible
words or a density statement cannot replace these obligations. In
particular no probabilistic/Haar hitting assertion from the inverse-measure
context is being used for this specified source.

## Post-mortem and remaining construction

The finite simulation construction tries to remove an unproved remaining-depth bound by a closed
finite simulation. The failure is structural, not just a search timeout:
repeated all-E branches force the fixed affine intercept to double. The
inequality repair then met an actual pair whose left state cannot decrease
by any one-block word while the right state decreases in one O step.
The complete finite two-block test did not repair the19 remaining local
obligations. The direct paid-companion test changed the construction, but
its formal common-center return signatures do not meet in the tested
rectangle; moving the center makes the natural cleared integer charge
nondecreasing.

These results remove specific proposed suppliers from the written C
sketch. They do not move the acceptance condition to a finite census or
make the unpaid source a counterexample. GAP4 and GAP5 remain the exact
open links. No target resolution is asserted.

The named next construction is a **parameterized native response relation
with an independently proved ordinary price invariant**, permitting the
unbounded mode index outside the fixed-coefficient class excluded by L13145, or a direct numerical
merger with the paid companion outside the coefficient-prescribed
common-center template. Its first discriminating instance is the adjacent
x,y above: give a finite multi-block native response below O(y), retain its
full original price, and prove how the resulting parameter is handled on
every later branch. A single such response would not yet close a simulation.
The tested a,b<=128 panel has no response, so the proposal needs new
arithmetic structure rather than simply reusing that panel. No all-depth
bound, ordinary small-root theorem or decreasing integer charge for this
construction is currently available. There is no additional credible
completed supplier to claim.

## Transport from source-qualified paired blocks

A direct repair would transport a real state z into the native system
8g'=9g+e, e in {0,1}, where paired-block comparisons act. All length3
shortcut words containing two odd letters have maps

    OOE: (9z+5)/8, OEO: (9z+7)/8, EOO: (9z+10)/8.

For a pair c<d from {5,7,10}, put alpha=d-c and z=alpha*g-c.
Then the c and d words become exactly the e=0 and e=1 native steps:

    (9z+c+alpha*e)/8 = alpha*(9g+e)/8-c.

Their actual parity guards hold when g=0 or7 mod8, with e=(-g) mod8.
Conversely integral E9 admission requires those two residues. These are
all three affine conjugacies with this ordered binary alphabet and two
of the three fixed macros; reversing the digit labels is equivalent
under g -> -g-1 and supplies no additional positive price argument.

The exact actual-state test keeps each whole divisor3^k before reducing
modulo8*alpha. At the original n the three residues of z modulo16,40,24
are15,23,15: alpha2 gives integral g=2 mod8 and fails the first native
guard; alpha5 andalpha3 do not even give integer g. At y0 the residues
are1,25,1: the first two give g=3 and6 mod8 and fail admission; the
third is nonintegral. At x the residues are2,26,10, so all three g are
nonintegral. At y=x+1 they are3,27,11: the integral possibilities give
g=4 and6 mod8, both inadmissible. All12 immediate transfers therefore
fail at a named initial guard. The checker also replays3072 native
ordinary macro edges on the full relevant residue classes as calibration.

This decides direct use of these embeddings at the four named cuts only.
Later cuts, other macro lengths, nonlinear conjugacies and a construction
on arbitrary originals remain open. A favorable rational g does not
supply a native source or an originally paid donor. Even after admission,
L13124 still needs its complete tiling, odd-factor divisibility and
unchanged original price. Its joint kernel equation keeps
v*q(E)*f_a=q(E)*Delta c; the retained ordinary fixture has nonzero
carry forcing. No comparison result eliminates those missing inputs.
