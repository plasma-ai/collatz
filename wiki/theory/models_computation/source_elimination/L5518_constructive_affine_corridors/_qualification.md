---
name: theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_qualification
desc: "Exact finite-profile, cofactor and native-choice counterexamples separating controllable merger cylinders from fixed-original coverage."
tags: []
sources: []
created: 2026-10-28T04:50:00Z
updated: 2026-10-28T04:50:00Z
---

# theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_qualification

***

These author-recorded limitations concern proposed global consumers of
[L5518](_proof.md), not its selectable-cylinder statement. They do not refute
the conjecture. The exact programs and mathematical witness tables named below
are under `wiki/research/models_computation/recursive_source_guards/evidence/`,
in `util/` and `assets/`. The owner's `main.py --steering-only` reconstructs
them. Numbered subsection labels are retained for local mathematical references.

The original progression used here is supplied by
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511]]:
N=181549864782+188286357654*j, A=2N/3+2,
K=(2^(N+6)+17)/3^23, n=2^30*K-5 and R=n+1.
It reaches 3^A-10 at original clock N+36. The eligible odd labels are
b_d=2*3^(A+d-1)-1, of rank2^(A+d). The
[[theory/models_computation/source_elimination/L5513_odd_companion_window/_index|L5513 window theorem]]
is used only with its two-clock bound t+q<=floor(N/35), and with an
odd terminal checkpoint to remove the even-run exception.
The [[theory/models_computation/source_elimination/L5516_nested_original_guards/_index|nested original guards]]
supply the 639-letter return below. None of these qualifications excludes
an arbitrarily late companion clock outside that window.

## 2. Pair transport and finite-horizon completeness

For y=3^e*x+D, with D in Z[1/3], numerator parity is defined. The
four exact transitions are:

    D even, p=1: (e,   (3D+1-3^e)/2)
    D even, p=0: (e,   D/2)
    D odd,  p=1: (e-1, (D-3^(e-1))/2)
    D odd,  p=0: (e+1, (3D+1)/2).

Solving for first entry into (0,0) gives exactly (e,D,p)=(1,1,1) and
(-1,-1/3,0). Every step changes e by at most one, so |e|>B excludes
a merger in the next B letters.

`steering_core.py` uses integer states (e,a), where D=a/3^max(0,-e). The original1279 states are reconstructed directly
from their defining word and initial states:

    F = first326 letters of (OOOOEEEE)^infinity,
        then (OEO)^100, then EEEEOEEEEEEEE;
    |F|=639, odd count365;
    initial unnormalized state (e,D) of d: (d,10*3^d-1).

At the return there
are152 distinct states. The eight with |e|<=20 are the five nearest states
together with

    (9,13), (18,-156983458061), (20,-1412851122541).

The first is carried by offsets15--22,29,30,33--38. The five-state
truncation loses it.

Offsets outside [-639,639]
cannot intervene in the next161 letters: at clock639, e=d+p-365 with 0<=p<=639.
Thus d>=640 gives e>=275, while d<=-640 gives e<=-366. This exact
clock argument does not make a fixed palette complete at all later clocks
or throughout W=floor(N/35).

Raw state infinitude is true, but finite state counts alone do not prove
it. For b_31 alone, six O letters reach (-5,-242/243). Then drive the
source by E. At the numerical source test point zero its companion runs

    -242/243,-121/243,-20/81,-10/81,-5/81,11/27,
    10/9,5/9,4/3,2/3,1/3,1,2,1,... .

The affine state reaches (0,1), then (1,2),(1,1),(2,2),(2,1),... .
It never merges and its defect is unbounded. This proves an infinite raw
single-pair state space, not impossibility of a symbolic compression with
integer parameters. Other companions can pay this particular word.

## 3. A genuine original refutes five-state completeness

From the returned source X, take

    w=11111110110111000000  (1=O, 0=E).

Its length is20 and it begins with actual third exit K=1. On

    X=98943 modulo 2^21,

the endpoint is odd. State (9,13), represented by b_15, merges at the
twentieth letter, while every near state stays nonzero. The complete
finite profile has its first hit there, with offsets15--22,29,30,33--38.
Excluded offsets are too far from a gate. `steering_original_guards.py` checks the full profile and the original
pullback.

Write F's affine action on an input x as (a*x+c)/h, a=3^365,h=2^639.
Since the input is Y-10, a guard X=r mod2^B requires

    Y=10+(h*r-c)/a modulo2^(639+B).

The +10 is essential. In L5511,

    A=A0+DA*j, A0=121033243190, DA=125524238436,
    N=181549864782+188286357654*j.

The target Y lies in 3^A0's coset modulo16. Since v2(3^DA-1)=4,
successive binary lifting gives one j class modulo2^(639+B-4).
The program constructs it by modular squaring and checks 3^A at the
full modulus. The integer witness is in `steering_original_guards.json`.
At B=21 its least representative already has N>70*660. This establishes
an actual original and b_15 eligibility; the odd endpoint and L5513
exclude earlier source rank payment.

The terminal head clock is f=659. The original and
b_15=2*3^(A+14)-1 meet at clocks N+695 and660. The boundary is
delta_n-delta_b15, with the same atom4/R^2 and cost below

    256*(N+1355)*4^(-N).

This guard refutes the proposed equivalence. It is not a replacement
for complete coverage.

## 4. Long live paths by a common-basin construction

This mechanism uses a negative integer test point to construct an exact
profile loop. It does not infer a positive survivor. At X=-50425 the
five companion values are

    -5623,-5607,-16943,-16835,-50426.

All enter the negative cycle {-5,-7,-10}. Following their native words
without formal merger, after128 letters the source is -10 and the
five states are

    (3,265),(3,263),(3,265),(3,263),(3,263).

The prefix is reconstructed from x=-50425; its odd count is73. EOO
returns the entire profile and sends a positive source x in its cylinder to

    (9x+10)/8=-10+(9/8)*(x+10)>x.

This is a longer exact return missed by the twenty-letter test. Equal
odd counts on the source and companion cycles certify coefficient return;
a numerical return alone would not suffice.

The same negative source gives an all-time nonmerger certificate for the
whole retained finite palette. `steering_full_shadow.py` reconstructs all152
distinct states and propagates each rational companion. No formal merger
occurs. By clock5007, all companions are on four known cycles:

| Companion cycle | Distinct states | Defect change per66 letters |
| --- | ---: | ---: |
| positive {1,2} | 83 | -11 |
| negative {-5,-7,-10} | 24 | 0 |
| negative17-cycle | 17 | -2 |
| negative {-1} | 28 | 22 |

The source has44 odd letters per66. All phases of one66-letter period
are checked. A different cycle cannot numerically equal the source. A
same-cycle companion has zero defect drift, so absence of formal merger
in the checked period proves absence at every later period. This is an
all-time finite-palette certificate, not an all-offset theorem.

Every finite prefix has a positive L5511 original lift by section3's
exact pullback; the program also checks a160-letter example. The original
changes as prefixes are prolonged. The negative test point is not one
ordinary positive source with the infinite itinerary.

Replenishment by new original offsets was first-tested on this specific
branch. `steering_admit_offsets.py` reconstructs the exact rational terminal input

    Y_*=10+(2^639*(-50425)-c)/3^365

and tests 640<=|d|<=2400 through their actual transients. Every companion
reaches a known cycle before the numerical cap, so there are no cap exits.
There are3106 different-cycle and416 same-cycle nonmerger certificates,
with no formal merger. This remains finite-offset evidence: an unlisted
offset can still intervene, and no all-offset exclusion follows.

## 5. The proposed live-path height charge fails at a precise scope

The five-state loop defeats every strictly size-increasing charge on that
fixed affine state. A finite source-residue component does not repair it:
choose x=-10 mod2^(B+3), so one loop preserves B low bits while increasing
the positive source.

There is a broader failure for the full retained finite profile. Suppose

    V(P,x)=F(P)+c*log(x), c>0, F uniformly bounded below.

At section4's periodic part, arbitrarily many66-letter blocks have actual
positive original lifts. Their profiles P_m depend on the word and not
on the chosen large lift. Their multiplier is lambda=(9/8)^22>1;
the negative source center gives x_m>lambda^m*x_0. Nonincrease would force

    F(P_m)<=F(P_0)-c*m*log(lambda),

contradicting the lower bound. Exact full-profile returns are unnecessary.
This refutes the proposed nonnegative profile-penalty-plus-log-height
construction, not every Lyapunov function.

F here sees the finite affine states only. It does not see numerical sizes
of original labels, a growing eligible palette, R, or unbounded actual
digits and valuations. A nonseparated arithmetic rank using those data is
outside the argument.

The expectation proposal is also insufficient. Under two equally weighted
binary letters, odd D makes e change by -1 or+1, while even D leaves it
fixed. Thus e is a martingale under that artificial measure, and e^2 has
increment1 on odd-D states. A log-height statistic can have negative mean
drift, but binary cylinder weights are not the atoms of a fixed original.
The measure mismatch is explicit in section7.

## 6. Ternary cofactor repair and its unpaid reset

Let x shadow a negative integer cycle point C and D=x-C>0. While
the source and center have the same parity, D is even and

    D'=3^p*D/2.

The positive integer q(D)=D/3^v3(D) therefore halves at every matched
letter, even on an expanding real cycle. This is genuine local progress,
using the actual ternary valuation, and repairs the separated-height
obstruction during a single excursion.

The actual exit defeats its proposed reset even if the best of all three
known negative integer cycles is selected. At phase C=-10, write

    x=3^r*q-10, q>0 odd, 3 not dividing q.

The source uses O while the center uses E, so

    T(x)=(3^(r+1)*q-29)/2.

Let S be the full negative1-, negative5-, and negative17-cycle set:

    -1,-5,-7,-10,-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34.

For C' in S and r>=8,

    v3(T(x)-C')=v3(29+2C')<=5.

The maximum5 is at C'=-136; no constant vanishes. Before the exit the
minimum cofactor over S equals q, at C'=-10. Every other pre-exit
constant -10-C' has valuation at most4, giving a larger cofactor.
After the exit, all cofactors are at least

    [3^(r+1)*q-27]/(2*3^5)>q.

This proves the failed inequality, rather than extrapolating the sixteen
exact calibration tests in `steering_cofactor_charge.py`.

The failure has an actual unpaid-original witness. Set

    X=-50425+27*2^128 modulo2^130.

It shadows the negative test point for exactly128 letters and exits at
the -10 phase with r=73+2=75 and q=3 mod4. The post-exit endpoint is
odd. The exact valuation2 comes from
X+50425=[a*3^A+c-10a+50425h]/h: the integer constant has valuation2,
whereas a*3^A has larger valuation and h is a power of2. This is checked
directly from F, not assumed from a free ternary parameter.
`steering_cofactor_original.py` pulls this back to L5511 and checks no merger
with the complete window palette through terminal head clock768.
The omitted offsets cannot reach a gate in these129 extra letters: their
initial absolute defects are at least275 or366. L5513 and the odd
endpoint exclude earlier source rank decrease. This is a failed charge
on a real unpaid transition, with original R unchanged.

The next repair carries the counterfactual center through the wrong-parity
source branch. At C=-10 that center is -29/2. It keeps the ternary
reserve, but the new displacement is 3^(r+1)*q/2. Its apparent cofactor
q/2 is not an integer. Restoring the denominator factor2 restores q and
removes the claimed descent. This locates the missing integrality payment;
it does not prohibit rational centers with a paid denominator coordinate.

An odd-denominator replacement has an exact precision cost. If C'=a/b,
b odd and coprime to3, approximates -29/2 to ternary order r, then
-29b-2a is a nonzero odd multiple of3^r. Therefore

    b*|-29/2-C'|>=3^r/2.

A bounded real center interval forces a denominator of this scale; a small
denominator forces a large center excursion. If3 divides b, the needed
numerator divisibility is stronger still. The missing global input is an
inequality paying these successive center/denominator costs from the same
original's fixed data. It is unknown here, not refuted by a finite center
list. Neither this cost nor the dyadic denominator may be a free reset.

## 7. Original atoms and the information-horizon inference

The Binary survival fractions are binary cylinder proportions. The source
measure is atomic. On L5511's progression N(j)=N0+D*j,
D=188286357654, the retained bounds imply

    4*4^(-N(j))<a_j=4/R(j)^2<256*4^(-N(j)).

Total mass at odd j divided by the mass at j=0 is at most

    64*4^(-D)/(1-4^(-2D)),

not one half. At later splits the least original in a residue class
similarly dominates. An expected decrease under unbiased fresh bits cannot
be integrated against these atoms without a new theorem. A guard split
does not divide the mass of one fixed original.

The parity/residue bijection is elementary: the affine slope numerator is
odd, so lifting n mod2^t by2^t flips the next bit. It does not say that
an arithmetic argument cannot work beyond log2(n). A modulus exceeding n
singles n out only after a size range is supplied; its cylinder still has
arbitrarily large positive lifts. A finite exponent parameter can specify
a much larger integer power. This is a difficult arithmetic input, not
a theorem banning a same-frame construction.

Each single negative shadow must eventually be left by a fixed positive
integer, since its positive integer displacement has finite binary
valuation. The missing statement concerns endlessly changing shadows of
that same original, or its original-labelled mass tail. Finite-stage
summability and the present periodic certificates do not supply it.

## 10. Adaptive integer centers: local repair proved, global charge false

Write x=C+Mq>0 with M=3^r, -M<=C<0 and q a positive integer. Set
p=x mod2 and epsilon=q mod2. The exact integral recentering is

    M'=3^p*M,
    C'=(3^p*C+p-epsilon*M')/2,
    q'=(q+epsilon)/2=ceil(q/2).

Parity of x=C+Mq proves integrality, and direct substitution gives
T(x)=C'+M'q'. The new center remains in [-M',0). If q' contains a
factor3, it can instead be absorbed into M'; this only reduces q'
further. Thus every q>1 decreases, with all original labels unchanged.

For the actual r=75 reset of section6, q=3 mod4 and3 does not divide q.
The first two recenterings are

    C' =-(3^76+29)/2,   q' =(q+1)/2;
    C''=-(3^77+85)/4,   q''=(q+1)/4.

They pay for integrality by accepting a large negative center. This
repairs the failed fixed-center formula, but it does not supply global
progress. The unit state q=1 is invariant and encodes an arbitrary
positive trajectory: choose M>x, C=x-M, then keep M'=3^p*M and
C'=T(x)-M'. A unit cofactor is therefore not absorption. The same
construction retains all four complete positive control cycles. The
3x-1 and5x+1 versions replace3^p*C+p by a^p*C+b*p.

Without optional ternary stripping, q_t=ceil(q_0/2^t). If the current
center is pulled back through the source's actual affine prefix to its
initial coordinate, the initial center is

    c_t=x_0-M_0*2^t*q_t.

It is negative and changes by -M_0*2^t at each odd-q reset. This makes
the transferred height cost explicit; halving q has not erased it.

**A bounded original-center budget is false.** Start with the actual
original n=27, R=rho(27)=28, M0=1,C0=-1,q0=28. At clock6 the
pulled-back center is -37, whose height37 and positive canonical rank38
both exceed R. The source is107 and is still unpaid. At clock8 the
source is242, of rank122, and is still unpaid.

This is complete at the claimed clock, rather than a single-companion
test. Every lower-rank odd original has the unique form

    m=2^u*3^(s-u)*w-1,
    1<=u<=s, gcd(w,6)=1, 2^s*w<28.

There are16 of them. Their full native orbits all reach1, have maximum80,
and contain none of the source's checkpoints through8. Every source
checkpoint in this interval has rank at least28. Even aliases either
enter those odd orbits or would give a lower source rank. Consequently
none supplies an omitted payment. The source atom remains1/196.

The same example refutes an unconditional known-upper deadline: the
eligible original80=3*27-1 has rank4 and first reaches1 at clock8,
while the target is242. It does not refute the statement about
*completed* returns to known=3*target-1. It refutes extending that
statement to arbitrary intervening exits.

`steering_adaptive_centers.py` retains all16 complete orbits, the recenterings,
the deadline witness and the four positive control cycles.

## 11. Orientation-changing input: exact identity, incomplete exit grammar

The orientation-changing splice was reconstructed directly, from the exact native words. On x=27z-10 and z=38910 mod131072, the17-letter words

    A=EEEEEEOOOOOEOEOOE,   B=EOOOOOOOOOOEOEEEO

give B(z)=3*A(x)-1. The known smaller original now supplies the upper
track. Appending its retained absorber gives the33-letter head words

    W=EOEOOEEEEEEOOOOOEOEOOEEOEEOEOOOEE,
    V=EOEEOEOOOOOOOOOOEOEEEOOEEOEEEEOEO.

Their common shifted carry is11399970445. On U=37811 mod65536 the
fifteen-letter clause applies; the thirty-three-letter clause uses

    U=5709692851 mod2^34,
    k=8059355861 or33829159637 mod38654705664

for U=3^k in the original i=2 family. The guards are disjoint. For a
general canonical source with U=3^J*w, all forward terminal ranks in
the33-letter word exceed2^J*w when J>=15: the smallest exact affine
coefficient is14348907/2^32, and every additive coefficient is positive.
This checks forward prices only; no broader direct-price classification is needed. `steering_swapped_splice.py` retains the exact
maps, guard lifts and valuation table.

The supplied return words and absorber were also reconstructed in
`steering_return_grammar.py`. They have entry guards

    m=2469887 or4007935 mod2^22;
    m=1754 mod2048 for the absorber.

They do not constitute a complete exit grammar. The native entry class
m=4 mod8 belongs to none of them. Through the actual splice it pulls
back to k=725 or25166549 mod75497472 in the i=2 original family. The
next target EE and known OO give (target v,known27v-1), with v odd;
the two heads remain distinct. Their finite source prefix has no earlier
rank reduction, by the carry bound in the finite-corridor proof. Later returns and
other companions are not excluded by this statement.

The constructive finite-corridor theorem removes the need for a search cap at any prescribed finite power gap. It does not complete this native exit grammar.

## 15. The r=75 original tests the quantifier, not just the algebra

After128 shadow letters and the actual odd departure, b31 is exactly
at compact state(2,127). The constructive controller gives the13-letter continuation

    source    1010101000001,
    companion 0001010000100.

Appending this continuation and an odd endpoint gives an exact
descendant of the original r=75 guard. Its b31 merger is at terminal
head clock781, hence original clocks N+817 and782. The donor rank is
2^(A+31)<R. The final odd endpoint and L5513 exclude earlier forward
rank reduction. The correction is delta_n-delta_b31, with cost at most
256*(N+1599)*4^-N. `steering_reset_steering.py` and its witness table retain the full original j
progression and verify it by modular exponentiation.

But the least fixed original of the r=75 guard before refinement has the actual
suffix1101010100101. Its second bit differs from the selected word.
It remains unpaid by the complete short-window compiler through this
interval: every one of the1279 retained
offsets is live through161 relative letters, and all omitted offsets
still have exponent distance greater than161 at the return. The actual
source has an odd endpoint at relative142 (terminal clock781), so the
even-run exception cannot hide a rank payment before then. No value
of3^A was expanded; exact powers modulo the required binary modulus
determine the same fixed positive original's native letters.
This is L5513's two-clock scope. It does not exclude a smaller original
meeting at a companion clock outside that window. The original27 witness,
whose entire lower-original orbits are closed, has the stronger scope.

This is the precise failed implication:

    every finite original guard has a paying descendant
       DOES NOT imply that its fixed original belongs to that descendant.

Compact steering also implies that the paying cylinders are dense in
each admissible binary guard space, but density supplies no atomic tail.
One may always refine away from a prescribed original before invoking
the controller. Such a construction can leave that original's positive
atom forever even while supplying a paying descendant in every open
guard. No selected branch splits the atom of the unselected original.

The controller's integer contraction uses the coefficient3/4. The
analogous5x+1 two-letter translation has coefficient5/4 and does not
give that contraction. A corresponding finite-cylinder phenomenon can
also hold for3x-1 without convergence: x=12+32t and y=16+32t meet
through EEOEE/EEEEO at1+3t, but the actual pair1,5 stays on disjoint
cycles. The complete positive control cycles retain their mass in the
retained tests. Every original supplier here has i>=2, so n=3 mod4
begins literal OO for3x+1; the second letter is E for3x-1 and5x+1.
