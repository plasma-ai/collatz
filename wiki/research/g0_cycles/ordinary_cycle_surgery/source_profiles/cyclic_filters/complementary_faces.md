---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/complementary_faces
desc: "Complete complementary-face joins, an exact changed-forcing failure, a bounded one-retained-exit repair, and the remaining ordinary residue intersection."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/complementary_faces

***

Let e be a primitive mixed binary exponent word, of length K and sum A,
with D=2^A-3^K>0. Write b2=A-K for its number of twos and O=2K-A
for its number of ones. These counts are distinct from the forcing b in
`3x_i+b=2^e_i x_(i+1)`. Put

    B_i=sum_(j<i)e_j, W_i=2^B_i, C_i=W_i x_i,
    E=2^b2-1, H=E(Y-2)^(-1)W, V=(4-Y)H=2H-EW.

Here Y is the twisted shift with Y^K=2^A. The
[[theory/g0_cycles/L2946_binary_complementary_shadow_consumer/_index|binary
shadow consumer]] proves that V and J_V=(Y-3)^(-1)bV=EC-2bH are
positive integral and

    (YV)_i=2V_i+2EW_i*1[e_i=1].

At an old two, V doubles. At an old one it more than doubles. Common-phase
rounding `T_i(alpha)=2^floor(log2(alpha V_i))`, with 1<=alpha<2,
therefore gives positive target exponents and changes every old two to
a target one. The total remains A. Every admitted target has strictly
smaller primitive lexicographic rank (A-K,number of exits). The missing
step is admission of at least one literal target.

The finite inputs below are explicit exponent words in `evidence/assets/cases.json`:

    E29=(1,1,1,1,1,2,2,2,1,2,1,2,2,2,1,2,2,1,2,2,1,2,2,2,1,1,2,2,2),
    E17=(1,1,1,2,2,2,2,2,1,2,1,2,1,2,1,2,2),
    E10=(1,1,1,1,2,2,2,2,2,2),
    E20=(1,1,1,1,2,2,2,2,1,1,2,2,2,2,1,1,2,2,2,2),
    E3=(1,2,2), E5=(1,2,1,2,2).

For each word, let rho_e be its cyclic cofactor, G=gcd(D,rho_e), and
b=D/G. Then x_i=rho_(e,i)/G is a positive odd integer source. A target
with the same counts is integral at this actual forcing exactly when
G divides rho_f. In an ordinary source b=1, the required modulus is the
entire D. No finite changed-forcing test replaces that requirement.

## Complete rounding families

For any positive vector Z, its common-phase family changes only at the
exact rational thresholds `2^(floor(log2 Z_i)+1)/Z_i`. Checking these
thresholds, with the twisted wrap, gives the complete family. Applied to
H, the target words are binary. Applied to V, their exponents may exceed
two, and every old two becomes one.

A larger family chooses the lower or next strictly larger power separately
on each strand formed by joining vertices across old-two edges. There are
O strands, hence exactly 2^O assignments before legality filtering.
Choices on a strand must agree to preserve its exact doubling relations.
Assignments with a nonpositive target exponent are rejected. At an exact
power, this adjacent-power convention permits that power or its double;
the usual floor/ceiling convention is a subset, checked separately.

The following counts are distinct words followed by admitted words, with
admission tested modulo the entire actual G:

| Source | H phases | V phases | V adjacent-power strands |
|---|---:|---:|---:|
| E29 | 29 / 0 | 12 / 0 | 2303 / 0 |
| E17 | 17 / 0 | 7 / 0 | 95 / 0 |
| E10 | 10 / 1 | 4 / 1 | 11 / 1 |
| E20 | 20 / 4 | 8 / 2 | 191 / 39 |
| E3 | 3 / 3 | 1 / 1 | 1 / 1 |
| E5 | 5 / 5 | 2 / 2 | 3 / 3 |

The two difficult sources have G=39409 and G=71. Neither admits a
target in any of the displayed rounding families. Thus separate local
rounding choices do not repair their common-phase failure.

Every admitted V target in these tests decreases primitive block rank;
none decreases maximum. For E10, the admitted V target

    f=(5,2,1,2,1,1,1,1,1,1)

changes rank (6,6) to (6,3), but increases maximum 41459 to 105935.
Its minimum decreases 7789 to 7585. The admitted H target

    f=(2,2,1,2,1,1,2,2,2,1)

instead decreases maximum to 28787 while preserving block rank. These
are distinct consumers, requiring distinct least-source assumptions.

## The whole complementary face

Remove the rounding-width restriction. Fix f_i=1 at every old source-two
position and allow arbitrary positive f_i at the O old-one positions,
with sum f_i=A. There are `binom(K-1,O-1)` such words. All have at most
O<b2 exits and inherit the strict primitive-rank guarantee after admission.

The complete residue test uses a meet-in-the-middle identity. Split the
target as pq, with prefix length c and sum c+u. Then

    rho_(pq)=3^(K-c)rho_p+2^(c+u)rho_q.

For each u between zero and b2, enumerate every positive prefix and suffix
compatible with its fixed-one positions and excess total. Group suffixes
by residue modulo G and match

    rho_q = -3^(K-c)2^(-(c+u))rho_p modulo G.

The power of two is invertible because G is odd. Multiplying the two half
counts and summing over u must reproduce the entire binomial face count.
The evidence checks this identity and checks every admitted full word,
all cyclic states, and its primitive rank.

| Source | Entire face | Admitted at actual forcing |
|---|---:|---:|
| E29 | 21474180 | 563 |
| E17 | 8008 | 106 |
| E10 | 84 | 4 |
| E20 | 50388 | 10524 |
| E3 | 1 | 1 |
| E5 | 4 | 4 |

Thus the two long rounding failures do not persist in their whole
complementary faces. This conclusion is complete for the fixed inputs,
not a nonemptiness theorem for an unknown ordinary source.

## Exact failure and one-retained-exit repair

The [[theory/g0_cycles/L2947_forcing_uniform_complementary_supplier/_index|forcing-uniform
supplier is false]] at

    e=(1,2,1,2,2,1,2,2,2), K=9, A=15,
    D=13085, G=5, b=2617.

All 28 complementary words miss residue zero modulo five. The source's
V and J_V are nevertheless positive integral. This defeats any argument
using just those shadow properties and full complement enumeration to
force an admitted literal member at arbitrary integer forcing. It does
not defeat an ordinary-only implication. The source's isolated ones are
already within L2926's ordinary reduction scope; this example concerns
the constructor, not additional ordinary coverage.

The tested repair frees one old-two position as well as all old ones.
When O+1<b2, every admitted target still has strictly smaller primitive
rank. The nine-letter example has repairs after freeing site 1, 6 or 8,
with nine admitted words at each site, and none after freeing site 3,
4 or 7. The exact witness on L2947's refutation page checks every row.

The bounded first test visits every primitive binary necklace through
K=16, in increasing length and lexicographic order. There are 8800
primitive necklaces, 2206 with D>0, and 231 with D>0 and G>1. Exactly
22 of these have an empty complementary face. Every one is repaired by
freeing one old two, and every one satisfies O+1<b2. The first successful
repair is retained for each, after 27 extra-site faces in total. All 22
source-target pairs and their full integer cycles are replayed from the
retained assets. The bound K<=16 is part of the result; no unbounded
statement follows, and no larger census is needed to express the gap.

## Why averaging cannot supply admission

For any positive integral vector Z, the phase-rounding vectors satisfy

    Z = 2 integral_(1 to 2) T(alpha)/alpha^2 d alpha.

For one coordinate z=2^h r, 1<=r<2, split the integral at alpha=2/r.
On the first interval T=2^h and on the second T=2^(h+1); integrating
gives z/2 before the outer factor two. Combining all thresholds gives
cell weights `2(1/a-1/b)`, which are positive, sum to one, and are
dyadic because every threshold has a dyadic reciprocal. Thus the
integral cofactor of Z is a dyadic convex combination of the phase
cofactors. This does not force an integral vertex: E29 and E17 provide
positive integral V,J_V with no admitted phase target.

Even the unrestricted generic shadow-to-literal implication is false.
At K=3, A=5, D=5, take either

    Z=(10,35,100), C=(59,187,596),
    Z=(11,32,100), C=(59,188,596).

Both satisfy `(Y-3)C=Z`, with positive integral entries and all Z row
ratios strictly between two and four. The second forcing vector has
gcd one. The six positive compositions of five into three parts have
cofactors 19,23,31,29,37,49, none divisible by five. Hence no ordinary
literal target exists at these counts. Neither example includes the
extra ordinary joint source required by the intended theorem.

## Exact remaining link and controls

For each allowed free-site set and excess total u, form the two complete
residue sets in the half-join above. A target exists exactly when at
least one corresponding pair intersects. The original ordinary source
supplies a zero cofactor at its original binary word, outside the strict
target faces. The shadow supplies a dyadic positive combination of phase
cofactors. Neither fact places zero in any required target residue set.
The full-complement counterexample proves this defect is real at changed
forcing. A source-conditioned intersection inequality or constructive
cyclic carry exchange is the missing input.

Nonbinary coverage remains separate. The same construction at
e=(1,1,1,4), forcing47, gives source (65,121,205,331), H=(2,11,36,100)
and V=(-3,8,44,144). Thus V positivity cannot simply be extended beyond
binary exponents, even with A<2K and D>0. A binary source may have a
nonbinary target, so the descent argument must choose a least source
among all ordinary countercycles, not merely among binary ones.

The native 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and
17 are retained. The binary V and rank proof uses positive forcing,
multiplier three and D>0. The simpler formula H=FW gives strict convex
averages on all four native controls too; nonliteral maximum contraction
is consequently no cycle exclusion. Positive ordinary integrality enters
through the full source C and full-D literal target admission.

All finite statements on this page are checked by `evidence/main.py`.
Their standing is author-recorded. The one-retained-exit construction is
a tested repair aimed at the unresolved ordinary residue intersection,
with no claim of uniform coverage, independent verification or K status.
