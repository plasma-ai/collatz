---
name: theory/g0_cycles/L2363_common_exchange_first_exit/_proof
desc: "A finite first-exit argument treats common reversals and transfers the held SD prefix classes."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g0_cycles/L2363_common_exchange_first_exit/_proof

***

**Verification record.** Author-recorded complete conditional argument. Use the actual rows, notation and clocks of [[theory/g0_cycles/L2362_all_repetition_pair_exchange/_index|L2362]]. No independent verification.

## High steps preserve absolute order at forcing one

For an individual column, squaring removes both flags:

    X_next^2-Y_next^2
      = 3*(X-Y)*(3(X+Y)-2C)/2^(2alpha).

Thus the absolute order changes precisely when 0<3V<C, V=(X+Y)/2.
At a common-flag column nu2(3V-C)=alpha because the next mean is odd.
At a differing column L2362's terminal mean clock gives an even larger valuation. If f=1,
0<C-3V<C<2^H rules out either situation when alpha>H. All actual
order changes then occur at low normal columns, before the final letter.

This necessary condition is useful but does not imply a normal group or
even a seed-generated terminal tail on the enlarged changed-forcing
domain. The exact countercontrols of L2364 satisfy it, and also have every
individual reversal flip the sign of W. Those two sign conditions alone
cannot replace actual forcing-one height divisibility.

## A common exchange supplies a first-exit dichotomy

Choose any exchange group on the forcing-one source. By the preceding argument it
contains an interior normal mean crossing 0<3V<C. Normalize by its actual
constant group denominator d_j. This yields a crossing seed
0<3v<d_j, so d_j>3. Its first negative magnitude belongs to S(d_j).

Follow the actual group from this seed. Before a first eligible common
reversal output, a common reversal from a negative mean has a small
positive output 0<3v_next<d_j. Its next step is normal and negative:
a common reversal or the doubled terminal column cannot consume this
small seed since d_j<=c<2^H. Hence each such reversal restarts another
ordinary seed excursion in the same S(d_j). There are only finitely many
letters in the actual group; no assumption that the complete seed union
is finite is used.

Either a first common reversal has output s with 3s>=d_j, or it does not.
In the first case it comes from a negative state in S(d_j), has exact
valuation alpha>H, and is an eligible event. In the second case the final
mean is on a negative normal seed tail, and the terminal clock is a seed-generated
all-output event of valuation at least 2H+2. Thus every exchange supplies
at its actual mean denominator one of

    (E) Lambda(d_j)>H at a first eligible common output;
    (T) Gamma(d_j)>=2H+2 at the terminal differing letter.       (7)

This is a finite-path proof. It does not use L1084's ordinary-source
decrease, claim a closed mean cycle, or infer eligibility for (T).
For even regrouping d_j=d and Q(d) hold; odd pairs retain only d_j|d|c.
Proving both universal U and U2 would exclude these alternatives, but U
already excludes the original source through L2017. Therefore (7) is
not advertised as a weaker universal supplier. Its use is in the actual
source-conditioned excursions and in transferring proved prefix classes
past common reversals.

## A held SD family can reset arbitrarily many common reversals

Let F_SD be the union of the unbounded prefix families actually proved
in L2334: all nonunit letters in the first five positions with size at
most four; one normal two at position at most 33; prefixes from any
phase of the positive minus cycles through 1,5,17; all letters at least
two; and R<3^m. The respective qualifications in that claim persist.

Suppose each segment, starting at the first mean crossing or a subsequent
small reset and ending at the next common reversal, has normal prefix in
F_SD. Scale to c/d_j as in L2334. SD gives s<=v<d_j/3 at every such
reversal. Alternative (E) is impossible, and induction through any finite
number of common reversals puts the terminal event in S(d_j). Common
reversals preceding the chosen crossing do not matter.

Consequently a full exchange group is excluded if these intervening
prefix conditions hold and its final seed-to-terminal prefix is in a
proved doubled-event exclusion class. For example, use the all-one
exclusion, or L2360's one-exceptional-letter theorem when

    d_j^64 <= 2^(50H+35).

This permits arbitrarily many common reversals and uses the actual
denominator; it does not move a reversal, change S, or claim that the
mean itself closes. The final core condition is imposed on the path
from its last actual seed, not on the entire group. The first unhandled
common segment has an arbitrary mixed or late-exceptional prefix for
which the needed SD comparison is unknown. The last core may also be
outside the held doubled-event exclusions. Neither membership is
forced by the source predicates currently available.

For completeness, the all-one terminal exclusion needs no incoming
ternary factor. For word (1^(m-1),ell), the seed equation is

    3^m(d_j-v)=2^m*d_j+2^(m-1+ell)*s.

At ell>=2H+2 this has nu2(d_j-v)=m<H. It also gives
s<d_j*(3/2)^m/2^(ell-1)<2^(H+m-ell+1)<1, contradicting positive
odd s. Thus that terminal class really is excluded after any of the
SD-controlled small resets.

The single retained d127,H7 path from seed7, with word

    (1,1,2,5,1,1,1,2,1,3,1,1,1,2,3,2,1,1,3,10),

reaches -1 and a common reversal resets it to seed1. This is an exact
test of the reset mechanism at actual height divisibility; the prefix
contains a five and is NOT asserted to be in F_SD. Its inequality is
checked on this path only. No new denominator-orbit census is made.

There is also an exact nonvacuous family WITH a held SD prefix: for every
H=5 mod6, take d=2^H-1, v=(2^H-5)/9 and Y=(2^H+1)/3. Then
3v-d=-2Y and 3Y+d=2^(H+1). Thus the all-one normal prefix in word
(1,H+1) reaches a high common reversal and resets to seed1<=v.
The two exponents are exact, d is odd and prime to three, and v,Y are
positive odd integers. Direct cases H5,11,17,23,29,35 pass. These are
actual-height local excursions, not a claim of a complete ordinary source.


## Controls and exact checks

For an odd multiplier p the crossing is 0<pV<f(B-1), the seed map uses
oddpart(pY+d), and eligibility is ps>=d. Negative forcing reverses the
crossing direction. The ternary SD bounds cannot be transferred to p=5
or negative forcing; negative 3x+1 sources fail positivity. The seven
literal controls and (213,35)->(5,53) remain intact.

The complete-source checks verify 4470 first eligible common exits and
12936 doubled terminal cases. Another 3382 exchanges have high mean
crossings and are explicitly outside the forcing-one stepwise premise.
No ordinary forcing-one cycle is constructed, and no arbitrary-prefix
supplier is inferred from these finite tests.
