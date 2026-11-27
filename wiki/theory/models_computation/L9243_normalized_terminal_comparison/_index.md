---
name: theory/models_computation/L9243_normalized_terminal_comparison
title: "Terminal comparison for the normalized ordinary companion"
desc: "An open arithmetic condition could pay every normalized original using its smaller donor's completed clock."
tags: []
sources: []
id: "L9243"
statement: "For every positive even h, put A_h=(9^(2^h)-1)/2^(h+3), n_h=12*8^(2^h-1)-3, Z_h=3^(h+2)A_h-1 and Y_h=3^(h+1)A_h-1. If the ordinary S trajectory of Y_h reaches 0, let B_h be its binary count at first arrival. The trajectory of Z_h, evaluated at its first full-letter boundary with binary count at least B_h (padding by u at 0 if it reaches 0 earlier), has value less than n_h."
status: "open"
depends_on: ["L9241"]
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:05:32Z
---

# Terminal comparison for the normalized ordinary companion

[[theory/models_computation/_index|..]]

***

The [[theory/models_computation/L9241_normalized_companion_donors/_index|explicit donor]] is
\(m_h=8^{2^h}-3<n_h\), and \(Y_h\) is its literal descendant.
In a strong-induction attempt for \(n_h\), convergence of this donor
would therefore be available. The claimed comparison would give a
literal endpoint below the unchanged original without assuming convergence
of \(Z_h\). No terminal clock is assigned if the donor is unfinished.

**Standing.** Open. Every positive even \(h\le18\) passes the retained
exact test, with endpoint zero. This is finite evidence, not a proof of
the quantified assertion. Its strength relative to convergence is unknown;
no strictly weaker keystone or equivalence is claimed.

| \(h\) | bits in \(Z_h\) | completed companion clock \(B_h\) | tested endpoint |
| --- | --- | --- | --- |
| 2 | 15 | 64 | 0 |
| 4 | 54 | 333 | 0 |
| 6 | 207 | 1133 | 0 |
| 8 | 817 | 3930 | 0 |
| 10 | 3253 | 15560 | 0 |
| 12 | 12992 | 60780 | 0 |
| 14 | 51945 | 248536 | 0 |
| 16 | 207754 | 1002217 | 0 |
| 18 | 830988 | 4017603 | 0 |

The corresponding unrestricted comparison is false. For original 13 and
smaller donor 6, the donor first reaches zero at binary clock 5, but the
original is 35 at that clock. The normalized recurrence must therefore
do real work in any proof.

Even this claim is stronger than the asynchronous meeting condition of
L9241. A failure would not refute that consumer or exclude a later descent.
The cases \(h=2,4,6\) already show why equal-clock zero heads are too
restrictive: their excess-one completed clock identities fail permanently,
whereas the tested terminal comparison succeeds.

## How to verify

The [[research/cofactor_approximation/companion_dynamics/evidence/_index|companion evidence]] recomputes every entry with exact
GMP integers, checks its batched evaluator against single-letter evaluation,
and rejects an unfinished trajectory instead of assigning it a clock.

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/companion_dynamics/evidence/main.py
```

## Roadmap

The [[research/cofactor_approximation/companion_dynamics/_index|current arithmetic route]] asks for control of the two
actual growing prefixes through this completed donor clock. The
[[research/cofactor_approximation/_index|whole convergence sketch]] also retains separate successor and universal-occurrence
gaps for originals outside the normalized family.
