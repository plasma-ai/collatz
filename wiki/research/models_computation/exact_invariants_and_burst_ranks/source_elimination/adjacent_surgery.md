---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/adjacent_surgery
title: Adjacent EE and OO source surgery
desc: Exact negative-boundary normal forms and complete valuation regimes leave two template classes whose universal redundancy is unproved.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Adjacent EE and OO source surgery

***

Use the original-rank and physical-word conventions of
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery|native word surgery]]. This is an author-recorded
analysis of a two-edit repair. It does not prove universal redundancy
of the remaining template classes.

## Exact boundary normal form

Let A start E, have length ell>=1 and r odd letters, and write
A(U-1)=(3^r U+D)/2^ell. Cancel an arbitrary common suffix. Since
EE(x)=x/4 and OO(x)=(9x+5)/4, the exact two orientations are

    actual A EE, incoming A OO: U'=(U-c)/9,
    actual A OO, incoming A EE: U'=9U+c,
    c=(8D+5*2^ell)/3^r.

Positive odd 3-divisible U' and integral endpoint equality force the
incoming word to be native. For ell<=3 the only canonical possibility
is A=EE,c=12. Forward orientation requires i=1 and actual EEEE
already pays by ordinary normalization at clock 2. In the reverse
orientation Q=2(3^(i+1)w+4)>R. Direct enumeration of these short
first-E prefixes gives c=2,4,12,32,16,32/3,16/3 as applicable;
the other values cannot join two starts divisible by three.

For ell>=4, integrality forces c=8a with a positive odd integer;
canonicality forces 3|a. The exact formal identity is

    A(-a-1)=-5/8.

The first nonnative letter must be third from the end, because after
it the reduced dyadic denominator doubles at every step. The only
integer states three letters before -5/8 are

| Last three letters | Prior negative state |
| --- | ---: |
| EEE | -5 |
| EEO | -3 |
| OEE | -2 |

Thus A=B C with B a native negative path to the displayed state.
The -3 case is impossible: every native negative ancestor of -3 has
magnitude 3*2^s, since the odd inverse is unavailable at a multiple
of three. It would give a=3*2^s-1 not divisible by three. Exactly
the negative-five and negative-two classes remain.

Let b=5 or 2 be that boundary magnitude, s=|B|, q=#O(B), e=s-q.
Inverse E doubles negative magnitudes and inverse O maps z to
(2z+1)/3<=z, so a+1<=b*2^e. On the actual positive path put
X=(U+a)/2^s. It is a positive odd integer and

    B(U-1)=3^q X-b.

The local guards are exact, in addition to the native B prefix:

| Boundary and C | Original A EE | Original A OO |
| --- | --- | --- |
| -5, EEE | 3^q X=5 mod 32 | 3^q X=29 mod 32 |
| -2, OEE | 3^q X=23 mod 32 | 3^q X=31 mod 32 |

## Complete valuation split

Write a=3^k h, k>=1, 3 not dividing h. In the EE-to-OO direction:

- If k>i, the incoming height is i-2, requiring i>=3. Positivity
  means w>8*3^(k-i)h and Q=2^(i-2)(w-8*3^(k-i)h)<R/4.
- If k=i, let t=v3(w-8h). Require w>8h and i-2+t>=1.
  Then Q=2^(i-2+t)(w-8h)/3^t<R/4. This includes i=1,2
  cancellation cases with t>=3-i.
- If k<i, canonicality requires k>=3. Set d=i-k>=1. Then
  Q=2^(k-2)(3^d w-8h)>0 exactly when 3^d w>8h, and Q<R
  exactly when (3^d-4*2^d)w<8h. The latter is automatic for
  d<=3 and is an additional upper bound on w for d>=4.

In the OO-to-EE direction, k<i+2 gives
Q=2^k(3^(i+2-k)w+8h)>R, and k>i+2 gives
Q=2^(i+2)(w+8*3^(k-i-2)h)>4R. Only k=i+2 can pay.
With t=v3(w+8h),

    Q=2^(i+2+t)(w+8h)/3^t,
    Q<R iff 4*2^t(w+8h)<3^t w.

In particular t>=4 is necessary. This regime occurs: i=1,w=33607,
a=27,A=EEOEEEE gives R=67214,U=100821,U'=907605,
Q=53120 and t=4; both words meet 5318. It is already paid by an
earlier ordinary normalization.

## Why one-edit redundancy does not finish the argument

Appending E to the negative-two boundary sends -2 to -1, but the
actual corresponding positive state is odd, either21 or 29 modulo32.
That appended E is nonnative. The tempting kappa(y+2) has a head
reaching y+1, not y. For i=3,w=3571,a=351,
B=EEEEEOEEE,A=B OEE, the state y=565 has
kappa(y+2)=112. Its head follows111,167,251,377,566. This
shifted-neighbor relation is not a merger at 565. The original is
already ordinarily paid; the example exhibits the invalid inference.

Nor may the two edits be factored through a canonical A EO. If
U_E=9U_O+8a, its unique formal intermediate input is

    M=3U_O+2a-2^(ell-2)/3^r.

It is nonintegral for r>=1 and not divisible by three for r=0.
The A OE intermediate is nonintegral already at its local block.
[[theory/models_computation/source_elimination/L8720_single_substitution_redundancy/_index|Single-substitution redundancy]]
therefore cannot be applied twice through canonical intermediates.

A bound on rho only at the final B state is also insufficient.
Padding B=EEOE by(OOE)^80 keeps the negative-five template for
a=27. A guarded i=3 original pays forward at the early EEOE state,
but its final B-state rho exceeds 72R and its direct odd-only price
is invalid. A negative cycle may increase the final raw slope by 9/8
per padding block while the useful earlier state remains hidden.

The precise residual question is whether every priced, natively guarded
member of either boundary class has **some** earlier ordinary or valid
odd-only price below R. The magnitude bound and shifted relation do not
prove this. A finite panel cannot close it.

## Exact finite evidence and controls

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/_index|evidence entry point]]
checks all 33334 canonical R<=100000 with i>=1 through 100
endpoint positions:703 paying EE-to-OO pairs and one reverse pair,
all already paid. A height panel covers52693 originals with2<=i<=80
and positive odd 3-free w<=2000, stopping at elementary payment;
all stop before1000 clocks. Its3011296 unpaid positions have1949
canonical adjacent pairs and zero paying pairs.

The algebra check visits 65535 first-E formal prefixes of length at
most16. Of108 integral canonical offsets, one is short,74 have
negative-five boundary and 33 negative-two boundary. For i=1..12
and the first four native lifts it checks3858 canonical pairs, every
valuation regime, and 213 paying long-template lifts, all already paid.
No universal redundancy follows from these counts.

The same literal inputs1664 and 176 meet 26 after six native steps
for 3x+1, with words EEEEEE and EEEEOO. Under3x-1 the endpoints
are 26 and 8; under 5x+1 they are 26 and 14. The incoming final letters
change to OE. The local9x+5 identity and negative boundary-5/8
are not silently transferred to either control map.
