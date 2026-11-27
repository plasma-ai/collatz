---
name: theory/g2_divergence/L10262_ordinary_block_odd_coset_price/_proof
title: "An exact odd-coset price criterion for three ordinary block languages: argument"
desc: |
  Explicit original coordinates, complete content and coefficient prices, with the precise applicability limits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# An exact odd-coset price criterion for three ordinary block languages: argument

***

## Actual anchors and integrality

Put P_t=(a_t,E_t), P_t(z)=2^t z_t. The ordinary macro maps are

    GE_bin: 128*X'=243*X+c, c in {287,251};
    GE_9_8: 8*X'=9*X+c, c in {5,7};
    GE_2187_2048: 2048*X'=2187*X+c, c in {2363,2491}.

All expand positive X. In GE_9_8, if 110 occurred only finitely,
the eventual constant 101 tail would give 8^j dividing X+7 for
every j at one fixed positive tail source X. This is impossible.
Indeed 8(X'+7)=9(X+7) and gcd(8,9)=1. In the eleven-bit language,
an eventual constant second block similarly gives 2048^j dividing
139X+2491 for every j, since

    2048*(139X'+2491)=2187*(139X+2491).

Thus the stated head anchors are cofinal. The binary anchors are all
available. These conclusions use a single ordinary positive integer,
not changing finite cylinder realizers.

## Nonempty specified odd cosets

[[theory/g2_divergence/L10260_two_block_binary_four_zero_sections/_index|The two-block four-zero section]] supplies the binary bank;
[[theory/g2_divergence/L10261_ordinary_head_paid_sections/_index|the general head section]] supplies the other two banks.
Their sufficient floors are at most N. Apply the relevant section to
the primitive target (1,2^N-z). Its paid output is J*(1,2^N-z),
with J odd. Since g0 is a power of three, multiplying the whole row
by g0/gcd(g0,J) is an odd rescaling and makes its value an odd
multiple of 2^N*g0. This gives a member of the coset, including its
odd coefficient sum and m actual zeros. Linear equalities and linear
congruences make this set an affine integer coset. A least positive
integer price B_T therefore exists; no algorithmic minimum is assumed.

For any member c, the final leading coefficient is divisible by g0.
The value at the integer z is divisible by g0, so the other original
coefficient is too. The complete gcd g is a multiple of g0 and is
odd, because the leading coefficient is odd. The imposed odd congruence
forces the value to be nonzero with exact valuation N. Dividing by g
therefore leaves primitive precision N. A coefficient-row gcd is
separate: removing it may leave the specified coset, so B_T is defined
before that optional division.

## Uniform original-height bounds

Since a_t,E_t are nonnegative and nondecreasing, every row c satisfies

    norm1(F_m(c)/g)<=B(c)*(a_N+E_N)/g0.

The required uniform constants are

| Language and anchor | (m,S,N-T) | g0/a_T | a_N/g0 at most | E_N/a_N at most | K |
| --- | --- | --- | --- | --- | --- |
| GE_bin | (4,11,15) | 27 | 3^8 | 172/115 | 3^8*287/115 |
| GE_9_8 at 110 | (2,3,5) | 9 | 9 | 6 | 63 |
| GE_2187_2048 at 11110111000 | (4,5,9) | 81 | 27 | 2352/139 | 27*2491/139 |

The leading-coefficient columns form nested powers of three, so g0 is
their first and smallest entry. Counting actual E steps proves the
leading-coefficient columns and bounds in the table. In the binary case
the largest index is T+15, including the first E step of a third block;
this statement uses the infinite-language hypothesis.

For the remaining column, the shifted macro deposits are respectively
{136,172}, {4,6}, {2224,2352}. For macro multiplier P/Q and
maximum shifted deposit D, the original ratio after i complete blocks is

    E/a <= (D/P)*sum_(j=0..i-1) (Q/P)^j < D/(P-Q).

The ratio increases only at actual C steps, so its bound at the next
complete block bounds every intermediate phase. This proves all three
E/a bounds, with no assumption about a new original source.

For a least-price row the preceding height estimate now gives

    primitive height <= K*B_T,
    Qquality >= 2^N/(K*B_T).

The integer consumer gives Qquality<=z. Thus an unbounded 2^T/B_T,
in particular B_T=o(2^T), would contradict the assumed source.
No such upper rate is established here.

## Lower price and the exact gap

The same odd congruence and the triangle inequality imply

    2^N*g0 <= |F_m(c)(z)| <= B(c)*(a_N*z+E_N).

This proves the lower bound in the statement, a positive multiple of
2^T for fixed z and the displayed constants. A source-conditioned
subcritical upper bound would contradict it and prove the intended
exclusion. The lower bound does not forbid seeking that contradiction;
it does forbid deriving a subcritical rate merely from finite rank,
unpriced directions or homogeneous lattice short vectors.

If y_T grows like (P/Q)^i at macro clocks T=L*i, an estimate
B_T<=C(z)*y_T^kappa would suffice when
kappa<log(Q)/log(P/Q). This is a proposed sufficient estimate, not
a proved exponent. Because it is quantified only on hypothetical
excluded sources, the resulting supplier is logically equivalent to
the relevant exclusion by the consumer and vacuity. No strictly weaker
keystone or independent referee confirmation is asserted.

## Connection to L528 and controls

Each language has bounded runs of odd parity bits, at most 4 in all
three cases, so d_t=v2(n_t+1) is uniformly bounded. To obtain a pd
cut after any clock t, maximize the integer 3d_s-2s over s>=t.
Bounded depth ensures the maximum exists; a maximizer T satisfies
3d_(T+j)-2j<=3d_T for every j>=0. These cuts are cofinal as t grows.
The positive macro expansion implies divergence. Hence L528 excludes
all three languages. No converse, classical Z-number bridge or external
valuation theorem is used.

All three exclusions remain open. The signed 9Z control at z=0 has
zero evaluation and fails the specified odd congruence. Quinary controls
use the native lattice z=3n+1; their deposits and E-step counts differ.
The adjugate and Smith algebra alone exclude none of their trajectories.
