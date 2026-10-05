---
name: theory/g0_cycles/L575_corner_deviation_gap_fence/_refutation
desc: |
  Refutation of L575 as stated: the unconditional cell valuation
  identity v_2(n Delta - 3^K) = v_2(n+1) is false at
  (K, A, n) = (1, 3, 7); it requires the omitted hypothesis
  v_2(n+1) < A. The orbit laws and corner caps survive under that
  hypothesis.
tags: []
sources: []
created: 2026-07-29T19:48:53Z
updated: 2026-07-29T19:48:53Z
---

# theory/g0_cycles/L575_corner_deviation_gap_fence/_refutation

***

## The false clause

The statement asserts, as an unconditional equivalent of the orbit
law s_1 = v_2(n+1):

> at any cell (K, A) with Delta = 2^A - 3^K,
> v_2(n Delta - 3^K) = v_2(n+1) for every odd n

## The counterexample

Take K = 1, A = 3, so Delta = 2^3 - 3 = 5, and the odd n = 7. Then

```
n Delta - 3^K = 7 * 5 - 3 = 32 = 2^5,   so v_2(n Delta - 3^K) = 5,
n + 1 = 8 = 2^3,                        so v_2(n + 1) = 3.
```

5 != 3, inside the literal "any cell / every odd n" quantifier. One
line of integer arithmetic; re-verified independently by the first
commissioned audit and again at adjudication before this label
moved.

## Where the proof breaks

Writing n Delta - 3^K = n 2^A - (n+1) 3^K, the two terms have 2-adic
valuations A and t = v_2(n+1). The minimum-valuation argument gives
the identity exactly when t < A; at t >= A (as above, t = A = 3)
cancellation is possible and the argument is unavailable. The proof
silently consumes t < A; the statement's quantifier does not carry it.

## Scope of the refutation

Only the unconditional cell identity falls. Under the missing
hypothesis v_2(n+1) < A the identity and everything built on it hold,
and every corner-cell application satisfies it: there
n <= X* < 2^74, so v_2(n+1) <= 74 << A = 325919355854421968365. The
orbit laws (i), the corner caps (ii) (s_1 <= 74; s_2 <= 114 when
s_1 <= 26; s_2 <= 190; the h <= 138 comb cap; 328389), and the design
fence (iii) survive as the strictly narrower fragment — the caps were
additionally re-derived by the independent pass through a route
different from both author evidence legs. Fragment survival is not
promotion: the repaired statement (the identity under an explicit
v_2(n+1) < A) awaits independent verification as a whole. The evidence
documentation's advertised check count (15) exceeds the fresh log's
PASS rows (14); the repair pass corrects it.
