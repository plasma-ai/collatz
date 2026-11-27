---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_recode_tests
title: "Exact tests of carry recoding and seed pumping"
desc: "Disjoint exchanges fail their full divisor, overlapping edits can repair valuations, and pumping guarded donors preserves their binary guards."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# Exact tests of carry recoding and seed pumping

***

## Interface and scope

These are author-recorded repairs of proposed mechanisms for the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_lifting|original-priced carry supplier]].
The input N, original R, critical boundary H0 and terminal y are fixed
there. No argument here supplies a payer on every original, and none
excludes all variable words or actual cuts.

For a chronological physical word W, length ell and a O letters, write

    T_W(x)=(3^a*x+c_W)/2^ell,
    c_empty=0, c_WE=c_W, c_WO=3*c_W+2^ell,
    c_UV=3^o(V)*c_U+2^length(U)*c_V.

At an actual meeting Y and donor word V of length l and b O letters,
a complete canonical donor requires

    Z=2^l*Y-c_V,
    q=Z/3^b, Q=q+1,
    3^b divides Z, 3^b<=Z<3^b*(R-1), q odd,
    3 does not divide Q.

Every retained finite witness also replays all parities. The constants
c_W in this physical formula are distinct from the shifted inverse biases.

## Disjoint exchanges and their overlapping repair

If an adjacent OE pair starts at position j and has r later O letters,
exchanging it to EO changes c by 2^j*3^r; the opposite exchange has
the negative sign. For disjoint adjacent pairs, their r values are
distinct because each pair owns a different O. Any nonempty sum of
selected exchanges therefore has valuation exactly its least selected r,
which is below the total number b of O letters.

A native baseline with the same meeting, clock and O count would thus
have its donor changed by a nonintegral amount -delta c/3^b. This
rules out the disjoint-adjacent-exchange repair of that full divisor.
It says nothing about changed counts, a nonzero target residue, changed
clocks or overlapping edits. The finite check replays 10394 literal
exchange sums; the valuation argument supplies the unbounded assertion.

Overlapping changes really gain further factors:

    OEE to EEO: delta c=3*2^j*3^r,
    OEEEO to EOOEE: delta c=-9*2^j*3^r.

The latter blocks have constants 19 and 10. If p O letters precede
that two-O block, full fixed-count divisibility still requires
3^p dividing 2^j, hence p=0. At an initial block, the ordinary
examples n=32t+5 satisfy T_OEEEO(n)=T_EOOEE(n+1); their donor begins
E and requires canonical normalization. This is a local inhabited repair,
not a deep-source supplier.

More generally moving one O across 2k E letters changes the constant
by 2^j*(4^k-1)*3^r. The elementary identity

    v3(4^k-1)=1+v3(k)

shows that p earlier O letters require k divisible by 3^p. A single
move then needs at least 2*3^p E letters. That cost cannot be charged
to a large odd reserve without an original-price proof.

The first 256 actual letters after y for the fixed source contain no
EE, so neither elementary overlapping gadget occurs there. Tests of
(OOE)^k for k=1,...,6, preserving length 3k and O count 2k, have
only the original word in its constant residue modulo 3^(2k). This is
a finite diagnostic, not an all-k theorem or an extension of an all-word
exclusion. Coordinated overlapping modifications remain possible.

## Two seed mechanisms have different carries

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments|The guarded long-donor account holds the literal 61- and 180-letter pairs and their native guards]].
Their exact inputs remain in the sibling evidence/late_donors/assets
folder; the evidence here recomputes the constants from those words.

The 61-letter words have source/donor O counts 32/36 and constants
417842771920485361 and 1900258923001958161. Subtracting 10*3^32
and 10*3^36 gives the common value K=399312570031966951. Their
source guard is

    3^A=2022413263164742297 modulo 2^61.

On this guard they merge 3^A-10 and 3^(A-4)-10. The complete donor
is Q=(2^(N-2)-16)/9<R, with source/donor clocks N+97 and N+59.
At the common terminal put E=A+32 and H=(3^E+B)/2^61,
B=K+2^61. An inverse word with coefficients (u,beta,d) has full
signed carry

    J=uB-2^61*beta.

Reversing the 61-letter donor word reaches 3^(A-4)-9. Continuing
(OOE)^((A-4)/2) with its last E removed reaches
M=2^(N-4)-4 at inverse clock N+57, after E O letters. Therefore
J=-2^63*3^E. Two further O letters give Q=4M/9 and
J=-2^65*3^E. This seed crosses its reserve with nonzero full carry.

The 180-letter words instead have O counts 87/96 and common signed
constant

    K=3792770616670715854967185967248872729455724912587481533.

Their source guard is

    3^A=1379120121422610242515510152294201869961978087464604137
        modulo 2^180.

They merge 3^A-10 and 3^(A-9)-1. Reversing only the 180-letter
donor suffix already reaches shifted 3^(A-9). Its bias is
K+2^180, so J=0 after 96 O letters, before the reserve E=A+87.
The remaining O^(A-9) reaches Q=2^(A-9) at donor clock A+171;
the source clock is N+216.

This zero carry is compatible with
[[theory/models_computation/source_elimination/L11641_signed_shadow_backtracking/_index|the nonzero-integer-entry obstruction at its own stated cuts]].
The 180-letter seed has a different source guard and an initially rational
terminal shadow. That theorem does not forbid zero entry from every
rational shadow. A common supplier must allow both native mechanisms;
requiring all payers to cross reserve with nonzero carry would be an
unjustified restriction.

## Pumping preserves the failed binary guard

At actual source clock 34+3h, for 0<=h<=N/3-2, write

    x_h=2^(N+2-3h)*3^(2h)-5,
    N_h=N-3h, u_h=3^(2h).

The generalized 61-letter seed sees homogeneous terminal
3^(2N_h/3+2)*u_h=3^A, independent of h. Its raw donor rank is

    M_h=(9/8)^h*2^(N-4)-4.

At h=0 this has ternary valuation two; at h>=1 it is a ternary unit,
so Q_h=M_h whenever the source guard is met. The source clock stays
N+97 and the donor clock is N-3h+57+v3(M_h). The exact price for
h>=1 is

    D*2^(3h+4)*(R-Q_h)
      =[2^(40+3h)-D*3^(2h)]*2^N
         +(5D-C0)*2^(3h+4).

For the fixed N the full sign is positive at h=1,...,20 and negative
at h=21, as the exact constant bound certifies. Since M_h strictly
increases thereafter, all later permitted h fail as well. These are
formal price comparisons when the binary guard fails, not admitted donors.
Moreover M_h-1 is the h-th OOE iterate of M_0-1, so pumping only
cancels a prefix of the same donor trajectory. The 180-letter seed
retains the same terminal and the same power donor under this rebasing.

On the unchanged fixed source, the differences from the 61- and
180-letter source guards have binary valuations four and five. Their
prescribed words fail at letters five and six, respectively. A suffix
extension preserving that failed prefix cannot repair its parity.
The actual first 61/180 source letters have 45/130 O letters, not the
seed counts 32/87. Thus both guard invariance and the original-price
cutoff obstruct this specific pump. Other count-changing compositions
are not excluded.

## The early calibration and cut regressions

For n=27 modulo 48 set m=8n/3+1. The full native identity is

    T_OOEO(n)=(27n+23)/16=T_OEOOOEE(m).

The physical constants are 23 and 103. If r=v3(m+1), the canonical
head Q-1, Q=(m+1)(2/3)^r, reaches m after r O letters. The head
clocks are 4 and 7+r, and

    Q=(8R-2)(2/3)^r/3<R exactly when r>=3.

For these n this means n=1275 modulo 1296. In the source progression
it is precisely j=25 modulo 27: m+1=13+20j modulo 27.
To obtain the last identity for all j, use
2^P=1+3^24*u with P=2*3^23. After expanding (2^P)^j and dividing
by 3^24, all nonlinear terms vanish modulo 27; direct exact evaluation
of the linear unit gives coefficient 20. The fixed source has
n=27 modulo 1296 and m+1=20 modulo 27, so fails this guard.

The eleven-E-block j=25 boundary payer has 27 O and 13 E letters,
and its price coefficients are

    L=109980989783336942567424,
    K=-431659081810731181618836.

The original exponent makes L*2^N+K positive. Its source/donor clocks
are N+36 and N+42. It takes E while O is legal; mandatory maximal
O normalization would discard it.

A literal small regression gives T^23(31)=T^26(27)=167, with
R=32 and Q=28. Maximal inverse-O normalization of shifted 168 instead
gives rank 112, head 111. Every smaller canonical head than 32 has a
complete finite orbit avoiding 111. Thus a genuine full-word payer can
survive where mandatory maximal normalization loses it. The R=4
first-cut/later-cut example likewise enforces the existential actual-cut
quantifier. Both are fully replayed by the evidence.

## Controls and remaining repair

The full 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13
and 17 are retained. A 3x-1 physical exchange reverses its constant
sign; for 5x+1, moving O across two E letters gives a factor three,
not a factor five. The full source guard and shifted homogeneous O map
are therefore not interchangeable between the controls and 3x+1.
Valuation calculations alone prove no termination in any of them.

The overlapping and coordinated identities repair the disjoint-swap
objection, but their full native domain and original price still require
construction. The source-dependent two-block lift solves full admission
and exposes representative height as the missing step. The all-source
problem is neither refuted nor reduced to a separately established
strictly weaker statement.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/carry_lifting/_index|The shared evidence reruns the seed arithmetic, overlap witnesses, bounded two-block panels and ordinary cut regressions]].
