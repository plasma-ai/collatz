---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/long_words
desc: "Elementary mixed-word bounds feed a conditional effective exclusion of every long up word."
tags: []
sources: []
created: 2026-10-29T03:06:16Z
updated: 2026-10-29T03:49:08Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/long_words

***

Standing: author elementary reduction followed by a conditional logarithmic-form
exclusion. The external source interface remains claims-checked, proofs-unread.

Write f=e_H, e=e_L, N=3^r-2^F for the up case. RIG is

    N 3^j (2^e-1)=(2^f-1)(2^d-1),
    e|d, f|m, j>=0.

The down case has r<=46 by DENS/HW. Their raw inequalities give r<=47;
at r=47, F congruent r modulo 2 and F<=1.5r+3 force F<=73, while
HW gives F>47log2(3)-1.01>73.48. For r>=201 the up case has
F>=r, F<=1.5r+3, f<=m<r alpha-F+1.01<r. The proper-divisor bound in
the mixed-word reduction gives 2^(d/2)<=9fdN. It implies d<4r: at d=4r the reverse strict
inequality follows from (4/3)^r>36r^2, and the relevant ratios increase
thereafter. The t=d/e=1 case is already impossible because N>2^f-1.

Expansion modulo 2^min(e,f,F) gives
3^(r+j)==-1. For every positive integer t, v2(3^t+1)<=2, so e<=2 or
f<=2. Keeping this distinction prevents a wrong unrestricted LTE shortcut.

If e<=2, absorb 2^e-1 into the power of three, writing
N 3^J=(2^f-1)(2^d-1). Here
J<=log3(9fd)<r. Size gives d>F-2.01>f, and F>f. Reducing modulo 2^f
therefore gives 3^(r+J)==1. LTE gives

    f<=2+log2(r+J)<3+log2 r.

If f<=2, divide its power of three to get N3^J=Q(d,e), with J>=0 and
J<=log3(3d)<r. Reducing modulo 2^min(e,F) gives 3^(r+J)==1 again.
Since F>=r>3+log2 r, this forces e<F and e<3+log2 r.

Thus every r>=201 solution would obey

    min(e,f)<=2, max(e,f)<3+log2 r, d<4r, j<=log3(9fd)<r.

The necessary initial inequalities were checked exactly at r=201 and their
displayed ratios are monotone beyond it. The full exact RIG enumeration
through r=200 checked 5450 (r,F) shapes and returned the same 45 finite
parameter tuples in eight shapes; the r=1,d=e family is separately
unbounded and is not represented by only the enumerator's finite d range.

## Conditional long-word exclusion

[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_index|L11482]] applies to the displayed bounds and excludes every r>=201
solution, conditional on its explicit degree-one real additive logarithmic-form
premise from Matveev Corollary 2.3. Its proof retains n=r+j: first r<10^20,
then n<2*10^20, then exact rational intervals give r<1200. The entire
remaining congruence box is excluded by exact integer arithmetic.

The computation uses no floating-point certificate
or retained search output as an input. The arithmetic closes RF under that
source premise. It does not prove the source theorem, the other supplier
interfaces, or an integer-cycle exclusion.

[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_proof|The complete conditional argument]]
and [[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence/_index|its exact certificate]]
state the constants, coefficient ranges and finite obligations. Together with
the finite short-word and resonant exclusions, this pays the genuine two-cluster
H/L class under the complete actual-content, source, separation, quietness and
closeness hypotheses in [the reduction](reductions.md). Other support patterns,
falling-back presentations, aligned forms, one-law assembly and the integral
full-return supplier remain separate gaps.
