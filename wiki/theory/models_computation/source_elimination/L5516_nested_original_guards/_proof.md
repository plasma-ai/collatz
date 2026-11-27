---
name: theory/models_computation/source_elimination/L5516_nested_original_guards/_proof
desc: "Uniform original-source mergers through nested exits and an expanding adjacent return."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:40:00Z
---

# theory/models_computation/source_elimination/L5516_nested_original_guards/_proof

***

All results have author standing. Use the positive originals of L5511:

    N=181549864782+188286357654*j, j>=0,
    A=2N/3+2, K=(2^(N+6)+17)/3^23,
    n=2^30*K-5, R=rho(n), Y=3^A.

The source reaches Y-10 at clock N+36 and 2^(N-3)<R<2^N.
For every integer d with A+d>=1 let b_d=2*3^(A+d-1)-1.
Its rank is 2^(A+d) and its first image is 3^(A+d)-1.
The rank rho first removes the powers of two of its argument.
Put v=v2(35Y-363), o_v=4*floor(v/8)+min(v mod 8,4),
P=(13,37,73,127,208,104,52,26)/35 and
sigma=3^o_v*(35Y-363)/(35*2^v). The finite exit theorem gives
x_v=P_(v mod 8)+sigma. The exact native T map is x/2 on even
integers and (3x+1)/2 on odd integers, extended by numerator parity
to rationals of odd denominator.

## Nested original-source interfaces: a nested variable-word merger and a decreasing return

This repair uses existing in-window companions more effectively. It does not
try to add a companion that L5513 excludes.

### A reusable exact original exit interface

Use d=1, hence the eligible original b_1=2*3^A-1 of rank 2^(A+1)<R.
Its rational shadow enters the 17/35 cycle by clock 45. For

    v>=46, v=6 modulo 8,

its exact exit state is

    x_v=X=52/35+sigma,
    y_v=17/35+sigma=X-1.

Both are positive integers for the actual large originals. This equality
uses the literal companion head clock v; its original clock is v+1.
The original rank has not been reset. Since the source flips the even
shadow letter at phase 6, X is odd. Put

    h=v2(X+1)>=1, z=(X+1)/2^h odd, Z=3^(h-1)*z.

For every h, the next native words and endpoints are exactly

    source:    O^h       -> 3Z-1,
    companion: E O^(h-1) -> Z-1.

For actual phase-six originals v3(X+1)=1: in
35X=52+35sigma, adding 35 gives 35(X+1)=87+35sigma, with
v3(sigma)=o_v+1>1. Hence v3(z)=1 and v3(Z)=h. This is additional
arithmetic state, not an optional distributional assertion.

### Paying half of the next guard, uniformly in both long parameters

If Z=3 modulo 4, the next native words EE on the source and EO on the
companion meet at (3Z-1)/4. Thus the entire variable-h family has terminal
head clocks

    f/f, f=v+h+2,

and original clocks

    N+36+f  /  f+1.

Strengthen the guard to Z=7 modulo 8. The meeting is then odd. If
N>70*(f+1), all relevant clocks lie in L5513's window and that odd endpoint
excludes every earlier canonical-rank decrease. This is a literal merger
before ordinary rank payment, including at the meeting.

The full guard is an exact original j congruence, not merely an existential
pair construction. Given v,h, prescribe

    z = 7*3^(1-h) modulo 8,
    X = -1+2^h*z modulo 2^(h+3),
    Y = (363+2^v*3^(-o_v)*(35X-52))/35 modulo 2^(v+h+3).

The last residue lies in the original exponent image and determines a
unique j modulo 2^(v+h-1). It forces the exact exit v, the exact odd-run
length h, the two terminal words and their odd common endpoint. Positive
lifts with N>70*(f+1) exist. Finitely many smaller lifts, if any, remain
outside this no-earlier-rank statement; no exception is silently paid.

For example v=46,h=1 gives

    j=68830478959576 modulo 2^46,
    terminal clocks 49/50, original clocks N+85/50.

The retained checks also include (v,h)=(46,2),(46,17),(54,5),(70,64),
(326,129),(46,512), and two full guard lifts for each. They check the native
words, affine identity, exact exit, source endpoint parity and original
rank inequalities without constructing the enormous power 3^A.

The local word identity is related to the familiar sibling reduction.
Its useful new role here is the proved entire original exit interface:
the sibling at X is reached by the already eligible original b_1. One must
not apply rho(X)/2<R as an unjustified substitute. L5513 instead certifies
that the source's ranks stay above R on these examples and guards.

### Complementary interface with an actual decreasing integer parameter

If Z=1 modulo 4, the same two-letter comparison gives

    (source,companion)=(9U+2,U),  U=(Z-1)/4>0,
    U=2 modulo 3, v3(4U+1)=h.

The companion U is still a point on the original b_1 orbit, at head clock
v+h+2. For U=2830 modulo 4096, the native twelve-letter words

    source:    EEEEEEEOOOEO,
    companion: EOOOEOEEEEEE

return this pair to (9U'+2,U'), where

    U'=(81U+146)/4096,   1<=U'<U.

The identity follows by exact affine composition. Its native guard has no
search cutoff. Calibration U=2830 gives U'=56; the stronger U=6926 modulo
8192 gives U'=137 modulo 162 and an odd source at the return.

For the actual ternary domain the return satisfies

    4U'+1 = [81*(4U+1)+4599]/4096,
    v3(4599)=2,  v3(4U+1)>=1,

so v3(4U'+1)=2 and U'=2 modulo 3. Thus both the integer parameter and its
arithmetic domain are explicit; only U decreases, and no claim is made
that the original R decreases at this return.

To pull back the strengthened return guard, prescribe

    z = 3^(1-h)*(4*6926+1) modulo 2^15,
    X = -1+2^h*z modulo 2^(h+15),

and use the same Y formula. It gives an exact original j class modulo
2^(v+h+11). At clock f=v+h+14 the source is odd and the returned pair
has the stated exact coefficients. With N>70*(f+1) there is still no
prior source rank reduction. Four actual original tests cover
(v,h)=(46,1),(46,17),(54,64),(326,5); the first has

    j=62644236238947288 modulo 2^58.

This is a reusable contracting original transition, not a count of more
merging leaves. Its open obligation is to cover the other U guards by a
merger or by a compatible return; one contracting residue class does not
settle that obligation.

### Obstruction to closure by this one return state

A finite closure using only absorption or an exact return to (9U+2,U)
cannot cover every positive U. At the rational test value U=-1 the
companion stays -1, while the source cycles

    -7 -> -10 -> -5 -> -7

with native word OEO. The two values never meet. After 3k steps the source
coefficient has gained 3^(2k), the companion 3^(3k), so an exact return
to the initial affine ratio is impossible for k>0; at other phases even
the numerical pair differs from the initial one. Every finite prefix
has positive integer lifts U=-1 modulo 2^L, also compatible by CRT with
U=2 modulo 3 and v3(4U+1)=1. Hence this narrower finite compiler has a
specific surviving branch.

This is not a positive integer counterexample or a refutation of all
variable-word repairs. Its repair must change the pair configuration after
the actual exit of the competing OEO and O runs, retain their unequal odd
counts, or switch original companion. The finite exit theorem explains why erasing that
exponent drift would be invalid. Merely increasing the same finite tree's
depth would not supply the missing return rule.

The actual next exit has an exact unbounded-word interface. Put
ell=v2(U+1), z=(U+1)/2^ell, r=ell mod 3 and
q_ell=2*floor(ell/3)+1_{r>=1}. The source shadows OEO and the
companion shadows O for exactly ell letters. At their simultaneous exit,

    source = (-7,-10,-5)_r + 9*3^q_ell*z,
    companion = 3^ell*z-1.

This follows by propagating the initial differences 9*(U+1) and U+1
from the two negative centers. It retains the growing exponent difference;
it is not a reduction to three fixed phase states. The first exact tests
use ell=1,...,24 and z=9,27,45; all have positive U, U=2 modulo 3 and
v3(4U+1)=1, and both native words exit at precisely ell. For this valid
subfamily the source multiplier over complete three-letter blocks is
9/8>1, so this excursion does not inherit the decreasing-U proof of the
contracting return. The missing paying transition after these displayed
positive integer exits is unknown, not refuted. Changed original companions
or a charge controlling switches between the contracting and expanding
interfaces are the concrete next inputs to attempt.

## Original-source mass, signed flux, and controls

Every b_1 literal merger above carries the original atom 4/R^2 and
boundary delta_n-delta_b1. Its clocks have total N+37+2f, so its signed
occupation cost is less than

    256*(N+37+2f)*4^(-N).

On the stated window guards this is summable over the original progression.
Overlapping descriptions of a source must be resolved deterministically;
no source is counted twice and no binary cylinder mass replaces its atom.
The contracting U return itself removes no original mass. It changes the
current paired checkpoints while retaining the same original labels,
companions, R and signed terminal bookkeeping. Failed comparisons retain
both unmatched endpoints exactly as in L5511.

All four native positive control cycles were replayed in the exact check:
3x-1 through 5 and 17, and 5x+1 through 13 and 17. They remain nonabsorbing
positive components. The literal original OO guard at n=3 modulo 4 uses
(3n+1)/2 odd; for 3n-1 and 5n+1 that first image is even. Generic 2-adic
shadow compression is not offered as a convergence theorem for any map.
The new supplier uses the exact plus-one affine words, the eligible original
b_1, its retained plus-three rank construction and original n guards.


## The secondary shadow retains its exponent drift

Use the first-exit phase v=6 modulo 8 and the phase-six interface above. Write

    X=x_v=52/35+sigma_1,  x_v(b_1)=X-1.

For the subfamily shadowing X=-7, let

    L=v2(X+7)>=3,
    q_L=2*floor(L/3)+1_{L mod 3>=1},
    s=3^q_L*(X+7)/2^L.

Then the source follows exactly L letters of OEO repeated and exits at
clock L. With r=L modulo 3 its endpoint is

    P'_r+s,  (P'_0,P'_1,P'_2)=(-7,-10,-5).

Here s is a positive odd integer, not a free adic input. The first shadow
formula gives

    35*(X+7)=297+35*sigma_1,
    v3(X+7)=3,  v3(s)=q_L+3.

The first equality and v3(sigma_1)=o_v+1 prove the valuation for the
long-v domain used here. Also X=-7 modulo 8 implies h=v2(X+1)=1;
this is the h=1 complement from the phase-six interface. After its initial three
letters the earlier parameter is U=(X-1)/8, and L=v2(U+1)+3.

For a companion with current pair representation Q+3^e*(X-P), the
secondary rational shadow is Q+3^e*(-7-P). While both points follow
their shadow words, each odd source letter subtracts 1 from e, and each
odd companion letter adds 1. Thus if the two shadow cycles have common
period p and odd counts a,b, then

    e(L+p)=e(L)+(b-a).

This is an exact affine transfer law. A phase-only representation is valid
only when b=a; otherwise the integer drift must be kept.

For the original palette d=-12,...,40, take the fully stabilized first
phase v>=318, v=6 modulo 8. All secondary cycles enter by clock 257 and
have common period 66. The exact counts are:

| Defect change per 66 letters | Number of original offsets |
| --- | --- |
| -11 | 13 |
| -2 | 12 |
| 0 | 10 |
| 22 | 18 |

The balanced offsets are 23,24,25,26,27,28,31,32,39,40. The other
companions cannot simply be forgotten. For a specified post-exit horizon
B, however, a symbolic merger requires |e(L)|<=B, since one native step
changes the defect by at most one. The exact common-period table proves
all unbalanced offsets excluded from horizons B=14,32,100 respectively
once L>=549,1143,3387. This is only a bounded-horizon statement about
this finite original palette; it says nothing about all future clocks
or unlisted offsets.

The secondary rational shadow itself does not merge with this palette:
13 companions are positive while the source remains negative; the other
40 have exact cycles disjoint from the source's synchronized phase.
Thus no finite binary tree using just this palette covers the entire
shadow branch. Compatible finite positive original lifts exist. This
does not put a positive original on an infinite negative cycle. The
complete window compiler additionally finds no merger through 360
secondary letters at first lengths v=190 and v=326; that last test is
finite and is not an all-offset, all-time assertion.

## Uniform second-exit mergers with the original b_23

The selected companion needs only v>=190, v=6 modulo 8. Its secondary
transient ends by L=173. Direct native iteration and its three-letter
cycle prove, for every L>=173, the following exact pair at the exit:

| r=L mod 3 | Source | Original b_23 head | Defect |
| --- | --- | --- | --- |
| 0 | -7+s | -10+s/3^6 | -6 |
| 1 | -10+s | -5+s/3^7 | -7 |
| 2 | -5+s | -7+s/3^6 | -6 |

Propagating these affine expressions gives literal mergers on these
guards. A word is native on the whole displayed binary class, and the
strengthened guard makes the common endpoint odd:

| r | lag t | Strong s guard | Source word | Companion word | Common endpoint |
| --- | --- | --- | --- | --- | --- |
| 0 | 14 | s=32147 mod 2^15 | EEOOEEEEEOEEEE | OEOEOEEEOOOOOO | (27s+383)/16384 |
| 1 | 17 | s=250813 mod 2^18 | OOEEOEEEEEOEEEEEE | EOEOOOOEOEOOEOOEO | (81s+307)/131072 |
| 2 | 13 | s=15469 mod 2^14 | EEEOEEOEEEEEE | EOOOEEEOOEOOO | (9s+43)/8192 |

The weaker merger guards are s=15763 modulo 2^14, 119741 modulo 2^17,
and 7277 modulo 2^13. One extra binary bit selects the odd endpoint.
The identities are proved by equality of their affine coefficients and
constants, not just equality at a numerical calibration.

Here is an explicit original guard, including all long parameters. Choose
v,L and a table row with r=L modulo 3, put B=t+1, f=v+L+t and
M=v+L+B=f+1. In the following formulas the odd inverses are modulo 2^M:

    X=-7+2^L*3^(-q_L)*s,
    Y=[363+2^v*3^(-o_v)*(35X-52)]/35.

The displayed Y residue belongs to the actual 3^A progression. The exact
binary logarithm and v2(DA)=2 give one original class

    j=j_0 mod 2^(M-4)=2^(f-3).

For every positive lift satisfying N>70*(f+1), the same original source
has both claimed exit lengths and the displayed native words. Its original
companion is

    b_23=2*3^(A+22)-1,  rho(b_23)=2^(A+23)<R.

The literal unequal source clocks are N+36+f and f+1. The final endpoint
is odd, so L5513 excludes an earlier even-run rank payment as well as
every earlier odd checkpoint payment. Its normalized odd-companion
compiler has its full short-window scope; 2f+1<=W is ensured by the
stated N threshold.

Exact positive original guards were reconstructed for (v,L) equal to
(190,174), (190,175), (190,176), (198,300), (326,500), (190,900),
with extra full-period j lifts. On the first three, the complete compiler
over all offsets in its time window finds the first merger at (f,d)
equal to (378,23), (382,23), (379,23). This tests genuinely new
coverage before ordinary forward rank reduction. Firstness is not an
additional assertion for every member of the uniform families.

## An exact adjacent return, and a false height charge

At r=0, the guard s=5463 modulo 2^13 gives the native words

    source:    EEEEOEEEEEEEE,
    b_23 head: OEEEOOOOEOEOE.

They return after 13 letters to the adjacent pair (X',X'-1), where

    X'=(3s-5)/8192.

The stronger guard s=13655 modulo 2^14 makes X' odd. Use the same
original pullback as above with B=14 and f=v+L+13. This changes the
selected original companion from b_1 to b_23. It is not a self-return
of the complete original companion configuration, and assigns no new
source mass.

For L=0 modulo 3, substituting s yields

    X'=g_L*(X+7)-5/8192,
    g_L=3^(2L/3+1)/2^(L+13)=(3/8192)*(9/8)^(L/3).

The multiplier is unbounded. It is below 1 at L=174 and above 1 at
L=300 and L=600. In the last two cases X'>X for every positive X.
Both X and X' are odd with

    v3(X+1)=v3(X'+1)=1,

so their checkpoint canonical ranks also increase. This does not change
or replace the retained original rank R.

The exact actual-original guards at v=326 and L=174,300,600 have
return clocks f=513,639,939. The complete window compiler finds no
earlier smaller-rank merger through these clocks. The odd endpoint
also excludes hidden ordinary rank reduction before the return. Thus
the expanding examples are not transitions already eliminated by an
unexamined smaller original in that window.

For any fixed positive label weights w_1,w_23, the proposed uniform
decrease of w_d*X on these returns is false: choose L so that
g_L>w_1/w_23, then take any sufficiently large positive original lift.
This refutes that scalar height charge, not every state-sensitive or
lexicographic progress invariant.

The exact returned arithmetic is also informative:

    X'+1=(3s+8187)/8192,  v3(8187)=1,
    X'+7=(3s+57339)/8192, v3(57339)=2.

Since v3(s)=q_L+3, the new state has v3(X'+7)=2. The drop from the
initial valuation 3 is a local fact; it is not a proof that all future
recursive transitions strictly lower a ternary parameter.

## Repair of the expanding return: preserve original b_31

The changing-companion first test succeeds beyond the expanding return.
For v>=318, v=6 modulo 8 and L>=258, L=0 modulo 3, the secondary
state of b_31 is

    source=-7+s,  b_31 head=-10+s/3^9.

On the same strong return guard, b_31 follows OOEEOEOOEOEOO while
the source follows EEEEOEEEEEEEE. Exact affine propagation gives

    source=X',  b_31 head=(X'-38)/9.

This preserves the original b_31=2*3^(A+30)-1; it does not manufacture
a companion from the new checkpoint. Among the ten previously balanced
offsets, 23--28 coalesce to X'-1. Offsets 31,32,39,40 coalesce to
(X'-38)/9. At the next source center X'=-7 the former group shadows
-1 and has defect drift +1 per three source letters. The latter group
shadows -5, a phase of the same negative source cycle, with zero drift.
Thus the selected source/b_31 pair remains usable after the failure of
the simple height charge.

Put K=v2(X'+7)>=1 and

    q_K=2*floor(K/3)+1_{K mod 3>=1},
    tau=3^q_K*(X'+7)/2^K.

Then tau is a positive odd integer with v3(tau)=q_K+2. The third
shadow lasts exactly K letters. At its exit, r=K modulo 3 gives:

| r | Source | Original b_31 head |
| --- | --- | --- |
| 0 | -7+tau | -5+tau/9 |
| 1 | -10+tau | -7+tau/9 |
| 2 | -5+tau | -10+tau/3 |

Three exact paying guards are:

| r | lag t | Strong tau guard | Source word | Companion word | Common endpoint |
| --- | --- | --- | --- | --- | --- |
| 0 | 6 | tau=113 mod 2^7 | EOEEEE | EEOEOO | (3tau-19)/64 |
| 1 | 9 | tau=331 mod 2^10 | OEOEOEEEE | EEOOEOEOO | (27tau-233)/512 |
| 2 | 9 | tau=621 mod 2^10 | EEEOEEOEE | OEEEOEEEO | (9tau+43)/512 |

All common endpoints are odd. This is one class per phase, not an
exhaustion of each phase's possible tau values.

The full original guard is explicit. Put B=t+1,
f=v+L+13+K+t, M=f+1, and calculate modulo 2^M:

    X'=-7+2^K*3^(-q_K)*tau,
    s=(8192*X'+5)/3,
    X=-7+2^L*3^(-q_L)*s,
    Y=[363+2^v*3^(-o_v)*(35X-52)]/35.

Because K>=1, the s residue automatically lies in the strong
13-letter return guard. Pulling Y back gives j=j_0 modulo 2^(f-3).
Every sufficiently large positive lift has N>70*(f+1), the actual
three excursion lengths, and rho(b_31)=2^(A+31)<R. The literal clocks
are again N+36+f and f+1. There is no loss of original labels, their
rank, or any unmatched terminal endpoint during the intervening return.

Six exact full original tests use (v,L,K) equal to
(326,300,30), (326,300,31), (326,300,32), (318,258,1),
(318,258,2), (318,258,3). These check both the minimal transient
thresholds and a long expanding return. The first three first mergers
under the complete compiler are (f,d)=(675,31),(679,31),(680,31).
The remaining three first hits are (599,31), (592,23), (598,31).
In particular the minimal K=2 example is paid earlier by b_23; its later
b_31 identity is still literal but is not new first coverage. No finite
guard statistic is used as an original-mass estimate.

## Transport, controls, exact failure point and next work

For every second- or third-exit merger the original atom remains 4/R^2.
Its boundary is delta_n-delta_b_d for d=23 or 31, its total literal
clock is N+37+2f, and its absolute occupation cost is bounded by

    256*(N+37+2f)*4^(-N).

This is summable over the original progression on the stated N guard.
All returns before a merger retain their unmatched endpoints. A
deterministic first applicable certificate avoids double-counting an
original covered by overlapping descriptions. Neither splitting a binary
guard nor collapsing several companion paths divides or duplicates the
original atom. Finite exceptional original lifts that fail the window
threshold remain unresolved unless independently paid.

The control standing of the control paragraph above is unchanged. The construction uses
the exact plus-one native words and the original plus-three rank guard.
The four positive control cycles are not removed by a shadow or a return,
and no shadow-period theorem is being promoted to generic convergence.

The failed height charge has a precise repair candidate: carry the full
original companion profile and distinguish its balanced and drifting
classes at each new shadow. Its first test has been run, not merely named:
the ten balanced classes become two groups, the latter retains b_31,
and the three explicit third-exit paying families follow. This earns
continuation of the same mechanism. It does not show that the number of
available groups is a global decreasing rank, that every complementary
guard is paid, or that changing shadows cannot continue for one original.

The exact missing inputs remain GAP1' (complete actual-exit coverage,
including all complementary guards, transients and required new offsets),
GAP2 (entry of every original), and GAP3 (a well-founded global progress
argument or an original-mass tail bound). A meaningful next test is the
return alphabet of the third pair with its whole original companion
profile, asking whether every unpaid branch has a transition carrying a
common progress quantity. Merely adding more finite paying cylinders
without addressing that complement would leave the global gap unchanged.
