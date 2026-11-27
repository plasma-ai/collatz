---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/tail_cancellation
title: Real tails, primitive constants and the depth-only barrier
desc: |
  Conditional real and 2-adic identities, exact first-deposit valuation and a full-pd finite-floor family with unbounded partial tail.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Real tails, primitive constants and the depth-only barrier

For one shifted source put `C_t=E_t/a_t` and suppose
`C_infinity<infinity`. Then

```
R_T=sum_(s>=T, s a C step) 2^(s-T) 3^-(k_s-k_T),
z_T=(z+C_infinity)a_T/2^T-R_T.
```

The series converges in the reals exactly under the stated summability
hypothesis. The same series always converges 2-adically to -z_T:
the finite-prefix identity leaves remainder
`2^r z_(T+r)/3^(k_(T+r)-k_T)`, whose binary valuation is at least r
because z_(T+r) is an integer. DIV alone does not establish real
summability. A cross-completion comparison needs a further bound.

## Leading cancellation does not supply primitive quality

A row whose output leading coefficient is zero has constant output.
After complete content removal, a nonzero constant is `(0,1)` or
`(0,-1)` and its quality is1. A zero output is ineligible. Thus
leading cancellation alone does not give arbitrarily high primitive
quality, though a sharper raw integrality contradiction could still help.

For two prefixes i<j the leading-killing output is exactly

```
a_j E_i-a_i E_j
 = -a_i sum_(i<=s<j, s a C step) 2^s a_j/a_s.
```

If nonempty, this sum is negative. Its binary valuation is the first
intervening C clock: that term has an odd multiplier and all later
terms have higher binary order. Therefore its absolute value is at
least its binary divisor. This decides the two-prefix attempt without
an asymptotic approximation. More general signed rows are not refuted.

## Full-pd depth and a finite original floor still leave long tails

For odd K, `z=2(2^K+1)/3` follows `E C^K` to2, starts at a
full-pd cut of depth1, and has partial tail `(2/3)(2^K-1)`.
That example leaves its original floor. The stronger construction pays
the floor through the entire tested return.

For K>=1 put `e=2K`, `H=3e+6` and prescribe
`E^e C^K E C^H`, of length J. Let z be the positive residue
`-E_word/a_word mod 2^J`. Its actual ordinary prefix has that
word. At `T=e-1` the depth is1, the first return is `e+K`, and
every state through `e+K+1` is at least the original z: E
prefixes increase, the smallest multiplicative factor during the C
run is `(9/8)^K`, and all additive terms are positive.

The partial tail from T through that endpoint is still
`(2/3)(2^K-1)`. Its source's terminal state satisfies
`z_J<3^(e+1)+2<=3^(e+2)`. For every unspecified future from
Y, the specifically-three inequality27<32 gives
`3v2(y_r)-2r<=3log2(Y)`. Therefore its contribution to the
pd inequality at T is at most
`5(e+2)-2(J-T)<=0`. The observed suffix has only depth0
and depth1 states before its endpoint. Consequently T is genuinely
full pd, including the whole unknown future.

At K=3 the exact source is4116255808, T=5, return9, floor
endpoint10, word length34 and terminal525. At K=63 the
partial tail is18446744073709551614/3. The evidence reconstructs
K=3,7,15,31,63 with their actual sources and all future charges.
[[theory/g2_divergence/L10271_fullpd_conductor_price_barrier/_index|The related CRT construction additionally forces the maximal return conductor]]
while retaining the same kind of full-pd and finite-floor certificate.

This disproves a bound on these partial tails depending only on the
current depth. It does not disprove a bound depending on the fixed
source, a permanent floor, DIV, or a summable infinite real tail.
The unresolved step is a source-conditioned estimate on a nonzero
signed combination of real tails that is smaller than its proved
binary divisibility. No such closing inequality is established here.
