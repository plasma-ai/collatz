---
name: theory/g0_cycles/L8579_one_drop_ternary_localization/_proof
desc: "High ternary carriers reduce to a short wrap arc with large joint leading and constant content."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8579_one_drop_ternary_localization/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

There is a useful localization before trying to transfer the full ternary
tail. Let kappa=1+floor(log3(max(1,w))). Every nonzero original canonical
coefficient has ternary valuation at most kappa, by the elementary valuation
formula for 2^a-1. Cut the support after its own largest circular gap, leaving
an arc f<j<l of length L<=2K/3 and a fresh complementary gap of at least K/3.
Use r>=2^24(kappa+1), r<=k, and large K, so r<K/8.

The following reductions are proved at author level. If j-f>kappa, the first
term is the unique minimum ternary term in the forward leading coefficient.
That coefficient has valuation <=kappa. Fix the support arc and pay a fresh
past cylinder in the large complementary gap. The unbounded closing row, if
present there, costs only one ternary digit. If j-f<=kappa but L>=r/8192,
the final internal gap has at least r/16384 rows. Fix the first pair and
choose fresh complete blocks just before l. The residues of x_f,x_j modulo
3^r are pinned by their fixed past: a change in these blocks reaches them
only after the complementary gap of at least K/3>r. The last coefficient
has valuation <=kappa, so the high-valuation event forces a residue of x_l
and is paid by that internal past cylinder. The same block count as UB
gives an exponential bound with a deliberately weak absolute rate.

If L<r/8192 and the arc avoids the closing row, w<=2L+1 and LT3 applies.
For two active labels the same reasoning uses their unit coefficients; for
the equal-height fallback the bounded-arc alternatives suffice. Thus an
unpaid three-active case must have a short circular support arc through the
closing row and j-f<=kappa. If its forward leading content is <r/2, the
complementary past cylinder still pays it. Otherwise T high forces the whole
affine constant to have content at least r/2 as well. The missing input is
therefore JOINT ternary content in this short wrap arc, after the actual
primitive division, not a general absence of fresh choices.

**Open input ST.** Bound that joint content by C(L+log(K+2)), uniformly in
the closing exponent, or classify exceptional factors and charge their actual
probabilities. Such a bound would allow the short-arc threshold to be chosen
small enough and complete the UOD ternary tail. It is not proved here.

A concrete repair retains the closing exponent as an algebraic parameter.
Put Q=2^k. On a short wrap arc every pre-drop state is affine in a reference
X, and every post-drop state has the form (P X+B)/Q+A. The annular weights
are powers of two before the drop, and Q times powers of two after it, after
an innocuous common scaling. Their exponent offsets are O(L), since the
actual drop in floor height is k+O(1). The coefficient vector is linear in Q.
Consequently the FULL affine expression satisfies

    Q T_raw = R(Q) X+C(Q),

where R,C have degree at most two and coefficient heights O(L). First remove
the polynomial common content of the original coefficient vector; equal-height
presentations otherwise introduce spurious factors Q-2^a that the primitive
pair never has. The remaining actual scalar normalization is also retained.

If the resulting two polynomials are coprime after powers of Q are removed,
a Bezout/resultant identity bounds their joint ternary valuation by O(L).
Powers of Q are units at three. A weaker factor classification allowing
Q-epsilon*2^a, epsilon in {1,-1}, would still be useful: their valuations are bounded
by O(L+log(K+2)) through the same elementary binomial formula. The realized-root classification remains open.

**First test, passed at its exact finite scope.** The script
evidence/util/wrap_polynomials.py examines every crossing triple among the last
24 and first 24 labels of UOD seeds 1 and 2472 at K=15601. It checks the
whole affine identity at the actual Q exactly, including C, then removes
formal coefficient content before taking the polynomial gcd. There are
13248 crossing triples in each source. For seed 1 the resulting gcd is
constant in 11712 cases and Q in 1536; for seed 2472 the counts are 11736
and 1512. There is no other common factor in this test. Before coefficient
content removal there are many factors Q-2^a, including a=1,...,8 and a=-1;
they come from pair-reduced presentations and cannot be mistaken for a
high-content obstruction to the actual primitive member.

The two-polynomial formulation retains a precise open realized-root problem. The finite sample is not a common-factor theorem. The next proof must
cover every exponent word in both short arcs, every realized height recipe,
the actual primitive divisor, and constant/zero forms. It must not replace
the two polynomials by the leading polynomial alone.
