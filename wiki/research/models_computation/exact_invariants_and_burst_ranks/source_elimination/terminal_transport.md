---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_transport
title: Original-companion terminal transport and finite merger corridors
desc: A conditional companion clock, exact terminal branches and constructive finite merger corridors retain the prescribed-original occurrence gap.
tags: []
sources: []
created: 2026-10-28T04:59:08Z
updated: 2026-10-28T08:57:21Z
---

# Original-companion terminal transport and finite merger corridors

The target is convergence of every positive integer under the shortcut
3x+1 map. The complete original-source supplier remains equivalent to
that target. The constructions below prove particular terminal payments,
native transport rules and nonempty merger cylinders. They do not prove
that a prescribed original enters a paying cylinder.

All new arguments and finite checks here are author-recorded. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_return_payment|complete original-price induction]] supplies the
surrounding end-to-end sketch. The
[[theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption/_index|guarded quarter absorber]]
supplies the retained return grammar; its identities are displayed again
where their orientation matters. No unrefereed external result is a premise.

## End-to-end argument and open links

Write R=2^i w, i>=1, gcd(w,6)=1, U=3^i w. The original head
R-1 reaches U-1 after i native odd steps. The original R never changes.
Let H(R) assert convergence of all canonical heads Q-1 with Q<R.

1. [GAP 1 closed: representation.] Every positive input has a common
   future with a canonical head: strip even factors, and for odd n put
   Q=kappa(n+1), where kappa(a)=2^v3(a)*a/3^v3(a). The head
   Q-1 reaches n by its literal initial odd run.
2. [GAP 2 closed: consumer.] A literal merger with Q<R pays R under
   H(R). Strong induction on the positive integer R, beginning at 2,
   finishes the target if every original has such a certificate.
3. [GAP 3 open: universal supplier.] Retain every branch of the complete
   inverse grammar. If P is the faithful endpoint parent, c its actual
   even cost, A_k=P^k(R), D_k=sum_(j<k)c(A_j), and M_d the full
   inverse minimum, require finite k,b with M_(D_k+b)(A_k)<R for every
   R>2. Convergence supplies a meeting with rank 2, and step 2 proves
   the converse. This unrestricted supplier is C-equivalent, not a K.
4. [GAP 4 closed as decoder.] A physical incoming word of length ell,
   p odds and carry C meeting at y must have
   Q=(2^ell*y+3^p-C)/3^p. Check positivity, evenness, 3-freeness,
   integrality, every native letter, and Q<R. The decoder supplies no
   successful word by itself.
5. [GAP 5 partial: paid guards.] The original pure-even terminal and
   the power-constrained negative-offset pure-even terminal are paid.
   Odd power companions terminating within three odd letters are
   classified. Quarter absorbers, swapped-role absorbers and longer
   power corridors supply further exact guards, including families at
   every finite reserve. None covers every original.
6. [GAP 6 conditional clock.] Under H(R), a companion Q<R has a finite
   first-hit clock. Advancing it consumes this clock even on expanding
   returns. Switching to a smaller companion gives a lexicographic
   descent. This avoids a separate all-height return-lifetime bound
   for this conditional consumer, but does not pay terminal cuts.
7. [GAP 7 open: occurrence and assembly.] At every actual cut, either
   pay Q<R, continue the same preterminal companion, or switch to a
   strictly smaller covered companion. Constructed finite cylinders
   currently require selectable parity bits. The missing tool is a
   source-and-carry compiler that pays or covers the deviations forced
   by the bits of one prescribed original.

The faithful parent and full inverse minimum are the representations of
L5273/L5274, used here as context for the equivalent supplier. The explicit
terminal calculations use native words and elementary arithmetic except
where the linked terminal classification explicitly consumes published
Diophantine theorems. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_arithmetic|changing-carry terminal argument]]
retains their hypotheses, the unique-pair counterexample to a proposed
second-solution supplier, and the remaining unbounded-count gap.


## Conditional companion clock and terminal equation

For i=1 and R>2, the native OE prefix reaches y=(3w-1)/2, and

    rho(y)<=y+1=(3w+1)/2<2w=R.

For i>=2 the universal half entry uses q=R/2 and gives

    T^i(R-1)=x=U-1,
    T^(i-1)(q-1)=z=U/3-1,       x=3z+2.                 (1)

H(R) gives tau(z)=min{t>=0:T^t(z)=1}<infinity. This is a conditional
natural-number measure, not a hitting-time assumption about R-1.
Maintain (R,x,q,z), the two literal head clocks, the complete joint
guard, and the affine relation. An unpaid transition is allowed only if:

- **Continue:** a finite native macro advances the *same* companion by
  at least one actual step before or to its first 1 and yields an
  admitted chart. Clip a macro at its first-hit boundary.
- **Switch:** a finite native source macro attaches q'<q and an admitted
  chart, with a physical path from q'-1. The new clock exists by H(R).
- **Pay:** give a literal merger with some Q<R, or an explicit finite
  normalization proof of such a merger. Here Q can exceed active q:
  payment ends the obligation and is not a waiting-clock reset.

On unpaid transitions (q,tau(z)) decreases lexicographically. There are
finitely many strict q decreases and finitely many clock decreases at a
fixed q. If the clauses cover every reachable state, an unpaid path is
impossible. Every macro is finite, so the eventual payment is at a finite
original clock. At q=2 a terminal chart must pay; no smaller companion
exists. Merely attaching q'<R, or restarting q after it hit 1, supplies
no decrease. The sufficiency proof is elementary and does not supply
its coverage premise.

For a terminal cut of a chart x=lambda*z+delta, let W be the companion's
actual first-hit word, length t with p odds, and V the source's word of
the same length, with h odds. Write

    W(z)=(3^p z+C_W)/2^t=1,
    V(x)=(3^h x+C_V)/2^t=y.

Then exactly

    z=(2^t-C_W)/3^p>0,
    2^t 3^p y
      =3^h[lambda(2^t-C_W)+delta 3^p]+3^p C_V.          (2)

Both native words, their linked carries, their first-hit condition and
the original-R formula are needed. Equation (2) is not a payment
inequality. It was checked exactly on every row of the panel below.

The genuine expanding returns of L8722 have slope
3^14/2^22>1, but traverse 22 actual companion letters. They decrease
tau whenever the entire block precedes the first hit. Expansion therefore
does not refute this conditional consumer. Missing terminal coverage does.


## A deadline is not a payment certificate

The exact finite panel uses i=2,...,12 and odd 3-free w<=255, with
the half entry throughout and the quarter entry only where i>=3 and
U=11 mod64. There are 961 rows, including 26 quarter rows. Of these,
22 half rows remain unpaid at the deadline by the three checked clauses
(forward normalization, direct odd-only source, fixed companion). No
quarter row in this finite panel remains unpaid by those clauses.
This is not a universal quarter theorem.

The complete forward union of every canonical source q<=536576 is
constructed in increasing q, keeping its least source label. It has
750760 distinct states. Every path was completed; exceeding the finite
cap would raise an error, not count as payment. This distinguishes
absence of the three simple clauses from absence of *all* smaller
canonical sources at the specified source clocks. Eleven of the 22
cases really have no such merger by the deadline. The other eleven
already have a different smaller source; for example R=284 is paid at
source clock 0 despite failing the three initial clauses at its deadline.

The smallest decisive witness is R=28, q=14. Its first-even paths are

    source:    62,31,47,71,107,161,242,
    companion: 20,10,5,8,4,2,1.

Every canonical q<28 is among
2,4,8,10,14,16,20,22,26. Their complete forward union, including both
terminal phases, is

    {1,2,3,4,5,7,8,9,10,11,13,14,15,16,17,19,20,21,
     22,23,25,26,29,32,35,38,40,44,53,80}.

It is disjoint from all seven displayed source states. Thus even allowing
*every* smaller source at arbitrary donor clocks cannot pay that prefix.
The source is not a counterexample to C: its first literal smaller-source
meeting is at source clock 57, at 23, with Q=16 and donor head clock 1.
The first smaller rho is observed at clock 55; the attached q=14 first
meets at 62. These clocks are deliberately not conflated.

Other exact examples, all clocks from the original first-even endpoint:

| R | active q | companion deadline | source then | first all-smaller literal merger | Q |
|---:|---:|---:|---:|---:|---:|
|704|352|48|17614|76|124|
|872|436|18|17906|32|532|
|1696|848|20|19592|28|460|
|2752|1376|23|5959|37|1592|
|4256|2128|47|1276901|65|2368|
|7936|3968|29|16309|32|4078|

The following larger fixtures are exact calibrations. For
R=494130268160, forward observation is 32 and direct physical payment
36. For R=834146339962880 the quarter merger is 39, forward observation
40 and direct physical payment 42. R=32896 retains its unequal-time
merger and opposite terminal phase. These are calibrations of held
facts, not new all-input coverage.

L5511 independently supplies its already-filed infinite deadline failure
and later guarded repair. Its exact formula and qualifications were read;
no assumption that a companion deadline pays the source was retained.

**Consequence.** the finite companion clock is usable, but its zero is a
live arithmetic boundary. The repair must transport that liability with
the same original price, rather than reinterpret termination of the
companion as termination of the source.


## A smaller companion after terminal price inflation

Take

    k>=5, k=5 or 11 mod18,
    K=2^k,
    R=(2^(k+3)-4)/9=4(2^(k+1)-1)/9,
    q=R/2,
    n=R-1=(2^(k+3)-13)/9,
    m=q-1=(2^(k+2)-11)/9.                              (3)

These are positive integers. Since k=5 mod6 and v3(k+1)=1,
v3(2^(k+1)-1)=2: apply the elementary factorization valuation
v3(4^j-1)=1+v3(j), with j=(k+1)/2. Thus R is canonical with
v2(R)=2, and q is canonical with v2(q)=1.

The actual head words satisfy

    OOE(n)=2^k-1,
    OEEO(m)=2^(k-2).                                    (4)

The companion first reaches 1 at head clock k+2. Aligning the first-even
clocks (original head clock 2, companion head clock 1), this boundary
occurs at source clock k+1, or original head clock k+3. The upper word
in (4) is followed by k native odds and arrives at

    x=3^k-1.                                           (5)

The first-even source is 2^(k+1)-2. After one E, its successive odd
states are 3^j 2^(k-j)-1, 0<=j<k. Their rho is K; the initial
rho is K too. At (5), k odd gives rho=(3^k+1)/2>R. The initial
direct price is exactly R, and all later direct prices in this prefix
are K. Thus there is no elementary payment through this deadline.

There is no meeting with this fixed half companion at any donor clock
through the deadline either: every source value in this prefix is at
least K-1, whereas the maximum of the companion's entire path is
(2^(k+1)-4)/3<K-1. This does **not** exclude other smaller sources
for every k. The complete all-smaller exclusion above was proved only
for its finite specified originals.

At (5), the direct incoming rank is K>R. Resetting the induction to K
would be invalid. Nevertheless

    q'=2^(k-2)=K/4 < q < R < K.                         (6)

The canonical head q'-1 reaches 3^(k-2)-1 after k-2 native odds.
Consequently the same original can attach the genuine smaller companion
q' at the pair

    (3^k-1, 3^(k-2)-1).                                (7)

This is a valid decreasing-q switch. It does not yet establish that
(7) belongs to a terminally complete chart class. The deadline family itself is also the family in L5511. The
composition here keeps (6) below the unchanged R while using the
quarter absorbers.


## Literal payments on exact exponent classes

Use L8722 with its auxiliary canonical rank K=2^k, unit 1, and U=3^k.
Its literal companion is exactly q'=K/4 from (6). A theorem giving an
actual merger with this q' can be used because q'<R; it does not require
H(K). For reference, the seed and exit words are

    P=EOEEEO, Pq=EOEOOE,
    F=OEEOEEEEOEO, G=EOEEOEOOOEE,
    H0=EEOOOOOOOOOOEEEOOOEOEE,
    D0=OOOOOOOOOOOOEOEEEEEEEO.

The empty return code P F / Pq G has length 17 and guard
U=81099 mod2^17. The code0 words W=P H0 F, V=Pq D0 G have
length 39 and the exact identity

    W(U-1)=V(U/9-1)=(3^20 U+628706819653)/2^39,
    U=134986246795 mod2^39.                             (8)

The strengthened guard U=684742060683 mod2^40 fixes the endpoint
odd. For k>=14 L8722 proves every forward price through clock 39
exceeds K and every noninitial valid direct price exceeds K; the initial
direct price equals K. All therefore exceed the *original* R in (3).
Yet (8) pays R by q'<R. Combining with the terminal-switch family, this gives a merger
at original head clock k+42 and donor head clock k+37, with no
elementary payment from the original first-even state through its clock
k+40. No all-source exclusion is asserted along this unbounded family.

Exact bit lifting in the powers-of-three group gives:

| U guard | k modulo the order of 3 | compatible k classes for (3) | joint period |
|---|---|---|---:|
|81099 mod2^17|9975 mod32768|42743,239351|294912|
|134986246795 mod2^39|84127991687 mod137438953472|496444852103,908761712519|1236950581248|
|684742060683 mod2^40|221566945159 mod274877906944|496444852103,2145712293767|2473901162496|

Each entry names all intersections with k=5 or11 mod18, using the
displayed joint period. It can also be read as two explicit infinite
arithmetic progressions of exponents. The computations use modular
exponentiation; neither 2^k nor 3^k was materialized for those very
large exponents.
For b>=3 the order of 3 modulo 2^b is 2^(b-2), obtained by squaring
and v2(3^(2^j)-1)=j+2. Every lift changes k by 2^(b-2) and is
checked against the next bit, so the table is an exact finite check.

The natural 3x-1 mirror of these specific guards is U equal to the
negative of the listed residue. That residue is 5 mod8, whereas every
3^k is 1 or3 mod8. Hence this *power-unit restriction* excludes the
natural mirror of these three clauses. It is a scoped arithmetic
discriminator, not a claim of global sign separation or universal
occurrence of a plus guard.

**Consequence.** terminal inflation K>R is not itself fatal: an actual
smaller source can cross it. The repair is a genuine unbounded paid
subfamily. Its complement needs additional rules; merely quoting the
nonempty exponent classes would leave the original selection gap intact.


## Variable valuation transport beyond fixed quarter tables

Fix any N>=1. Choose arbitrarily large k in (3) with
k=1 mod2^(N+4). These congruences are compatible: both require k odd,
and the remaining mod9 condition is independent. Write U=3^k.
Then v2(U-3)>=N+6.

At the 2-adic comparison value U=3, the two entries in (7) are

    upper:   2 ->1 ->2 ->1 ->...,
    quarter: -2/3 ->-1/3 ->0 ->0 ->....                  (9)

Their native words are EOEO... and EOEEE.... Every difference between
an upper and lower value in (9) is nonzero and has 2-adic valuation at
most 3. At any two clocks a,b<=N, replacing 3 by U changes each
value by a multiple of 2^(N+6-max(a,b)), since denominators other
than the at-most-N powers of two are odd. This cannot cancel the
displayed differences. The parity prefixes also remain native. Thus

    T^a(3^k-1) != T^b(3^(k-2)-1),  0<=a,b<=N.           (10)

The actual inputs are positive integers because k>=5. The rational
comparison pair is a proof device, not an admitted positive orbit.
Equation (10) rules out a fixed finite list of quarter merger-word
pairs covering this family: take N above both lengths of every pair.
It does not exclude variable words, a grammar with unbounded loops,
other donors, or a meeting whose donor clock exceeds N.

The repair is to consume a variable, exactly known prefix. Set

    v=v2(k-1)>=1,
    d=(3^(k-1)-1)/2^(v+2),
    a=floor(v/2)+2, t=v+2.

The valuation identity makes d a positive odd integer, d>=5. Starting
from (7), the lower word EO E^v reaches d. The upper word is
(EO)^(t/2) if t is even, or (EO)^floor(t/2) E if t is odd. Direct
composition gives

    pair after t = (3^a d+delta,d),
    delta=2 if v even, delta=1 if v odd.                 (11)

For example T^(2r)(U-1)=2+3^r(U-3)/4^r while that EO prefix
is native. The exact valuation of U-3 is v+2; it determines the last
allowed letter, gives (11), and proves all earlier guards. The lower
path stays above 1 throughout this macro. Hence (11) consumes t
units of the same finite companion clock, regardless of source growth.

One more native pair step, putting z=(3d+1)/2, gives

    v even: (A z+(7-A)/2,z), A=3^(v/2+2),
    v odd:  (A z+(1-A)/2,z), A=3^((v+1)/2).             (12)

The offsets are negative and the multiplier is unbounded as v grows.
The exact coupled equation is retained:

    2^(v+2)(2z-1)+3=3^k.                               (13)

Throwing away (13) would replace the actual integer family by arbitrary
negative-offset charts. A finite palette of bounded multipliers does
not close (12). Equations (11)--(13) are proved native transport,
not a terminal payment theorem. They provide a usable variable rule
past (10), and expose the next arithmetic boundary.


## A second terminal boundary and a direct-merger repair

The first switch cannot be accepted without terminal closure of its
output. At k=5, (3) gives R=28, old q=14 and new q'=8. Pair (7)
is (242,26). Its actual words up to the new companion's first 1 are

    upper: EOEOOEOO, ending at233,
    lower: EOEEOEEE, ending at1.

The new incoming canonical rank is kappa(234)=104=8*13. Every
canonical power-of-two divisor with that same odd unit has rank at
least 2*13=26>8. Thus the proposed same-unit decreasing reset fails
even after the legitimate decrease 14->8. Rank 26 is below original
28, so it could be used in a *proved direct merger*, but not as a free
waiting reset in the proposed measure.

There are terminal states where this same-unit class has no originally
admissible member at all. For R=704, the source is 17614 at deadline
48. One E gives 8807 and K=kappa(8808)=5872=16*367. Its smallest
same-unit canonical rank is 734>704. This is an exact exclusion of
that subclass at these clocks, not of changed units or later meetings.

Direct payment by a donor larger
than active q, works on the deciding finite case R=2752. At deadline
23 the source is5959, active q=1376, and K=5960=8*745. The smallest
same-unit companion is1490, between q and R. A direct merger with
Q=1592 is earlier: the native word

    OOOEOEOOOEEOEE

sends5959 to2387, and O(1591)=2387. This is source clock37 and
donor head clock1. Q>q is harmless because Q<R and the obligation
is paid. The tentative1490 donor also has a literal merger, at source
clock94 and donor head clock23, at11; its full words are retained in
terminal_transport.json. Neither fixed example proves a universal
terminal word selector.

**Consequence.** decreasing-q transport is sufficient if complete, but
forcing every useful donor to decrease q would discard valid direct
payments. The repaired calculus separates payment from waiting reset.
It must still construct the payment word or a strictly decreasing
covered switch; merely knowing another donor converges is insufficient.


## Power-constrained negative-offset transport

The v=2 branch of (12) is especially concrete. Its exponents are
k=5 or29 mod72, and it gives

    x=27z-10,       z=(3^k+13)/32,
    R=(2^(k+3)-4)/9,       active q'=2^(k-2)<R.           (14)

Both head clocks are known: the original reaches x at k+8, and the
companion reaches z at k+3. In particular, 32z-13=3^k is an exact
constraint on this *same* pair. The 3-adic condition z=2 mod3 and
the binary exponent class must not be discarded.

A negative offset is not a negative-center chart. The affine decoder
z=(x+10)/27 has fixed point5/13. The general even-v decoder in
(12) has center (A-7)/(2(A-1))>0, and the odd-v decoder has
center1/2. Therefore negative-unit-cycle cyclic charts do not supply terminal recovery here: they require a different
fixed-center hypothesis and a complete cyclic identity. This distinction follows from the displayed affine maps. No such cyclic result is imported as a premise.

There is nonetheless a genuine negative-*constant* native macro.
For x=A z-10 with A an odd power of three and 8 dividing z,

    (EOO)(x)=9A(z/8)-10,       EEE(z)=z/8.               (15)

It follows by applying the literal plus-map word with affine form
(9x+10)/8; the constant -10 follows its native integer cycle
-10,-5,-7,-10. This is an algebraic device acting on positive inputs.
Starting (14), write e=v2(z), s=floor(e/3), and d=z/2^(3s). Then
the pair after 3s clocks is

    (A d-10,d),       A=3^(3+2s),
    2^(5+3s)d-13=3^k.                                  (16)

The same q' stays attached and 3s units of its actual clock have
been consumed. Set r=v2(d) in {0,1,2}, and h=d/2^r odd. If h>1,
the *complete* next residue split is:

| r | upper word | companion word | output relation, with new companion value z1 |
|---:|---|---|---|
|0|O|O|x1=A*z1-(A+29)/2|
|1|EE|EO|x1=(A/3)*z1-(A/3+5)/2|
|2|EOE|EEO|x1=A*z1-(A+7)/2|

All parities follow from h odd and A odd; direct affine substitution
checks each identity. These are positive native macros with the same
companion. They cover the immediate exit from (15), but their new
offsets have no supplied universal terminal clauses. With no preceding
EOO return (A=27), the three new pairs are respectively
(27z1-28,z1), (9z1-7,z1), and (27z1-17,z1).

If h=1, stop at the companion's FIRST hit of1, rather than completing
the last O in the table. The source boundary would be A-10, A-5,
or3A-7 for r=0,1,2. On the actual curve (16), the power equation
forces

    3^k+13=2^(5+3s+r),
    5+3s+r=2 mod6,

using k>=2 and reduction modulo9. Therefore only r=0 and odd s
can occur here. Its terminal source is 3^(3+2s)-10. The known
case k=5,s=1 gives233 exactly.

The actual terminal class is completely classified by
[[theory/models_computation/source_elimination/L10365_negative_offset_terminal_payment/_index|L10365's fixed-equation argument]].
Bennett's at-most-two theorem and the pairs (n,k)=(4,1),(8,5)
exhaust 2^n-3^k=13. Hence k>=5 forces k=5,s=1,r=0:
the only original is R=28 and the terminal source is 233.
The native payment word

    OEOOOOEOEEOOOEOOEOOOOOOEEOOOOEEEOEOEOEEEOEE

takes 233 to 23 in 43 steps, while donor head 15 reaches 23 in
one step. This is a completed merger with canonical rank 16<28.

The same-unit reset obstruction remains relevant. Formally the
terminal's incoming rank and minimum same-unit rank are

    Kterm=4(3^(1+2s)-1),
    smallest same-unit canonical rank =3^(1+2s)-1.        (17)

For the actual s=1 that smallest rank is 26, above active q'=8.
The successful donor 16 also exceeds 8. Both facts preserve the
distinction between a completed payment against R and a decreasing
waiting reset. There are no further pure-even terminals on (16).
The three nonterminal exits in the table are not closed by this
classification.

The finite first test used k=5,29,77,101,149,173,221,245,293,317,
365,389. It checked both original head clocks, (14)--(16), every
encountered residue split, the first-hit clipping and all three simple
payment clauses. Only k=5 remained unpaid by those clauses at this
companion's deadline. That fact is finite calibration, not an all-k
estimate. All three nonterminal residue types and a nontrivial return
were realized, including A=243 and offset-136 at k=389.

### A further literal paid guard

On this chart take

    F=EEEEEOEEEO,       G=EOOOOEEOEE,

the affine data are F(X)=(9X+608)/1024 and
G(z)=(243z+518)/1024. Consequently

    F(27z-10)=G(z)=(243z+518)/1024,
    z=158 mod1024.                                     (18a)

The exact residue makes both words native; positivity is immediate
for admitted z. The guard z=1182 mod2048 fixes the merger odd.
This pays with the same eligible q', with no rank or clock reset.
It is a subguard of the r=1 branch of the table, including its subsequent
native continuation, rather than closure of all three branches.

Composing the v=2 entry gives an ordinary quarter-source identity:

    W=EOEOOEEEEEOEEEO,       V=EOEEOEOOOOEEOEE,
    W(U-1)=V(U/9-1)=(3^5 U+19735)/2^15,
    U=5043 mod32768.                                   (18b)

It holds for every canonical R0=2^i*w with i>=3 and U=3^i*w
on this guard, with literal donor Q=R0/4. It is not limited to unit1.
The strong guard is U=37811 mod65536. The seed itself uses
U=19 mod32 and yields (27z-10,z), z=(U+13)/32; the full paid
guard has U=51 mod64, outside L8722's U=11 mod64 seed.
It is an additional guarded clause, not a whole-source supplier.

On this strong guard, the exact original-price table has16 forward rows and12 noninitial
valid direct rows, plus initial direct price R0. The same elementary
valuation calculation as L8722 gives alpha*U+beta with beta>0,
max(v-p)=0 and

    min(alpha)=81/16384,
    corresponding beta=17501/16384.

The table is reconstructed from these15 letters in packet_clause.py.
For i>=14,

    min(alpha)*(3/2)^i >= 3^18/2^28 >1.

Hence every forward and noninitial valid direct price through15
exceeds R0, although Q=R0/4 pays at15. Exact head replays at
i=3,14,21 cross-check the general reserve statement. These are author checks, not independent verification.

For the fixed-original family (3), use R0=K>R and Q=K/4<R.
The exponent guards are

    k=5589 mod8192,
    k=13781 or62933 mod73728 after intersecting (3);

and, for an odd merger endpoint,

    k=5589 mod16384,
    k=87509 or136661 mod147456 after intersecting (3).

The full original merges at head clock k+18, and the quarter at head
clock k+13. On the strong guard no elementary price falls below R
through original first-even clock k+16. The exact guard lifts and the
price comparison were checked, including a materialized k=87509
representative. Native formula (18a) supplies a real paid part of the
newly exposed complement; the other residues remain open.

**Consequence.** the variable rule is useful and the next split is
complete, with one further paid guard now supplied, but clock progress
does not control the terminal source in general.
The unreduced obligation now includes the linked power equation and
the evolving affine offset. Replacing it with arbitrary negative
templates, or forgetting R when a large incoming rank appears, would
lose precisely the structure needed for a proof.


## Other donor classes and their exact limits

### Fixed changed-unit tails

The nonzero-offset barrier of L5283 can be re-derived directly for
the present terminal family, including unequal finite tail lengths.
Let W be a fixed source word from3^k-1, length t with h odds and
shifted carry D_W=C_W-3^h. Let a donor Q=2^j w have its complete
initial odd run j and a fixed tail V of length ell with p odds and
D_V=C_V-3^p. A merger of these first-even paths requires

    2^t 3^(p+j) w = 2^ell 3^(h+k) + B,
    B=2^ell D_W-2^t D_V.                               (18)

If B!=0 and k+h>v3(B), full 3-freeness forces
j+p=v3(B). Thus j is fixed (or inadmissible), and Q is a fixed
positive multiple of3^k plus a constant. It eventually exceeds
R=(8*2^k-4)/9. If B=0, oddness forces ell=t, then w=1 and
j=k+h-p. Payment requires p-h>=1. Thus a fixed finite-tail repair
on arbitrarily large exponents must have an exact pure-power donor
identity; a fixed nonzero changed-unit offset cannot do it.

This is an application/extension of the held constant-offset barrier,
not a new universal no-word theorem. Variable tails, a growing donor
shift, cuts inside the initial odd run, and unrestricted inverse words
remain outside its hypotheses. It explains why the successful finite
changed-unit witnesses in the second terminal boundary do not by themselves give a uniform
repair of (14).

### A finite list of other power companions

The next first test replaced the quarter by shifts1<=r<=24, with
donor2^(k-r), and examined the exact rational shadow at U=3:

    upper2,       lower3^(1-r)-1.

For any equal-clock affine merger, the lower word must have exactly
r more odd letters than the upper word, as well as the same endpoint.
Each of these 24 rational pairs enters an explicitly detected finite
pair cycle. The exact check follows the odd-count difference through
that cycle, including its possible drift. None ever has both equality
of values and the required difference r. For unequal tail lengths an
affine identity is already impossible by the powers of two in (18).

This rejects the proposed fixed finite power-companion palette as a
repair *at this rational limiting branch*. It is not an all-r theorem
and does not say that the positive pairs fail to merge at variable
clocks. The native words of a prescribed positive exponent eventually
leave the rational shadow. Adaptive shifts and variable words remain
possible; enlarging this finite palette without a selection argument
would not resolve the current gap.

### A different proper-height ordering

L1563 uses a different ordering
J(a)=2^d q^9, where a+1=2^d q with q odd. Lower J is not substituted for lower original R. The explicit candidates were tested on the current chart.

During a full negative-cycle block in (16), d is divisible by8 and
A is divisible by27. After the first E the upper value is
n=(A d-10)/2. Its proper-height parameter is

    Qroot=(n+1)/4=A d/8-1=26 mod27.                     (19)

Thus the L1563 three-extra donor guard Qroot=22 mod27 is absent
at these phases. Some phases also fail its odd-unit hypothesis, so its
complete classification is not silently imported.
The Qroot=5 mod27 variant likewise misses
(19); its new donor word is not assumed or consumed here.

The known two-extra candidate m0=(8n-5)/9 can be re-derived anyway:
it is integral, OOE(m0)=n is native, and

    kappa(m0+1)=4A d/9-4 >=12z-4
                  =(3^(k+1)+7)/8 > R.                 (20)

The inequality uses A d=27z(9/8)^j at the j-th full block and
k>=5. The other candidate m1=2m0+1 has twice that canonical rank.
So these literal candidates do not pay our original obligation. This
is an exact price/guard mismatch on the tested construction, not a
refutation of L1563, its J-consumer, other negative-five donors, or
different future endpoints. No result for this other ordering is consumed as a premise.

**Consequence.** neither a changed-unit finite tail nor a fixed power
palette nor the newly available proper-height donor removes the
terminal liability in this construction. The surviving attempt needs
variable native words with the *same* power-constrained original, and
an actual R-price test. These failures narrow the next construction
without claiming a barrier against every possible compiler.


## Complete original terminal branches and variable companion gaps

[[theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/_index|The original pure-even terminal theorem]]
proves that z=2^e at the half entry forces e odd,
i=2+v3(e), and R=2^i(2^e+1)/3^(i-1). Its upper terminal
y=3^((e+1)/2)+1 satisfies rho(y)<R. This uses the original equation;
it is not licensed after an arbitrary later return to the same affine profile.

[[theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps/_index|The full one-odd decoder]]
uses k odd, 3|(k+1), i=1+v3(k+1), U=2^(k+1)-1 and
R=2^i U/3^i; call these original equations (P4). The lower word EE O E^(k-2) first reaches 1 while
the upper E O^k reaches 3^k-1 without elementary payment. With
K=2^k, the exact least waiting gap is

```text
r_wait=min{r>=1:2^(i+r)>3^i},    r_pay=r_wait-1.          (P5)
```

The first price is for Q_r=2^(k-r)<q=R/2; the second is only for
a completed direct payment Q_r<R. For reserves 2 through 10,
r_wait is 2,2,3,3,4,5,5,6,6. At i=4 the quarter K/4 lies between
q and R; at i=6 it exceeds R. Thus fixed-gap payment cannot cover all
reserves. For s=r+(r mod 2), the exact two-letter native transport is
x'=3^s z'+(3^s-1)/4, with EO on the source and EO/EE on the
companion according as r is even/odd. This is transport, not closure.


## A failed sign invariant and the role-swapping splice

On the curve x=27z-10 of the power-constrained chart, write a synchronous profile
x_t=3^a*z_t-b while a>=0. It was tempting to preserve b>=0
until payment and then bound the source at the lower first hit.
The exact positive-integer test refutes that proposed invariant.

At k=725, the first four letters give x_4=z_4-3, but at clock16
x_16=z_16+1. Every ordinary forward and direct price through17
exceeds the unchanged R, and the complete companion path has
no merger with this target prefix. At k=101, independently,
x_83=z_83-1, x_90=z_90+1 and x_91=3z_91+2; the first ordinary
price decrease is only at254. An equal slope or a small signed
translation is not a payment certificate.

The precise repair uses the orientation, rather than discarding
the crossing. Starting at x=27z-10,z, let

    A=EEEEEEOOOOOEOEOOE,
    B=EOOOOOOOOOOEOEEEO.

These length17 words are jointly native on z=38910 mod131072 and

    B(z)=3*A(27z-10)-1.                               (P7)

Thus the *known companion is now the upper track* of the standard
pair (3m-1,m), with the unknown target m=A(x). On the power curve,

    m=(3^(k+11)+15671935)/2^22,
    known=(3^(k+12)+42821501)/2^22,
    k=725 or6292181 mod9437184.                       (P8)

The original source and companion head clocks at this cut are k+25
and k+20. The power equation and the old label q=2^(k-2) remain
attached. An early attempted identification of (P7) as the unswapped
positive half profile was rejected by the exact affine check; it
is the swapped negative-half profile displayed here.

The 84-exponent calibration k<=3000 in the two curve classes
completed every lower first-hit path, with maximal clock24662.
Only k=5 lacked the three checked clauses by that deadline.
Many other exponents crossed to negative b before either ordinary
price clause paid. This finite observation motivated (P7); it
does not prove a terminal bound for all k or an all-source exclusion.


## Swapped absorption after any finite return code

Use the exact H_e,D_e,F,G words of sections5 and12. In the
standard relation upper=3*driver-1, H_e acts on the upper track,
D_e on the driver, and F/G are the absorbing pair. Consequently
after (P7), the target must take the D_e words and then G, while
the known companion takes H_e and then F. This reversed assignment
is essential; the original donor label does not move to the target.

Prepending the five-letter power-pair seeds from the power-constrained chart, the
empty return code gives words on U-1,U/9-1:

    W=EOEOOEEEEEEOOOOOEOEOOEEOEEOEOOOEE,
    V=EOEEOEOOOOOOOOOOEOEEEOOEEOEEEEOEO,
    W(U-1)=V(U/9-1)=(3^16*U+11399970445)/2^33.          (P9)

Both words have length33. Their joint weak guard is
U=5709692851 mod2^33. Requiring the common endpoint to be odd
gives the same residue modulo2^34. On actual original powers,

    k=8059355861 or33829159637 mod38654705664.          (P10)

These satisfy the reserve-two original family and are not fresh
independent CRT originals substituted mid-orbit. The literal merger
is at original source head k+36 and donor head k+31, with
Q=2^(k-2)<R. Its initial curve z is1022 mod1024, disjoint from
the fifteen-letter clause's z=158 mod1024.

Every finite code e_1...e_j gives the corresponding words

    target:    seed_W A D_e1 ... D_ej G,
    known:     seed_V B H_e1 ... H_ej F.                (P11)

They retain one joint binary guard and one literal original-quarter
merger. On the seventeen-letter entry guard, increasing z by2^17
increases the new driver by3^11, an odd unit. Each return maps
its residue-class parameter with odd leading coefficient3^14.
Consequently every finite prescribed return code followed by the
absorber has exactly one nonempty lifted binary cylinder. Its U
residue remains3 mod8, so exact power-exponent lifting and CRT
with the original ternary exponent class give actual positive
originals; sufficiently large representatives meet the price bound.
Guards are computed by exact successive parity constraints;
there is no independent choice of each return for a prescribed k.
The empty,0,1,01 codes were re-derived, with complete lengths
33,55,55,77 and native positive replays. Their source equations,
exponent classes and full words are in swapped_absorption.json.

There is also a conditional finite-clock consumer with the known
track now upstairs. Under H(R), its first hitting time is finite.
Each complete return consumes22 of its actual steps. If it has
already entered the1,2 cycle, a completed positive relation
known=3*target-1 can only have known=2 and target=1; that has
already paid. Thus an unpaid orbit cannot execute infinitely many
complete returns in this orientation either. The other exits remain
open; the argument does not force the absorbing guard.

For completeness, the guarded mergers can precede all ordinary
forward and direct price payments. From the curve source
(3^(k+3)+31)/32, a prefix of length t with h odd letters has
numerator 3^(k+3+h)+c_t over2^(t+5). The elementary recurrence
gives

    0<c_t+2^(t+5)<=63*3^t<3^(t+4).

For k>t its increment has valuation at most t+3. Its direct
price is therefore at least3^(k-t)/2^(t+5). For a curve word
of length L, k>=5L+32 makes this larger than2^k>R at every
prefix. Indeed 3^(4L+32)>2^(6L+37), since81>64 and3^32>2^37.
The odd-endpoint guard makes every earlier even checkpoint normalize
to an odd checkpoint on the same word. The five-letter entry has
the explicit prices K,(3^k+1)/2,(3^(k+1)+7)/8, all above R
apart from the original price before this terminal construction.
Thus the bound also covers the full source path. For the empty
code L=28, the sufficient threshold is172; both classes in (P10)
lie above it. This is not an all-incoming-source absence claim.


## Finite paths through unpriced intermediate powers

The growing price requirement (P5) need not be met by treating an
intermediate larger source as a new induction hypothesis. A different
construction uses literal merger identities as edges:

    P_k=3^k-1 -- P_(k-2) -- ... -- P_(k-2m).            (P12)

An edge asserts an actual common future. No vertex on this finite
path is assumed to terminate except the final donor, whose canonical
label is2^(k-2m)<R. If the adjacent edges meet at equal clocks
t_1,...,t_m, deterministic continuation makes all endpoints equal
by max(t_1,...,t_m). This proves a direct source/final merger;
there is no waiting reset at the intervening labels.

This repair passed two nontrivial first tests. The first two adjacent
edges meet at clocks15 and22, yielding the full gap-four identity

    W4=EOEOOEEEEEOEEEOOEOEEEO,
    V4=EOEOEOOOEOOOOOEEOEEOEE,
    W4(U-1)=V4(U/81-1)=(3^8*U+3318125)/2^22.           (P13)

Its weak guard is U=299955 mod2^22; its odd-endpoint guard is
U=4494259 mod2^23, equivalently k=988629 mod2097152.
For (P4), the final donor2^(k-4) is below R for reserves2 through8.
At reserves6 through8, the intermediate2^(k-2) is already above R.
For instance

    i=6, k=638522837 mod1528823808                    (P14)

has the complete original valuation and native guard. The final
donor pays by a literal word even though the first intermediate is
inadmissible as an induction source. Source head i+k+23 meets
final donor head k+18. This repairs the actual reserve-six price
failure of a fixed quarter, on the stated infinite class.

Three edges can likewise meet at clocks15,24,48. The complete words
are

    W6=EOEOOEEEEEOEEEOOOOEEEEEOOEEEOOOEEEEEOEEEEOEEEEEO,
    V6=EOEEEEOEOOOEEOEEEOOEEEOOEOOOEOEOOOOEEEOEOEEEOOEE,
    W6(U-1)=V6(U/729-1)
           =(3^16*U+148128898099853)/2^48.             (P15)

The weak guard is U=80460885889971 mod2^48; the same residue
modulo2^49 makes the endpoint odd. Its exponent class is
k=110615815574997 mod140737488355328. The final donor2^(k-6)
is below R through reserve11. An actual reserve-nine example is

    k=2321153273771644373 mod2770135983297921024.       (P16)

Here both intermediate labels2^(k-2),2^(k-4) exceed R. They are
finite equality witnesses, not unpaid convergence premises. Source
head i+k+49 meets final donor head k+42.

The original exponent and unit are checked without materializing
these enormous integers: the power guard is verified by repeated
squaring, and k+1 has exactly the prescribed ternary valuation.
The CRT modulus combines the binary exponent period with3^i;
the displayed original therefore exists as one positive ordinary
integer, and all subsequent certificates refer to that same k.

These two fixed words can also precede ordinary price descent.
For a word on P_k beginning E, its noninitial increment carry
delta_t=C_t-3^h+2^t satisfies0<delta_t<3^t. This follows from
delta -> delta+2^t under E and delta ->3delta under O. Therefore
v3(delta_t)<=t-1, and for k>t every direct price is at least
3^(k-t+1)/2^t. The sufficient bounds k>=5L+32, namely142 and272,
make them exceed K>R; the odd-endpoint guards handle all forward
normalizations too. Before this cut, the one-odd decoder supplies the original
price bounds. The literal final donor has thus added a real payment
on these guards; local normalization need not have already paid.

The search retained its exact failures as well. The initial256
lifts at24 bits supplied the two-edge certificate but no three-edge
one. Extending the precision to40 then56 bits supplied the three-edge
certificate at the293rd specified deterministic test. The512 tested
lifts at those two precisions supplied neither a four-edge nor a
five-edge certificate. These are finite unsuccessful first tests,
not exclusions of those path lengths, of other incoming words, or
of arbitrary code precision.


## Constructive finite corridors and the occurrence boundary

Write a compact affine pair as

    y=3^e*x+D, D=a/3^max(0,-e), e,a integers.          (P17)

Here x is the controlled source coordinate of a cylinder construction,
not a freely changeable current value of one prescribed orbit. If its
next parity is p in{0,1}, integrality gives companion parity
q=(p+a) mod2. With E=0,O=1, the exact update is

    e'=e+q-p,
    D'=(3^q*D+q-3^e'*p)/2,
    a'=3^max(0,-e')*D' in Z.                          (P18)

These equations follow directly by substituting
x=(2x'-p)/3^p into y'=(3^q*y+q)/2. They retain the whole
ordinary relation, including the denominator when e<0.

There is a finite control word taking any such state to e=a=0.
First reduce e to zero. If a is nonzero even, choose source E;
a halves and e stays fixed. If a=0 and e!=0, choose source O;
this produces a nonzero a of magnitude below3^|e|. If a is odd,
choose O for e>0 and E for e<0. In these two cases respectively,

    (e,a) -> (e-1,(a-3^(e-1))/2),
    (e,a) -> (e+1,(a+3^(-e-1))/2).                    (P19)

Thus |e| drops at every odd move. Let
M=max(|a_initial|,3^|e_initial|), B=bitlength(M). During this
phase |a| never exceeds M. Between successive reductions of |e|,
there are at most B+1 letters, including a possible zero injection.

At e=0, halve an even a. For a=1, the source word001 reaches
the diagonal; for a=-1 use100. For other odd a the two-letter
source choices are

    a=1 mod4: 10, returning to e=0,a'=(3a+1)/4,
    a=3 mod4: 01, returning to e=0,a'=(3a-1)/4.        (P20)

These strictly reduce |a|. For |a|>=5 their contraction is at
most4/5; even halving is stronger. Four such operations use at
most eight letters and more than halve the magnitude. The small
values3,-3,1,-1 close directly. Hence one explicit bound is

    length <= |e_initial|*(B+1)+8B+3.                 (P21)

Every chosen finite source parity word specifies one binary cylinder.
The necessary odd ternary divisibility in (P17) is compatible with
it by CRT, and taking a sufficiently large positive representative
makes both initial coordinates and every native iterate positive.
The final e=a=0 is an affine identity, not a numerical coincidence
at that representative. This proves finite-cylinder merger existence.

To apply the construction to a corridor, first consume every binary
bit that the previously retained guard already fixes. For the next
pair P_(k-2j),P_(k-2j-2), follow the forced words to that cut and
calculate its compact state. Only then use (P19)--(P20) to choose
new parity bits. The source coefficient is an odd unit after clearing
the known powers of two, so each new choice has exactly one lift
of the original U guard. All previous corridor edges remain valid.
After any prescribed finite number m of repetitions there is a
literal P_k/P_(k-2m) merger on a nonempty refined cylinder.

Start with U=3 mod8. Every refined cylinder remains in the image
of odd powers3^k modulo its binary modulus. The elementary order
ord_(2^n)(3)=2^(n-2), n>=3, gives the exponent lift. For every
fixed reserve i, choose m with2^(i+2m+1)>3^i, impose
v3(k+1)=i-1 by CRT in the exponent, and take k sufficiently
large. Then (P4) is an actual ordinary original and the FINAL
power donor2^(k-2m) is below its unchanged R. Intermediate labels
are still equality witnesses only. Therefore a proved guarded
family exists at every finite ternary reserve, not only through
the reserves8 and11 of the earlier fixed examples.

This construction resolves the finite-search precision difficulty
for existential corridors. The separate implementation checked
1053 states, e=-6..6 and a=-40..40, using separate affine and
positive native replays. Following each full fixed prefix before
steering constructed gaps2,4,6,8,10 with lengths8,18,22,34,38.
All preceding binary guards, whole first/final affine identities
and ordinary power-exponent lifts were checked. The proofs above,
not these finite counts, establish every finite-state/corridor claim.

It does NOT select a cylinder containing one given original. There
is an exact positive witness to the difference. For R=28, the
legitimate new power pair is (242,26). Its forced common prefix
EOE reaches (91,10), so (P17) has e=-2,a=-1. Rule(P19) chooses
source E to reduce |e|, but the actual source91 is odd and must
take O. The successful lifted cylinder excludes this fixed input.
No further exponent bits may be chosen on its behalf.

The control distinction is equally explicit. For 3x-1, the ordinary
pair(12+32t,16+32t) has a literal merger via EEOEE and EEEEO,
at3t+1. Nevertheless the fixed pair(1,5) never merges:1 is fixed
and5 lies in the5,7,10 cycle. Existence of finite positive merger
cylinders is therefore compatible with the control obstruction.
The source-specific parity/price selector is still indispensable.

The updated hardest link is now precise: convert this controlled
finite-cylinder steering into a certificate followed by the actual
bits of a prescribed original, or supply another original-priced
incoming word when it deviates. The universal supplier remains
C-equivalent; the general half-entry complement is unchanged.
Neither the existence of corridors at every reserve nor the finite
steering bound is claimed as a K or an occurrence theorem.




## Controls, evidence and remaining construction

The original pure-even +1 proof uses the complete ordinary ternary divisor.
For 3x-1 the pair (10,4) reaches (7,1), with 7 in the cycle 5,7,10.
Moreover selectable merger cylinders coexist with that cycle: the positive
pair (12+32t,16+32t) merges via EEOEE/EEEEO at 3t+1, whereas the
fixed pair (1,5) never merges. For the specific plus power clauses the
natural minus guards are 5 modulo 8 and miss all 3^k; this is a
power-slice discriminator only. The 5x+1 cycles through 13 and 17 remain.

Integrality enters at the complete valuations, strict integer price margins,
native head and first-hit clocks, and the unchanged source carried by every
identity. Intermediate powers in a corridor are equality witnesses only;
their convergence is not assumed. Neither a rational shadow, a compatible
family of finite words nor a freely chosen infinite binary sequence is the
orbit of a prescribed positive integer.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_transport/_index|exact terminal-transport evidence]]
retains all mathematical programs and the exact input guards. Run from the
repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_transport/main.py
```

The default runs twelve sequential components. They reconstruct the 961-row
terminal panel, complete finite smaller-source unions, guard lifts, native
macros, full finite price tables, the 24 specified rational comparison pairs,
84 power-curve profiles, original terminal branches, swapped-return codes,
all retained waypoint search guards, explicit gap-four/gap-six certificates,
1053 compact states and five refined corridors. All finite search ceilings
are explicit and an exhausted orbit completion raises a failure. Saved JSON
objects are witnesses and input panels, never cached verification warrants.
The infinite assertions follow from the written inductions and exact formulas.

The construction can always refine a finite cylinder to merge an additional
power companion. It cannot yet pay the contrary bit chosen by an actual
original. The exact next link is a source-sensitive rule for those deviations,
with both the original R-price and the incoming companion clock retained.
R=28 at (91,10), where the controller asks E but the source forces O,
is the minimal retained test of that distinction. A complete rule must also
cover the other original half-entry terminal languages. The universal
supplier remains C-equivalent and unproved; no strictly weaker K is claimed.
