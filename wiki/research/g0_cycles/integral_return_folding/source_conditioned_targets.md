---
name: research/g0_cycles/integral_return_folding/source_conditioned_targets
desc: "Exact full-gcd interfaces and low-exit obstructions; closed ordinary landing supplies two complete nonbinary exclusions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:14:42Z
---

# research/g0_cycles/integral_return_folding/source_conditioned_targets

***

The target is L526. A complete ordinary supplier must preserve the
full conductor and compare the primitive target with one primitive
source turn. The results below distinguish a formal-word obstruction,
a guarded ordinary descent, and a direct ordinary landing exclusion.
None supplies arbitrary cyclic coverage.

## What a finite formal supplier can cover


Write Z=A-K and let C_E count rooted length-A binary shortcut words
with K ones and E cyclic 10 exits. For 1<=E<=min(K,Z),

    C_E=(A/E) binom(K-1,E-1) binom(Z-1,E-1).

Choose the E positive one-run lengths and E positive zero-run
lengths, then a labeled starting position; divide by E for the
choice of the first one-run. This counts rooted words, including
repeated words, not necklaces or primitive orbits.

For a finite family with M states in total, select one accepted
one-turn fixed state per source. The pair (target word,state)
determines the source numerator by its affine conductor identity,
and that numerator determines the source parity word at fixed K,A.
Thus at most M sum_(j<E) C_j E-exit words can receive a strict
exit-saving fold. Put

    r=E(E-1)/((K-E+1)(Z-E+1)).

When r<1, the successive ratios are at most r, so the covered
fraction is at most M*r/(1-r). At E=2 it is exactly bounded by
2M/((K-1)(Z-1)).

The counting result concerns all formal words. It imposes no
positive lower bound on the number of ordinary words. Consequently
it does not prove that an ordinary supplier must use the minimum
coordinate or growing state count. It makes those design choices
necessary only for uniform formal-language coverage.


## A minimum rank does not repair the presented-word bound

At fixed K,A, the minimum possible cyclic numerator is
3^K-2^K. Indeed, swapping 01 to 10 decreases the numerator,
and moving all ones first gives that expression. A one-exit
cycle has this minimum and all its rotations differ by units made
from two and three modulo Delta.

Take K=3 mod11, A=2 mod11, Delta=2^A-3^K>0, and let
b=A-K-9>=1. The positive exponent word

    (10,1^(K-2),b+1)

has two exits and numerator

    N=3^K-2^(K+9)+2(2^9-1)3^(K-1).

Two and three have order eleven modulo 23, with 3=2^8. Direct
reduction gives Delta=N=0 mod23, whereas 3^K-2^K=19 mod23.
Thus there are two-exit words in the modulo 23 class but no
one-exit target in it.

Here E counts the exits in the displayed same-total target word,
before taking its primitive root. Among the finite set of two-exit
cyclic words of these totals
whose numerator is divisible by 23, choose one with least cycle
minimum. No same-total target whose numerator is divisible by
the full source gcd can have fewer exits, or the same number of
exits and smaller minimum. Such a target would still have numerator
divisible by 23 and contradict either the one-exit obstruction or
the choice of the minimum. This obstruction applies to arbitrary
same-total affine maps required to improve this presented-word
rank, not just bounded-state dictionaries. It does not forbid a
target with more displayed exits whose primitive root has fewer,
or a target assembled after several source turns.

For the explicit cell K14,A24, the complete two-exit enumeration
has three cycles in this class. Its least-minimum word is

    1^13 0 1 0^9,
    Delta=11994247, gcd(N,Delta)=23,
    minimum=207599/521489.

It is an explicitly nonintegral rank trap. The checker enumerates
all positive two-run compositions, rather than a target search box.

The obstruction persists at unbounded rational minimum. Choose
the same residue pairs with Lambda=A log2-K log3 decreasing to
zero positively; write K=3+11k and A=2+11a. The fractional parts of
k log2(3) are dense because log2(3) is irrational. Choose a so that
(2+11a)-(3+11k)log2(3) decreases to zero positively. This gives
such pairs with K unbounded, and also b=A-K-9>=1 eventually. Every positive word in that cell has minimum at least

    (1-(2/3)^K)/(exp(Lambda)-1),

which tends to infinity. The minimizing two-exit construction
therefore has unbounded minimum as well. This is a theorem in the
rational domain; no assertion that every member is nonintegral
is needed or made. In particular it provides no ordinary
counterexample and no obstruction to a supplier using additional
ordinary landing equations.

**Consequence.** The uniform low-exit minimum repair with
nonincreasing presented exits is false at formal scope even with
unbounded state complexity and arbitrarily large minimum. A fixed
minimum threshold is not the missing hypothesis. Retain exact
ordinary landing/closure data, restrict the source language, or
prove a separate primitive-root advantage before using that repair.


## A nonbinary restricted descent using the conductor

Put A0=110 and B0=11100 in shortcut bits. Each has one exit.
The map

    H(x)=(69x-95)/44

satisfies

    H F_(110)=F_(011) H,
    H F_(11100)=F_(11100) H.

On any cyclic word in A0,B0, the complete target saves exactly
the number of A0-to-B0 boundaries. The internal and boundary
exit counts give this identity directly: an 011 block has no
internal exit and contributes a boundary exit only before another
011; a 11100 block has one internal exit and none at its end.

For a mixed ordinary primitive source, positivity of Delta and
A_total<2K make the target positive and nontrivial. Its full
identity is

    44 N(target)=69 N(source)-95 Delta.

If 11 does not divide Delta, the source's ordinary integrality
and the target's conductor cancel every denominator of H. The
same holds if the ordinary source boundary is 6 mod11. The
target is then an ordinary cycle with fewer primitive exits.
No claim that every source satisfies one of these conditions
is made.

For r A0 blocks and s B0 blocks, the resonant condition is
7r+s=0 mod10. Both source maps fix6 modulo 11. Outside that fixed
residue, the resulting source cycle can satisfy the finite-field
closure only in the resonant count class. Thus the exception is
an exact ordinary residue question, not a neglected denominator.

The source A0 B0^3 demonstrates the exception at rational scope:

    K11,A18, Delta84997, Nsource496199, Ntarget594614,
    gcd(Nsource,Delta)=11, 11 does not divide Ntarget.

## Two repairs of the exception and their first tests

All fifteen one-state maps obtained by independently rotating
the two one-exit targets have been enumerated exactly. Only two
strictly save on mixed words:

    (69x-95)/44,  (101x+285)/44.

Both require the same residue 6 modulo 11. Hence another choice
of these phases cannot repair the exception.

Lagging the first target by two bits gives a normalized rational
two-state fold

    a(x)=(23x-50)/33, b(x)=(69x-95)/11,
    a A0 -> 110,a; b A0 -> 000,a;
    a B0 -> 11111,b; b B0 -> 00111,b.

It is finite and closes in one turn, but both states still have
ordinary guard6 modulo 11. A finite extension at denominator 11
cannot cover the other ten residues: repeated P=110 permutes
them with period 10, whereas the complete positive 3x-11 census
below odd minimum 66 permits only P-state period one. Its only
compatible odd cycle is (55,77). This uses the exact minimum-bound
argument of [[theory/g0_cycles/L2455_rational_fold_residue_constraint/_index|L2455]],
and the evidence recomputes its full denominator 11 P census. The repair
by a nonsynchronizing residue component therefore fails here.

An integer-slope repair was also tested without a multiplier box.
Use memory L=5, P=110, B0=11100, and require every constant-B0
cycle not to increase exits. Its target fixed point must belong
to the one-exit phase set {19,31,38,49,76}/5. The complete seed
equation is

    lambda=(2^(5L) n_B-5 N(t)+5 n_P 3^h)/(44*3^h),
    n_P in {5,7,10}, n_B in {19,31,38,49,76}.

The residue filter leaves 5235376 candidates, 225 fixed-transit
seeds, and only the identity synchronizing recurrent core. The
same exact implementation reproduces the prior memory-four P,Q
census and its memory-five extension; all three classifications are recomputed with signed-integer overflow
instrumentation. This is a
bounded-memory, normalized-integer-class negative result. A
minimum-only dictionary with more exits on homogeneous B0 words
is not covered by it.


## Full-gcd low-exit targets and exact counterexamples

For fixed totals K,A, Delta=2^A-3^K and source numerator N_s,
put g=gcd(N_s,Delta). The
[[research/g0_cycles/integral_return_folding/global_folds|whole-word
admission criterion]] is

    g | N_t.                                      (1)

It is necessary and sufficient for a same-total affine relation
N_t=alpha N_s+beta Delta with coefficients in Z[1/6]. Necessity
uses gcd(g,6)=1, and sufficiency follows from Bezout, even with
integer coefficients. Adding a multiple of Delta/g to alpha makes
the slope positive while changing beta by the compensating integer.
This is an admissibility condition, not a complete target construction.

For a two-exit target 1^a 0^b 1^(K-a) 0^(A-K-b), the numerator is

    3^K + 3^(K-a)2^a(2^b-1) - 2^(K+b).           (2)

The domain1<=a<K,1<=b<A-K exhausts all cyclic two-exit targets up
to rotation. Rotating multiplies the numerator modulo Delta by a
unit generated by 2 and 3, so admission is independent of rotation.
The one-exit case has numerator3^K-2^K. For three exits the checker
exhausts positive three-part compositions of both K and A-K using
the exact run numerator. It uses no target-height or multiplier box.

Use the source alphabet A0=110,B0=11100. The primitive source

    BBBABBBABABBBABB

has K44,A72 and exact data

    Delta=3737595580686033980815,
    N_s=24375158581218199070393,
    g=4832201=11*271*1621.

There is no target with one, two, or three presented exits satisfying
(1). Its reduced denominator is 773476844337815, so this is a
rational-word counterexample, not an ordinary countercycle.
The exact inputs and full enumeration are retained in
[source_target_witnesses.json](evidence/assets/source_target_witnesses.json)
and [source_targets.py](evidence/source_targets.py).

Presented exit count is not primitive exit count. If v has totals
k,a and w=v^m, then

    N(w)=G N(v),
    G=(2^(am)-3^(km))/(2^a-3^k),
    g | N(w)  iff  g/gcd(g,G) | N(v).             (3)

The failed K44,A72 source does admit the fourth power of the primitive
K11,A18 target with run lengths(2,3,9,4). Its remaining modulus in
(3) is 11. Its primitive target has two exits although the displayed
same-total target has eight. Thus the three-exit failure is not a
failure of every primitive-rank descent. A second K44,A72 source
BBBABBBABBABABBB has g583 and the same fourth-power repair. The
K50,A80 source BBABABABAABABABABABA has g5489 and a tenth-power
repair with base runs(5,3), remaining modulus 1. The evidence
reconstructs every full source and every power numerator independently.

Nontrivial powering is unavailable when gcd(K,A)=1. The following
three primitive sources have coprime totals and no admissible target
with one or two exits, but each has the displayed three-exit target.
Runs list successive positive one-run and zero-run lengths.

| Source in A0,B0 | K,A | Full gcd | Three-exit target runs |
| --- | --- | --- | --- |
| BAABBBBBBAABAABBBABBBBBAAB | 69,112 | 34991 | 3,2,10,37,56,4 |
| BABBAAAABAABBABABBAAABBBBAAAABAABBAB | 89,142 | 19151 | 1,13,3,37,85,3 |
| BBBBBAABABBABBBBBABBBBAABBBBBBBBBBBBBB | 107,176 | 1573 | 1,4,2,37,104,28 |

Each source has positive conductor and a proper nontrivial gcd. These
are additional formal counterexamples, not ordinary ones. They refute
the universal two-exit congruence selector; they do not establish a
universal three-exit selector, nor prohibit a source-dependent rank
or a direct contradiction from ordinary landing equations.

## Complete finite admission interface

The [source-target driver](evidence/source_targets.py), with exact
inputs in [resonant_targets.json](evidence/assets/resonant_targets.json),
enumerates every primitive mixed A0,B0 necklace of length at most 14
with positive conductor and 7r+s=0 mod10. The exact scope is 260
necklaces, six count cells and seven full-gcd classes. Every class
has a same-total two-exit target satisfying(1). The nontrivial
classes include g143 at r=s=5, so preserving the factor 11 alone
would miss a real obligation.

For example A0 B0^3 admits target11 000 1^9 0000, with K11,A18
and target numerator divisible by 11. This succeeds where both
saving one-state phase choices fail. The larger counterexamples
above show why this finite interface does not extend to an
unbounded two-exit theorem.

To consume the interface, compute the entire source numerator and
g=gcd(N_s,Delta), choose a retained target of the same count cell
and gcd class, and check g|N_t. Do not replace g by 11, by the
count congruence, or by a divisor selected from a prefix. Passing
the congruence admits the whole affine target; ordinary transfer
then additionally uses Delta|N_s from one actual ordinary source.

## Closed ordinary landing as a separate repair

[[theory/g0_cycles/L2459_nonbinary_landing_exclusion/_index|L2459]]
uses the actual source coordinates U=(x+5)/4 and the literal rows
A0:U->9U/8, B0:U->(27U+11)/32. It excludes every complete cyclic
word A0^r B0^s A0^t B0^u and every(A0^p B0^q)^j B0^s, including
unbounded j,p,q,s. No selection of a low-exit target is needed.

The mechanism is landing divisibility at actual integer endpoints.
For C=A0^p B0^q=(MU+c)/D, let Z=(M-D)U+c. Actual consecutive
copies give D^j|Z. The entire terminal B0 run proves that the
entry U is the global minimum. In the contracting case this gives
0<Z<D^j, a contradiction. In the expanding case it gives a bound
linear in log U on the full odd count. L2921 then reduces it to
an exact finite remainder. All original interior heights are
compared in the proof.

The precise next input is a **common closed-source height comparison**
for differing interiors or several exceptional B0 tails. With t valleys,
the known estimate grows with G_t=sum_(i<t)(log_8 9)^i. It is not
a uniform polynomial maximum bound. The local landing at an arbitrary
entry cannot simply be renamed a global reset: for C=A0^2 B0,
U=-704*139^(-1) modulo 2048^j, plus any sufficiently large positive
multiple of 2048^j, supplies an ordinary increasing C^j open path.

Thus the local-reset surrogate is false, while a coupled closed-source
version remains open. The proved single-terminal-run minimum argument
is a positive first test of this repair. A complete descending parsing
is an alternative; either must cover omitted binary contexts and
general nonbinary words before it supplies L526. Rational full-gcd
target construction and ordinary source exclusion remain distinct
obligations, and no classification as a weaker keystone is made.

## Controls and standing

These are author-recorded proofs and finite classifications. The formal
rank traps, finite state limitations and bounded-memory outcomes are
qualified by their exact construction classes. They do not discard
the positive 3x-1 cycles through 5 and 17, the positive 5x+1 cycles
through 13 and 17, H19 nesting, normalized aliases, or arbitrary finite
ordinary continuations. The direct landing exclusion uses the positive
3x+1 forcing11 and the multiplier-specific L2921 sector. The affine
transfer alone is sign covariant. No independent verification tier,
ordinary counterexample, or complete cycle proof is asserted.

## Whole-conductor coordinated continuation

The [closed-source landing and surgery account](closure_and_landing.md)
records the complete two-different-interior exclusion and the corrected
height comparison. It also constructs targets through disjoint exponent
transfers, retaining every source prime power. Two of the coprime
formal sources above admit no single transfer but do admit simultaneous
ones with strict exit saving. The existence of such a saving pair for
every surviving ordinary source remains open. The formal-rank
obstructions do not imply that every ordinary source repair fails.
