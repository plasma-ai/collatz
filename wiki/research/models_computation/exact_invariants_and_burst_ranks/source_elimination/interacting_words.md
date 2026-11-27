---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/interacting_words
title: "Interacting words and paired-return budgets"
desc: "Overlapping word edits lead to a native quarter-source phase obstruction and a whole-C paired relation whose expanding returns admit arbitrarily large budget recharge."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:20:36Z
---

# Interacting words and paired-return budgets

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/arithmetic_repairs|source-repair argument]]
reduces the target to a smaller literal source for every unchanged
canonical rank R. Disjoint edits alone do not supply it. This argument
allows overlaps and different clocks, then tests a relational induction.

## Overlap is a tool, not complete guard coverage

In the shifted coordinate a=n+1, replacing adjacent EO by OE at
positions j,j+1 changes the full affine constant by -2^j 3^s, where
s counts later O letters. Replacing E by O at position j changes it by
3^s(2C-2^j), where C is the constant of its prefix. These follow from
the affine constant updates and are identities of formal words; each
candidate source still needs native admission.

For the length-28 quarter pair of
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|L5282]],
two E-to-O changes followed by signed adjacent swaps recover the
equal-constant word. A decreasing-constant greedy rule can get stuck
although that target is attainable; increasing moves can be necessary.
Thus formal edit debt is not a decreasing quantity.

[GAP 1 closed as a decoder.]
[[theory/models_computation/source_elimination/L5292_exact_constant_fiber_decoder/_index|L5292]]
decodes a fixed constant fiber in O(L^2) arithmetic operations: for each
possible odd count h follow the native parity word from
r_h=-B*3^(-h) mod2^L and accept only the exact count and constant.
There is at most one word for each h. This removes word enumeration
at a fixed clock; it gives no clock at which the desired source exists.

[GAP 2 false for a fixed quarter source and equal clocks.]
Consider the six-letter actual and alternative seed

    P=EOEEEO, (o,B)=(2,93),
    Q=EOEOOE, (o,B)=(3,95).

For U=3^i w=11 mod64 and i>=3 these are native from U and U/9,
the latter belonging to rank R/4. The actual seven-letter seed EOEEEOE
has guard U=11 mod128.
[[theory/models_computation/source_elimination/L5293_native_quarter_seed_phase_obstruction/_index|L5293]]
gives its native instance R=32896=2^7*257 with no smaller direct
incoming-fiber source meeting within those seven letters. The original
and quarter endpoints enter shifted 3 at clocks 96 and 115, and hence
have no equal-clock merger at any time. No number of signed edits can
complete that fixed quarter/equal-clock supplier.

Different clocks repair this instance: the endpoints both reach shifted
183 at clocks 37 and 56. A changed source rank 2 also meets the
original at clock 96. A direct incoming-fiber rank 13174 meets at
clock 8. Normalizing the actual physical even state at clock 6 all the
way to its odd head gives rank 824, but the displayed merger is at
clock 12. It is not an incoming payment by clock 6. Other source units,
odd-count differences, and legal suffix cuts remain available.

## A relational whole-target sketch

Write U=64v+11 and m=3v+1. After P and Q the physical states are

    x=3m-1, y=m, m=(3^(i+1)w+31)/64.                     (1)

Let A(m) assert that the positive integer trajectories from m and
3m-1 intersect, allowing different clocks.

1. [GAP 3 closed as a reduction.] Universal A(m) is equivalent to
   Collatz. The forward implication follows because convergent trajectories
   meet at 1. Conversely induct on n: an even n halves; for odd
   n=2m-1>1, its next value 3m-1 merges with m<n, which terminates
   by the inductive hypothesis. The base n=1 is explicit.
2. [GAP 4 open.] Construct A(m) for every prescribed positive integer,
   using an exact paired-word grammar that preserves the native binary
   guard and affine constants. The gap is equivalent to the target,
   not a strictly weaker keystone.
3. [GAP 5 conditional.] Apply the induction. Within the original-source
   construction, A(m) at (1) would merge the original with its rank-R/4
   source. That smaller source is inductively available even when its
   current value m exceeds R. The separate induction on the relational
   parameter must not substitute m for the unchanged original rank.

For physical words W,V of common length L, odd counts p,q and physical
affine constants D,B, the pair evolves as

    x_L=[3^p(3m-1)+D]/2^L,
    y_L=[3^q m+B]/2^L.

Here an O at position j sends a physical constant to 3B+2^j; E
leaves it unchanged. These are different constants from the shifted
word convention. A symbolic merger requires q=p+1 and D-3^p=B.
A return to the same orientation has

    p=q, D-3^p-3B=-2^L,
    m'=(3^p m+B)/2^L.                                    (2)

Examples include the decreasing returns m=1 mod4 to (3m+1)/4 and
m=2 mod8 to (3m+2)/8, and a symbolic merger at m=3 mod16.
They do not cover the complete residual binary language.

## Expanding returns and changing centers

[GAP 6 false: every first return decreases the parameter.]
[[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_index|L5294]]
gives two native same-orientation first returns with

    L=22, p=q=14, a=3^14=4782969, N=2^22=4194304,
    B1=6867833, D1=21192164, m=2469887 modN,
    B2=6886265, D2=21247460, m=4007935 modN.

Both maps f_j(m)=(a m+B_j)/N increase every positive input in their
guards. Their literal words and proper-prefix checks are retained.
Exchanging the trajectories does not fix the first example: its earlier
swapped relation has parameter (531441m+551921)/65536>m.

The original-source seed realizes the first return at
R=191439588352=2^10*186952723. Every canonical rank obtained by
normalizing the actual states through the displayed 28-letter word
exceeds R, the smallest being 258735265792. This is a finite absence
of ordinary forward payment through that word, not exclusion of all
smaller incoming branches or of later payment.

An incoming source outside that normalization test does pay this original:
[[theory/models_computation/source_elimination/L5295_guarded_paired_return_payments/_index|L5295 gives rank 129367632896]],
whose head follows O^10 EO to the original's endpoint clock 20.
The same early clause pays both paired guards at reserves 3 through 10.
Later fixed and variable-tail words give further guarded payments, retaining
the unchanged original rank. Their complementary guards remain open.

One fixed block can be compressed. Put d=a-N=588665 and
K_j(m)=d m+B_j. Then its native guard is N|K_j(m) and

    K_j(f_j(m))=(a/N)K_j(m),
    v2(K_j(f_j(m)))=v2(K_j(m))-22.                         (3)

Its number of consecutive repetitions is exactly floor(v2(K_j(m))/22),
finite for each positive integer. The fixed point -B_j/d is negative;
it is not substituted for the original. Formula (3) is an instance of
the general affine displacement identity, rederived here for this
application, not a new general compression theorem.

[GAP 7 false for the current block's valuation as a global measure.]
Since B2-B1=18432=2^11*9, for every r>=1 there is a positive integer
that follows block 1 once and then block 2 exactly r times, with all
return parameters increasing. L5294 constructs it by exact congruences
and proves

    v2(K1(m))=33,
    v2(K1(f1(m)))=11,
    v2(K2(f1(m)))=22r.                                   (4)

The old block spends its valuation, while changing to the next actual
block can reset the available valuation arbitrarily high. A different
integer realizes each requested finite r; this is not an infinite
positive Collatz orbit. It refutes the proposed inference from fixed-block
compression to a decreasing active-block budget.

Generic periodic compression is insufficient: the native toy map
H(n)=(3n+b(n))/2, with b(n)=1 for odd n and 2 for even n, increases
every positive integer. Every fixed branch block nevertheless has a
negative fixed point and a finite integer repetition budget of the same
type. This is not a Collatz counterexample. A successful repair must use
the actual sparse paired-return guards and their permitted switches.

## A further induction repair and the exact remaining input

The expanding word begins with EE on the upper trajectory, so it can
already close by ordinary descent in the separate A-induction. Assuming
A(t) for t<m gives convergence of every n<2m-1 by the same ordinary
strong induction. Hence A(m) also closes if the upper trajectory reaches
below 2m-1; the lower driver m is already below that threshold for m>=2.
With upper parameters p,D at clock L this descent is exactly

    (2^(L+1)-3^(p+1))*m > D-3^p+2^L.                      (5)

The finite complete-cylinder test of this repair did not provide a
symbolic rule on its full residual language. No claim of exhaustive
all-depth failure is made. Equation (5) is a valid additional closure
rule, but it cannot replace the much smaller original R threshold in
the source-elimination argument.

[GAP 4 remains open.] The needed construction is a rule on every
prescribed positive integer's native residual language that forces a
merger, a valid induction decrease, or original-R payment. It must survive
the overlapping quarter pair, the phase obstruction at 32896, and arbitrary
recharge (4), while retaining every earlier incoming payment. The fixture
above has an incoming payment even though its ordinary normalization test
fails. These calibration tests do not supply a common interblock rule.
Another catalogue of isolated words or a larger finite coverage fraction
would not supply the missing implication.

The next candidate is a guard-sensitive transfer that carries the original
rank and the full affine displacement across changes of center. Its first
test is whether it gives a net payment on the two-block family (4)
without assuming a uniform bound on r. A proposed measure that depends
only on the active block's valuation or current m already fails.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_return_payment|The guarded-payment argument]]
retains the complete continuation sketch and the tested arithmetic repairs.
[[theory/models_computation/source_elimination/L5296_paired_return_finite_height_bound/_index|L5296 bounds this two-block language through an explicit finite source-height range]],
without paying its positive exits or proving a lifetime bound at every height.

## Integrality and controls

All native return cylinders above contain positive integers. Their
positive displacement is nonzero, making each fixed-block budget finite.
Compactness of the compatible finite cylinders cannot convert varying
integers into one positive integer with an infinite unpaid itinerary.

For 3x-1 the analogous relational property compares m with 3m-2;
at m=3 the driver reaches 1 while 7 lies in the 7,10,5 cycle. For
5x+1 it compares m with 5m-2; at m=3 the driver and 13 lie in
different cycles. Both controls therefore fail universal co-orbiting,
at the exact step a successful target proof must distinguish. Their
literal cycles and all retained witnesses are checked in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/_index|the interacting-word evidence]].
No proof of C, a pillar, or a strictly weaker keystone is asserted.
