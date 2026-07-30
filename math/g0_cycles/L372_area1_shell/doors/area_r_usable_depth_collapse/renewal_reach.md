---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/renewal_reach
title: 'Theorem R: the low-run renewal reach, and (G) as the intrinsic ceiling'
desc: |
  Candidate proof (tier 0): on a low-digit run (a_i <= 2 for
  r+2 <= i <= j) following a renewal digit a_{r+1} >= 3, (W2) holds as
  soon as N > 4(gamma log2 q_{r+1} + (8/5)(1+gamma)(m-1) + 4m + 2) with
  gamma = 133/10 — one application of L328 instead of m, so the reach
  is linear in N (exponential in r) instead of the fixed-horizon
  dossier's J_m <= 7m+15. Measured on the live ladder the reach
  improves 65-130x and (W2) is nowhere near binding: (G)'s
  m <~ log2 q_j ceiling is intrinsic to the selector's gap argument
  (relaxable by at most about 0.83 in the exponent) and Theorem R
  essentially saturates it — the next push targets the gap argument,
  not the Diophantine input. Proves nothing about actual run lengths.
  Checker: evidence/depth_free/renewal_reach.py.
tags: []
sources: []
created: 2026-07-30T17:33:52Z
updated: 2026-07-30T17:33:52Z
---

# Theorem R: the low-run renewal reach, and (G) as the intrinsic ceiling

**Standing: author-recorded, tier 0, audit open.** This is CONVERGE 2.9's own
new mathematics and has had **no** adversarial audit. Candidate proof.

## Statement

Let r >= 3 with a_{r+1} >= 3, let m = j − r >= 2, and assume **a_i <= 2 for
every r+2 <= i <= j** — the low-digit run that follows the last renewal digit.
Put N = p_{r+1} − 3p_r − 21 and gamma = 133/10. Then (W2) holds as soon as

    N > 4 ( gamma * log2 q_{r+1} + (8/5)(1+gamma)(m-1) + 4m + 2 ),

using **one** application of L328, not m of them.

## Why the improvement is structural

The fixed-horizon theorem reaches a horizon m by iterating L328 m times, so its
coefficient of log2 q_{r+1} is gamma^{m-1} + gamma^m — exponential in m — which
is exactly why its envelope is J_m <= 7m+15, i.e. a renewal digit certifies
level j only from inside the last ~1/7 of the prefix.

But on a low-digit run no Diophantine input is needed for the intervening
steps at all: q_i <= 2 q_{i-1} + q_{i-2} <= 3 q_{i-1} gives, exactly,

    log2 q_j < log2 q_{r+1} + (8/5)(m-1)        [using log2 3 < 8/5]

and L328 is needed only **once**, for the single genuinely unknown digit
a_{j+1}: log2 q_{j+1} < 9 + gamma * log2 q_j. Assembling,

    L = log2( q_j (q_j + q_{j+1}) 9^(m-2) / q_{r+1} )
      < gamma * log2 q_{r+1} + (8/5)(1+gamma)(m-1) + 4m + 2,

and (W2) is N > 4L. The reach is therefore **linear in N**, hence exponential
in r, instead of logarithmic in the horizon.

## Measured effect on the live ladder (exact)

| depth r | a_{r+1} | reach from (W2) | reach after (G) | fixed-horizon reach |
|---:|---:|---:|---:|---:|
| 8 | 23 | 194 | 38 | 0 |
| 13 | 55 | 147,681 | 69 | 0 |
| 19 | 15 | 73,654,234 | 99 | 0 |
| 23 | 5 | 5.0e9 | 121 | 1 |
| 30 | 11 | 6.3e13 | 164 | 2 |
| 35 | 10 | 4.5e16 | 195 | 3 |

Soundness: across the whole certified range this predicate never certifies a
level at which the exact (W)/(G) predicates fail.

## The consequence worth filing: (G) is now the binding constraint

In every row above, (W2) is nowhere near binding and **(G)** is. And (G) is
consumed in `selector_theorem.md` only to give log2 q_j > m+1, which makes the
two (Gaps) strictly positive; the sharp requirement there is
log2 q_j > m − 1 + eps_r + 117/100. So (G) can be relaxed by at most about 0.83
in the exponent: **the m <~ log2 q_j ceiling is intrinsic to the selector's gap
argument, and Theorem R essentially saturates it.** The next push on this door
should therefore target the gap argument itself, not the Diophantine input.

## Runnable check

    python3 evidence/depth_free/renewal_reach.py > /tmp/reach.json  # prints JSON to stdout

## Fences

Size leg only — no sign inference, no descent, census, or gcd claim. Consumes
L328 at its stated interface (once), the corpus (W)/(G) predicates verbatim, and
the same candidate S1/S2/selector standing as the fixed-horizon dossier. Proves
nothing about how long the actual runs are.
