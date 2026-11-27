---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words
title: "Guarded source words and the variable-length coverage gap"
desc: "Whole-branch counterexamples, positive reference bounds, and exact affine-word decoders retain the original rank while leaving eventual coverage open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:05:15Z
---

# Guarded source words and the variable-length coverage gap

***

The target is termination of every positive integer under the shortcut
map T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. A smaller positive
integer source whose literal trajectory meets the original gives a
termination certificate by rank induction. The constructions below give
such certificates on exact guards, and disprove several proposed ways
of closing the remaining guards. Universal coverage remains open and
equivalent to the target. All new results are author-recorded, tier 0.

## Whole argument with every remaining gap

For a positive integer a put kappa(a)=2^v3(a)*a/3^v3(a). The canonical
ranks are the positive even integers not divisible by 3. Write
R=2^i*w with gcd(w,6)=1. Its canonical odd head R-1 reaches the even
endpoint Psi(R)=3^i*w-1 by exactly i odd steps. The
[[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|faithful parent return]]
P is the first positive-time return to endpoints congruent to 2 modulo 6;
its even cost c(R) is 1 or 2. The
[[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|complete weighted child grammar]]
defines M_d(A), the least incoming canonical rank using at most d even
letters and arbitrary legal odd work. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete recurrence and its earlier obstructions]]
remain part of the argument.

1. [GAP 1 closed.] Strong induction on canonical rank reduces the
   target to finding, for each original R>2, a literal incoming source
   of rank below R at some actual meeting. Ordinary forward payment
   is also permitted. Rank 2 is the terminal base.
2. [GAP 2 closed.] The exact finite minima retain every positive incoming
   word. For A_k=P^k(R), let D_k be its accumulated even cost. Every
   M_(D_k+b)(A_k) is at most R and is nonincreasing in k for fixed b.
   A smaller intermediate branch is not automatically a safe substitute
   for a larger branch's whole inverse subtree.
3. [GAP 3a false at its stated scope.] Whole-subtree twin domination
   fails at R=304 even with unlimited extra allowance on the smaller
   branch. Keeping both branches repairs a uniform progression. Keeping
   all fiber siblings is essential at R=11548.
4. [GAP 3b false at its stated scope.] Smaller-source coverage at the
   original endpoint alone fails on unbounded attained minima in the
   terminating component. Even the first four actual ancestors of 128
   admit no smaller source at any allowance. Later actual ancestors of
   the same original must remain available.
5. [GAP 3c closed as a lower-bound tool.] Positive integer reference
   states give exact congruence lower bounds for entire inverse subtrees.
   These certify nonpayment, not eventual payment. Negative reference
   states at the next ancestor prevent transferring the bound unchanged.
6. [GAP 3d closed as a conditional decoder.] Equal affine constants
   with a larger odd count give a smaller source. Reserve exhaustion
   has a legal-suffix decoder, and a change of constant permits another
   odd unit. The length-28 pair below pays R/4 above twelve actual
   ancestors whose ranks all exceed the original R.
7. [GAP 3e open, equivalent to the target.] Force some finite k,b with
   M_(D_k+b)(A_k)<R, or force the complete equal-clock endpoint condition
   below for each R>8. If the conjecture holds, an actual ancestor is
   rank 2, so the first condition is necessary as well as sufficient.
   The acting tool is an exact source-labelled transition on word
   constants, odd-count supports and residual cut thresholds. No
   well-founded quantity for every nonpaying transition is constructed.
8. [GAP 4 open through GAP 3e.] The finite source-reassignment consumer
   in [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250]]
   and [[theory/models_computation/source_elimination/L5486_finite_clock_stages/_index|L5486]]
   identifies the remaining original mass. Its extinction requires the
   same pointwise supplier; summability of the original atoms does not
   prove it. Direct rank induction does not need that analytic consumer.

## Local elimination and complete branches

[[theory/models_computation/source_elimination/L5276_local_half_rank_merger/_index|The local half-rank merger]]
eliminates an original with i>=2 and 3^i*w=1 modulo 4: its half rank
meets at the same parent with one fewer even step. Binary valuation one
already has P(R)<R for R>2. Thus a least unresolved original must have
i>=2 and 3^i*w=3 modulo 4.

The valid local statement cannot erase another source's larger branch.
[[theory/models_computation/source_elimination/L5277_whole_subtree_twin_failure/_index|The complete twin counterexample]]
is

    304 --cost1--> 770 <--cost2-- 608 <--cost1-- 160.

All 101 smaller canonical ranks have terminating parent traces avoiding
304, proving M_d(304)=304 for every d. Nevertheless M_1(608)=160.
Retaining that branch gives R=304+46656t, A=770+118098t and
Q=160+24576t<R for all t>=0, with P(R)=P(2R)=A and P(Q)=2R.
Only the base 304 has the asserted all-budget subtree exclusion.

[[theory/models_computation/source_elimination/L5278_noncanonical_branch_and_complement/_index|The noncanonical sibling construction]]
has M_7(11548)=11392 while the canonical first child's remaining-budget
minimum is M_5(46190)=46190. Its only paying root branch is the other
fiber sibling. The complete path has costs 2,2,1,1,1 and general output

    (524288X-301952)/531441<X,
    4|X, v3(4096X-2359)=12.

A shorter three-edge path has output

    H=2^(r+1)*(16X-7)/3^r, r=v3(16X-7),
    H<X exactly when r>=9.

The remaining strata r=0,...,8 are an exact complement. At r>=3 the
residual unit alone is below X, but the co-orbit rank includes the factor
2^(r+1). Its parents retrace the excursion. Quotient induction without
a literal decoder therefore loses the original-rank obligation.

[[theory/models_computation/source_elimination/L5279_unbounded_inverse_tree_minima/_index|Unbounded inverse-tree minima]]
rule out inverse-only coverage outside every finite base. The proof uses
disjoint infinite child subtrees below rank 4 and their attained minima.
It does not rule out payment at a later actual ancestor. The finite
calibration 128,1094,274,206,52 has no smaller source at its first four
endpoints at any allowance, but pays at the fifth endpoint.

## Positive reference bounds and the first branch change

[[theory/models_computation/source_elimination/L5280_positive_ghost_minimum_bounds/_index|The positive-ghost bound]]
states that, for even C>=2, canonical X>=C, X=C modulo 3^N and
C*2^d*(2/3)^N<2,

    M_d(X)>=2X/C.

In particular R=2 modulo 3^(2d) gives M_d(R)=R. If the first parent
has valuation one and R lies in the remaining one-even parent class,
its two children are R and 2R. Applying the fractional bound to 2R
gives M_(d+1)(P(R))=R. There are infinitely many positive integer
examples for every d. This controls a whole branch without assuming
that the smaller twin dominates it.

The next actual branch change can be written exactly. For odd i>=3,
w=1 modulo 8 and U=3^i*w, put

    Q_0=(U+1)/2,
    h=v2(3^(i-1)*w-1)-1>=2, l=floor((h-1)/2),
    Q_t=2+3^t*(U-3)/2^(2t+1), 0<=t<=l.

Since v2(Q_t-2)=h-2t, the intermediate parent is
P(Q_t)=(3Q_t+2)/4 for t<l. For odd h the last Q_l has valuation
at least two. For even h it is 6 modulo 8 and its next parent is

    Y=(Q_l+2)/4=1+3^l*(U-3)/2^(2l+3).

Here Y=1 modulo 3, so no ternary normalization is omitted. This change
can leave the original unpaid: R=18560 gives Q_0=158558 and Y=39640,
with Y/2=19820>R. The natural short twin word has valuation only 1,
2 or 3 along this block, below its payment threshold 7. When 4|Y,
the three-edge sibling word has residual valuation 1 or 2, below its
threshold 9. These failures leave longer words available.

## Exact constant fibers and reserve exhaustion

In shifted coordinates a=n+1, E(a)=(a+1)/2 and O(a)=3a/2. For a
word W of length L with o odd letters,

    W(a)=(3^o*a+B)/2^L.

The full native binary guard is a=-B*3^(-o) modulo 2^L. Final
integrality implies every prefix is integral; valid steps from a>=2
remain positive. The support F_L(B) of possible odd counts is exactly

    F_0(0)={0}, F_0(B)={} for B!=0,
    F_L(B)=F_(L-1)(B-2^(L-1)) union (1+F_(L-1)(B/3)),

with the nonnegative and divisibility guards on the two terms. It is not
an interval: F_14(24573)={1,2,5,6}, F_14(24609)={3,4,7,8}.
[[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|The complete word and overflow decoder]]
retains every count and its unique word.

For an actual W at U=3^i*w, an equal-constant word with o+delta odd
letters gives a smaller source R/2^delta when 0<delta<i. At delta=i,
odd-part normalization of the even head w-1 pays when w>1; w=1 is
impossible. At delta>i, reverse the alternative from the actual meeting
until its first illegal odd inverse. The remaining prefix of length r
and constant B_rem gives a positive integer cut

    a=(w+B_rem)/2^r,
    a<R iff B_rem<(2^(i+r)-1)*w.

The already reversed suffix is literal and positive. Its direct
inequality suffices for payment; odd-part normalization can also pay
when that inequality fails. A smaller complete constant support must
not suppress this suffix. The two support-hole fixtures validate the
decoder but already forward-descend, so they supply no new coverage
of a persistently unpaid source.

[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|The twelve-ancestor family]]
uses

    W=EOEEEOEOOOEEEEOEEEOOEOEEEEEO,
    V=EOEOOEOEEEOOEEEOEOEEOOEEOOEE,
    L=28, B=422849469, o_W=10, o_V=12.

For every odd i>=23 and U=3^i*w=8680203 modulo 2^29, all twelve
actual parents traversed by W exceed R, but V pays R/4 with 16 even
steps against 18 on W. CRT also permits R=2 modulo 3^(2d) for any
d, so first-ancestor nonpayment coexists with this later certificate.
The literal words and the complete ancestor table prove the family;
finite tests are not used to extrapolate to all parameters.

## Different units and the exact finite-clock obstruction

Same-unit halving at an equal endpoint clock is incomplete even on
terminating inputs. Ranks 2 and 4 have one phase on the terminal cycle,
whereas rank 8 has the other. No equal clock makes the endpoint of
rank 8 meet either smaller half. Rank 44 gives another such phase
failure. This does not exclude the overflow cuts.

Allow a different constant B' and odd count o' at the same length L.
[[theory/models_computation/source_elimination/L5283_equal_clock_capture_and_obstruction/_index|The exact endpoint cone]]
is

    N=3^(i+o)*w+B-B'>0 odd,
    t=v3(N)>o', Q=2^(t-o')*N/3^t<R.

These conditions are necessary and sufficient for a smaller canonical
first-even endpoint with that literal meeting. Requiring a finite pair
for every R>8 is equivalent to Collatz: rank induction gives one
direction, and conditional convergence to the two terminal phases,
represented by ranks 2 and 8, gives the converse.

No uniform finite clock suffices. For any H there are infinitely many
canonical sources with U=-1 modulo 2^H. Their actual prefixes are
E O^(L-1) for L<=H, with maximal constant B=3^(L-1). Equal constants
give only ranks R and 2R; smaller constants give either an ineligible
endpoint or Q>2*3^i*w>R. This theorem does not restrict variable
length, unequal clocks or the complete inverse grammar.

A fixed nonzero offset B-B' has another limit: once i+o>v3(B-B'),
the candidate's valuation is fixed and its leading rank grows relative
to R as a positive multiple of (3/2)^i. Exact constant cancellation
escapes that obstruction. Variable words and cuts remain available.

## Failure assessment and next construction

The local half-source lemma is valid, but whole-subtree pruning is false.
Retain both twins and every fiber sibling. Inverse-only coverage is
false, so retain actual ancestors of the unchanged original. Positive
reference bounds certify lower minima only. Interval compression of
constant supports and fixed-clock closure are false; use the complete
support and variable clock. These are failures of specified implications,
not exclusions of every construction in this frame.

The construction appends the next actual parent word to a
source-labelled state. Keep the exact constant support, all literal
decoders, the cut threshold B_rem/(2^(i+r)-1), and the different-unit
endpoint cone. A successful argument must force payment or strictly
decrease an arithmetic quantity tied to the unchanged positive integer
w on every unpaid transition. The support-hole cuts, twelve-ancestor
family and different-unit fixtures are completed first tests of these
interfaces. There is no universal transition inequality. In particular,
a decrease below the current parent, a family chosen by CRT, or a density
of successful words does not pay the prescribed original.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/arithmetic_repairs|arithmetic repair construction]]
supplies exact composable offsets, including repair of provisional
nonintegrality, but its shallow single-gadget closure and frozen signed
half/quarter completions fail at precise cost and congruence bounds.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/interacting_words|interacting-word construction]]
retains an efficient exact fiber decoder and tests unequal-clock paired
returns. A native fixed-quarter phase obstruction and expanding returns
with arbitrarily large budget recharge show what the unresolved transition
must handle. A rule across actual changes of block, retaining the full
original-rank debt, remains unconstructed.

## Integrality, controls and evidence

Integer prefix guards, finite valuations and well-ordering of positive
rank are essential. Formal rational or adic words need not supply a
positive integer payer. CRT here constructs integer subfamilies; it
does not select a guard for an arbitrary fixed original.

For 3x-1, shifted coordinates a=n-1 give E(a)=(a-1)/2 and O(a)=3a/2.
Word constants change sign, so equal-constant algebra alone does not
separate this control. A universal native-guard coverage theorem would
have to do so. For 5x+1, a=3n+1 gives E(a)=(a+1)/2 and O(a)=5a/2,
with native a=1 modulo 3. The two long words have different constants,
957144645 and 2512172517. The native cycles through 5 and 17 for
3x-1 and through 13 and 17 for 5x+1 remain intact.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/_index|The executable evidence and exact scope]]
regenerate the complete smaller-source exclusions, literal word witnesses,
finite ghost tests, support holes and native controls in normal and
optimized Python. Infinite conclusions require the written proofs on
their owning cards. Neither the finite checks nor these conditional
decoders settle the universal supplier.
