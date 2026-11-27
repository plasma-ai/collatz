---
name: research/spine_potential/late_source_green/source_moments/failures
desc: "The surviving fixed-source estimate needs signed compensation; polynomial age and initial Holder pricing do not propagate it automatically."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:04:10Z
---

# research/spine_potential/late_source_green/source_moments/failures

***

Use the [[research/spine_potential/late_source_green/source_moments/_index|fixed-source moment sketch's notation]].
Its uniform estimate remains open. These failures identify specific missing
steps and do not refute the full fixed-v construction.

## Quantitative cost of decoupling

The [[theory/spine_potential/L10851_head_moment_decoupling/_index|existential HEAD condition equals PHEAD]],
a(z)<=C(z+1)^kappa for some kappa<3/4. A fixed q offers a moment tool,
but varying q does not lower that pointwise threshold. No necessity for
the complete Green sum follows. At the level of the available band norms,
choose in each band an atom z_H with minimum b weight and assign the
abstract value a(z_H)=2^H, zero elsewhere. The band budget gives
b(z_H)<=C2^(-7H/4), so sum b*a is finite, while PHEAD fails.
This array is not asserted to arise from actual Collatz heads.

## Signed ancestry and omitted originals

[[theory/spine_potential/L10852_original_band_adjoint_sign/_index|Whole original bands can contribute positively]]
to the signed incoming adjoint. The complete original pairing must sum
across bands before taking positive parts. For the declared diagnostic
original cutoff 2^25, the incoming sum is nonpositive on root bands
H=12,...,16 at every tested age, although some finite reset-depth
partitions are positive. These are floating finite-source observations.
They do not establish the sign of the infinite-source pairing or refute
a sign for complete Q^i w at one depth.

The explicit omitted-ancestry allowance is

```text
T_(H,N)=8*2^(sigma(H+1)-(sigma+3/4)N)/(1-2^(-(sigma+3/4))), H<N,
<b,d><=<b^(N),d>+T_(H,N)*max_(B_H)(d)_+.
```

It keeps known negative terms. Its maximum positive coefficient still
depends on the actual late head, and the finite sum has no proved uniform
negative margin. Directed finite certificates for selected bands are
possible in principle; none follows from floating output alone. Merely
letting the source cutoff grow does not fill the uniform gap.

## Sparse classes and moments

Deleting only O(H) original atoms cannot remove the binomial(H,2)
surviving class with H-2 odd inputs. Its image has total variation at
least 1-binomial(H,2)/2^j from uniform. The
[[theory/spine_potential/L10858_survivor_residue_support_barrier/_index|aggregate support obstruction]]
also defeats full next-window TV uniformity after sparse classes are
removed. This does not rule out integrating one particular multiplier
well. The required replacement is a weighted moment estimate including
unobserved parity bits and every sparse original source.

The homogeneous parity multiplier phi(r) is below one for 0<r<1 and
above one for r>1. Nevertheless the actual complete-band q=2 and q=3/2
moments expand at age 6 to 7 in the certified bands. At q=8 the moving
all-odd source defeats first-age contraction after every finite cutoff.
The [[theory/spine_potential/L10853_one_age_head_moment_nonexpansion/_index|exact scopes of these failures]]
do not refute HEAD_q, an unspecified larger low-moment cutoff, or a
two-window positive-defect budget.

## Original spike splitting

The optional split uses the ORIGINAL source condition
3^(2 v_3(m+1))>=m+1. Define w_bulk by the complementary condition,
b_bulk=sum_i Q^i w_bulk, and I_bulk=b_bulk-w_bulk. Every spike remains
in the complementary full law. The following diagnostics retain originals
m<2^25; all ratios are approximate and all omitted ancestry is absent.

| H | Maximum I/w | Maximum I_bulk/w | Maximizing bulk root |
| --- | --- | --- | --- |
| 12 | about 61.5989 | about 11.9864 | 8110 |
| 14 | about 1355.19 | about 34.7569 | 28408 |
| 16 | about 922.228 | about 46.9843 | 108973 |
| 18 | about 8877.00 | about 61.9741 | 319339 |
| 20 | about 2155.96 | about 146.538 | 1939459 |

They establish no exponent for complete I_bulk/w. In particular the
suggested lower barrier near 0.88 is only conditional on an infinite
spike family with bounded exit-size ratio, multiplier bounded below and
controlled exit valuation. Those hypotheses are not proved by finite
feeders. No unconditional refutation of a smaller exponent is recorded.

## Exact remaining signed law

For q=7/4 and r=49/80, the two-window defect is exactly

```text
V_(H,g+2)-(4/5)V_(H,g)
 = sum_(z in B_H,g<gamma(z)) w(z)*lambda_tau_g(z)^r
     [1_(g+2<gamma(z))
        (lambda_ell(x)(x)*lambda_ell(R(x))(R(x)))^r-4/5],
x=R^g(z).
```

The indicator requires both intermediate sampled endpoints to exceed
the SAME z/2. Re-entry never erases an earlier exit. Neither the current
state nor its residue class substitutes for the original z and w(z).
The first-window Holder argument applies to a complete original band;
its pushforward at a later age is not another such band.

The lower moment makes the odd-predecessor factor less than one, but the
[[theory/spine_potential/L10857_guarded_moment_profile_contraction/_index|exact 13/20 transfer controls]]
block propagating the scalar profile Cw. Their actual original heads
exit in one window, so they do not refute the killed joint-law estimate.
A repair must retain that extra threshold and ancestry structure, or
directly price the signed expression above.

With theta_g=(1+g/64)^2, the open requirement is the sum of theta_g
times the positive part of this WHOLE expression, bounded by
C W_H 2^(beta H) for beta<5/16. Its finite q=7/4 test has Q_H=0
on H=8,...,24. The largest diagnostic two-window ratio is about
0.5316559113 on that range (H=8, g=1), and about 0.3761530218 on
H=12,...,24 (H=12, g=3). Bands H=4,...,7 have positive costs and
remain in the finite core.

At the individual controls 27,31,63728127, full head lengths are 10,9,14.
Their polynomial singleton Q/w costs are about 28.79661,23.27974,256.44287.
These are not band-aggregated Q_H. The all-odd and ternary-spike families,
ordinary 13/20 guards, native-minus expanding head and positive cycle
tails remain explicit. The polynomial-age identity fixes boundary and
rate accounting, but the all-band signed arithmetic estimate is still
unproved and unrefuted.
