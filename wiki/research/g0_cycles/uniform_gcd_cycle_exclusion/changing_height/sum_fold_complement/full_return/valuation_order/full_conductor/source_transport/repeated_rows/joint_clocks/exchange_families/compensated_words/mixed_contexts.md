---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/mixed_contexts
desc: "Exact full-source repairs, active remaining conductors, and the nonfolding actual-height gap."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:45:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/mixed_contexts

***

The complete inputs are in evidence/assets/complete_sources.json. Evidence
reconstructs the word, both numerators, every inverse phase and rank; the
JSON stores no cached verdict. All forcings below remain fixed under the
replacement.

## A mixed reset with its complete surrounding word

At H=8 take gamma=(6,4,2,7,9,3,5,11,6,6,11) and flags
{4,7,15,18,21} in gamma^2. Its last common reset and two-defect core are
the final four letters (11,6,6,11). Replace these by (2,2,3,27), with
new flags {4,10,15}. The original and new primitive periods are 44;
their maxima are respectively

    171867398437049846739700937628536867062630260451868521644507589,
    171867359371050509226389355882275261317148911737623496322936261.

Both effective residuals are one, so this example does not test active
remaining conductor requirements. Moving flags alone is integral but
increases the maximum.

In the original unrotated word gamma=(6,6,11,6,4,2,7,9,3,5,11), flags
{2,7,10,18,21}, an actual common word (3,5,11) resets the pair mean to
v/d with

    d=1393796574908163946345982392040553975183385,
    v=768147355767735588417234838206252377843.

The final mean tail (6,6,81) has backwards reference 4163/9, delta=10,
R=4297, total 93, and output -s/d where s=604746893260182377.
Exactly d*4297=27v+2^93*s. Its full half-word numerators and denominators are

    P=768440207392911243359811551348530407155,
    K=768147355734451736280947582176585639667,
    D=1393796574908163946345982392040491213064167,
    M=d.

The mean terminal is not assumed eligible. Its actual d fails d|255.

## A nonfolding context with both residuals active

The retained dense source has H=4, gamma primitive of length 326 and total
517, beta=gamma^2, and original primitive period 1304. There are 21 varying
columns, exceeding 2^H. With X=2^517,Y=3^326, its coarse guards are
gcd(X-Y,17)=17 and gcd(X^2+Y^2,15)=5. Every rational forcing-one inverse
phase exceeds 26. Scale by the least positive odd forcing f recorded with
the complete word. Then

    den(f R(gamma)/(X-Y))=17,
    (X-Y)/gcd(X-Y,17f)=7,
    (X^2+Y^2)/gcd(X^2+Y^2,15f)=5.

Thus its actual ordinary sum cannot fold at this f, and neither residual
test is vacuous. A common reset gives an actual small mean seed, followed by
the tail (2,3,1^11,29). The doubled terminal has valuation 29>=2H+2,
although its physical differing letter is 6. The reduced seed denominator
has 1033 bits and fails d|15.

At positions (311,312,313,325), change (9,2,3,6) to (3,2,6,9), retaining
the intervening eleven ones and the whole complement. Remove the common
flag pair and toggle the terminal pair as recorded in the input. Moving
the flags without changing the letters has signed remainder 3 modulo 5.
Of the 455 positive choices of these four letters with the same total and
last letter greater than H, 24 clear both 7 and 5, and 12 lower original
rank. The displayed replacement keeps period 1304 and changes the maximum
from between 469044f and 469045f to between 409297f and 409298f.
Every inverse phase is positive odd integral.

The input includes the exact old and new flags and f; both complete
numerators are freshly computed. Independent formulas for the same rational
paired construction agree at all 652 oriented pairs before and after the
replacement. This is an author cross-check, not independent verification.

A second retained long example has primitive gamma of length 1458 and
total 2311, 103 varying columns, and residuals s=1,m=5. The same four-letter
replacement succeeds. It also fails the actual-height mean divisor condition.
The shorter 326-letter example is the sharper test because its sum residual
is active as well.

## Complete context, rather than a free reference

For a normal core b of length r and total E, the backwards reference from
one is p/q with q=3^r and p=2^E+R_b. A complete sum source gives

    p/2^E = 1+u_after-(3^r/2^E)u_before.

The upper bound p/2^E<1+u_after is only the ordinary sum transport again.
It supplies no upper charge on the complete complementary word. A prefix A
and suffix T have P_full=3^len(T)R_A+2^sum(A)R_T, while their signed
numerator is still mandatory. The compensation tests preserve both rather
than replacing one by a free positive quantity.

The missing implication is existence of such a rank-lowering compensation
for every nonfolding actual-height source, not existence of this one
changed-forcing example. Neither a coarse gcd guard nor rational positivity repairs
the missing actual denominator. The H21 changed-forcing first-exit control
has the same scope issue: its zero-defect eligible word (1^61,38) has a mean
denominator with log2 about 840, rather than a divisor of 2^21-1.
