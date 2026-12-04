---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/cancellation_failures
desc: "Six-label leading deletion, large full content, response ceilings and the exact scope of failed repairs."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/cancellation_failures

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies its stated input]], [[theory/g0_cycles/L8562_whole_response_small_ball/_index|L8562 supplies its stated input]].

### Shared top labels do not classify leading deletion

On K=15601,E=24727,input 1 take the original canonical forms

    T1=-x22+3*x40-2*x43,       branch (9,3),
    T2=5*x6-21*x34+16*x50,     branch (3,9).

All six labels are distinct. Their norm gap has absolute value about
0.6252912422, minimum active height 18 and active width 6. An exact five-unit
zero subsum removes a largest term, leaving amplitude ratio 8/27. The
removed group's affine constant is -16177/15116544. Thus the proposed
classification by shared top labels and equal normalized top coefficients
is false. This is not a refutation of every quantitative amplitude bound.
The 34 selected nearest pairs in the declared three-window finite scan happen to have theta=1;
that selection cannot erase a genuine degeneracy.

**A partial repair is proved.** If both forms have identical coefficients on
two shared labels, equal normalizing units, and equal remaining coefficient c,
their difference is u*c*(x_i-x_j). A nonzero close gap has strict stripped
norm. Since N(u)=1 and N(c)>=1, it forces an ordinary strict pair. This
cancellation cannot survive on a strict-original-free source. The displayed
six-label example is outside those hypotheses. A reduction of every deleted
group to a legal original strict certificate, with its constant kept, is open.

### Full affine content is not deterministically logarithmic

Let full binary content be min(v2(R2),v2(C2)), and similarly at three with
C3. Finite tests show large leading/full differences. But the proposed test
bound 4*ceil(log2 b)+10 for full binary content is false even canonically.

Replace every climb block of the input-1 K=15601 word by 1113, retaining
descent and closing. At m=95,377,754, the labels 0,4m,8m have successive
height gaps d=32,128,256, with actual canonical vector

    (1,-(2^d+1),2^d).

Width is 2d, coefficient parameter b=d+1, and both binary leading and full
content equal d. The last two refute the explicit logarithmic test bound.
These are rare constant-climb contexts, not counterexamples to probabilistic
tails. CB repairs the obstruction by charging the middle-to-last future
cylinder. Its exact 64-completion test gives counts 16,4,1 at 6,12,18 bits.
CT supplies the analogous past layout. No linear content penalty is paid in
L8567's probability assembly.

### Response limits are not a universal impossibility result

VR's exact response is

    Delta Z=Delta beta_j*(rho R_before+R_after)
             /((1-rho)Pblock_(j+1)).

VR2 bounds far-window responses on a close event by O(2^(2W)), leaving
O(W+1) potentially large responses. Thus unused long-valley entropy alone
does not give an H-scale lower amplitude. An exp(-cW) estimate could still
be useful when W grows. In the selected low mixed gaps, every support-free
response is below one. A width-scale lower-response-or-nonlocal-certificate alternative is open and must include the six-label deletion and stable cylinders. L8565 refutes the version confined to the gap support. VR2's upper bound proves no such dichotomy.

## Complete closure and the response ceiling

Put
sigma_t=O_(0,t)/P_(0,t), so x_t=P_(0,t)(x0+sigma_t). Let x be the first support
row, eta=sigma_x/(x0+sigma_x), and E'=sum_t w_t P_(0,t)(sigma_t-sigma_x).
Then exactly

    R_0*x0 = (1-eta)*(Z-E'),   |E'| <= C*sum_t|w_t|*2^W.

The bound uses only geometric offset sums forward from x: the climb
(offset/multiplier geometric) and the descent (offset geometric, multiplier
below one), both through the peak. It holds for every support with active
heights in [H,H+W], single-arc or two-window. Consequently every block
response is at most C(|Z|+sum|w_t|2^W). Responses decay like (64/81)^j into
the climb valley, like (9/64)^j into the descent valley, and like
2^(H-height) into the peak. **On a close gap every response is at most C*2^(2W),
and only O(W+1) blocks have response >=8.** This supplies at most O(W+1) large coins for a dissociated real small-ball argument. It does not exclude width-scale decay or a different arithmetic repair. It explains the 8076-cut result (every tested middle response below
four). It is consistent with L2323's stable cylinders, whose conditional
close-gap probability is one.

## Precise scope of the other failures

[[theory/g0_cycles/L8566_logarithmic_survival_loss/_index|L8566]] refutes ell<=4log2 K for all pairs; a bound restricted to actual close pairs remains unknown. [[theory/g0_cycles/L8565_support_local_gap_certificate/_index|L8565]] refutes a support-local strict certificate; it explicitly retains a strict pair outside that support. The finite canonical content witnesses refute the displayed finite logarithmic bound, not an unquantified asymptotic claim. Overlapping prime-tail probabilities are never multiplied.
