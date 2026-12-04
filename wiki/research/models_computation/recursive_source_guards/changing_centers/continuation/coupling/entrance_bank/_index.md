---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank
desc: "Two discounted native entrances, exact finite payment certificates, and the remaining pointwise original-price continuation problem."
tags: []
sources: []
created: "2026-10-29T02:55:00Z"
updated: 2026-10-29T05:40:41Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence/_index|evidence/]]: Native guarded meetings, first-exit charts, finite complete entrance banks and fixed positive lifted words, checked with exact arithmetic.

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/_index|full_carry/]]: Full-head price estimates and exact native inverse components; the missing input is a pointwise cut-and-carry selection.

***

Two uniformly affordable heads reach useful donors for the same prescribed
positive original. The first supplies an81-fold compact relation and an
exact first-exit tree; the second reaches the adjacent exponential donor
at the source's entrance clock. Both supply new native paid guards.
Every-original payment, general entry and cumulative exit payment remain
open. All arguments and finite checks here are author-recorded.

The original is
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511's positive integral family]]:

    A=A0+DA*j, A0=121033243190, DA=125524238436, j>=0,
    N=3(A-2)/2=N0+DN*j,
    N0=181549864782, DN=188286357654=2*3^23,
    n=(2^(N+36)+17*2^30)/3^23-5,
    R=n+1, 2^(N-1)<R<2^N,
    T^(N+36)(n)=3^A-10.

For positive x with odd part y, rho(x)=(y+1)(2/3)^v3(y+1).
H(R) denotes termination of every positive canonical head of rank below
the unchanged original R. A literal native meeting with such a head's
orbit pays the original under H(R). H(R) does not furnish the meeting.

## Prices depend on the entrance

For a head h*2^K-5, h in{1,3}, K>3, its canonical rank is

    Q=(h*2^K-4)*2^r/3^r,
    r=0 if h=3 or K is odd,
    r=1+v3(K-2) if h=1 and K is even.

The last formula follows by factoring4 and applying the elementary
3-adic lifting formula to2^(K-2)-1. The four specified entrance families
used in the finite bank are the power head2^B-1 and the following heads:

| Terminal | B parity | h | K |
|---|---|---:|---|
| 3^B-5 | even | 1 | 3B/2 |
| 3^B-5 | odd | 3 | 3(B-1)/2 |
| 3^B-7 | odd | 1 | 3(B-1)/2+1 |
| 3^B-7 | even | 3 | 3(B-2)/2+1 |
| 3^B-10 | even | 1 | 3(B-2)/2+2 |
| 3^B-10 | odd | 3 | 3(B-3)/2+2 |

The ordinary negative-five-cycle words prove these entrances whenever
their displayed binary depths are positive. All finite tests here have
B=A+d enormous and K>3. The powers have price2^B, including the
affordable endpoint B=N-1.

For c=5,d=-2 the head2^N-5 has r=1, hence
Q=(2^(N+1)-8)/3<R. A sufficient raw-size cutoff d<=-3 omits it.
For |d|<=7000 this is the only omitted negative-cycle member relative
to cutoffs d<=-3 for c=5,7 and d<=-2 for c=10. This finite-offset price
statement is uniform in j: K-2=N+delta with |delta|<=10505 and

    3^23 < N0-10505 < N0+10505 < 2*3^23.

Thus v3(K-2)<23 is fixed along N=N0+2*3^23*j. Canceling2^N in
Q-R makes the comparison exact without constructing the original.

[[theory/models_computation/source_elimination/L10021_discounted_native_entrances/_index|L10021 proves both this discounted entrance and another entrance]]:

    Q-1 -> 3^(A-2)-5 at clock N+1,
    h=n/3-2 -> 3^(A-1)-10 at clock N+36,
    rho(h)<=(R-4)/3<R.

The canonical head for h adds r=v3(h+1) to its clock. This second
entrance lies outside the four head formulas in the table, even though
its terminal has shape3^B-10. Completeness for those formulas is never
completeness for all heads reaching their terminals.

At terminal-relative clock2, the first donor gives x+1=81(z+1).
At the actual first even departure, k=2+v2(A-2), it gives x=81z+40;
the next step gives x=81z+20, and the next three steps have eight
explicit charts, all realized by positive originals. L10021 retains
their exact proof and four paid guards. This settles entry to these
charts for this family, not their universal continuation.

## Relative transport and finite completeness

Use W=x+1 and u*W_z=v*W_x+g, u=3^max(-e,0), v=3^max(e,0).
The native transition formulas appear in
[[theory/models_computation/source_elimination/L10022_joint_formal_nonabsorption/_proof|the relative-state argument]].
The only one-step formal-merger predecessors are(1,-1) with source O
and(-1,1) with source E. These are called danger states here. Compact
states(1,0) and(-1,0) persist during common O steps; their actual exits
may fail to pay.

A merger through relative clock T needs offset d=o_s-p_s for some
s<=T. Consequently the complete necessary offset interval is
[o_T-T,o_T]. For a danger at any clock through T enlarge both ends
by1. Identical states can be combined because their later native states
are identical. A state with |e| greater than the remaining horizon plus1
cannot reach a danger or merger within that horizon. The checker uses
these exact reductions and prices each retained head canonically.

These reductions prove completeness only for the table's specified
entrances, and for equal elapsed clocks at their terminals. For
c in{1,5,7,10}, A>=3T+3, a literal meeting with both elapsed clocks at
most T is formal and equal-clock: positivity forces B>=A-T, and the
cross-multiplied carry has magnitude at most20*6^T while divisible by
3^(A-T)>=3^(2T+3)>20*6^T. It must vanish; unique factorization fixes
the clocks and exponential powers. This extends the
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/_index|power-donor short-clock argument]],
not its scope to arbitrary heads or unrestricted donor clocks.

## What donor termination does and does not supply

Under H(R), every member of any fixed finite affordable bank reaches
{1,2} by some common terminal-relative time S. If the source is still
unpaid then rho(x_t)>=R, hence x_t>=R-1. For R>9 and t>=S none of
the two compact states or two danger states is possible: those with
positive e require z>=3x+1, impossible for z in{1,2}; those with
negative e require x=3z+2 in{5,8} or x=3z+1 in{4,7}.

It is therefore false that every positive source must have infinitely
many such states. The conditional assertion that perpetual nonpayment
forces infinitely many dangers would itself prove payment under H(R);
it is not supplied by the donors' convergence.

More precisely put beta=3+1/(R-1)<4. Under perpetual nonpayment,

    x_t <= x_0*beta^o_t/2^t,
    o_t >= (t-log2(x_0/(R-1)))/log2(beta).

A settled donor has p_t<=t/2+C. Thus every fixed donor's relative
exponent e=d+p_t-o_t tends to minus infinity in this hypothetical case.
Termination of the cheaper donors does not prevent exponent separation.
This conditional conclusion supplies no positive counterexample.

The exact canonical-rank charge in the
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/exit_charge/_index|native run-exit analysis]]
telescopes its ternary credits. None of these extra entrances provides
a new independent credit after every failed exit.

## Native finite tests and the formal obstruction

At j=187 the complete table bank first pays at6165. Its danger clocks
are24,140,153,569,662,6164. The closed interval[663,6163] has length5500
and2686 odd steps, so3^2686<2^5500, but no danger. The source rank
stays above R throughout. This refutes a danger in every contracting
unpaid interval. The adjacent donor of L10021 has no merger through7000
and only an earlier failed danger at15; it does not repair this window.

At every unpaid clock of j=0,37,68 and
j=326211293769454532 there is a12-letter avoiding suffix for the complete
table bank, even when its odd runs are capped at6. The bank's actual
first payments are61,129,54,121 respectively. These suffixes are
separate extensions, not one continuing positive orbit. The bank must
be initialized and pruned for the entire requested suffix horizon;
pruning at the actual earlier payment would miss relevant donors.

Nine retained1500-letter words are lifted independently to positive
parameters and then repriced and replayed. Every prefix has multiplier
at least1, both run lengths are at most4, and the complete table bank
is unpaid through1500. Their odd counts are960,999 or1000, and1050.
This is neither an infinite positive survivor nor a lower bound against
all parameter-dependent allowances.

[[theory/models_computation/source_elimination/L10022_joint_formal_nonabsorption/_index|L10022 gives a genuinely infinite obstruction at a different scope]]:
after the15-letter prefix111111011101110, arbitrary OOE/OOOE blocks
avoid formal merger with every power donor and both new donor formulas.
A positive-dimensional irrational subset also obeys logarithmic rational
separation. Its scope excludes all other negative-cycle donors, arbitrary
affordable heads and positive originals. The least positive parameter
for this prefix is1591; its actual next bits00110011 leave the grammar,
and it pays the adjacent donor at68. Choosing a new tail would change it.

The finite entrance repair tested b_s=(n+5)/2^s-5 for1<=s<=29 and
(n-c)/2 for all odd c in[1,511], retaining the positive leading term
while following the rational affine constant. All traces reach one of
the listed integer constant cycles. The latter finite range supplies
only(d,c_terminal)=(-6,5),(-6,7),(-6,10),(-5,5),(-5,7),(-5,10),
(-4,10),(-1,10). Only the last enlarges the already affordable early
bank. This is no classification of all inverse entrances or integer
orbits. In particular T^37((n-15)/4)=2^(N-3), so that donor reaches1
at N+34, before the original enters its terminal chart.

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence/_index|self-contained evidence]]
replays all finite claims above. The retained words are witnesses, not
cached success output. Negative and five-multiplier positive control
cycles are also replayed. Their exact entrance bits differ from the
3x+1 formulas, preventing a generic global-payment inference.

## Remaining whole-proof links

The conditional proof has the following separate obligations:

1. Normalize each positive original and use strong induction on its
   unchanged canonical rank. The consumer is proved.
2. Supply useful originally affordable native charts for arbitrary
   originals. This is open; L5511 and L10021 cover only the stated family.
3. For each fixed j, supply a literal affordable merger or canonical-rank
   descent after all actual failed exits. This is open. A source-specific
   occurrence or cumulative-charge estimate must retain3^A and actual carries.
4. Supply universal unblocking and pay cumulative changing-center exits.
   These are separate open inputs; finite-center transport settles neither.
5. Give a parameter-dependent exhaustive supplier. Finite lists of
   binary or mixed binary/ternary guards do not exhaust the family.
6. Keep the three positive aperiodic block exclusions separate:
   [[theory/models_computation/source_elimination/L10012_binary_block_exclusion/_index|GE_bin]],
   [[theory/models_computation/source_elimination/L10019_nine_eighths_block_exclusion/_index|GE_9/8]], and
   [[theory/models_computation/source_elimination/L10020_long_block_exclusion/_index|GE_2187/2048]].
   All remain open.

Under H(R), payment on the prescribed family is equivalent to that
family's termination: a terminating source meets the rank2 head.
A converse from family termination to full Collatz is not known here.
The complete general-entry and payment supplier is equivalent to the
full target; no strictly weaker keystone or recognized published
equivalence is established.

A surviving continuation is an adaptive inverse-entrance construction
at the actual moving source cut. The
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/_index|full-head price and full-carry analysis]] proves a necessary
early-cut classification, refutes compulsory normalization, and supplies
complete bounded inverse components together with an early ternary
payment guard. The adjacent donor's canonical head uses A+40+r odd
letters to its clock31 meeting, where r=v3(h+1) is unbounded on that
guard. No universal cut, peak or excess selector is proved. The tested
construction retains every normalization letter and the original R.
