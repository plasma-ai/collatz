---
name: research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/seed_irrationality
title: Irrationality of the dyadic block witness's seed
desc: |
  An independently reviewed irrationality proof for the dyadic block witness:
  completing a prefix by ones gives rational approximants whose exact
  2-adic error outgrows their ordinary numerator and denominator heights.
tags: []
sources: []
created: 2026-10-20T00:15:07Z
updated: 2026-10-20T00:15:07Z
---

# Irrationality of the dyadic block witness's seed

***

**Standing.** The literal seed-irrationality and DIV*/TENDING-H1
composition has a whole-conclusion independent **refutation-failed**
review and a separate **pass** grade, examined on 2026-10-20 by an
independent reviewer and contract grader using gpt-6-astra in distinct
fresh contexts. The [complete verification package](evidence/verify/seed_irrationality/_index.md)
retains the exact scope, proofs, finite evidence and independence
limitations, including the separately adjudicated helper-method
deviation. The finite checks support the identities and do not prove
the infinite conclusion. This establishes the stated single-word
instance, not a theorem about all automatic words, the Perron stratum,
the cascade word or L527.

## Statement and conventions

Let `w_0 = 0`. For every integer `m >= 0`, on the interval
`[2^m, 2^(m+1))` let the word be `1^{d_m} 0^{2^m-d_m}`, where

    d_m = ceil(2^(m+1)/3).

Put `O_N = sum_{k<N} w_k`, and define integers

    C_0 = 0,
    C_(N+1) = 3^{w_N} C_N + w_N 2^N.

The seed and finite sums are

    nu = -sum_{k>=0} w_k 2^k 3^{-O_(k+1)} in Z_2,
    S_N = sum_{k<N} w_k 2^k 3^{-O_(k+1)} in Q.

The infinite series converges in `Z_2`, since its nonzero summands have
valuation `k`. Induction on the displayed recurrence gives
`S_N = C_N/3^{O_N}`. Only the finite `S_N` are compared at the real
place; no equality between real and 2-adic limits is asserted.

**Candidate theorem.** The seed `nu` is irrational. In particular it is
not a nonnegative integer and its binary expansion does not terminate.
The word satisfies DIV* and H1 in the TENDING form, with the predicates
defined and proved in
[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/automatic_word_proof|the exact membership argument]].
Thus this is one explicit instance of the tape-infinitude conclusion.
No integer realization is assumed.

## Exact prefix counts

For `j >= 0` the paired block lengths are

    d_(2j) = (2*4^j+1)/3,
    d_(2j+1) = (4*4^j+2)/3,
    d_(2j) + d_(2j+1) = 2*4^j+1.

Fix `J >= 1`, and write

    r = 4^J,
    D = O_r = (2r-2)/3 + J,
    d = d_(2J) = (2r+1)/3,
    e = r+d = (5r+1)/3.

The prefix count follows by summing the paired lengths for `j < J`.
Since `d < r`, the bit at `e` is zero, and the next one-run starts at
`2r`. The merged initial run does not alter these counts.

## Rational completion and exact error

A run of `d` ones starting at `R`, with `D_old` preceding ones, has
finite sum

    sum_{l=0}^{d-1} 2^(R+l)/3^(D_old+l+1)
      = 2^R/3^D_old - 2^(R+d)/3^(D_old+d).               (1)

Complete the prefix before `r` by an infinite run of ones. Since
`|2/3|_2 < 1`, its seed is the rational number

    a_J = -S_r - 2^r/3^D = P_J/q_J,
    P_J = -(C_r+2^r),       q_J = 3^D.                  (2)

The fraction need not be reduced. Applying (1) to the actual run at
`r` gives, in `Q_2`,

    nu-a_J = 2^e/3^(D+d)
             -sum_{k>=2r} w_k 2^k 3^{-O_(k+1)}.        (3)

The first term has valuation `e`. The remaining sum belongs to
`2^(2r) Z_2`, and `e < 2r`. Hence

    v_2(nu-a_J) = e.                                   (4)

In particular the error is nonzero for every `J >= 1`. This calculation
controls the infinite tail, not just a finite residue.

## Ordinary height

For the block beginning at `2^m` put

    A_m = 2^(2^m)/3^(O_(2^m)).

At the real place its contribution to `S_N` is positive and less than
`A_m`, by (1). With `R = 4^j`, the prefix counts give

    A_(2j)   = 2^R/3^((2R-2)/3+j),
    A_(2j+1) = 2^(2R)/3^((4R-1)/3+j).

Cubing yields the exact comparisons

    A_(2j)^3   = 9*3^(-3j)*(8/9)^R  < 27*3^(-3j),
    A_(2j+1)^3 = 3*3^(-3j)*(64/81)^R < 8*3^(-3j).

Thus `A_(2j) < 3*3^(-j)` and `A_(2j+1) < 2*3^(-j)`, so

    sum_{m>=0} A_m < 5 sum_{j>=0} 3^(-j) = 15/2 < 8.

The finite quantity `-a_J = S_r + A_(2J)` is less than this majorant.
Consequently

    |P_J| < 8q_J.                                      (5)

This real bound applies to finite rational approximants only.

## Irrationality

Suppose `nu = a/b` in lowest terms, with `b > 0`. As `nu` belongs to
`Z_2`, `b` is odd. The integer `M_J = bP_J-aq_J` is nonzero by (4).
Both `b` and `q_J` are odd, so (4) gives `v_2(M_J) = e`. Therefore

    2^e <= |M_J| < (8b+|a|)3^D < (8b+|a|)2^(2D).       (6)

But

    e-2D = (4^J+5)/3-2J -> infinity.                   (7)

Indeed the difference between successive values in (7) is `4^J-2`.
Inequality (6) is impossible for all `J`. This proves the candidate
theorem.

## Role in the route and evidence

The mechanism is the rational-approximation shell already described by
[[research/spine_potential/g1_tower_kill_l527/leads/transfer_gap_complement_atlas/_index|the complement atlas's quality dial]].
For these approximants the ratio of error valuation to denominator
bit-height tends to `5/(2 log_2 3) > 1`. The proof above establishes the
needed comparison directly, without assuming a theorem of that atlas,
a Mahler lifting theorem, or L696--L699.

[[theory/g1_tower/L601_tape_infinitude_form/_index|L601 supplies the tape-infinitude formulation and the seed vocabulary]];
its equivalence with L527 remains at its own tier-0 standing. The
irrationality proof and the direct word-membership argument do not use
that equivalence as a premise. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/_index|Perron route's distinct lifting and admissibility obligations]]
remain open.

From the repository root, run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/main.py
```

The entry point checks the literal word against the five-state machine,
finite pd suffix records, exact prefix counts, (1)--(5) for `J = 1..7`
at 32768-bit precision, and the four-series decomposition at 16384-bit
precision. A numerator mutation by `2^17` at `J = 3` must change the
error valuation from `107` to `17`. These are finite checks with an
explicit failure exit, also under `python -O`; the proof of irrationality
is (1)--(7).
