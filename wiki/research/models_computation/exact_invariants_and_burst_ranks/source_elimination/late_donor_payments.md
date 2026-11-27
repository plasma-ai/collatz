---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments
title: "Late native donors at the unchanged original price"
desc: "Whole binary guards pay sources with arbitrary early reserve; long negative-cycle donors extend to odd coefficients while universal coverage remains open."
tags: []
sources: []
created: 2026-10-28T23:15:00Z
updated: 2026-10-29T04:02:12Z
---

# Late native donors at the unchanged original price

***

The target is convergence of every ordinary positive integer. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|complete source-selected argument]]
uses canonical ranks R: positive even integers not divisible by 3.
Under convergence of all canonical heads below R, an actual merger
T^s(R-1)=T^t(Q-1), Q<R, pays R. Strong induction proves the target
if every rank is paid. Conversely, convergence supplies Q=2 and a
common visit to 1. The unrestricted supplier is therefore equivalent
to the conjecture; no strictly weaker keystone is claimed.

The concrete tool is joint selection of an actual forward cut and a
complete incoming word, with full integer divisors and both clocks.
The results here close proper guarded leaves, not the original-price
assembly gap. Standing throughout is author-recorded.

## Original family and the paid CRT cylinder

Put D=3^23, C0=452462283127 and

    N=181549864782+188286357654*j, j>=0,
    A=2N/3+2, n=(2^(N+36)-C0)/D, R=n+1.

These are positive ordinary odd multiples of 3, with R canonical and
2^(N-3)<R<2^N. The native word W0=(OOE)^10 EOOO has length 34
and sends n to 4*2^N-5. Then (OOE)^(N/3) OO reaches 3^A-10 at
head clock N+36. This is the family of
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511's terminal companion construction]].
The [[theory/models_computation/source_elimination/L10814_ordinary_anchor_cost_and_crt/_index|ordinary-anchor reserve]]
is arbitrarily large in a specified early subtree. A later merger need
not cross that reserve at the same cut.

The exact 180-letter words in the shared evidence's
`assets/power_words.json` act on source 3^A-10 and donor 3^(A-9)-1.
They have odd counts 87 and 96 and equal signed constant

    3792770616670715854967185967248872729455724912587481533.

Both denominators are 2^180, and A+87=A-9+96. Their native words
at j=1 extend to every j=1 mod2^176 by
v2(3^(125524238436*m)-1)=4+v2(m). The canonical donor
Q=2^(A-9)<R supplies exact head clocks N+216 and A+171.
This finite certificate is a calibration; its full binary guard and
CRT consequence follow from the exact affine and valuation identities.

For each K>=6, L10814's condition n=27+3^K mod3^(K+1) fixes
one j modulo 3^K. CRT combines it with j=1 mod2^222, which is
inside the 180-letter guard. Thus that entire contrary CRT family
is paid at a later cut. Its failure of the particular early guard
union remains true; it is not an unresolved input for the general
supplier.

## Long donors and arbitrary odd coefficients

[[theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/_index|L11115 gives a 61-letter guarded identity]]
between 3^A-10 and 3^(A-4)-10. On j=0 mod2^57 its canonical donor
is Q=(2^(N-2)-16)/9<R, with head clocks N+97 and N+59.
The donor entrance OO (OOE)^(N/3-2) OO has length N-2.
Since v2(Q)=4, it uses N+55 steps after its maximal initial odd
run. It is a genuinely long path, even with a 61-letter final
suffix. Its source shadow at the merger is positive; it does not
pay while that shadow stays below -1.

At a positive odd actual cut x, the more general native guard is

    x+5=2^(N+2)*u, u odd positive, N>=6 divisible by 3,
    3^(2N/3+2)*u=2022413263164742297 mod2^61.

Put M=(x-251)/64, r=v3(M), Q=M*2^r/3^r. L11115 proves that Q
is canonical and T^(N+63)(x)=T^(N+57+r)(Q-1). When x+1 is
canonical, Q=M<(x+1)/64. At x=T^s(R-1), the source head clock
is s+N+63 and the donor clock N+57+r; payment still requires Q<R.
A saving from the current cut is not automatically a saving from R.

The original W0 entrance also allows every positive odd u for which
n=(2^(N+36)u-C0)/D is integral and canonical. Its full divisor
forces v3(M)=2, and

    D*(R-M)=(2^40-D)*2^(N-4)*u+17*2^30>0

proves Q=4M/9<R, with head clocks N+97 and N+59. The proof and
full words are in L11115. Constructing a favorable u does not change
the coefficient of an already chosen original.

## Short arbitrary-cofactor donors and finite native tails

[[theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/_index|L11116 treats every affordable canonical donor and all partial initial odd runs]].
For A>=33h, R<2^N and Q=2^B*w<R, no source meeting by clock h
occurs during the initial B donor steps. A meeting within h further
donor steps forces w=1, equal clocks and matched affine data.
Adding arbitrary odd cofactors to that short suffix class does not
remove its obstruction.

Combine this with
[[theory/models_computation/source_elimination/L10052_binary_power_barrier/_index|L10052's formal constant floor]]:
every prefix of 1111{1101110,1110110}* has source shadow below -1,
whereas any word from donor shadow -1 stays at least -1. No
canonical donor in the stated clock window pays such a prefix.
Longer donor clocks remain outside the conclusion.

Every finite word w in this language has an ordinary positive source
lift. Its length-L parity residue rho modulo 2^L is 15 modulo 16,
so rho+10=9 mod16. The map j->3^(A0+125524238436*j) is a
bijection onto that coset modulo 2^L, fixing j modulo 2^(L-4).
CRT combines this binary guard with any finite ternary reserve K.
A sufficiently large representative gives A>=33L. These are actual
finite originals, not one ordinary integer surviving an infinite code.

## Complete finite long-bank tests

For target phase 3^B-c, c=5,7,10, set q=0,1,2 respectively,
B-q=2k+b with b in {0,1}, and E=3k+q. The raw head
2^E*3^b-5 follows (OOE)^k O^q to that phase. Normalize its full
rank by r=v3(2^E*3^b-4). Its exact original price is

    D*3^r*(R-Q)=3^r*2^(N+36)-D*3^b*2^(E+r)
                +3^r*(D-C0)+4D*2^r.

For a common terminal clock t<=h, formal equality requires
d=B-A in [-h,h] and matching powers and constants. At the tested
A>=h+4 these conditions are also necessary for a literal meeting:
unequal powers differ by at least 2*3^(A-1), while the signed
constant difference is at most 20*3^h. This proves completeness
of the finite offset search for this bank and clock window.

| Fixed input | Horizon | Affordable templates | Meetings |
| --- | ---: | ---: | ---: |
| j=0 | 225 | 671 | One, first at 61 |
| j=1 | 226 | 674 | Seven, first at 180 |
| j=37 | 128 | 380 | None |
| Alternating tail, L=256 and K=6 | 256 | 764 | None |
| The same unchanged original | 1024 | 3068 | None |

The last original is fixed by

    j=1459496671757834122103436258709470307111638647474261862182822545006511862668855.

Its full finite word and CRT construction are replay inputs. No state
cap or numerical tolerance is used. Unequal terminal clocks, other
donor shapes and later behavior remain outside this test.

The next tested bank uses the reflected 3x-1 cycle with odd centers
17,25,37,55,41,61,91, whose words have length 11 and seven odd
letters. Write B=7k+b. Its raw head is 2^(11k)*3^b-c and its
canonical rank Q=(2^(11k)*3^b-c+1)*2^r/3^r. At j=0, j=1 and
the retained L=256 originals with K=6,64, all seven phases and
every offset -1024<=B-A<=1024 fail original price: 57372 exact
rejections. Their maximum normalization depths are 8,9,10,12.
With E=11k the checks give

    Q>2^(E-1+r)/3^r >=2^(E-1-r) >=2^N >R.

Every modular valuation resolves; an exhausted limit is an error.
This is a fixed-original finite price result, not a uniform valuation
theorem for all possible inputs.

## Remaining construction

Short donor suffixes collapse to the power class under their height
hypothesis. Long negative-five entrances escape it on a proper guard,
including ordinary coefficients beyond pure powers. Other long paths
can still be too expensive; full normalization must precede payment.

The missing input is a continuation or aggregate estimate on one actual
unpaid source that supplies this guard with Q<R, or a complementary
completed incoming word at the unchanged original price. Unconditional
visitation of this guard is false: 3,5,8,4,2,1,2,... never visits it.
A selector must allow earlier payments and control the remaining
unpaid continuations. A larger guard list or a density of residues
does not supply that fixed-integer statement.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/moving_cut_reserves|moving-cut analysis]]
prices the complete new early siblings and the failure of fixed extra
inverse work; it does not prohibit the late certificates here.
All three ordinary-positive infinite block exclusions stay open.
No unexamined literature bridge is used as a premise.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_donors/_index|shared exact replay]]
keeps the complete words, ordinary inputs and price checks. Both
control maps fail the source's literal OO entrance. Every rank
comparison uses a positive ordinary integer.

## Bounded-excess continuation beyond the long guards

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_boundary|The late-boundary analysis keeps a fixed original outside the tested paying guards and compiles bounded-excess words into ordinary endpoints]].
It also proves that all-sign later cuts through 1024 merely backtrack within
its stated odd-count range. Those scoped exclusions do not invalidate a
proper paying guard or supply the missing joint cut-and-carry selector.
