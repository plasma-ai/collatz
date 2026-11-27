---
name: theory/models_computation/source_elimination/L11641_signed_shadow_backtracking/_proof
title: "Proof of signed-shadow backtracking"
desc: "All-word signed-shadow estimates and a complete exceptional panel at one fixed ordinary original."
tags: []
sources: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T03:55:00Z
---

# Proof of signed-shadow backtracking

***

This is a complete author argument, with a finite computational panel
for its fixed-input application. No global convergence result for either
sign of 3x+1 is assumed.

## Source and conventions

Use shortcut T(x)=x/2 for even positive x and T(x)=(3x+1)/2
for odd positive x. A canonical rank is a positive even integer not
having a factor 3; its physical head is one less than the rank. Inverse
letters act on shifted ranks by E(H)=2H-1 and O(H)=2H/3, with O allowed
only when the whole integer H is divisible by 3. Every intermediate
physical state is positive. The inverse word is read from meeting to donor.

The fixed original used in the computational clauses is defined exactly by

    D=3^23=94143178827, C0=452462283127,
    N0=181549864782, P=188286357654,
    j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    N=N0+P*j*, A=2N/3+2,
    n=(2^(N+36)-C0)/D, R=n+1, y=3^A-10.

Here N is divisible by 6 and 2^(N+36)=C0 modulo 3^24, so n is
an ordinary positive odd multiple of 3 and R is canonical. The
inequalities 2^36<D<2^39 and the signed constant give
2^(N-3)<R<2^N. These comparisons, the congruence and the exact input
are checked directly by the evidence without materializing 2^N.

The forced 34-letter word W0=(OOE)^10 EOOO sends n to 4*2^N-5:
its affine multiplier is D, denominator 2^34 and constant C0-5*2^34.
Its parity guard is checked modulo 2^34. After k further OOE blocks
the value is 3^(2k)*2^(N+2-3k)-5, with each OOE native while k<N/3.
The two final O letters then reach y. Thus the original head clock
at y is N+36. This is one fixed integer, not a different finite realizer
for each search bound.

At an actual cut s write

    H_s=T^s(y)+1=(3^E+B_s)/2^s,
    E=A+a_s, B_s=C_s+2^s.

## Negative ordinary shadows

Write U(a)=a/2 for even a and U(a)=(3a-1)/2 for odd a.
These are the ordinary positive 3x-1 rules, used only to analyze
negative shadows of 3x+1. We do not assume a convergence theorem for U.

Let a0>=2, a0 not in {5,7,10}, and consider any finite native U path
from a positive integer a to a0, with p odd and q even letters. Suppose
a0<13*3^s, s>=0, and put k=2s+4. Then

    q > (51/100)*p-k.                                      (S1)

For a0 outside {2,3,4,5,7,10}, every ancestor is at least 6.
Indeed the complete forward orbits of 1,2,3,4,5 are contained in
{1,2,3,4,5,7,10}. Every even ancestor is at least 12, since its
half is another ancestor. With z=a-1, an odd step multiplies z by
3/2, and an even step multiplies it by (a-2)/(2(a-1))>=5/11.
Consequently

    (3/2)^p*(5/11)^q <= (a0-1)/5.

For a0 in {2,3,4}, neither 1 nor the 5-cycle can occur before the
endpoint. The only even steps below 12 that can occur are 4,6,8,
each at most once (their complete forward paths show no return).
Relative to the factor 5/11 their losses are 11/15,22/25,33/35.
Their product is >1/2; all other even steps obey the usual bound.
Thus (3/2)^p*(5/11)^q<6 in these three cases.

The exact integer inequalities

    3^100*5^51 > 2^100*11^51,
    (11/5)^4 > 6,    (11/5)^2 > 3

show that q<=(51/100)p-k would contradict either bound: its left
side would be at least (11/5)^k, which exceeds both 6 and
(13*3^s-1)/5. This proves (S1) at every length, without bounding
the size of the negative ancestor.

## Negative-shadow price through and beyond reserve

Start a native positive inverse path at

    H=3^F-(a0-1),   2<=a0<13*3^s, a0 not in {5,7,10},
    F>=1000(s+1),   R<2^N, N<=(3/2)(F+s-2).              (S2)

Until and including its F-th O, the homogeneous term is an integer
multiple of 3 whenever another O is being checked. Therefore its
negative shadow is an ordinary integer and follows native inverse U
steps. In particular (S1) applies to every such prefix. This is a
whole-divisor argument; it is not continued past the F-th O.

For any fixed counts p,q, putting all O before all E minimizes the
affine output, even if that reordered word is not native. Indeed
O then E is 1/3 smaller than E then O. Hence every native output obeys

    H_out >= 2^q*((2/3)^p*(3^F-(a0-1))-1)+1.

If p<=F, its leading term is 2^(p+q)*3^(F-p), and its relative loss
is at most (a0-1)/3^F+2^(-F)<1/2. The latter follows already from
F>=s+4 and 13/81+1/16<1/2. Since 3>2^(151/100), (S1) gives

    H_out > 2^((151/100)F-2s-5).                         (S3)

This covers every prefix up to the F-th O, including p=0. In particular
it cannot pay R. After the F-th O, use only the FULL positive rank:
each E increases it, and each O multiplies it by 2/3. Since
3^10<2^16, log2(3/2)<3/5. With at most floor(F/100) further O's,

    H_out > 2^((188/125)F-2s-5).

The exponent exceeds N: its difference from the upper bound in (S2)
is F/250-(7/2)s-2, which is positive for F>=1000(s+1).
Thus NO native path satisfying (S2), with at most

    F+floor(F/100) O letters,

has positive endpoint below R. There is no bound on its E count,
total length, shadow height, or number of partial odd runs.
This is an obstruction to this stated near-boundary class, not to
paths with a larger odd excess.


## Positive integer shadows The positive integer shadow gives an all-word price barrier

Consider the actual full state

    H=3^F+k, 1<=k<=3^s,
    F>=200(s+1), R<2^N, N<=3(F+s-2)/2.

If k=1, every available inverse letter is E. The full states are
2^q*3^F+1, always 1 mod 3, so no O is native and no endpoint pays R.

Suppose k>=2. Until and including the F-th inverse O, write a word of
length ell and odd count p as

    H_w=2^ell*3^(F-p)+k_w.

The shadow k_w is an integer because the homogeneous summand is integral.
Before each of these O letters, the homogeneous summand is divisible by 3;
hence the full divisor forces the shadow divisor. Thus k_w follows the
ordinary integer inverse rules E(k)=2k-1 and O(k)=2k/3. It stays at least 2.
The physical shadow x_w=k_w-1 is therefore a positive integer whose native
forward 3x+1 path returns to x0=k-1. Its affine forward identity has a
nonnegative constant, and gives

    k-1 >= 3^p*(k_w-1)/2^ell >= 3^p/2^ell.

Consequently EVERY such prefix, with arbitrarily many E letters, satisfies

    H_w >= 3^F/(k-1) > 3^(F-s).                         (P1)

This is an ordinary-positivity argument, not a supposition that all positive
shadow orbits converge. It allows any positive shadow cycle.

After the F-th O, use only the FULL positive rank. Each E increases it and
each O multiplies it by 2/3. For at most e=floor(F/10) additional O letters,

    H_w > 3^(F-s)*(2/3)^e
        > 2^[(79/50)(F-s)-(3/5)e]
        >= 2^[(38/25)F-(79/50)s].                       (P2)

The exact integer comparisons used here are 3^50>2^79 and 3^10<2^16.
The exponent in (P2) exceeds N because

    (38/25)F-(79/50)s - 3(F+s-2)/2
      = (F-154s+150)/50 > 0.

The last inequality follows from F>=200(s+1). Thus no full native inverse
word with at most F+floor(F/10) O letters can pay the unchanged R. There is
no bound on E count, total length, shadow height, or partial O runs. Ordinary
shadow nativity is used only through the reserve, never after it.

## Every signed entry Clearing the dyadic denominator partitions every entry, at either sign

Consider any s initial inverse letters from H_s. Write their full affine
coefficients as (u,b,d), initially (1,0,1), with

    E: (u,b,d) -> (2u,2b+d,d),
    O: (u,b,d) -> (2u,2b,3d).

At length s and odd count o0, u=2^s, d=3^o0, and their full endpoint is

    H'=3^F+k,
    F=E-o0, k=(B_s-b)/3^o0.                            (P3)

Since F>0 here, actual endpoint integrality forces k to be an integer.
The physical source constants obey, at EVERY clock (not only negative ones),

    -10*3^s <= C_s <= 3^s-2^s.

The lower bound follows from the initial -10 and nonnegative additions.
For the upper bound, E keeps C unchanged and O sends C to 3C+2^s;
induction from C_0=-10 gives the stated expression. Word reordering gives

    0<=b/3^o0 <=2^(s-o0)-1 <=2^s-1.

Therefore 1-13*3^s < k <=3^s. The complete sign partition is:

* k>=1: the positive-shadow price bound applies (k=1 is separately E-only).
* k<=-1: put a0=1-k, so 2<=a0<13*3^s. The all-word off-cycle theorem
  proved above applies unless a0 is 5, 7 or 10.
* k=0: this is the pure homogeneous construction in the next section.

No entry word is enumerated or discarded to establish this partition.

For the fixed original and s<=1024, F>=A-s>=1000(s+1). If the complete
word has total O count at most E+floor(A/200), its remaining odd count
after these s letters is at most F+floor(A/200). Since A>=2s,

    floor(A/200) <= floor(F/100) <= floor(F/10).

All positive entries and all noncritical negative entries are consequently
too expensive, with all E counts allowed.

An inverse word of length ell<s cannot pay either. Each inverse letter is
at least a factor 2/3 on the full positive rank, so its endpoint is at least

    (2/3)^s H_s >= (3^A-10)/3^s >3^(A-s-1)>2^N.

The first lower bound uses C_s>=-10*3^a_s, the sharper immediate bound
from the forward affine formula; the final inequality holds for this fixed
enormous A already from 3^16>2^25 and A>25s-23.

## Zero carry and the exceptional panel A genuine constructive repair, and its exact deciding test

If the first s inverse letters could give k=0 in (P3), then O^F would be
fully native and yield the canonical rank

    Q=2^F.

The same unchanged original satisfies F<=A+s<N-3, so Q<2^(N-3)<R.
The source head clock would be N+36+s, and the donor head clock would be
s+F. This is an actual sufficient construction, not an unpriced residue
condition. It uses the full original ternary unit 1, not a replacement unit.

Here zero carry cannot be created later from a nonzero integral k, even
after the ordinary shadow loses integrality. For a residual word of length
ell, write its inverse affine output as

    [2^ell*(3^F+k)-b]/3^p.

If its last E is in position j (positions start at 1), expansion of b as
the sum of contributions of the E letters shows

    v2(b)=ell-j<ell.

The last E contributes an odd power of 3 times 2^(ell-j), and every earlier
E contribution has a strictly larger 2-adic exponent. Thus b=2^ell*k is
impossible for any integer k when an E occurs. With no E, b=0, and zero
carry holds exactly when k=0. This proof is affine and independent of
ordinary-shadow nativity, so it remains valid past reserve.

A zero-carry word directly from H_s cannot have length ell<s: its full
output would be 2^(ell-s)*3^(E-p), which is not an integer. Equivalently,
B_s is odd for every s>=1 here, so 2^ell*B_s=2^s*b requires ell>=s.
More sharply, if a direct word has an E and zero carry, comparison with
v2(b)=ell-j forces its last E position to be exactly j=s. Since B_s is
nonzero, an all-O direct word cannot have zero carry. Thus every possible
zero-carry construction has an s-letter entry ending in E, followed only
by O letters. Negative B_s excludes it immediately because b>=0; the
positive sign change therefore opens a genuine candidate, but not one
that the actual exceptional panel realizes.
Once the first s letters are removed, the preceding last-E argument applies.
Thus the existence of ANY zero-carry word at a fixed cut is decided by the
presence of k=0 among its s-letter entries; an unbounded late suffix cannot
repair a missing zero entry. If k=0 is present, native all-O continuation
necessarily ends no later than its F-th O.

At the actual fixed source, a k=0 entry is precisely a same-clock merger
with the family 3^F-1, the physical-center-1 template. Likewise the only
remaining critical negative entries are the physical centers 5, 7, 10.
Every possible exponent shift F-A lies in [-s,s]. The exact rerun in
the shared evidence tests all four centers, every shift -1024..1024,
and every clock 1..1024, without a price filter: 8,196 templates. The only
hit is physical center 10, shift 0, first recorded at clock 1, i.e. the
original itself. Different homogeneous exponents cannot be masked by the
constants: their difference is at least 2*3^(A-1024), whereas the physical
constant difference is at most 20*3^1024.

This is the deciding failure of the zero-carry repair for these actual cuts.
It also rules out the nonidentity critical negative entries. A center-10,
shift-0 s-letter forward word is the forced actual source prefix, hence
its inverse simply returns to the same y. Both clocks shorten by exactly s
when this common segment is cancelled; the original R never changes.


## Conclusion and scope

For every s in 1..1024, the signed entry partition and the complete
exceptional panel leave only the original center 10 and exponent A.
The ordinary forward path of this center is deterministic. Thus every
paying inverse word in the stated odd-count range starts with the reverse
of the actual s-letter prefix. Removing it changes neither Q nor R,
subtracts a_s from the odd count and s from each head clock. This proves
the card's assertion. A shorter word is excluded by the explicit full-rank
lower bound above.

The panel tests centers 1,5,7,10, all 2049 shifts from -1024 through 1024,
and every clock through 1024, stopping a template only at a hit, which then
persists by determinism. The sole hit is center 10, shift 0, already at
clock 1. The first positive B_s occurs at 473; the first positive C_s
occurs at 483. Thus the sign extension is used on actual positive cuts.
The complete table is recomputed by the shared evidence; a sampled inverse
entry list is only a diagnostic and is not used for coverage.

For a word of length ell with p odd letters the exact shifted output is
(2^ell*H-b)/3^p. Positivity and full integrality, rather than a free residue
or a formal word, are required throughout. In particular the ordinary
shadow rule is never imposed after its ternary reserve is exhausted.
The 3x-1 control cycles through 5 and 17 are legal: the former is an
explicit exception of the negative-shadow estimate, and the latter meets
its slower inequality. Positive-shadow reasoning allows positive cycles;
it compares their size to a separate original price. The shifted odd
inverse rules for 3x-1 and 5x+1 are (2H+2)/3 and (2H+2)/5, not 2H/3.
Both controls therefore require different affine identities. Their complete
known cycles are replayed without contradiction.

## Verification record

Author-recorded proof with exact integer and rational evidence. Finite tests
support the inequalities but do not replace the all-word deductions.
The complete exceptional panel supplies the sole finite exclusion premise.
No external source theorem or independent tier is claimed.
