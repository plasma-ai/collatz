---
name: theory/models_computation/source_elimination/L10028_bounded_inverse_price_components/_proof
desc: "Complete finite inverse components with full ternary units and exact unchanged-original price bounds."
tags: []
sources: []
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10028_bounded_inverse_price_components/_proof

***

The positive integral original and its native entry are supplied by
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511]].
Keep the same original price throughout:

    R=alpha*2^N+beta,
    alpha=2^36/3^23, beta=17*2^30/3^23-4,
    N=N0+DN*j, N0=181549864782, DN=2*3^23.

## Actual roots and full inverse rules

The critical inverse word from 3^A-10 is
(OOE)^((A-2)/2)OO. It uses A O letters and N+2 letters in total;
its endpoint is 2^(N+2)-5. Thus H0 is its actual shifted value, not
a freshly chosen original. For the original cut roots, v2(n+5)=30
gives the first thirty native bits by the negative-five cycle. If c_t
is the positive 3x-1 cycle value starting at 5 and o_t its odd count,

    T^t(n)+1 = [2^(N+36-t)+17*2^(30-t)
                +(1-c_t)*3^(23-o_t)]/3^(23-o_t),  0<=t<=30.

In particular the roots at cuts 27 and 6 are

    (512*2^N-836)/3^5,
    (2^30*2^N-4363833196)/3^19.

Write any inverse state as W=(a*2^N+b)/3^p. Its actual inverse
letters are

    E: (a,b,p) -> (2a,2b-3^p,p),
    O: (a,b,p) -> (2a,2b,p+1), only if W=0 modulo 3.

These are exactly the positive native inverse steps on W=x+1. Both
are retained whenever permitted. A canonical endpoint has W even and
W nonzero modulo 3. Price this full W against the original R before
any further inverse step.

If W=1 modulo 3, no O is possible, and inverse E preserves that unit.
After one E the shifted value is odd, and stays odd under all subsequent
E steps. Hence there is no new canonical endpoint on that infinite
tail. The endpoint at the current node, if canonical, is still tested.
This is a proved closure rule, not compulsory O normalization.

## Exact price and uniform ternary guards

All peak and price comparisons are signed integer comparisons. For
D=3^23,

    D*3^p*(W-B*R)
      =(a*D-B*2^36*3^p)*2^N
        +b*D-B*(17*2^30-4*D)*3^p.

For each recorded comparison with nonzero leading coefficient, the
absolute constant term has bit length below N0. Thus the leading
coefficient determines the sign for every N>=N0; a zero coefficient
leaves the exact constant comparison. The same test with B=1 gives
strict affordability, including all equality cases. The evidence
also proves W>1 at every retained node.

For j!=jprime, elementary lifting gives

    v3(2^(N_j)-2^(N_jprime))=24+v3(j-jprime).

Every a is a power of 2. Consequently the integrality and ternary unit
of a node of denominator exponent p are unchanged if the parameter
difference is divisible by 3^g with 24+g>p. Choosing
g=max(0,p_max-23) therefore makes every native branch and closure rule
uniform on the stated ordinary parameter class. The real price signs
were already uniform for N>=N0.

## Finite exhaustion certificates

Each required JSON input records every retained native word, its
(a,b,p), its ternary unit, every edge cut by the strict peak comparison,
and the full list of canonical endpoints. The checker starts at the
stated actual root and visits every node. At each node it checks both
allowed inverse edges unless the proved unit-one closure applies; an
edge not visited must have next value strictly above B*R. It checks
that the node and cut sets have no extraneous or duplicated words,
and reconstructs the complete canonical endpoint set and all prices.

The resulting exact data are:

| Root | B | Guard | Nodes | p_max | Canonical endpoints | Cheaper endpoints |
|---|---:|---|---:|---:|---:|---:|
| H0 | 32 | j=0 mod 3^10 | 288 | 33 | 81 | 0 |
| H0 | 64 | j=0 mod 3^12 | 486 | 35 | 141 | 0 |
| H0 | 128 | j=0 mod 3^18 | 890 | 41 | 261 | 0 |
| H0 | 256 | j=0 mod 3^20 | 1707 | 43 | 497 | 0 |
| T^27(n)+1 | 32 | j=0 mod 3^10 | 248 | 33 | 71 | 0 |
| T^6(n)+1 | 32 | j=25 mod 3^23 | 288 | 46 | 77 | 1 |

The original price R occurs in each of the five negative components;
the failure is strict discount. For a root with an initial denominator,
p is not the odd count from that root: the stored word retains that
count separately. Every canonical endpoint in the claimed peak region
is covered, since its inverse word must follow the checked finite tree
or a unit-one tail containing no further canonical head. In particular
no hypothetical infinite branch within the peak is silently discarded.

Discovery safeguards return an incomplete result if reached; none is
reached in these certificates. Their exhaustion has no assumed O cap.
The price and native identity in the sixth component also follow from
[[theory/models_computation/source_elimination/L10026_early_ternary_donation/_index|L10026's early ternary donor]],
whose direct proof enlarges its guard to j=25 modulo 27.

## Exact limitation

These are statements about paths from the listed roots which never
exceed the listed peak. They are not statements about all ancestors
with small endpoints. A cheaper head may have a larger intermediate
value, depart from the critical stem earlier, or meet at another cut.
The known j=0 long donor meets the source at terminal clock 61, so
j=0 itself rules out interpreting these certificates as nonpayment.

For completeness, its original canonical price is
Q=(2^(N-2)-16)/9<R. Here v3(N-6)=1, so the head Q-1 reaches
2^(N-4)-5 in two O letters. The native word
(OOE)^(N/3-2)OO then reaches 3^(A-4)-10. Thus its entrance clock
is N-2 and its full odd count is A-2. Positivity and integrality
follow from the displayed powers; affordability follows by comparing
its leading coefficient 1/36 with alpha and the constant terms.
The exact j=0 terminal replay has equal source and donor affine
numerator 399312570031966951 at clock 61. Its two full clocks are
N+97 and N+59, and its full odd excess is 2. For j=187 the same
donor remains unpaid through that cut. Neither comparison resets R.

The repair to compulsory normalization is nonvacuous: on the ordinary
target 167 and original price 32 the same full-word rules recover
the canonical donor 27, price 28, in a 174-state component below
shifted peak 1024. The failed compulsory-normalization rule is
separately refuted by
[[theory/models_computation/source_elimination/L10027_normalized_ancestor_cover/_index|L10027]].
The coefficients here use the exact 3x+1 inverse rules. No global
payment conclusion is transferred to the control maps.
