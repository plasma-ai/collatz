---
name: theory/models_computation/ordered_phase_cover/L11017_common_level_covers/_proof
desc: "Complete author argument with original-unit integrality and exact limits."
tags: []
sources: []
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:05:00Z
---

# theory/models_computation/ordered_phase_cover/L11017_common_level_covers/_proof

***

Write alpha=log_2(3), rho=alpha-1, t=A-r and delta=A-r alpha.
For a primitive ordinary source put h=min x_i>=3, M=max x_i,
D=2^A-3^r and x_i=C_i/D. Every native equation uses input one.
In the band M<=3h+1,
[[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|the correlated band theorem]]
supplies coprime (r,A), q_i=iA mod r, b_i=1+[q_i>=r-t], and one
common set J subset {1,...,t-1}, with k_i=1_J(q_i) and
native letters a_i=b_i+k_i-k_(i+1). These hypotheses are not imposed
on arbitrary-height sources.

## Complete polynomial and signed phases

Write t=A-r, P_j=floor(jA/r), and let s_j be the indicator that time j
belongs to the common lift set J. In the band, s_j may be one exactly when
0<jA mod r<t. Its native word is

    a_j=P_(j+1)-P_j+s_j-s_(j+1),  s_0=s_r=0.

Every such word has positive native letters and total A. At the original
phase zero, put

    T_j=3^(r-1-j) 2^P_j,
    C_*=sum T_j,
    c_j=T_j/2 for the eligible times j.

Then the complete numerator is exactly

    C_0(s)=C_*-sum c_j s_j,       D=2^A-3^r.

The time indices of the t-1 eligible positions have the particularly useful
form

    j_l=ceil(l r/t),  1<=l<=t-1,
    c_l=2^p_l 3^q_l,
    p_l=j_l+l-1=ceil(l A/t)-1,
    q_l=r-1-j_l.

To verify the indexing, eligibility is exactly a wrap of j*t modulo r;
floor(j*t/r) first reaches l at j=ceil(l*r/t). Coprimality prevents an
interior endpoint equality. The two valuations move in opposite directions:
p_l strictly increases and q_l strictly decreases. This fact concerns the
complete correlated word, not independent branch counts.

The full conductor is not replaced by a radix or a prime factor. A partial
node retains its fixed bits, all unresolved bits and this exact polynomial.
All other original numerators remain the numerators of the single resulting
native word. In particular D|C_0 implies D|C_i for every i, by the native
recurrence and the fact that 2 and 3 are units modulo D. Every C_i is odd.
Thus a completed integral leaf gives positive odd integer phases at input
one, with all native equations, rather than a different forcing vector.

The source phase gaps are recoverable without independent realizers. If
N_j^*=sum_(i<j)3^(j-1-i)2^P_i, the common forward vector satisfies

    x_j=2^s_j [3^j h+N_j^*
              -sum_(i<j, eligible)3^(j-1-i)2^(P_i-1)s_i]/2^P_j.

All signed differences refer to this same h and this same s. For a good
cell, the order theorem of L10996 supplies the intended normalized
rank order, levels and band for every complete J. For other tested cells
these words may form a larger family; excluding that larger family is safe,
but its coordinate jA mod r is not silently declared to be its actual rank.

## One integer interval and exact digit completion

Suppose all unassigned variables form one interval l<=i<=u in time order.
Let S be the sum of the selected fixed coefficients and U the sum of all
unassigned coefficients. An original ordinary phase h>=3 must lie in

    ceil((C_*-S-U)/D) <= h <= floor((C_*-S)/D),   h>=3,
    h == D^(-1)(C_*-S) modulo g,
    g=gcd(c_l,...,c_u)=2^p_l 3^q_u.

Intersect these with the inherited interval. The same h is used in both
radices. Choosing either end bit changes S and U exactly, and the next
common modulus is a multiple of the previous one. An empty intersection
therefore discards the entire partial assignment, with all its completions.

**A first attempted consumer is false:** these interval and gcd conditions
are not sufficient. At (r,A)=(5,8),

    D=13, C_*=319, (c_1,c_2)=(36,32).

The relaxed conditions give 20<=h<=24 and h=3 mod 4, hence the odd h=23.
But C_*-Dh=20 is not one of 0,32,36,68. This counterexample has the exact
complete D and one common integer h; a scalar gcd and a real interval still
lose the binary word constraint.

**Repair, proved:** once an interval contains at most one candidate h, recover
all remaining bits in descending time order. If the next coefficient is
2^p 3^q, all later unprocessed coefficients have strictly larger three-adic
valuation. For residual R=C_*-Dh-S, first require 3^q|R. Then

    s == (R/3^q) 2^(-p) modulo 3

has at most one solution s in {0,1}. A residue two refutes the leaf. Otherwise
subtract s*2^p*3^q and continue; the final residual must be zero. Distinct
three-adic valuations also prove that two distinct binary vectors cannot
give the same exact C_0 or the same h.

For h=23 in the false first consumer, the coefficient 32 forces its bit to
one, leaving -12; that remainder is not divisible by the next required 9.
The repaired consumer rejects it. No rounding of a rational phase enters
either the search or the completion rule.

At a successful leaf the implementation reconstructs the entire native
word and checks every positive odd phase and every equation
3x_i+1=2^a_i x_(i+1), including the final return. For coprime (r,A), a
proper repetition is impossible. These checks would reconstruct the same
ordinary cycle, not a smaller one; no descent conclusion is attached.

The binary completion argument works with native multiplier m=3 or 5 and
offset c=+1 or -1 whenever the profile is positive. Its target denominator
in the integer equation is c*(2^A-m^r)>0, and its digit test is modulo m.
The control cycles survive this general consumer. The positive 3x+1
specialization uses m=3, c=+1 and D>0; there is no sign-independent
universal exclusion theorem here.

## Size bound and finite certificates

Let H be the width of the initial integer h interval and
k=ceil(log_2(H+1)), with k=0 when H=0. Removing bits only from the left
gives, after d removals, the exact common divisor

    g_d=2^[ceil((d+1)A/t)-1],

because the rightmost eligible time is r-1. After at most

    d_*=min(t-1, floor(t*k/A))

removals, either no bit remains or g_d>H. Every node then has at most one
candidate h and uses the exact completion rule. Consequently the tree has
at most 2^(d_*+1)-1 branching states, and in particular

    number of states <= 2^(1+t/A)(H+1)^(t/A).

Indeed d=floor(t*k/A) implies (d+1)A/t>k, so g_d>=2^k>H.
Each child interval and modulus refines its parent, and the binary tree
through depth d_* has at most the displayed number of nodes.

This bounds the number of branching states, not the total bit cost or the
number of remaining digit checks. The full conductor and coefficients can
have order r bits. The streamed implementation computes C_* and U from all
r terms but materializes only the coefficients its active branches need.
It does not allocate a dense r-by-r phase matrix or one large integer per
unused level choice. The bound is polynomial in H and is not polynomial
in the bit length of H.

The exponent tends to (log_2 3-1)/log_2 3, about 0.36907. This is an actual
complete original-unit cover with a cost theorem; it is not a proof that
the cover is empty for all cells.

The exact results include:

| Cell (r,A) | Common binary choices | Initial ordinary h interval | Policy | States | Maximum branching depth |
| --- | ---: | --- | --- | ---: | ---: |
| (41,65) | 2^23 | 593--867 | alternating ends | 7 | 2 |
| (306,485) | 2^178 | 48202--72058 | alternating ends | 33 | 5 |
| (15601,24727) | 2^9125 | 137461418--206178386 | left end | 1023 | 9 |
| (190537,301994) | 2^111456 | 473482882171--710220447737 | left end | 28241 | 14 |

All these trees are empty after completion, with no capped or unresolved
leaves. The last tree is bounded by 32767 states by the theorem and took
about 32 seconds including streaming its full polynomial. These are fresh
complete common-J certificates, not enumeration of every subset and not
a larger random-J census. These certificates also lie in the period range of L11015; the
additional conclusion here is the complete cover construction and its size.

The materialized and streamed versions agree on every branching count and
every completion-conflict count for seven small cells and all three end
policies. Independent brute subset enumeration checked 66070 band words.
A separate enumeration of 8373 words in 216 native perturbation families
agreed exactly with the cover, including its ordinary surviving profile.
The specified native controls are additionally checked as
below. This is author verification, not independent examination.

## Complete multilevel source neighborhoods

The construction is not confined to a mechanical binary base. Given an
arbitrary complete positive native word a, with cumulative exponents S_j,
choose one common bit s_j at each time j>0 whose incoming letter a_(j-1)
is at least two; keep the other bits and s_0 at zero. Then

    a'_j=a_j+s_j-s_(j+1) >= 1,
    sum a'_j=A,
    C'_0=C_0-sum_(eligible j)3^(r-1-j)2^(S_j-1)s_j.

The coefficient's two-adic valuation again strictly increases and its
three-adic valuation strictly decreases with j. The same two-ended cover
and exact binary completion apply. This changes one shared level vector;
it does not discard the base word's original larger levels or replace its
full D by one prime. All original C_i remain part of the retained source
audit, and the perturbed complete word determines every target C'_i.
For a general base, actual dyadic levels and order must be checked again
before applying a height or rank theorem. Both long witness bases here
have the mechanical effective word in their good cell, as checked from
their exact minimum-phase vectors; this is not assumed of arbitrary words.

Both retained 306-phase witnesses were rotated exactly to their actual
rational minima, with D unchanged. Their original gcds remain 1 and 929.
Their rational phases and all numerators were reconstructed exactly; no
flooring of phases or denominator normalization was used to make an
ordinary source. The resulting family tests are:

| Source | Eligible common increments | Candidate ordinary phase-zero interval | States | Result |
| --- | ---: | --- | ---: | --- |
| wide_word | 116 | 3250--4253 | 7 | all 2^116 native words have proper denominator |
| prime_word | 118 | 2015--2419 | 3 | all 2^118 native words have proper denominator |

The original full rational witnesses occur at the all-zero increment
vector. These tests therefore exercise correlated neighborhoods of each
whole witness, rather than only checking their already known denominators.
They do not exhaust arbitrary level vectors or all height ratios.

The native multiplier and offset are retained in the controls. The same
family consumer reconstructs the original cycles

    3x-1: (5,7), (17,25,37,55,41,61,91);
    5x+1: (13,33,83), (17,43,27).

The terminal 3x+1 unit cycle is reconstructed separately. The rational
19/5 and 5/7 profiles are kept as proper rational profiles. No universal
odd-multiplier exclusion, arbitrary dyadic scale bound, or smaller unit
cycle is inferred from these finite family exclusions.

## Computational scope and exact gap

`util/common_level_cover.py` materializes the exact coefficients;
`util/streamed_level_cover.py` streams them; `util/common_level_checks.py`
checks direct finite subsets and one common integer at both ends.
The [[research/models_computation/ordered_phase_cover/evidence/_index|evidence driver]]
rejects every capped or unresolved leaf before reporting an exclusion.
The initial integer interval is the phase-zero interval, not an asserted
minimum interval for a generic non-good cell or arbitrary perturbation.
It contains every putative ordinary completion with h>=3. Good cells
and actual band sources have the additional minimum and rank properties.

The cost theorem does not show all trees empty. The remaining consumer
would force a forbidden digit or nonzero final residual for every candidate
h and every remaining cell, or give a genuine smaller ordinary unit cycle.
No uniform extraction of a cheap signed filter from these adaptive
conflicts is proved. Arbitrary multilevel sources are not exhausted by
one-level perturbations of two chosen words.
