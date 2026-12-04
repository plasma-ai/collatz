---
name: theory/g0_cycles/L2329_canonical_bottom_band_decay/_proof
desc: "Conditional close-gap decay for original canonical forms through the bottom h/20 band."
tags: []
sources: []
created: "2026-10-27T20:10:00Z"
updated: 2026-10-27T20:15:13Z
---

# theory/g0_cycles/L2329_canonical_bottom_band_decay/_proof

***

Use the literal-source, normalization and canonical-form conventions of [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317]] and [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322]]. The denominator D is positive and prime to six; all coefficients are the actual primitive integer coefficients, with inactive labels removed. Put alpha=log2(3), s=v2(D*T), t=v3(D*T), and N(T)=strip23(D*T)/D. The PS law has independent climb permutations of (1,1,1,3), independent descent blocks (2,4)/(4,2), and the bounded deterministic closing piece. No observed height or valuation is conditioned on when applying the product law.

 Along
the PS upper-convergent laws, let b0 be a deterministic lower height for
xmin as in [[theory/g0_cycles/L2327_narrow_band_gap_tails/_index|L2327]]. The expected number of distinct close ORIGINAL
CANONICAL vector pairs whose active heights lie in

    [h,h+floor(h/20)],       h=floor(log2 xmin),

tends to zero. More precisely it is at most

    C*(b0+1)^12 * 2^(-b0/160)

for sufficiently large periods. The onset is ineffective because the
[[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_index|L2324]] input is ineffective. This does not cover original bounded
extensions in that wider band, or all-height canonical pairs.

Proof. First take deterministic W<=b0/20. [[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_index|L2324]] with a=1/20 and beta=3/4
applies because beta+4a=19/20<1. Thus, eventually, a distinct close
canonical gap forces

    max_i(s_i+alpha*t_i) > (3/4)h >= (3/4)b0.

The actual canonical coefficient bound gives b<=W+1. [[theory/g0_cycles/L2328_canonical_content_alternative/_index|The content alternative and shift bound]] show that
neither a formal integer constant nor a collapsed x+1 form can supply
this cost for large b0. In the ordinary case, the two content bounds sum
to at most

    (6b+8)+(7b+32) <= 13W+53.

Choose J=floor(b0/25). Since

    13W+53+2J <= (73/100)b0+53 < (3/4)b0

for sufficiently large b0, one of the two forms must satisfy

    s_i>6b+8+J,       or       alpha*t_i>7b+32+J.

For that ONE form choose the cut following its own largest circular gap.
There are at most three active labels, so that gap has at least K/3 rows.
Condition only on this form's intervening blocks and endpoint blocks.
Do NOT condition on all the other form's blocks: that could consume its
fresh endpoint cylinder. The coefficient and residue target are now fixed,
and [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326]] requires at least J fresh binary bits or J/alpha ternary digits.
The constant-dominated cases cannot meet the chosen threshold.

The needed precision fits: b0<=h<=E+4<1.6K+O(1), hence J<=0.064K+O(1),
well below the K/3-row gap, even after discarding endpoint and closing
blocks. Each row contributes at least one parity bit. The same argument
works separately for the other prime. No product of prime probabilities
or independence between the two forms is used. The four-event union gives

    Pr(a specified realized canonical pair is close)
       <= C_a' * 2^(-J/(4alpha)) <= C_a'' * 2^(-b0/160).

This bound is obtained context by context. In a context where the actual
canonical realization is impossible, its event is empty. In an exceptional
context of [[theory/g0_cycles/L2328_canonical_content_alternative/_index|the content alternative]], either the shift bound or the integer-constant bound rules out the high cost.
Only in the ordinary context is realization dropped to apply the fresh
cylinder bound. This preserves the canonical hypothesis rather than
silently extending PC to the control vector of [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/interfaces|the arbitrary-vector counterfamily]].

All possible active labels of the bottom band lie in the deterministic
valley arc of length L=16W+64, even if this bound covers the circle. Enumerate
three labels, their relative heights in {0,...,W}, and their at most six
mantissa orders. This gives at most 6L^3(W+1)^3 candidates, with at most
L^2 additional primitive-pair vectors after dropping inactive presentation
labels. Two vectors therefore cost O((W+1)^12), not exponential coefficient
entropy and not a factor K. Their first moments may be summed regardless
of dependence. This proves the bound for deterministic W. The uniform
b0<=h<=b0+7 enlarges W by at most a constant for the stated realized band;
that changes only constants and the eventual cutoff. No effective onset
is inferred.



The source premise remains exactly the qualified one in [[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_index|L2324]]: the relative rational S-unit specialization, its projective-height interpretation and the removal of zero subsums are not independently verified here. The proof is a conditional implication, with no effective onset. The finite checks in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/_index|the exact finite replay]] exercise its algebraic content and exceptional cases; they do not verify that external premise or a probability limit.

The h/100 compact bottom-band class is included, but the h/8 band, wider compact supports, all-height mixed supports and bounded extensions at h/20 remain separate. The combined rational strict-or-close supplier and L526 are open. Integrality is used only in the earlier integer-norm obstruction and in the formal-constant alternative. The PS law, not an integer orbit, is the object of this probability bound.
