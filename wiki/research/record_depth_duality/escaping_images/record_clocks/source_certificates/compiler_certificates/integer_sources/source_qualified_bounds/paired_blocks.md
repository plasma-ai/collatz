---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/paired_blocks
desc: "Paired-block contractions supply a complementary guarded source family while leaving the original-source selector and carry forcing open."
tags: []
sources: []
created: 2026-10-30T12:47:57Z
updated: 2026-10-30T12:47:57Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/paired_blocks

***

[[theory/models_computation/L13124_source_priced_paired_blocks/_index|The paired-block theorem]] uses
b=8^j, u=9^j-8^j, v=9^j+8^j and transforms every input tile UU
into U complement(U). Its boundary source is A=(ug-b)/v.
Every output guard is proved, and the residue reduces to v|2g+1.
For one unchanged original G, the strict price 0<A<G restricts
u<=2G-1 and the actual start to 0<=s<=24. This extends the
denominator-17 paired-symbol construction without dropping its
arithmetic guards or its original-time price.

## A complementary ordinary fixture

    j=2,  u=17,  v=145,
    G=32893583222239232,  A=3856489067434944,
    input  =0000111110100101,
    output =0011110010010110.

The input tiles are 0000,1111,1010,0101 and the output tiles are
0011,1100,1001,0110. The full carry sequence is

    -64,-72,-81,-73,-64,-56,-47,-55,-64,
    -56,-63,-73,-64,-72,-65,-55,-64.

At this original start, the input fails the paired-symbol 00/11
rule and the 0/11 tiling (its interior one-run has length five).
It also contains 00011 and 01001, excluded by the scale-one signed
denominator-73 and affine denominator-217 rules respectively.
These missing words are independently enumerated in the exact checker.
The example does not exclude their other dilations or starts.

The retained evidence checks all 126 blocks of lengths j=1,...,6,
five fixed ordinary source fixtures for j=1,...,5, and six eligible
original/start pairs obtained by exact ancestry. Each fixture is fixed
before its full input/output paths, carries and price are checked.
No fixture is an eternal source.

## Complete finite banks and the uncovered class

For each following ordinary G, the checker computes its actual path
until the first failed guard and checks every j with u<=2G-1 and
every available start s<=24. This is a finite-source calculation,
not coverage of hypothetical future states beyond native failure.

| Original G | Lifetime | Largest eligible j | Residue and price candidates |
| ---: | ---: | ---: | --- |
| 56 | 4 | 2 | None. |
| 1927 | 5 | 4 | j=1,s=2,A=143; known tiling fails. |
| 891711488 | 18 | 9 | None. |
| 434769975929407 | 23 | 15 | None. |
| 32893583222239232 | 16 | 17 | j=2,s=0,4,8,12 pass all retained complete tiles; the j=1 candidates fail. |

The last source also has a residue/price candidate at s=16 with
zero remaining tiles. It is not a continuation certificate. The
construction does not repair the finite donor-selector counterexample
at 891711488, whose lifetime is 18 while every smaller source has
lifetime at most 14.

A least positive eternal original would be excluded if one eligible
start satisfied the entire infinite tiling, positive integral output
and original price. Universal existence is open. The precise uncovered
class consists of possible least eternal originals failing every
eligible paired-block and earlier guarded comparison, without a
complete affordable kernel or native-exit certificate. Neither its
emptiness nor its inhabitation is established. For fixed j the tiled
formal language has entropy (log 2)/2; this does not rule out
arithmetic coverage of countably many ordinary sources.

## The unpaid joint kernel step

With f_g(t)=g_(t+1)-g_t and f_a defined similarly,

    v f_a-u f_g=Delta c.

Therefore an input filter q with q(E)f_g=0 yields

    v q(E)f_a=q(E)Delta c,

not automatically zero. The output need not have q in its difference
kernel, so the input's entrance divisibility cannot simply be reused.
In the ordinary j=2 fixture already u f_g(0)-v f_a(0)=8. This
illustrates the nonzero carry term, not a counterexample to a claimed
affordable filtered transfer. At tile boundaries the carry is constant,
so macro-increments transfer existing relations by a scalar; they add
no independent rank. Controlling the actual carry-forcing term or
selecting a complementary source remains the missing input.

A tested comparison at slope 1/8^k gives a separate finite failure:
for k=1,...,5 the complete graph on c in [-8^k,1], with edges
8c'=9c+8^k eta-e, has only nonbranching recurrent components.
Their sizes are respectively (1,1,1,1), (1,1,1,1), (1,1,1,1),
(1,1,1,1,2), (1,1,1,1,3,3). These graphs emit only eventually
periodic infinite words, which cannot come from an eternal positive
native source: a periodic tail would make 8^L divide a fixed positive
state difference for arbitrarily large L. This tests exactly five
denominators, not all k. The paired-block family supplies a constructive
continuation beyond that finite normalization test.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/_index|The complete sketch retains COVER, complete EXIT, H/W, arbitrary-endpoint DEPTH and matching FAST]].
No comparison result here settles E9 or the whole boundedness target.
