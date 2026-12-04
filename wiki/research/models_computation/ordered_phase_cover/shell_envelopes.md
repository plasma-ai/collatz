---
name: research/models_computation/ordered_phase_cover/shell_envelopes
desc: An open native shell envelope with an explicit conditional consumer, exact induction failures, and common-height and larger-alphabet tests.
tags: []
sources: []
created: 2026-10-29T14:25:53Z
updated: 2026-10-29T14:25:53Z
---

# research/models_computation/ordered_phase_cover/shell_envelopes

***

## The missing native estimate

The [[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]]
keeps one positive odd integer vector at original unit input, its full
D=2^A-3^r and every cyclic numerator. In the band X<=3h+1,
[[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_index|the positive CRT majorant]]
gives r<=|J(r,A)|<=E<=U. Its uniform bound remains open.

H8 uses exactly those common classes c=(q,s_0), native cubes F_c,G_c
and original phase interval [h_lo,B], B=3h_hi+1. Put W=B-h_lo,
Q=Q2 Q3, where Q2=2^M and Q3=3^n are the first powers above B,
and P_c=|F_c||G_c|. At T_j=min(Q,2^j W), let N_c,j count the
class's CRT pairs at doubled circular distance at most T_j from
h_lo+B. For every remaining band cell, every class and every shell,
the proposed sufficient estimate is

    N_c,j <= 8 (1+P_c(T_j+1)/Q).

The support lengths grow with B without a fixed bound. The pure-prime
units, common q,s_0 and original anchor are part of the question. The
estimate is not asserted for independent endpoint ranks, arbitrary
translated windows, perturbed units or separate realizers. The constant
8 is a sufficient test target, not a proved optimal constant.

[[theory/models_computation/ordered_phase_cover/L11030_shell_envelope_consumer/_index|L11030 proves the conditional implication]]
H8 implies E<=U<2^20 B^(1/16). Telescoping eligibility gives
P<24 K B^(13/14), where K counts distinct common classes. Positive
summation by parts gives U<1552 K, and K<=12(M+1) absorbs into the
explicit count bound. These cardinality estimates do not prove H8's
placement estimate.

The consequence would supply
[[theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/_index|the open native count]].
Its full-band consumer still uses qualified L328 and the retained
finite overlap. Even full band exclusion leaves arbitrary heights,
noncoprime words, actual successor order and ordinary descent open.
No strictly weaker-keystone standing is claimed.

## Exact first tests and failed induction

Every class and shell in these cells was checked with integer counts
and rational weights. Decimal entries are displays only.

| r | A | U | zero-shell class pairs |
| --- | --- | --- | --- |
| 5 | 8 | 0.4143807493 | 0 |
| 17 | 27 | 3.6867539036 | 0 |
| 29 | 46 | 4.4548920542 | 0 |
| 41 | 65 | 2.1468891524 | 0 |
| 94 | 149 | 10.4536454261 | 4 |
| 147 | 233 | 3.8754975829 | 0 |
| 200 | 317 | 3.6323900083 | 0 |
| 253 | 401 | 12.2245034431 | 0 |
| 306 | 485 | 1.1324982632 | 0 |
| 971 | 1539 | 0.2973422013 | 0 |
| 1636 | 2593 | 0.8403285333 | 0 |
| 2301 | 3647 | 0.8641804589 | 0 |
| 2966 | 4701 | 0.5194379929 | 0 |
| 15601 | 24727 | 0.0377190447 | 0 |
| 79335 | 125743 | 0.0503837097 | 0 |
| 190537 | 301994 | 0.0008335015 | 0 |

All U<r comparisons are exact, inside the already excluded finite
range. No new range extension is claimed. Every tested class and
shell satisfies H8; the largest ratio N_c,j/(1+P_c(T_j+1)/Q) is
strictly between 3012448/10^6 and 3012449/10^6 at (15601,24727).
Finite success does not prove the uniform estimate.

U is not monotone along upper semiconvergents. Restricting to upper
convergents does not repair the proposal:
[[theory/models_computation/ordered_phase_cover/L11031_nonmonotone_shell_certificates/_index|L11031 certifies an increase]]
between the consecutive upper convergents (15601,24727) and
(79335,125743). The pairs (12,19),(53,84),(665,1054),(31867,50508)
instead have D<0 and cannot use this positive source anchor.

The induced rank rotation alone gives no induction on U. The
[[research/models_computation/ordered_phase_cover/joint_majorants|return construction]]
retains offsets 2 or 1 and 10 or 7 after normalization, while the
native-depth cubes are unchanged. A contraction must control those
offsets and the absolute anchor. The envelope asks for that missing
placement information while allowing fluctuations.

## Shared height and native completion

At (94,149), h_lo=1631, h_hi=2419 and B=7258. The four zero-shell
pairs represent one integer, 6011, at tags (64,0),(65,0),(69,0),(70,0).
Its actual unit successor is (3*6011+1)/2=9017>B. Thus it cannot
belong to the hypothetical source. The same native orbit begins

    6011,9017,6763,10145,7609,5707,8561,6421,301.

For decoded phases x_j, one band minimum must be an odd integer in

    [h_lo,h_hi] intersect intersection_j [ceil((x_j-1)/3),x_j].

The first eight displayed phases give the empty interval [3382,2419].
The first successor already suffices. This uses one integer at unit
input, without rounded rational phases or independent realizers.
Uniform rejection at a controlled depth is unproved; unspecified
eventual clearing retains
[[theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_index|L11021's equivalence limitation]].

## Larger level alphabets

The band cardinality exponent cannot be transplanted to arbitrary
levels after dyadic normalization. At (r,A)=(190537,301994), take
b_i=floor((i+1)A/r)-floor(iA/r), allow s in [-K,K], start and end
at s=0, and retain positive native edges a_i=b_i+s_i-s_(i+1)>=1.
The exact recurrence is

    v_0(s)=1_(s=0),
    v_(i+1)(t)=sum_(s: b_i+s-t>=1) v_i(s).

At N=16, total valuation E=25, there are 100629 closed paths for
K=1 and 626445 for K=2. In particular
100629^7>4^7*2^(3*25), so the naive extension of the forward band
bound 4*2^(3E/7) fails with positivity already enforced. These are
finite paths in an enlarged language, not complete ordinary cycles.
A useful wider cover must restore the actual common integer vector,
signed phase gaps and successor order.

## Backward zones and a conditional sieve limitation

For an ordinary band edge 3x+1=2^a y, x,y in [h,3h+1], h>2,
one has 2^a h<=9h+4<16h, so a is in {1,2,3}. Modulo three,
2^a y=1: a is odd for y=2 mod 3 and even for y=1 mod 3. Also

    a=3: 8y<=9h+4,
    a=1: 2y>=3h+1,
    a=2: 4y<=9h+4.

The odd-letter zones are disjoint. The open zone between them can
contain only y=1 mod 3, and the uppermost zone only y=2 mod 3.
Both forbidden zones have relative logarithmic measure

    log(4(3h+1)/(9h+4)) / log((3h+1)/h),

which tends to log_3(4/3). Limiting shares are not exact finite-h
shares or a proved orbit-frequency law, and do not establish an
entropy exponent for the native cubes. The local inequalities were
checked on all 1275 permitted odd edges with odd 3<=h<=101.

If S has m integers in an interval of width H>=1 and occupies at most
nu(p^k) classes for each chosen power of 2 or 3, Cauchy--Schwarz
gives at least m^2/nu(p^k)-m ordered distinct pairs equal modulo
p^k. For each pair the sum of log p over these divisibility conditions
is at most log|x-y|. Thus

    m(sum_(p^k) log(p)/nu(p^k)-log H)
        <= sum_(p^k) log(p)-log H.

For budgets nu(p^k)>=p^(ck), c>0, the first sum is at most
log(2)/(2^c-1)+log(3)/(3^c-1). Once log H exceeds this constant,
there is no positive coefficient of m and no upper bound from the
inequality. This obstructs those budgets, not every two-prime sieve:
budgets nu=1 have an unbounded sum. Positive entropy alone does not
give that pointwise lower bound with prefactor one, and a fixed fully
correlated cyclic language eventually has bounded cardinality.

## Remaining input and controls

H8, another adequate native estimate, or controlled full completion
failure remains missing.
[[theory/models_computation/ordered_phase_cover/L11028_native_support_spacing/_index|Native spacing]]
retains an uncontrolled span factor. Its translated (3,3) Hamming
pair refutes universal one-bit extraction, not H8 at the original
anchor. The perturbed-unit and separate-count countermodels also
omit hypotheses of H8.

All arguments and checks here have author standing only. The
[[research/models_computation/ordered_phase_cover/evidence/_index|finite replay]]
keeps both complete 306-phase words, all C_i, full conductor gcds
1 and 929, the native 3x-1 and 5x+1 controls, terminal 1, and
rationals 19/5 and 5/7. Positive 3x+1 supplies D>0, unit forcing
and the original band anchor. Shell summation alone does not exclude
those controls. No unproved asymptotic law, wider-source consumer,
ordinary descent or divergence exclusion is asserted.
