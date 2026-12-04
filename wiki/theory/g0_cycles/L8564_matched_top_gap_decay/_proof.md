---
name: theory/g0_cycles/L8564_matched_top_gap_decay/_proof
desc: "Elementary all-width control for matched highest-label cancellations with equal actual units."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# theory/g0_cycles/L8564_matched_top_gap_decay/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies its stated input]].

**Proved, elementary, author; no S-unit or LF3 premise.** Consider two
canonical forms with one common highest label z of height J=H+w. Their
other labels are a,c and b,e, with

    h_a=h_b=H, h_c=h_e=H+d, 0<d<w,

and all four lower labels distinct and in one monotone PS region. Orient
both vectors to give their common highest coefficient the same sign and
suppose their actual signed normalizing units agree, u_1=u_2=u. Put
V=-log2|u|. For H>=100000, a distinct close gap necessarily satisfies

    V > J-100001.                                      (MT)

The large explicit constants are only a convenient uniform choice.
Consequently the expected number of this entire matched-top close class,
over every width, tends to zero under L8561. A bound
C*sum_(J>=b0) (J+1)^6*2^(-J/8000) applies after enlarging the starting
threshold and the absolute constant.

Here is the complete argument. Let g=2^gcd(w,d)-1<2^d. The high terms cancel
as actual states, including their constants. Write

    Delta_l=x_a-x_b, Delta_m=x_c-x_e,
    F=Delta_l-2^d*Delta_m, G=Delta_m-Delta_l.

The whole expression is exactly

    Z=(u/g)*(2^(w-d)*F+G).                              (MT1)

On the arc through the four lower labels, the leading coefficient of F
is nonzero. All its coefficients are signed powers of two, and the first
temporal label gives the unique minimum ternary valuation. This argument
rules out every nonempty leading zero subsum of F as well. It does not
remove its affine constant.

Two different same-height labels in one monotone region lie within 128
rows. Their exponent sum is at most 768. Their homogeneous multiplier is
not one, since 3^q!=2^S for q>0, so |P-1|>=2^(-768). The forward affine
offset is at most 128 on a climb with same-height endpoints, and at most
one on descent. Therefore, for height U>=800,

    2^(U-770) <= |x_i-x_j| <= 2^(U+1).                 (MT2)

The four lower labels lie in an arc of length at most 16d+128, with exponent
sum S<=96d+768. Relative to its first label, the nonzero leading coefficient
of F is in 2^(-S)Z and its whole constant is bounded by 2^(2d+10).
Also |G|<=2^(H+d+2). Three cases give a uniform bound.

1. If d>=400 and w>=774, MT2 gives
   |F|>=2^(H+2d-771). The first term in MT1 dominates G by at least a
   factor two. Since g<2^d,

       |Z| >= 2^(J-V-772).

2. If d<=399 and w>=S+2d+5, H>=100000 makes
   |F|>=2^(H-S-1). The first term again dominates G, giving

       |Z| >= 2^(J-V-(S+2d+2)),   S+2d+2<=39872.

3. In the remaining cases, either d>=400 and w<774, or d<=399 and
   w<S+2d+5. Thus respectively S<=74880,w<=773, or S<=39072,w<=39874.
   After the common top term cancels, the remaining coefficients of the
   original difference are integers bounded by 2^w; the factor g has
   already divided them. If its leading coefficient vanishes, L2322's
   actual-normalized alias rule gives Z=0 or |Z|>=2. Otherwise its
   unnormalized leading magnitude is at least 2^(-S), and the full
   constant is at most 2^(w+d+10). The chosen H makes
   H>=S+w+d+12, and therefore

       |Z| >= 2^(J-V-(S+w+1)),   S+w+1<100000.

Every nonalias close case consequently has |Z|>=2^(J-V-100000), proving
MT. For large J, this forces V>J/2. One of s,t exceeds J/20; CB or CT,
not their product, gives the probability estimate. No branch equality is
conditioned on in applying those tails.

The first tests check MT1 exactly on the four optimal-loss examples of L8566, the
actual common divisor, the common branch, and the unique ternary minimum.
Their H=17 is below MT's deliberately conservative analytic threshold; they
test the identities and the mechanism, not that threshold. The proof above
is what supplies the uniform high-H statement.

The hypotheses matter. If the lower labels straddle the two regions, small d
need not give a short arc; the proof meets M again. Unequal normalizers or
different lower height patterns need another decomposition. No assertion
about all shared-top cancellations is made.

## Verification and limits

This is an author-recorded argument. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] validate their declared finite domains only. No finite pass proves the probability limits, the external premises, or L526.
