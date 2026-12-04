---
name: theory/g0_cycles/L8567_localized_canonical_gap_bands/_proof
desc: "Elementary canonical H/120 decay and wider conditional regional and mixed-end bands."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# theory/g0_cycles/L8567_localized_canonical_gap_bands/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8560_global_canonical_content/_index|L8560 supplies its stated input]], [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies its stated input]], [[theory/g0_cycles/L8563_largest_height_gap_separation/_index|L8563 supplies its stated input]].

**Claim SR-E (author, elementary, effective).** For large K the expected number of
close single-arc canonical gaps with W<=floor(H/120), summed over all H>=b0,
both regions and the bottom arc, is at most C(b0+1)^12 2^(-b0/192). No
S-unit premise is used.

Proof. L2327's regional geometry puts every possible label of [H,H+W] in one
region in a deterministic arc of length L<=16W+128, with the bottom valley arc
L<=16W+64. The support's exponent sum is S<=6L<=96W+768. At the first support
row r, x_r>=2^H. L2322 gives R_r in (2^(S+s)3^t)^(-1)Z. The regional offset
bound of L2327, with each form coefficient bounded by max(2,2^W), gives |C_r|+2<=2^(2W+14). A close nonalias
gap gives 2^(H-S-s-alpha*t)<=|R_r|x_r<=|C_r|+2. Hence

    s+alpha*t >= F := H-98W-782.                                  (E1)

An alias (R_r=0) has gap 0 or >=2 (L2322). By L8560, a canonical formal constant is an integer with total logarithmic prime valuation at most 42, on every cut. A shifted form +/-(x_k+1) has v2<=7 and v3<=9. If F/2>max(42,7+9*alpha),
the larger of s and alpha*t therefore belongs to an ordinary form. For that
form L2328 bounds the content by 6b_c+8 (binary) or 7b_c+32 (ternary, in
bits), with b_c<=max(1,W). Use excess precision J=min(H/2-56W-C,H/20), with an absolute C covering endpoint and fallback conventions. Use L2329's
device: condition on that ONE form's internal and endpoint blocks, after its
own largest gap, which has at least K/3 rows because the form has at most three active labels. L2326 then gives at most
4*64*2^(-J/6.4). There are at most O((W+1)^12) candidate vector pairs per
(H, arc), counted as in L2329. At W=floor(H/120), J>=H/30-O(1). Summing over
H>=b0 gives the claim. Fresh length is as in L2327: H<=1.7K+O(1) and J<=H/20.
QED

This sharpens L2327 from H/700 to H/120 for canonical pairs only. The
noncanonical (17,-81,64) family prevents transferring this canonical content proof to arbitrary bounded vectors; L2327 retains its own H/700 scope.

## Localized conditional H/20 bound

**Claim SR-S (author, conditional on L2324's qualified Evertse
specialization, ineffective onset).** For large K the expected number of close
single-arc canonical gaps with W<=floor(H/20), summed over H>=b0, is at most
C(b0+1)^12 2^(-b0/160).

Localization, with every constant retained (h replaced by H):

* (PC) holds on every arc; the regional arc is L<=16W+128 (L2327).
* Clearing: G=g1*g2<=2^(2W), with two-active triangles reduced to their pair
  and the fallback (1,-2,1) given g=1. There are at most 24 signed pure units.
* Height: log2 Q<=2W+1+(6+alpha)L+2V<=124W+974+2V, V=max_i(s_i+alpha*t_i).
* Amplitude floor (AM): every unit term has M*x_r>=2^(H-1-V-2W), because
  x_t/2<=P_(r,t)x_r and x_t>=2^H, even after every largest term is deleted.
* Constant (AC): |C|+2<=2^(2W+14), from the regional offset bound of L2327
  (climb: offset/multiplier geometric; descent: offset geometric). The
  whole affine constant is kept; zero leading subsums are deleted only from
  R, never from C. This keeps the 1/432 example and all 112 deleted-constant
  cases.
* Separation: for W<=aH, V<=beta*H, beta+4a<1 and mu=1-beta-4a, choose epsilon
  with epsilon(124a+2beta+974)<=mu/4. Then |R|x_r>=(c_eps/2)2^((2a+3mu/4)H),
  which exceeds 2^(2aH+14) for H>=H0(a,beta,eps). So no close gap.

At a=1/20, beta=3/4, a close gap forces V>3H/4. An exceptional form has
s_i+alpha*t_i<=max(42,7+9*alpha) and cannot carry this, so the carrier is ordinary. Its
content is at most (6W+14)+(7W+39)<=0.65H+53. With J=floor(H/25),
13W+53+2J<0.75H for H>2000. Hence s_i>6W+14+J or alpha*t_i>7W+39+J. Charge
that one form's one prime after its own largest gap (at least K/3 rows; J<=0.068K
fits): C*2^(-H/160). There are O((W+1)^12) pairs per (H, arc); sum over
H>=b0>=H0. QED.

The H=h case has the scope of L2329; SR-S extends it to every single-arc support at
every height. The amplitude-loss and 152-relation regressions enter only
through (AM) and (AC), which assume neither nondegeneracy nor a surviving
leading term.

## Actual clearing costs

For a three-height form of width w_i, g_i=2^d-1, where d divides two distinct
positive exponents at most w_i; hence d<=w_i/2. Pairs and fallbacks use
g_i=1. Put d_i=log2(g_i) and c=max(w_1-d_1,w_2-d_2). The fallback
coefficient two is absorbed in an absolute factor. With G=g_1*g_2, the
same at-most-24-term expansion and deletion as L2324 gives

    M*x_reference>=2^(H-1-V-d_1-d_2),
    d_1+d_2+c<=3W/2,                                    (G1)

where w_i<=W and V=max_i(s_i+alpha*t_i). Every surviving term has this
minimum amplitude, even if every originally largest term is deleted.
The complete original affine C is retained. At the peak, |C|+2 is at most
constant*2^c. On the valley arc, it is at most
constant*2^(H-h+W+c). This retains the nonshared-label deletion in the six-distinct-label example on the research page and
the earlier 1/432 regression.

## Wider conditional bands

The following wider bands are **author implications conditional on the
qualified L2324 S-unit specialization**, with ineffective onset:

1. One monotone region, or a peak cap: for any fixed a<2/3, the expected
   number of distinct close pairs in [H,H+W], W<=aH, summed over H>=b0,
   tends to zero.
2. Mixed low end: for fixed C0 and a<2/5, the same holds for
   h<=H<=C0*h and W<=a*h.
3. Mixed high end: for fixed theta>0 and a<2/3, the same holds for
   H>=theta*K and W<=aH.

A peak cap means a forward support arc through the peak of O(W+1) rows.
A bottom-valley arc belongs to item 2, not the nonwrapping geometry of 1.

Proof: in item 1 the projective exponent diameter, after common scaling,
is O(W+1), even if the peak reference is far away. Thus log2 Q<=C1(W+1)+2V.
In item 3 the diameter is O(K+W+1)=O(H+1). The peak bound of L8563, G1, and the qualified
S-unit inequality exclude close nonaliases eventually if V<=beta H and

    beta+3a/2<1.

Choose beta>0, then epsilon small enough to pay the height loss. Only
leading zero subsums are removed; the whole C stays in the comparison.

In item 2 the valley arc has O(H-h+W+1)=O(h+1) rows. Its additional
constant factor changes the sufficient condition to

    V<=beta*h,       beta+5a/2<1.

Thus closeness forces V>beta*H, or beta*h. One selected form and prime
exceeds r=floor(beta*H/10), or floor(beta*h/10). These r fit below K/4,
using H<=1.7K+O(1); CT's logarithmic-width onset holds eventually because
w_i=O(H), or O(h). Apply CB or CT, never their product. At each H there
are O((W+1)^12) recipes in deterministic label windows; item 2 adds only
O(h) possible H. The exponential tails make the sums tend to zero.

They do not cover h<<H<<K
uniformly: fixed C0 and fixed theta leave that transition. Item 1 covers
many formerly wide pairs but not arbitrary W/H. All-height all-width
canonical avoidance remains open.

## Verification and limits

This is an author-recorded argument. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] validate their declared finite domains only. No finite pass proves the probability limits, the external premises, or L526.
