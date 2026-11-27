---
name: research/g0_cycles/nonaffine_words/literal_returns/word_inverse/weighted_controls
desc: "Complete capped prime-cancelling weights, a genuine cap failure, and exact controls of unrestricted inverse reachability."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/nonaffine_words/literal_returns/word_inverse/weighted_controls

***

All results here are author-recorded. They retain the original rank
(primitive odd period, odd maximum), actual transient, literal forcing,
complete conductor and source inverse. The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/_index|ordinary supplier]] is open.

## Complete K-state prime cancellation

For w=(1^12,2,3,7), write X_i=N_i/b, b=13p, p=186793. For a pair i<j
and q=3^h, cancellation of p in the weighted seed is exactly

    c*(N_i-N_j)+q*N_j=0 modulo p.

Every pair difference is invertible modulo p. Enumerate every lift with
0<c<q and 3 not dividing c, not just the least positive residue. After
cancellation, any periodic target has denominator dividing 13. Every
nonconstant such cycle has odd period at least five: at denominator 13,
the order condition is A=4K modulo 12 and the positive product bound gives
A<=4K, with equality forcing the constant 1/13. The remaining small
possibilities are checked exactly. Ordinary nontrivial cycles have A<2K,
whose words with K<=4 are checked separately.

Consequently the [[theory/g0_cycles/L2803_multiplier_power_returns/_index|denominator-depth
bound]] for t+ell<=15 sharpens here to h<=v_3(N_i-N_j)+10. The valuations
range from zero to thirteen, so the largest h is 23. Exact states can be
written n/(13*3^r); their next numerator is oddpart(n+13*3^(r-1)) when
r>0, or oddpart(3n+13) when r=0. Only powers of three are reduced in this
coordinate representation.

| Outcome | Reduced parameter choices |
| --- | ---: |
| Leaves source maximum | 707394 |
| Exceeds 15 visited states | 325873 |
| Trivial return | 88642 |
| Accepted | 12084 |

The 1133993 choices give exactly the seven denominator-13 five-cycles,
whose maxima are (557,653,665,761,797,905,1121)/13. These counts are
parameter choices, not distinct seeds. Each retained target is separately
reconstructed with fractions and the complete source inverse. Changing
its weight by one destroys p-cancellation.

This is completeness only for this source, prime cancellation, maximum
and state cap. It is not a complete description of lower-rank targets.

## The cap omits a legitimate target

The entire bounded denominator-13 graph has 5857 vertices n/13, with n
positive odd and n<=floor(13*max(X))=11714. Its cycles are the constants
1/13 and 1, the seven five-cycles, and a primitive 15-cycle through 275/13
with maximum 1853/13. This last cycle pays a same-K maximum decrease.

The [[theory/g0_cycles/L2807_relaxed_return_cap/_index|explicit cap
counterexample]] proves that no source-pair weight lies directly on that
15-cycle, but an inverse search reaches it with three transient states.
The source-bounded layers have 15,66,237,775 new states, with the first
accepted weight at depth three. The seed 92857/117 has transient exponents
(5,2,3), 18 actual visited states and a full source inverse. A second
weighted step from this tail gives primitive period five. The proof keeps
all exact rows and both original-rank comparisons.

This refutes complete target coverage by the state cap. It does not refute
existence of a useful capped output: the seven five-cycles already supply
such outputs on this rational control.

## Unrestricted inverse range and the unit boundary

The [[theory/g0_cycles/L2805_weighted_inverse_range/_index|exact range
theorem]] writes y-x=2^u*m^v*gamma and g=gcd(abs(d),gamma). A strict
multiplier-power mean reaches a supplied positive odd integer Y through
a positive finite transient exactly when Y modulo g lies in the orbit
<2,m>*(x modulo g). For unit forcing the condition is vacuous. The proof
uses finite affine permutations, a literal binary prefix and real inverse
contractions; it does not require periodic source closure.

The criterion is substantive for changed forcing. Under 3x+5 the whole
source (19,31,49) is literal. Every weight of its pair 19,49 is 4 modulo 5,
and every odd edge multiplies this residue by a unit, so none can reach
the native fixed point 5. The pair 19,31 has gamma=1 and does reach it.
The nonunit-core pair 19,49 can also reach the smaller cycle through 23,
whose residue is in the same multiplicative orbit. Equal gcd is weaker
than orbit membership: modulo 23, <2,3>*1 excludes 5 though both are units.

| Inputs and supplied target | Verified outcome |
| --- | --- |
| Ordinary 5,53 to 1 | h=3, c=4 on 53, seed 109/9, two transient states. |
| Ordinary 17,27 to 1 | h=13, c=486481, seed 31968301/1594323; maximum 8191/3 exceeds 27. |
| 3x-1 pair 5,7 to 17 | Seed 433/81, five transient states, target period seven; rank increases. |
| 5x+1 pair 17,43 to 13 | h=9, eleven transient states, target maximum 83 exceeds 43. |
| Forcing-5 pair 23,29 to 19 | h=5, four transient states, same-period maximum increases to 49. |
| Forcing-5 pair 19,31 to 5 | h=4, three transient states, fixed tail. |
| Forcing-5 pair 19,49 to 23 | h=8, seven transient states, smaller nonconstant tail. |

For the native prime source, N_12-N_11=2*3^13*229 and gcd(229,b)=1.
The theorem therefore reaches every supplied native positive odd integer,
and every positive unit cycle of denominator dividing b. Exact tests use
this same pair with four target anchors:

| Unit-normalized target | h | Actual transient | Target kind |
| --- | ---: | ---: | --- |
| 275/13 | 137 | 126 | Same-K maximum descent to 1853/13. |
| 319/13 | 145 | 132 | Period-five descent with maximum 557/13. |
| 1/13 | 129 | 116 | Constant rational target, excluded by the nonconstant filter. |
| 1 | 130 | 117 | Full conductor cancellation to the excluded ordinary fixed point. |

These paths use initial inverse exponent 77 and exceed the source maximum
during their transients. They are tests of unrestricted reachability; the
shorter source-bounded witness has stronger excursion control. Twenty-four
specified paths are reconstructed in total, including self-tail paths on
all thirteen nonconstant retained sources. Negative unit controls use the
exact reflection U_(m,d)(-x)=-U_(m,-d)(x). The finite residue formula is
also checked on 438 parameter sets and 1446870 ordered residue relations.

The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/_index|evidence contract]] states the finite search brakes
and distinguishes the written universal proof from these checks. For ordinary
sources, the missing input is a nontrivial lower-rank target integer and its
word. Neither inverse reachability nor full rational conductor cancellation
to the fixed point supplies that input.
