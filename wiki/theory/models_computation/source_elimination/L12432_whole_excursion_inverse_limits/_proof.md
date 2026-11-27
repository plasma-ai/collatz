---
name: theory/models_computation/source_elimination/L12432_whole_excursion_inverse_limits/_proof
title: "Two inverse-language limits over a whole excursion: proof"
desc: "Native least-exponent cutoffs exclude two incoming languages at every OOE-block cut in a fixed actual excursion, with the original price retained."
tags: []
sources: []
created: 2026-10-29T10:33:00Z
updated: 2026-10-29T10:33:00Z
---

# Two inverse-language limits over a whole excursion: proof

***

## Conventions and fixed originals

Use T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Shifted
inverse letters are E(H)=2H-1 and O(H)=2H/3, read in written order.
Native means every division gives an integer with physical state H-1>0.
A canonical rank is positive, even and not divisible by3. Payment always
means Q<R against the unchanged original.

For j in {25,j_star}, define

    j_star=j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    D=3^23=94143178827, C0=452462283127,
    N=181549864782+188286357654*j,
    n=(2^(N+36)-C0)/D, R=n+1,
    H0=2^(N+2)-4, B=(2^(N+7)-209)/81.

These ordinary sources and the actual entrance are established in
[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_index|L11642]].
They satisfy 2^(N-3)<R<2^N, R=12 modulo16, R=1 modulo3,
B=24 modulo27 and 2R<B<2^(N+1). The direct native inverse entry
O^4 E at H0 equals B. The original source reaches H0-1 at clock34.
The exact shared input is
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/assets/fixed_source.json`.

## Every OOE-block cut in the known excursion

Failure at H0 does not rule out a cheaper common future. Consider every actual OOE-block cut in the known source excursion:

    H_t=2^(N+2-3t)*3^(2t)-4,
    0<=t<=N/3,       source clock 34+3t.            (18)

The first inverse family is E^b O^q, b,q>=0. Since H_t>=H0>R+1,
any payer must have b<q: if b>=q, its coefficient on H_t-1 is at least
(4/3)^q>=1. The final ordinary endpoint is divisible by 2^q, so q<N.
All later O normalizations are already included in q.

For q<=2t, native admission forces

    3^q | 5*2^b-1.

For q>=3 this implies 2^b(2/3)^q>2^q/5>=8/5, so the endpoint exceeds
R. For q=1 the least b is 1 and the multiplier is at least 4/3. For
q=2, b=1 modulo 6; b=1 gives the exact backward step EOO(H_t)=H_(t-1),
and every larger b grows too much. The case q=0 cannot pay. Therefore
a payer must cross the entire scaling reserve:

    q>2t,  2^b=1/5 modulo 3^(2t),  b<N.           (19)

The least b in (19) is nondecreasing in t. It reaches N at t=95 on j*
and t=15 on j25, cutting off ALL later t, including the enormous remainder
of the excursion. For every earlier actual t, lift the full target
2^b=-1/(H_t-1) modulo 3^q until its least b reaches N, and test all
earlier representatives b<q. The largest q cutoffs are 193 and 30.
There are 124 candidates, all unpaid by the full original price

    D*3^q*2^(3t)*(R-Q)=2^N L_t+K_t,
    L_t=3^q*2^(3t+36)-D*2^(b+q+2)*3^(2t),
    K_t=3^q*2^(3t)*(D-C0)+D*2^(3t+q)*(5*2^b-1).   (20)

This proves the stated one-E-run exclusion at every cut in (18), not just
the first 95 cuts. It is not an exclusion of arbitrary incoming words at
those cuts or of cuts after the known excursion.

A local repair stops the ordinary inverse EOO return after EO,
then changes its E run. For t>=1 its exact partial state is

    X_t=EO(H_t)=2^(N+4-3t)*3^(2t-1)-6.

Try EO E^c O^q, c,q>=0, at H_t. Again payment forces c<q<N. If
q<=2t-1, admission forces 3^q | 7*2^c-1. For q>=3 the multiplier is
greater than 2^q/7>=8/7. For q=1, c=0 is the backward step to H_(t-1)
and positive admissible c>=2 grows; q=2 has c=2 modulo 6 and also grows.
Thus payment requires

    q>2t-1, 2^c=1/7 modulo 3^(2t-1), c<N.         (21)

The resulting t cutoffs are again 95 and 15. Full subsequent target lifts
have largest q cutoffs 196 and 29. All 230 candidates fail their exact
original price, whose leading and constant terms are

    L'_t=3^q*2^(3t+36)-D*2^(c+q+4)*3^(2t-1),
    K'_t=3^q*2^(3t)*(D-C0)+D*2^(3t+q)*(7*2^c-1).

The donor clock is 2+c+q. This excludes every parameter of this partial
backtrack/retuning repair on the whole excursion, while retaining the
original price. More than this one local edit, or a different later
actual cut, remains outside the argument.


## Finite certificates and scope

For each fixed target, the order of2 modulo3^m is2*3^(m-1).
The least nonnegative logarithm at the next modulus equals the previous
one plus zero, one or two old periods. Thus a certified least-root
lower bound at least N excludes all later parameters in that lift.
The 1/5 or1/7 target is fixed as t grows; for each retained t the full
inverse-run target for that actual state is fixed as q grows. All smaller
exponent representatives satisfying b<q or c<q are considered.
The retained driver verifies all cutoffs and the 124 and230 prices.
Its stopping condition is the proved height threshold, not a chosen
search depth.

The exact price sign is evaluated by first bounding the absolute constant
term by the nonzero leading term times2^N; a zero leading coefficient
uses the constant. All arithmetic is integer or modular, retaining D and
every O divisor. No enormous number2^N is materialized.

Only the two specified inverse languages and the indicated actual OOE-block
cuts are quantified. A more complicated incoming word, another parity
phase or a cut after the known excursion remains outside the result.
At a prescribed cut, absence of a cheaper donor would not itself contradict
Collatz; the full supplier has an existential cut.

Ordinary positive endpoints supply the binary bound q<N. The actual
3x+1 entrance supplies the constants5 and7; the control odd inverses
(2H+2)/3 and(2H+2)/5 do not preserve those formulas. The shared evidence
replays all four complete control cycles. No control-cycle termination
or universal merger exclusion follows from this theorem.
