---
name: theory/g2_divergence/L4869_negative_lag_original_reset/_proof
title: "A paid original reset after a negative odd-count lag — proof"
desc: "Complete original payment, conditional clearing and an exact missing-zero family."
tags: []
sources: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:15:00Z
---

# A paid original reset after a negative odd-count lag — proof

***

No convergence, H2, forward floor or Subspace input is used here. Suppose the
actual original has prefix 1^r011, r>=2, and n+1=2^r u with u odd. At the
original clocks r+3,r+2, [[theory/g2_divergence/L4859_half_source_paid_anchors/_index|L4859's complete original-prefix formulas]] give

    Y=(3^r u+1)/8,    X=9Y-1,    a=2.                  (6)

Suppose Y has an odd run d=3q+2 with q>=2, and write Y=2^d v-1. Since -10
has word (011)^infinity, after these d actual steps

    X_d=3^(2q+3)v-7,
    Y_d=3^(3q+2)v-1,
    X_d=3^(1-q)Y_d+beta_q,
    beta_q=3^(1-q)-7.                                (7)

Put p=q-1. This negative rational has exact denominator 3^p. Its actual
rational orbit reaches its first integer M after exactly p odd steps and
some finite length ell. A nonzero numerator cannot keep halving forever;
each odd step removes precisely one factor of three while any remain. Zero
can arise only when the final factor clears. M can have either sign or be zero.

For either branch, |T(z)|+1 <= (3/2)(|z|+1); an even step does not increase
|z|+1. Hence

    |M|+1 < 8(3/2)^(q-1).                             (8)

If the ACTUAL Y_d supplies ell zeros, the paired X follows the clearing word
of beta_q, by induction on odd-denominator parity. Consequently

    T^ell(X_d)=T^ell(Y_d)+M,     a_final=0.             (9)

The originals remain n and h, at clocks r+3+d+ell,r+2+d+ell. A negative M is
a signed difference, NOT a positive original. If M=0 the sources have a common
future. Otherwise (9) is an actual bounded-difference cut if |M| is bounded.

The whole original prefix supplies the needed bound:

    2^(d+3) <= 3^r u+9,
    (|M|+1)^3 < 512(27/8)^(q-1) < 2^(3q+5)=2^(d+3),
    3^r u+9 < (2^r u)^3=(n+1)^3.                      (10)

The middle strict inequality is 2(27/64)^(q-1)<1, true for q>=2. The last
uses r>=2,u>=1. Thus

    |M|<n.                                           (11)

This is an original price, not a bound against Y or X. All supplied resets
lie in the fixed bank |M|<=n-1. An arbitrary later numerical visit to 9Y-1
does not inherit the original divisibility in (10).

## Actual original witnesses

The retained `evidence/main.py` constructs v simultaneously by CRT:

    v=3^(-d) mod 2^ell,
    v=9*2^(-d-3) mod 3^r,
    Y=2^d v-1, u=(8Y-1)/3^r, n=2^r u-1.

The same positive odd v supplies the whole original guard, the d output ones
and ell output zeros. The checker replays both prefixes, checks a_final=0,
checks (10) and the endpoint difference. It covers r=2,3,10 and
q=2,3,4,5,8,16,32,64,128,256,512,1000, up to 5008-bit originals.

| q | ell | M |
| --- | --- | --- |
| 2 | 3 | -2 |
| 3 | 4 | -3 |
| 4 | 8 | 0 |
| 8 | 12 | 0 |
| 16 | 23 | 10 |
| 256 | 525 | 880 |

The q=4 and q=8 rows are actual original mergers. Their r=10 versions keep
every displayed input value at least n, so no forward descent is assumed in
their guards. These statements remain conditional on actual occurrence.

## The clearing zeros are not forced

For each odd q>=3, let d=3q+2 and n=2^(d+5)-5. Here r=2 and v=9. The
actual original prefixes are

    n: 11011 (011)^q 01,
    h: 1001 1^d.

The input runs are at most two and all displayed input values are at least n:
the initial guard has partial multipliers at least one and endpoint multiplier
81/32, each 011 has multiplier 9/8 and partial minimum 1/2, and the final
01 has partial minimum 1/2. All additive carries are nonnegative. But

    Y_d=3^(d+2)-1=3^(3q+4)-1

has exactly one zero step, because 3q+4 is odd. Clearing needs at least
p=q-1>1 steps. Thus the reset is unavailable. The checker replays
q=3,5,7,15,31,63. This refutes immediate supply from this literal prefix,
bounded input runs and the full displayed floor. It does not refute eventual
supply using DIV and full H2 of one ordinary source.


## Scope and controls

The sign of M is retained: M<0 is not a positive original to which ordinary
minimality applies. Even M>0 needs a separate divergence and H2 argument.
Only M=0 supplies a common future immediately. The bound uses the entire
initial prefix; a later numerical encounter with X=9Y-1 does not inherit it.

For 3x-1, the positive cycle 5,7,10 has inverse numerator
(9-8)*5-5=0. The positive inverse-chain step therefore fails there.
The present calculation instead uses the negative 3x+1 cycle -10,-5,-7
and the positive-map odd-run formula about -1. A projection or a signed
carry identity alone excludes no quinary orbit. The original n=23 for
5x+1 also violates the analogous balance price, as retained in
[[theory/g2_divergence/L4872_half_source_balance_price/_index|L4872's price controls]]. The reset theorem is not an occurrence or convergence theorem.
