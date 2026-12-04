---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/selection
desc: "Positive-height localization, common-context bounds, exact failures and surviving nonlocal selection."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T12:56:57Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/selection

***

Let alpha=log_2 3, Lambda=A log 2-K log 3>0, delta=Lambda/log 2,
and S_j=j alpha-E_j. At the actual minimum m of the complete source,

    x_j=2^S_j(m+sigma_j),
    sigma_j=(1/3)sum_(l<j)2^(-S_l),
    Lambda=sum_i log(1+1/(3x_i))<K/(3m).

A positive backward prefix at a minimum has 2^E>3^h. At any
strict backward-record cut r, heights h_j=S_j-S_r lie above -delta;
the true minimum's height lies in (-delta,0), or is the cut itself.
Accounting for one possible wrap gives

    x_j<2^(h_j+delta)(K/(3Lambda)+K2^delta/3).     (B-cap)

A record need not be the true minimum. If two distinct rotations have
common backward context lambda, and first forward mismatch e<f after
common exponent sum E, then

    phi=E+e=v_2(x_a-x_b),  3^lambda divides D(x_a-x_b).

Primitivity makes the difference nonzero: equal source values force
the same future exact exponents. An ordinary source would consequently
satisfy 2^phi 3^lambda<=|x_a-x_b|<max(x_a,x_b). The B-cap can
contradict this, but does not do so for every word.

[[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 supplies literal division for more general forms]].
The exact Sigma interval and locally certified germ obstruction are
proved with [[theory/models_computation/L9681_signed_pair_germ_counterexamples/_index|L9681 the complete signed-pair counterexamples]].
The global minimum interval is formed from all low heights, with an
exact bound for the omitted tail. The final affine endpoint comparison
uses the actual forward or backward row for every selected coordinate.
It is not an independent choice of binary and ternary residues.

## Failure points and repairs

A common-context divided difference is odd but need not be a ternary
unit. For w=(1,1,3), x=(19,31,49)/5 and
(x_0-x_1)/4=-3/5. The false unit assertion is unnecessary:
oddness and distinctness give the required nonvanishing.
Likewise x_0+x_1-x_2=1/5 is an odd image outside the balanced
lattice (2/5)Z. The direct odd compiler avoids that parity error.
Fixing 28 forward and twelve backward integer letters only certifies
a radius-twelve germ, not a radius-twenty-four one. The retained germ
inputs are checked at every claimed offset.

The two words in `evidence/assets/small_germs.json` have length 306,
weight 485, anchors 2287 and 14495, and genuine radius-24 minimum
germs inside their exact intervals. Exhausting all rotation pairs
shows that even the stronger propagated rational record cap
U=K2^A/(3D) gives no common-context contradiction. The nonlocal
forms (x_39-x_73)/(2^9 3^6) and (x_68-x_92)/2^15 respectively
repair them by strict affine endpoint bounds. These examples block
a local-germ plus common-context cover, not arbitrary native pairs.
The propagated U cap is indeed below the displayed B-cap: put
R=2^A/3^K>1. Since log R<R-1, R K/(3 log R)>U, while
sigma_j<KR/3<KR^2/3. Multiplying by 2^S_j gives the comparison.
The complete 15601-letter counterexamples in L9681 also defeat
both signs of every native pair, and need nonlocal odd triples.

For the fixed source of length 971 at
`sparse_residuals/evidence/assets/mountain_word.json`,
(x_3+x_970-x_7)/3^5 has endpoint bound below 0.726809 and
literal even mass 17274, height 6474 and support eight.
For the fixed length-41 source in `sparse_residuals/evidence/assets/local_word.json`,
(x_13+x_18-x_34)/3^9 has endpoint bound below 0.007706 and
even mass 210248, height 110232 and support eight. These are
finite class certificates, not a uniform form-selection theorem.

For the unchanged length-190537 word in
`guarded_transfer/mixed_fibres/evidence/assets/complete_word.json`,
actual binary division gives

    (x_36-x_40)/2^49
      =-1485075583281919 x_36+1485075583281919 x_40
       +300778601141846 x_69-150389300570923 x_73.

The image is nonzero and below one in magnitude. Mass is
3421319068276607, height 1485075583281919 and support four.
The pair (84,504) has exact level 91 and a four-coordinate compiler
of mass 115245844848961896902592577999. Its absolute image is
also below one. The checker streams the source, retaining only
needed numerators. These positive witnesses do not justify a negative
or extremal claim from any capped context scan.

## Post-mortem and exact scope

Common-context transport preserves a balanced zero only while the
supported positions have the same following exponents. At a mismatch
there is no such preservation theorem. In particular, consider the
complete primitive word and its original source

    w=(1,1,1,2,3), D=13, rho=(227,347,527,797,601).
    v=(11,1,-14,17,-15), Sv=(-15,11,1,-14,17).

Here S shifts coefficient positions forward cyclically. Both coefficient
sums are zero, v dot rho=0, and Sv dot rho=-2. Both vectors have mass
58, height 17 and support five. Thus mismatch transport can take an
exact zero to the literal strict even residual -2/13. This is a rational
source counterexample to a transport prohibition, not a positive integer
cycle. It does not contradict preservation along a common context.

One useful exact replacement keeps the actual recurrence rows
R_i=2^e_i E_(i+1)-3E_i, each with image one. If sum c_i=0, then
V=sum c_i R_i has image zero and even coefficient sum, and

    (SV) dot x=sum c_i H_i,
    H_i=(2^e_i-2^e_(i+1))x_(i+2).

Its original and shifted coefficient masses are at most
sum |c_i|(3+2^e_i). The displayed counterexample is obtained from
c=(-1,-1,4,-3,1). These identities are author-recorded; the
[evidence record](evidence/_index.md) retains their exact counterfixture.
They prove no universal strict band or ordinary-source exclusion.
An exact decoder that characterizes the integral-source zero set also
supplies no impossibility theorem for further source-dependent selection.
No barrier for the whole residual framework follows from that equivalence.

The same mechanism repairs the unchanged 15601-letter source whose
predivision mass-three obstruction is retained in L9682. With its
minimum at index 160, one actual source-row combination V has image
zero, coefficient sum six and mass 288. Its shifted image divided by
two has the affine expression

    Phi(m)=(65m-4665007)/509607936.

On the full Sigma interval, 0<Phi(m)<3593/1000000. The actual
binary compiler gives a literal odd vector, and U-Phi has even
coefficient sum, mass 210, height 34 and support eighteen. Its
image is strictly between zero and two. All original row coefficients
and the literal vector are retained in `evidence/assets/mismatch_flux.json`
and replayed by the [evidence entry point](evidence/_index.md).
This is a finite certificate on one rational source. It supplies no
selection theorem for a hypothetical ordinary nonterminal cycle.

Fixed-germ covers fail even when all signed native pairs are included.
Predivision mass three fails on another complete source. Neither
failure excludes growing nonlocal mass, source-coupled affine forms,
or windows whose radius depends on the word. Successful repairs use
actual recurrence rows outside the failed window and retain literal
costs. [[theory/models_computation/L9682_native_mass_three_barrier/_index|L9682 makes the exact-zero subtraction visible in the first mass-four repair]].
A larger atom count or positive collision mass does not force its
strict excess; that is the missing universal input.

The narrow-strip count of L9680 applies to an entire nonwrapping
walk. Sparse visits do not bound the language of intervening excursions.
The small-germ examples leave the width-5/4 strip, so a fixed-width
assumption cannot cover the rational-source test domain.
No ordinary-source width bound has been proved here.

The native 3x-1 cycles through 5 and 17, native 5x+1 cycles through
13 and 17, and terminal repetitions all retain nonempty exact-zero
fibres and no nonzero strict even gap. Their odd normalized forms
remain integers. Dilute one-block words are calibrated separately;
the finite range K=2,...,120 has a strict subunit native quotient.
The whole-source positivity and one ordinary integer orbit, not a
family of independently chosen words or a density estimate, must
supply the still-open forcing step.
