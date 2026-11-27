---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_coalescence
title: "Two-track exit coalescence and the universal merger supplier"
desc: "An exact two-track normal form pays the fixed hard original; short-clock rigidity and a finite power-suffix decoder leave the unrestricted merger supplier open."
tags: []
sources: []
created: 2026-10-29T11:45:00Z
updated: 2026-10-29T20:24:54Z
---

# Two-track exit coalescence and the universal merger supplier

***

Use the shortcut map T. A canonical rank R is positive, even and not
divisible by 3, with head R-1. The target is the merger supplier of
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the native-template sketch]]:
every canonical R>2 has a canonical Q<R and finite s,t with
T^s(R-1)=T^t(Q-1). Strong induction then gives convergence, and convergence
gives Q=2, so the universal supplier is equivalent to Collatz.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_completion|numerical-completion sketch]]
retains the full physical defect while allowing nonpower donor odd parts.
It supplies a further guarded payer and exact admission and price constraints,
and leaves coupled waiting-time acquisition and universal coverage open.

## The argument and its gaps

1. **[proved] Representation and consumer.** These are steps 1 and 2 of
   the native-template sketch. The supplier quantifies over all canonical
   R and arbitrary finite source and donor clocks. It is equivalent to
   Collatz. No fixed donor family or coefficient-cancellation condition is
   part of that equivalence.
2. **[proved, restricted normal form] Unit-slope transport.** For integers
   a,b with b=3^r a+Phi, r integral and Phi in Z[1/3], Phi has a well-defined
   parity. One simultaneous physical step gives:

       Phi even, a odd:   (r, (3Phi+1-3^r)/2)
       Phi even, a even:  (r, Phi/2)
       Phi odd,  a odd:   (r-1, (Phi-3^(r-1))/2)
       Phi odd,  a even:  (r+1, (3Phi+1)/2)

   These recurrences preserve the relation. The state (0,0) is sufficient
   for equality and is absorbing. It is not necessary for concrete
   equality: a=1,b=4,r=0,Phi=3 gives T(a)=T(b)=2 with new state
   r=-1,Phi=4/3. The exact test is (3^r-1)a+Phi=0. An arbitrary pair of
   independent prefixes can also retain a dyadic slope factor; the stated
   parity rule applies only when the slope is a 2-adic unit. The general
   test remains the full cross-multiplied defect of those two prefixes.
3. **[proved in a short box] Homogeneous exit rigidity.** Compare exits
   3^A-10 and 3^F-c, with F>=1 and 1<=c<=10, after i,l<=H letters.
   If A>=6H+10, equality forces i=l, equal total ternary exponents and
   equal affine constants. The explicit bound is proved in
   [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|L12433's short-clock comparison]].
   It justifies using (0,0) as a complete test inside that box. It does
   not make coefficient equality necessary at arbitrary clocks or on
   arbitrary canonical sources.
4. **[proved examples; no completeness assertion] Donor entrances.** Power
   heads Q=2^F are canonical and have the literal prefix O^F to 3^F-1.
   For this source family every 1<=F<=N-1 pays the original price, since
   R>2^(N-1). Explicit entrances from the 5-7-10 offset cycle give other
   tested candidates. Those examples are not all cheap entrances; no
   theorem requiring an arbitrary donor to lie in a known offset cycle
   is available. In particular a test of one phase-5 entrance does not
   minimize over other phases, full odd normalizations or changing offsets.
5. **[proved at one guarded family] A hard-source payer.**
   [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 pays the fixed hard original]]
   with Q=2^(A+63), at source/donor clocks N+1201 and A+1228, on
   j=j* modulo 2^1161. Both exit suffixes have length 1165. The failed
   reserve-3 donor funnel is not used. Source and donor entrance clocks
   are independently certified.
6. **[GAP A, equivalent to Collatz] Unrestricted native selection.** Every
   canonical R>2 must have a cheaper canonical merger with both finite
   clocks. The fixed-source construction supplies one domain, not this
   selection theorem. No reduction from every canonical R to the retained
   exponential family, known offset cycles, or short homogeneous exits is
   proved. A supplier restricted to affine-zero power suffixes would be
   an additional premise, not the equivalence established in step 1.
7. **[open, C-implied] The exponential family's ordinary supplier.** Every
   j of the retained family has some cheaper canonical merger. This is
   implied by Collatz, but no converse or strict weakening is proved here.
   The finite decoder below decides a specified affine-zero subclass.
   Its failure need not mean that the ordinary family member is unpaid.

The block duties of the native-template sketch remain separate open
obligations. Neither the family result nor its decoder closes them.

## A complete finite power-suffix decoder

Write the actual source suffix at clock i as

    T^i(3^A-10)+1=(3^(A+o_i)+M_i)/2^i,
    M_0=-9,
    M_(i+1)=3M_i            on an O letter,
    M_(i+1)=M_i+2^i         on an E letter.

For a donor suffix V starting at 3^F-1 the corresponding shifted constant
starts at zero and follows the same two rules. Let S_i be the set of its
possible constants over all length-i formal words, with the O count retained.
Then

    S_0={0},              S_(i+1)=3S_i union (S_i+2^i).

An affine-zero power merger at clock i is exactly a representation of M_i
by a word V with b O letters, with F=A+o_i-b>=1. It has canonical entrance
Q=2^F and clocks N+36+i and F+i. Its price is checked against the same R.
For i<=N/3-3, every possible b gives 1<=F<=N-1, so price is automatic;
this is a sufficient affordable window, not an asserted universal horizon.

The representation also proves that V is native. Its terminal shifted
value equals the actual source's integer shifted value. A wrong parity at
any earlier letter introduces a factor two in the denominator which later
letters cannot remove. Thus integral final value implies every preceding
parity. Starting at the positive head 2^F-1 keeps the whole path positive.

One need not enumerate 2^i words. For each b=0,...,i, set F=A+o_i-b and
read the unique native length-i word from 3^F-1 modulo 2^i. Keep it exactly
when its odd count is b and its shifted constant is M_i. Every representation
must be this word by the preceding integrality argument. This is a complete
O(i^2) letter-operation decoder, using modular exponentiation rather than
materializing 3^A. The binary residue for the next b is obtained by
multiplying by 3^(-1) modulo 2^i. A naive inverse branching search needlessly
expands many incompatible words.

For i>=1 the smallest positive member of S_i is 2^(i-1). The recurrence proves this by induction: the next least positive value
is min(3*2^(i-1),2^i)=2^i. It is attained by O^(i-1)E at level i. In particular M_i>=0 is necessary but insufficient.

On the actual hard source M_i first becomes positive at i=473; its bit
length is 471, so it is below the least positive member of S_473. The
complete decoder also rejects clocks 474 and 475, although their constants
exceed the least positive bounds. At i=1165 it admits 22 donor odd counts,
including b=586 and F=A+63. At j=25 the first positive M_i occurs at 20,
clocks 20,21,22 have no representation, and clock 100 admits b=56,57.
These computations refute the proposed shortcut from nonnegative carry to
native cancellation. They do not refute eventual representation.

The exact remaining power-suffix question is whether the one actual
sequence M_i enters S_i with an affordable F. A finite membership algorithm
supplies no hitting theorem. Even such a theorem for this family would
still need the general-source bridge in GAP A.

## A positive ordinary obstruction to universal affine-zero selection

The proposed positivity-only extension of that hitting theorem is false.
[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/_index|L12434 excludes every affine-zero power-exit merger for 719=3^6-10]],
at every positive donor exponent and every pair of finite clocks. Yet
the canonical original R=320 reaches this exit after two odd letters and
has the ordinary merger T^37(319)=T^2(1)=1 with Q=2<R. Its exponent
6 is 2 modulo 4; positivity, ordinary integrality and that binary residue
restriction are therefore insufficient for the proposed universal repair.
This example is outside the special arithmetic progression A(j), and
does not refute its family supplier.

The complete exclusion uses terminal cycle data, rather than a larger
search. For an explicitly terminating input let d=s-2o, using its first
clock at 1 and its preceding odd count. An affine-zero merger of 3^A-c
with 3^F-1 requires equal exit clocks and the terminal charge identity

    2A-d(3^A-c)=2F-d(3^F-1).

For 719 the left side is 9. A positive trajectory terminating at 1 has
2^d<=x, so a matching donor would satisfy (4/3)^F<2^9 and hence F<27.
All 26 remaining literal trajectories are retained and replayed; their
charges omit 9. This excludes every later cycle-padded zero as well.
The source numerator becomes positive at clock 21, but no representation
with F>=1 ever follows. Concrete equality instead has a nonzero leading
defect canceled exactly by a nonzero constant defect.

A separate shooting repair fails at its proposed intermediate-value step.
After six native letters the exits with F=14 and F=15 have odd counts
3 and 1, so their total ternary exponents are 17 and 16. The function
F -> F+o_i(3^F-1) is not monotone. There is no discrete shooting argument
from the endpoint signs alone, and a matched exponent would still need
the affine constant to agree.

## Positivity-sensitive repairs and their failure points

The shifted-constant cone uses the special 3x+1 odd letter. For the map
with odd branch (mx+kappa)/2 and H=x+1, the odd step is
H -> (mH+kappa+2-m)/2. In both controls 3x-1 and 5x+1, its constant
is -1 instead of zero. Their numerator update is respectively
3M-2^(i+1) and 5M-2^(i+1), so S_i is not the same nonnegative language.
This distinction passes the sign control but does not prove that an actual
positive 3x+1 source enters the language.

A proposed additive size potential fails more directly. For every odd m>=3,
let the positive canonical ranks be

    R_m=3*2^m-4,          Q_m=2^m-4<R_m.

Their heads a=R_m-1,b=Q_m-1 satisfy b=a/3-10/3. Both have m//3 literal
OOE blocks. After each block the normalized defect returns to
(r,Phi)=(-1,-10/3), while a+5 multiplies by 9/8. Hence every potential
log(a+5)+f(r,Phi) increases by log(9/8) per block, whatever f is. The
same conclusion holds for log(a)+f(r,Phi). There are arbitrarily long
positive, original-priced examples, so a fixed-length negative drift of
that form is false. This does not exclude a potential remembering the
remaining binary reserve or an eventual decrease after a variable delay.

The exact physical size identity is

    log(a_k/a_0)=o_k log(3)-k log(2)
                +sum_(odd t<k) log(1+1/(3a_t)).

For positive tracks its correction is positive. On a negative control
cycle the corresponding correction in log|a| is negative and can cancel
an expanding multiplicative core. In particular the -17 cycle has seven
odd letters in eleven steps and returns its absolute size. A negative
drift for positive tracks therefore still needs a restriction on their
actual parity counts; the sign of the correction alone supplies none.
For the hard source the leading log2 size change through its payer is
649 log2(3)-1165<0, but its long initial expanding segment remains literal.

## Prescribed prefixes and nonperiodic survivors

The exponential image has A=2 modulo 4 and y=3^A-10=-1 modulo 16.
It cannot prescribe an arbitrary exit word. Every finite parity word
compatible with that residue can be prescribed: its source residue fixes
3^A modulo 2^L in the coset 9 modulo 16, and 81 generates
1+16Z/(2^L). Since A changes by 4*3^22 with j, lifting gives a unique
j class modulo 2^(L-4), for L>=4.

In particular prescribe y=-1 modulo 2^L. Its first L letters are O^L,
and the shifted shadow M_i/2^i=-9*(3/2)^i stays negative. No affine-zero
power suffix exists through that clock, at any shift. A sufficiently large
positive representative j also satisfies the short-clock comparison bound,
which excludes actual short-clock power-exit mergers as well. This is a
specific no-uniform-horizon result for that donor architecture, not for
all canonical donors. Its all-O reserve is finite on each ordinary
exponent: v2(3^A-9)=2+v2(A-2).

The surviving symbolic language is not confined to repetitions of a known
cycle. After O^4, concatenate either OOE or OOOE. On physical shadows
x<=-10 these blocks give (9x+5)/8 and (27x+19)/16, both still <=-10.
Thus arbitrary nonperiodic concatenations keep M_i<0 indefinitely in the
symbolic language. Their compatible finite prefixes have positive ordinary
realizers in the exponential family. An explicit 256-letter prefix chosen
by binary digit-sum parity has such a realizer and keeps all M_i negative.
The realizer changes when the prefix is extended; no positive ordinary
realizer of an entire infinite survivor is constructed. Excluding precisely
that possibility is an arithmetic input, not a consequence of finite guards.

The retained finite delay tests use L=32,64,128,256,512 and the -1 and
-17 templates, with shifts -64..64 and centers 1,5,7,10. First-panel
meeting delays after L are respectively 85,156,440,139,932 for -1 and
15,19,165,37,20 for -17. These are formal panel meetings, not an assertion
that every listed entrance pays; larger shifts and other donors are outside
this diagnostic. They give no uniform delay estimate.

## Other attempted entrances and probabilistic closure

The structurally different entrances Q=R-2d are automatically positive
and cheaper for the tested finite d, and are canonical when d is not
2 modulo 3. Their literal prefixes were compared with the original's
first 1000 letters for 1<=d<=5000: none of the 3333 canonical donors gave
a coefficient-zero merger there. The computation uses the actual source
residue -C0/D modulo 2^1000. This is only a bounded diagnostic; it leaves
larger translations, later cuts and nonzero numeric cancellation open.

An independent-bit version of the pair chain also leaves the universal
step open. In 256 fixed-seed trials for center 1 and shift zero, the
numbers unabsorbed at clocks 100,400,1600,6400 are 186,135,83,56.
No tail law or almost-everywhere theorem is inferred. Even a proved
Haar-almost-everywhere assertion would need a separate argument covering
all ordinary positive inputs. The coefficient chain alone is also
conjugate between 3x+1 and 3x-1 under Phi -> -Phi and source reflection;
its bit dynamics cannot supply the missing sign restriction.

## Extracting an ordinary donor after a negative-exponent prelude

Allowing F=-m<0 in a matched formal suffix does not by itself give an
ordinary entrance. There is, however, a precise extraction:
[[theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/_index|L12435 removes the rational prelude and certifies a positive canonical donor]].
Final equality with the positive source forces the unique rational parity
word from 3^(-m)-1. Its m-th odd letter removes the last factor of 3 in
the denominator by a clock tau<=2m^2. If p is that first ordinary value,
the matched positive endpoint implies p>=1, and

    p+1<(3/2)^m.

Strip e=v2(p) even steps, put v=v3(p/2^e+1), and take
Q=(p/2^e+1)(2/3)^v. Then Q is canonical and is cheaper than the original
R whenever 3^m<=2^m R. At i'=max(i,tau+e), the original source and donor
clocks are s+i' and v+i'-tau-e, where s is the source's entrance clock.
The actual donor starts at Q-1; no rational or changing realizer pays.

A complete test with m=42 has p=412, tau=73 and Q=104. A source with
R=47013781873902245683017956 gives T^80(R-1)=T^3(103)=350. Its exit
is 3^3-c with a large negative c, so this is a test of the extraction
interface, not a new c=10 packet payer. The finite test m<=512 finds no
charge 9 repairing the 719 obstruction; larger m are unclassified.

For the packet exit, b=A+o_i+m<=i forces i>A. Thus this conditional repair
requires a source clock of order A before its formal negative-exponent
suffix can even occur. No theorem supplies that suffix or its price on
the unchanged packet family, and no arbitrary-source bridge is proved.
It is a tested possible enlargement of the entrance language, not a
coverage statement or an iteration of the fixed short-clock funnel.

## Standing, evidence and next link

The payer and the displayed algebra have author standing only. The
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/evidence/main.py|payer evidence]]
checks both literal words, the source divisor, canonical ranks, original
price, guarded extension and control cycles. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/exit_selection/_index|suffix-selection evidence]]
checks the complete finite decoder, the actual nonnegative-carry failures,
size-potential counterexamples, prefix designs and scoped diagnostics.

The power-language hitting theorem cannot be obtained from ordinary
positivity alone: L12434 supplies a positive terminating survivor of its
admissible affine-zero condition. A theorem for the special progression
would need to use additional arithmetic of that progression. The native
negative-exponent extraction in L12435 supplies another conditional
entrance, with a tested full-price witness, but no selection theorem.
An unrestricted repair must allow nonzero numerical defect cancellation,
different ordinary donor families, or a justified source-specific entry
to the enlarged language. The precise missing input is an affordable
native choice for every original; no mechanism here establishes it.
The universal supplier and the bridge from the packet family to every
canonical R remain open, at their original quantifiers.
