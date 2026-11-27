---
name: research/g0_cycles/cyclic_lag_minors/height_rotation/local_selection
desc: "Paid affine contexts, ordered layers, adaptive rotation and the exact compatible-lift gap."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/height_rotation/local_selection

***

## Independent height and the same selected-form law

For one positive unit source, put D=2^A-3^K and
H0=K2^A/(3D). The product proof in
[[theory/g0_cycles/L2976_closed_product_depth_mass_height/_index|L2976]]
bounds its minimum without using S/D. Small ordinary descents from
every odd start 3,...,31 establish m>=33 for a nontrivial ordinary
minimum. The evidence reconstructs those descents exactly.

Suppose a selected form in actual shortcut phases is
F=sum_i u_i x_i=alpha*m+beta. For the retained forms alpha is
nonzero and -beta/alpha is not an integer, proving nonvanishing
at every ordinary minimum. To force divisibility by M0=2^p3^r,
let I0 be the largest support index and set

    h=max(I0,I0+p-v_2(2^I0 alpha)),
    z=max(0,r-v_3(alpha)).

The forward parity recurrence determines m modulo 2^h. The actual
preceding z odd rows determine m modulo 3^z. Combine them into
R modulo Q=2^h3^z. The evidence checks that alpha*R+beta and
alpha*Q are integral multiples of M0. Thus M0 divides F for every
ordinary source sharing those paid contexts. The maximum of |F|
on [33,H0] is attained at an endpoint. A strict bound below M0
excludes that ordinary source. This is one quantitative law, used
on every row of the following table.

| A/K | Actual selected form | (p,r) | H0 | Upper bound divided by M0 |
| --- | --- | --- | --- | --- |
| 27/17 | x_11-x_0 | (8,5) | 149.789737 | 0.000186181 |
| 46/29 | x_4-x_23+x_34-x_42 | (11,7) | 391.304752 | 0.00000503449 |
| 65/41 | x_38-x_0 | (26,10) | 1199.098390 | 9.37108e-12 |
| 149/94 | -x_39-x_42+x_72+x_74 | (23,6) | 3357.995854 | 7.24044e-9 |
| 485/306 | -x_50+x_134-x_191+x_462 | (22,10) | 99831.966800 | 1.55571e-8 |

The first three source profiles are I={1} union [3,A-K-1]. The
last two complete profiles are retained in `evidence/assets/profiles.json`.
All decisions use exact fractions; decimals are display only. These
are finite successful implications, not a universal selection theorem.

## Growing minimum residues

The exact ordinary parity lift starts r=y=0,a=1. At shortcut row j,
with bit b, set delta=(b-y) mod 2, r+=2^j delta and y+=a delta;
then use y=(3y+1)/2,a*=3 on an odd row, or y/=2 on an even row.
It supplies the least representative R_h modulo Q=2^h without
using the closed numerator S.

If 0<m<H<R_h, the form Theta=m+(Q-R_h)c is divisible by Q at
unit forcing and is strictly between zero and Q. It has degree one.
For the two retained sources with totals24727/15601, H0 is about
285820186.56, and the first crossings are:

| Source | h | R_h | Q-R_h |
| --- | --- | --- | --- |
| Long source 1 | 31 | 1087628223 | 1059855425 |
| Long source 3 | 32 | 2198474367 | 2096492929 |

Both actual prefixes are shorter than one period. The weaker global
minimum bound used in
[[research/g0_cycles/cyclic_lag_minors/selected_contexts/local_certificates|the long-context certificates]]
also has crossings at18511rows; those statements use a different
height premise and remain valid. H0 pays much shorter contexts.
Clearing multiplies Theta by q and changes c to q. A unit-source
residue class is never reused with unchanged forcing on the offset
source. Twenty-nine native and clearing cases test this rule.

## Arbitrary ordered layers

For coprime totals and a minimum-rooted ballot profile write
B_t=floor(At/K)-n_(At mod K), n_r>=0. Put
I_h={r:n_r>=h}, H=max n_r and V=sum_h beta(I_h), where beta counts
ordinary interval components. The exact shortcut indicator is

    1_J=1_[0,K-1]
        +sum_(h=1)^H(1_(I_h+Kh)-1_(I_h+K(h-1)))  mod A.

This telescopes the displacement of each actual odd position.
Its final values are zero and one because positive exponents keep
those positions distinct. Thus d(J)<=4V+2 and the length-L factor
count is at most d(J)L. At gap-free totals K>=17 the closed pin
bounds the maximum shortcut label by 2^(H+2)m for an ordinary
minimum m>=1. The full depth cost must be paid.

| Source | H | V | Exact d | L with 2^L>2^(H+2)H0 |
| --- | --- | --- | --- | --- |
| Original 306 | 31 | 1179 | 240 | 50 |
| Modified 306 | 31 | 1181 | 240 | 50 |
| Third 306 | 14 | 501 | 222 | 33 |
| Depth-one 94 | 1 | 16 | 66 | 15 |
| Depth-one 306 | 1 | 50 | 200 | 20 |
| Long source 1 | 179 | 165520 | 11544 | 210 |
| Long source 3 | 127 | 154308 | 11470 | 158 |

Even the exact dL exceeds A in every row. This defeats that
sufficient inequality on these sources, not every use of their
ordered layers or the actual union of translated boundaries.

## Discrepancy beyond depth one

The source-conditioned criterion of
[[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977]]
replaces the depth bound by a paid rotation-discrepancy bound.
Two declared interval codes illustrate its larger scope. Divide the
K ones and A-K zeros as evenly as possible into beta consecutive
one-runs and zero-runs on the residue circle, take the code
b_i=1_J(-Ki mod A), reconstruct its rational source, and rotate to
the actual minimum.

| A/K | beta | d | Continued-fraction sum C | E | L | dL | Maximum depth |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1539/971 | 2 | 4 | 19 | 181 | 200 | 800 | 7 |
| 24727/15601 | 7 | 14 | 41 | 1365 | 1394 | 19516 | 19 |

Both satisfy A>dL. Actual repeated pairs are (0,42) and (291,1345),
with two-adic gap valuations274 and4435. Their literal q-clearings
raise L to1729 and26105 and restore the ordinary floor. These are
closed positive sources outside the depth-one class. The native
control suite also includes noncoprime totals20/12 and32/20;
no phase fiber is silently dropped.

For a context-adaptive rotation let ell=p^(-1) modulo A. Adjacent
residue cells correspond to time separation ell, so exactly

    d_p=#{i:b_i differs from b_(i+ell)}.

The evidence tests every unit p on the fixed words using exact bit
rotations, then also uses the more favorable actual prefix-height
exponent E*=ceil(max_i(Ak_i-Ki)/K). This is not an enlarged word
census.

| Source | Minimum d_p | Actual-height L* | Root rows h | R_h | HM |
| --- | --- | --- | --- | --- | --- |
| Original 306 | 204 | 49 | 15 | 30143 | 1886.2102 |
| Modified 306 | 200 | 49 | 15 | 30143 | 1967.7722 |
| Third 306 | 194 | 32 | 18 | 239783 | 16164.9600 |
| Long source 1 | 11234 | 210 | 21 | 1303487 | 127532.9665 |
| Long source 3 | 11258 | 157 | 22 | 659071 | 206883.1383 |
| Lift-1279 source | 18 | 185 | 16 | 1279 | 2473.0616 |

All six fail both repetition inequalities. The five fixed stress
words pass the root-residue alternative h=min{j:2^j>HM}+4.
The lift-1279 source fails that alternative too, even with the
actual preceding twelve odd rows. This is the precise refutation
[[theory/g0_cycles/L2980_short_root_rotation_cover/_index|L2980]].
The candidate from32767 fails the improved upper mass bound;
the candidate from511 fails the lower mass bound. The1279
construction survives both, so the lower endpoint is not omitted.

## Phasewise compatibility and the live repair

L2980's phase-3 witness uses x_3+12065c on sixteen future rows;
its full minimum-rooted window ends at19. This repairs the particular
counterexample and motivates unequal phasewise precisions.

There is an exact limitation on what local consistency alone gives.
Suppose periodic positive bounds U_i obey
T_(b_i)([0,U_i]) subset [0,U_(i+1)]. Choose h_i with
2^(h_i-1)>U_(i+1) and2^h_i>U_i. If every actual length-h_i block
has a least ordinary representative N_i in [0,U_i], then the
representatives form an ordinary closed source. Indeed
T_(b_i)(N_i) and N_(i+1) share the actual overlap and are congruent
modulo2^min(h_i-1,h_(i+1)). Both lie in [0,U_(i+1)], shorter than
that modulus, so they coincide. Conversely any ordinary source
inside the bounds supplies those representatives.

For any positive rational closed source x_i, U_i=t x_i, t>=1,
satisfies the bound propagation because the forcing is positive.
This explains the consistency implication, not an independent
exclusion premise: it uses the actual rational labels. Thirty
native, cleared and nonordinary cases test this lemma. It does
not resolve the case in which the compatible source is ordinary.

The open step is to force one failed local bound, strict nonzero
form, or strict ordinary target from additional unit-source
structure. The live phasewise construction retains all overlaps,
phase heights and discrepancy costs. Its first test succeeds;
a uniform theorem is not supplied. No monotone wrap charge or
impossibility for all selected minors is inferred from the failures.
