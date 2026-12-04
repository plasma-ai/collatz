---
name: theory/g0_cycles/L2327_narrow_band_gap_tails/_proof
desc: "Elementary close-gap decay for bounded integer vectors in narrow bottom or single-region height bands."
tags: []
sources: []
created: "2026-10-27T20:10:00Z"
updated: 2026-10-27T20:15:13Z
---

# theory/g0_cycles/L2327_narrow_band_gap_tails/_proof

***

Use the literal-source, normalization and canonical-form conventions of [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317]] and [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322]]. The denominator D is positive and prime to six. The larger bounded-vector family in this claim need not be primitive; canonical and bounded original forms use their actual primitive coefficients, with inactive labels removed. Both evaluated forms must be nonzero. Put alpha=log2(3), s=v2(D*T), t=v3(D*T), and N(T)=strip23(D*T)/D. The PS law has independent climb permutations of (1,1,1,3), independent descent blocks (2,4)/(4,2), and the bounded deterministic closing piece. No observed height or valuation is conditioned on when applying the product law.

The cylinder ingredient is [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326]]; no external Diophantine theorem is used.

Fix a deterministic lower height b for xmin and an integer W<=b/700.
Consider distinct actual coefficient vectors, each with at most four active
labels, whose combined active heights lie in [h,h+W], h=floor(log2 xmin).
Use B=16*2^W. This includes original canonical and bounded forms, and
ordinary pairs in the band. In a bounded extension, a canceled triangle
label either has a same-height active replacement from the attached pair,
or the canonical triangle has already collapsed to a primitive pair.
Thus an inactive high presentation label cannot secretly force large
coefficients on a narrow active band. Primitive division only decreases B.
Count vectors once, not their possibly repeated inactive presentations.

The elementary valley geometry confines
all possible band labels to a deterministic cyclic arc of length

    L=16W+64.

The minimum need not occur at row zero. The proof uses the uniform climb
bound x_(4j+p)>=(3/8)(81/64)^j*xmin. Since (81/64)^3>2,
a bottom-band climb label is before row 12W+39. If m complete descent
blocks remain between a descent label and x0, positive affine correction
over an arc is at most the whole factor 2^Lambda<2, and the partial
descent and closing multipliers are at most 1 and 9/4. Hence
x_t>=(2/9)(64/9)^m*xmin. Such a label has m<W/2+2 and at most W+8
rows after it, including the closing piece. The two portions form a
fixed valley arc of length less than 13W+47. The stated L includes
endpoints, or the whole circle if the portions overlap. There is no
conditioning on realized heights or on the minimum.

For a close nonalias normalized gap, [[theory/g0_cycles/L2322_normalized_gap_reference/_index|the affine denominator inequality]] and the whole-constant bound give

    V=max_i s_i + log2(3)*max_i t_i
       >= b-6L-W-log2(4096B+2)
       >= v := b-98W-401.

Consequently one form has s_i>=v/2 or t_i>=v/(2 log2 3). From [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326]],

    k2 <= 122.6W+492+log2 L,
    log2(3)*k3 <= 122.6W+492+log2 L.

Set J=b/2-172W-710-log2 L. For J>0, each necessary tail requires at
least J fresh binary bits or J/log2 3 ternary digits. A deterministic
case cannot attain that threshold. Otherwise [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326]] and 4 log2 3<6.4 give

    Pr(this fixed vector pair is a distinct close gap)
        <= 4 C_a 2^(-J/6.4).

For J<=0 the same bound exceeds one and is harmless. Coefficients are
fixed before exposure. The events that they are original vectors, their
heights and signs are realized, and their gap is close may be dropped
from the tail upper bound. For each of the four single-prime events,
condition only on the selected form's internal and endpoint blocks;
do not expose the other form's remaining blocks. The selected support
span is at most L, so the same content and fresh-length bounds apply.
No branch enumeration is needed.

An ordered padded list of four signed label-coefficient entries encodes
any such vector. Thus the number of ordered vector pairs is at most

    (1+2BL)^8 <= (4BL)^8 <= 2^(8W+48)*L^8.

This overcounts all bounded integer vectors, not just the original family.
There are at most eight active summands, and x_target<2^(W+1)*xmin. The regional offset bound therefore gives |C|<=2120*B*2^W; the coarser 4096*B*2^W used above absorbs this factor and endpoint conventions. With C_a=64 the resulting bound is

    E[number of close ordered vector pairs]
        <= 2^180 * L^9 * 2^(-317b/11200),  W<=b/700.

Enlarging the absolute constant covers alternate endpoint conventions.
In particular it is C*(b+1)^9*2^(-b/40). Both deterministic content and
coefficient entropy are paid. This proves the narrow-band estimate; it is a statement about realized pairs on one random source.

Fresh length is sufficient for large PS periods. D>=1 and the full return
offset <=16 give h<=E+4; eventually E<1.6K. The needed future precision is
at most h/2+O(1) bits, and the needed past precision at most
h/(2 log2 3)+O(1) rows. The complement contains at least E-6L-O(1) bits
and K-L-O(1) rows. At W<=h/700 each exceeds its respective precision for
large K. The two tails are never required simultaneously. No external
Diophantine estimate for Lambda is used.

For the formulation with W<=h/700 at realized h, take the deterministic
b=floor(log2(1/[3(2^Lambda-1)])). Uniformly b<=h<=b+7 for sufficiently
small Lambda. Enlarge W by a fixed constant and absorb the change into C.
The same decay survives. The assertion that the minimum is exactly at the
row-zero boundary is unnecessary and should not be cited.

These are asymptotic local first-moment bounds. A numerical all-source threshold would also require all endpoint and availability cutoffs and would still leave mixed supports outside the stated classes.

## Single-region bands

Fix absolute height H and one region; put every active label in
[H,H+W], W<=H/700. The positive correction and factor-below-three range
of x0 across draws, with bounded partial-block variation, place every
possible such label in a deterministic regional arc of length at most
16W+128. This also handles a band touching a region endpoint by truncation.

Along a climb arc, offset divided by multiplier is bounded by a geometric
series; along a descent arc, offset itself is bounded by a geometric
series. The relative bound |C|<=constant*B*2^W therefore persists. The
bottom-band argument with H in place of b changes only absolute constants, giving
C*(H+1)^9*2^(-H/40).

PS geometry gives H<=1.7K+O(1), from h<=E+4 and the climb multiplier.
The local arc consumes at most (16/700)H+O(1) rows. Required single-prime
precisions H/2+O(1) bits or H/(2 log2 3)+O(1) rows fit the complementary
mixed-region arc for sufficiently large K. Hence the local tail interface
is still valid.

Summing over integer H>=b and the two regions gives
C'*(b+1)^9*2^(-b/40). No extra factor K appears: the possible labels at
fixed H were already counted in the regional arc. This proves the regional estimate at its stated scope. Wide compact clusters and mixed-region supports remain
outside that scope.

The support-size and coefficient bound in the statement are explicit. Ordinary pairs and canonical forms are included. For original bounded extensions, use the actual combined vector: a canceled triangle label with nonzero original coefficient has a same-height replacement, while an inactive triangle label leaves a primitive pair. This places the actual coefficient bound within 16*2^W without counting inactive presentations. This observation gives no larger-band bound for that family. The finite algebraic ingredients are replayed in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/_index|the exact finite replay]]; no finite test proves the asymptotic statement.

The estimate is for a particular rational-source product law using q=3,c=1, its positive translations, and its block multipliers. It is not an exclusion statement for an integer orbit or for either control law.
