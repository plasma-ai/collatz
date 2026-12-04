---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints
desc: |
  Exact source barriers, guarded cubic operations and approximation tests for integral Pell junction separation.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:35:48Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints

[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|..]]

[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|evidence/]]: Exact ordinary and rational control rows, full-index witnesses, elliptic operations and finite Hermite approximation checks.

[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/integral_lattice|integral_lattice]]: Saturated Hermite modules, exact weighted-basis intervals, signed Pell tubes, and the unresolved uniform separation estimate.

[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|return_arithmetic]]: Exact return constraints, reduced norm ideals, monomial unit isolation, and the complete payment condition for block exchanges.

***

The target is to exclude every nontrivial positive ordinary unit-3 cycle.
The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|junction sketch]]
has two separate obligations: produce a nonbase admissible relation from the
actual cycle, and exclude that relation by integral separation or an ordinary
descent. The arguments and tests here are author-recorded, with no independent
review or whole-target conclusion. L10642 and L10643 are provisional,
without independent examination; every use of them below is conditional.
None replaces actual cyclic endpoint
matching by a rational or modular equality.

## Exact endpoint equations and index conventions

Freeze one positive ordinary odd orbit, with 3n+1=2^a n'. Its norm-one
trace is 6n+1. The full index is the exponent in the least positive
integer-coefficient norm-one unit of the squarefree quadratic field. It is
not necessarily the index in the integer ring of that field, nor the index
relative to the least point of a chosen conic. An even full index occurs
exactly when 3n+1 is a square, equivalently when the odd successor n' is a
square. The equivalence uses the unit-3 equation modulo 3, which then forces
a even. For an odd full index j, the literal same-exponent core lift is

    n=u W_j(6u+1)^2, n'=v V_j(6u+1)^2, 3u+1=2^a v,
    W_(2h+1)=U_h+U_(h-1), V_(2h+1)=U_h-U_(h-1),
    U_-1=0, U_0=1, U_(h+1)(x)=2xU_h(x)-U_(h-1)(x).

The binomial expansion of (sqrt(3u+1)+sqrt(3u))^j proves the
formulas. It does not prove the source row has odd or proper full index.
On the prescribed ordinary domain j is prime to 3 and a proper odd index
is at least five; those restrictions must remain in any application.

If the actual outgoing core is g^s and the actual incoming core output
is g^r, with g>1 odd and prime to 3 and r,s positive odd, matching requires

    g^s W_j(6g^s+1)^2=g^r V_J(2cg^r-1)^2, c=2^a,
    t=g^((s-1)/2)W_j=g^((r-1)/2)V_J,
    C R^2-A t^2=1, B t^2-D S^2=1,
    A=3g, B=cg, C=3g^s+1, D=cg^r-1.

These are actual rows of the same orbit when used as a source. Independently
chosen Pell rows do not meet that obligation. Reducing gcd(r,s) changes g
to a power but preserves the complete equality. The retained-prime law
is (r-s)v_p(g)=2(v_p(j)-v_p(J)) for every p dividing g.
[[theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_index|L10643 bounds every primitive nonbase parameter tuple]]
by log g<2000, a,r+s<10^90, max(j,J)<10^291. The finite region is not
exhausted. [[theory/g0_cycles/unit_support/L10644_two_pell_calibrations/_index|L10644 completely classifies two numerical curves]],
including the unequal g=7,s=3,r=1,a=4 fixture.

## Ordinary source extraction and fixed-word rigidity

For a fixed odd multiplier m>1, fixed offset and exponent word, two periodic
tuples have differences d_(i+1)=m d_i/2^a_i. Closing the word gives
d_0=(m^k/2^A)d_0. Since m^k is odd and exceeds one, it cannot equal
2^A. Thus the tuples are identical, even over Q. A simultaneous Pell
deflation that preserves all exponents and exact endpoint matching cannot
yield a different, smaller periodic target. This obstruction applies to
both signs and to the rational control cycles as well as ordinary ones.

Changing the word avoids that obstruction but incurs a new integer
obligation. For a positive unit-3 word w, with E_i the cumulative exponent
before row i, its periodic rational start is

    C_w/D_w, C_w=sum_(i=0)^(k-1) 3^(k-1-i)2^E_i,
    D_w=2^A-3^k.

An ordinary positive target requires D_w>0 and D_w dividing C_w, plus the
odd-row guards. Cancelling old conductor factors does not prove this new
divisibility. The exact offset controls and residual denominators are
retained with
[[theory/g0_cycles/unit_support/L10156_linked_padding_defects/_index|the linked-padding integral-closure obstruction]].
No selector paying the new conductor and then decreasing an ordinary rank
is supplied here.

Nor does a long finite ordinary path force a proper full index:
[[theory/g0_cycles/unit_support/L10645_fundamental_pell_windows/_index|L10645 constructs arbitrarily long all-fundamental exponent-one windows]].
The concrete twenty-row path starts at 2097151 and ends at 6973568801.
The integer may depend on the window length; there is no infinite-orbit or
periodic counterexample asserted. A return-dependent extraction remains
open and is not refuted by this local obstruction.

Every nontrivial positive cycle has some a=1 row: if every a>=2, every
state n>1 would strictly decrease. This does not force a proper matched
junction. Using
[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_index|L10642's uniform matched exponent-one separation]],
the statement that every nontrivial positive cycle contains such a proper
matched junction is equivalent to excluding those cycles: the forward
direction uses L10642, and the reverse direction is vacuous. It is not a
strictly weaker intermediate problem. No additional recognized published
open problem with a proved implication to or from this extraction statement
is known here.

## The precise dyadic defect

For h=(j-1)/2 the exact identities are

    W_j(x)^2-1=2(x+1)U_h(x)U_(h-1)(x),
    V_j(x)^2-1=2(x-1)U_h(x)U_(h-1)(x).

When x is odd, v_2(U_h(x))=v_2(h+1). Indeed U_(2l) is odd,
U_(2l+1)=2T_(l+1)U_l, and every T_(l+1)(x) is odd. Induction on
v_2(h+1) proves the valuation formula. Therefore for odd proper j,

    v_2(W_j(6u+1)^2-1)=v_2(3u+1)+v_2(j^2-1),
    v_2(V_j(6u+1)^2-1)=v_2(j^2-1).

If every junction had equal incoming and outgoing cores and every row had
proper odd full index, matching would force these finite valuations to
increase strictly around the cycle, an impossibility. The conclusion
depends on both hypotheses. At unequal powers the extra g^(r-s)-1 term
prevents this telescoping. At a base index the corresponding valuation is
that of zero, so it does not give a strict finite chain. The evidence checks
867 exact row/index pairs as a first test of the identities.

For a matched positive point t>1 the second conic also gives
S^2=t^2+(t^2-1)/(B-1). Odd S>t implies S>=t+2 and hence t>=4B-3.
The weaker divisibility B-1 dividing t^2-1 is insufficient. Over
g in {5,7,11,13,17,19,23,25,29,31}, j in {5,7,11,13} and
1<=a<=24, the evidence finds 31 divisible candidates and no square S^2.
This finite observation is not a general integral separation theorem.

The fixed-index doubly-proper alternative
2^b(T_j(x)-1)=3(T_J(x')+1), x,x'=1 modulo 6, also survives the
specified local screens. At j=J=5 and b=1,2,3,4, its ordinary congruence
sets intersect at each of 64,243,125,49,121,169,17,19,23,29,31.
The evidence does not certify full fundamentality for all members of
those residue sets, nor a global solution. A varying-base integral
classification and a source supplier are still missing.

## The guarded cubic and integral operations

For H=CD, X=ABHt^2 and Y=ABH^2tRS one obtains
Y^2=X(X+BH)(X-AH). The guarded inverse requires rational squares
X/(ABH), (X+BH)/(BHC), (X-AH)/(AHD), with compatible signs.
Positive odd integer roots, the necessary g divisibility, full indices
and the entire cyclic return are additional conditions.

Write a0=AH,b0=BH and suppose X>a0. Translation by the two-torsion
points with coordinates X=0 or X=-b0 gives negative X and fails the
positive cover. Translation by X=a0 has

    X'=a0(X+b0)/(X-a0),
    (S')^2=(c+3)/(3D^2S^2).

The last expression has odd 3-adic valuation since c is a power of two,
so it is not a rational square. This rules out every nontrivial rational
two-torsion translation as a positive cover construction.

Direct duplication gives

    X(2P)-a0=[((X(P)-a0)^2-a0(a0+b0))/(2Y(P))]^2.

The S square-class guard divides this by AHD=ACD^2, which has odd
3-adic valuation. Thus a nonzero positive even multiple cannot lie on
the required cover. Torsion exceptions give no positive conic triple.

Odd multiplication may preserve the rational cover and still lose
integrality. Quintupling the matched baseline at (g,a)=(11,1) gives t
with denominator 676010910246265441, coprime to 2*3*g*C*D. The tests
at (7,2) and (53,1) likewise introduce denominator primes outside the
local support. The driver recomputes the group law, all three inverse
guards and compatible signs. These examples refute universal integral
promotion of a base point. They do not refute a selective descent whose
hypothesis requires an already proper integral point.

## A restricted two-unit-gap template cannot supply the normalization

Consider the proposed target template

    x^2-(M^2-k)y^2=k, y^2-bz^2=1,
    k in {1,-1,2,-2,4,-4}, M a positive integer.

Only its algebraic interface is considered here; no external classification
of this template is consumed. On the full fundamental-core domain,
C=3g^s+1 is nonsquare: if C were square, the outgoing core unit would
be the square of sqrt(C)+sqrt(C-1), a smaller integer-coefficient
norm-one unit. Similarly B=cg is nonsquare, because r odd would make
cg^r square and the incoming core unit a square of a smaller unit.

The only two-variable members of the diagonal pencil, with unit right
side, are

    C R^2-A t^2=1,
    B t^2-D S^2=1,
    [BC/(A+B)]R^2-[AD/(A+B)]S^2=1.

The first two cannot become the second target equation by rational
diagonal coordinate rescaling: their leading coefficients C and B are
nonsquares. In the third case, even if cC/(c+3) is a square and
y=sqrt(cC/(c+3))R is available, the other conic becomes
3cg t^2-(c+3)y^2=-c. Scaling to constant -h, h in {1,2,4},
would require x^2=3hg t^2 and M^2=3h/c. Its odd 3-adic valuation
precludes rational M. Thus every such diagonal pencil normalization
fails. No exclusion of nonlinear correspondences is inferred.

The third case is nonvacuous: at g=53,c=2 the full core traces 319 and
211 are fundamental and the third member is (8R)^2-7(3S)^2=1.
Nevertheless the required M^2 values 3/2,3,6 are nonsquares.
Likewise an at-most-one theorem would classify a matched curve only
after its hypotheses are supplied; on an unequal curve with no known
baseline, at most one still permits one.

## Integer approximation: established region and a precise repair

The proof of L10642 constructs three independent integer linear forms
from residues at q=(g,g+1/3,g-1/c). For m>=0 and ell=0,1,2, take
the residues of z^(m+ell-1/2)/product_i(z-q_i)^(m+1), remove the
factor 1/sqrt(q_i), and multiply by
Delta_m=4^m(c+3)^(2m+1)/(3c)^(m-1). The proof establishes polynomial
integrality, independence and the bounds

    Q=20(c+3)^3(g+1), E=3c(g-1/c)^2/(4(c+3)^2),
    |P_(ell,i)(g)|<=27c^2(c+3)(g+1)^2 Q^m,
    |sum_i P_(ell,i)f_i|<6c(c+3)E^(-m),
    f=(1,sqrt(g/(g+1/3)),sqrt(g/(g-1/c))).

Literal integer conics give |R-tf_1|,|S-tf_2|<1/(gt). Together with
the nonbase index lower bound this excludes all matched g>=1000(c+3)^5/c.
It excludes the entire incoming-exponent-one family after exact finite
certificates. The evidence here independently constructs rational
nullspaces through degree eight and residue forms through degree six
for c=2,4,16. These finite tests support the formulas but are not the
all-degree proof, which is retained with L10642.

At g=7,c=16 the present bounds give E=36963/23104<Q=1097440.
The two required size inequalities cannot be balanced by merely increasing
m in this estimate. The unequal fixture normalizes to integer coordinates
(t,7R,S) and nodes g,g+1/147,g-1/16; the same independence mechanism
does not by itself fix its coefficient sizes.

A naive extra dyadic factor is false even with full-index local guards.
Use the exact outgoing fifth-index row at g=7, t=7481,R=7309. The
actual incoming lift of 37->7 at full index J=8377 has joining factor
7481 and S=4481 modulo 28672=7*4096. Both cores are full fundamental;
j,J are odd, prime to 3 and 7, and meet the retained congruence modulo 14.
Yet

    cS+3R-(c+3)t = 12 modulo 16.

The joining factors are not equal as integers:
V_8377(223)>V_5(223)=198469>7481. This is a pair of genuine ordinary
lifts with only modular matching, not an integral junction or cycle.
The test refutes that particular local divisibility supplier.

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/integral_lattice|saturated-module and weighted-basis tests]]
construct the complete polynomial coefficient saturation through degree eight
at both fixtures. Integrality and independence pass, but the chosen polynomial
bases fail simultaneous real smallness. Weighted changes of the evaluated
basis give certified finite height intervals. They do not provide gap-free
all-height coverage. The exact signed Pell tube of L10649 removes false
candidates admitted by the coarse approximation bounds and gives a precise
dual-vector problem. A uniform arithmetic exclusion with every full-index
guard remains open.

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|return-arithmetic source tests]]
keep the ordinary endpoint requirement separate: L10646 extends the
all-fundamental obstruction to arbitrary repeated finite words, L10647
corrects the conductor norm-ideal premise, and L10648 excludes monomial
mixing as a new quadratic-unit constructor. L10650 proves that a nonidentity
single adjacent exponent swap cannot pay the native conductor. Longer block
exchanges have the exact criterion D_w|(D_v C_u-D_u C_v), with rational
witnesses outside that obstruction, but no ordinary source-dependent
selector or strict-minimum descent theorem.

## Controls and the remaining source obligation

The evidence rebuilds both 3x-1 cycles through 5 and 17, and both 5x+1
cycles through 13 and 17. Every full row index is one. The positive row
5->1 instead has full index two, since 31+8sqrt(15)=(4+sqrt(15))^2,
although its conic index is one. A genuine odd half-proper ordinary
junction is

    522343369 -> 391757527 -> 587636291,
    3*522343369+1=4*391757527,
    3*391757527+1=2*587636291,
    391757527=7*7481^2, 587636291=11*7309^2.

Its incoming full index is one and outgoing full index is five, with
fundamental core 7->11. Its incoming core output is the actual middle
state, which is not a power of 7. Thus dropping proportionality would
falsely discard an ordinary local example.

The literal rational cycles 5/7->11/7->5/7 and
19/5->31/5->49/5->19/5 retain offset one. Clearing denominators gives
offsets seven and five, respectively. Rational cubic identities survive;
ordinary integer unit, conductor and full-index conclusions do not follow.
All exclusions above name the positive sign, multiplier three, integer
core and actual matching hypotheses they use.

The hardest source obligation remains return-dependent production of a
nonbase admissible junction, or of a smaller ordinary target with its entire
new conductor paid. Arbitrarily long fundamental windows, modular matches,
rational elliptic operations and fixed-curve classifications supply none.
The bounded proper family and the uniform exponent-one theorem advance
integral separation while leaving this source implication open.
