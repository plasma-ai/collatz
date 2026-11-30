---
name: theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles
desc: |
  For every upper convergent p/q of log2 3 from 8/5 on, an explicit
  primitive positive rational cycle of the shortcut map: floor(log2 K)
  blocks (1, 2) and a balanced suffix, at a reduced cell n/K just above
  p/q that is not a convergent, with K eta^2 between 1 and 9/2 and
  tending to 1, run-start spread unbounded but below the number of runs,
  and no integer point.
tags: []
sources: []
id: L13498
statement: |
  Extend the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) to the
  rationals with odd denominator, x being even or odd as the numerator
  of x in lowest terms is. Let p_j/q_j (j >= 0) be the convergents of
  theta = log2 3. For an odd j >= 3 put p = p_j, q = q_j, p' = p_(j-1)
  and q' = q_(j-1); let d be the least integer d >= 2 with
  (dq - q') (d (p - q theta) + q' theta - p')^2 >= 1; put n = dp - p',
  K = dq - q', eta = n - K theta, t = floor(log2 K) and L = K - 2t; let
  e_(2i) = 1 and e_(2i+1) = 2 for 0 <= i < t, and
  e_(2t+i) = floor((i+1)(n-3t)/L) - floor(i(n-3t)/L) for 0 <= i < L;
  and let x_0 = rho / (2^n - 3^K) with
  rho = sum_(i=0)^(K-1) 3^(K-1-i) 2^(e_0 + ... + e_(i-1)). Then:
  (i) gcd(n, K) = 1, n/K > p/q, n/K is not a convergent of theta, and
  1 <= K eta^2 < 9/2, so 0 < eta < 1 and n = ceil(K theta);
  (ii) every e_i is 1 or 2, e_(K-1) = 2 and e_0 + ... + e_(K-1) = n;
  x_0 is positive with odd numerator and denominator; and the T-orbit of
  x_0 is a cycle of least period n which, from x_0, takes for
  i = 0, ..., K-1 in turn one odd step followed by e_i - 1 halvings, so
  it has K odd points and m = n - K run starts (odd points whose
  predecessor is even);
  (iii) with M = (9/8)^t and Q = 3^K / 2^n, the ratio R of the largest to
  the smallest run start satisfies M <= R <= 2M/Q^2, and R < m;
  (iv) no point of the cycle is an integer;
  (v) as j tends to infinity, K eta^2 tends to 1 and R tends to
  infinity. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-11-29T09:08:06Z
updated: 2026-11-29T22:05:19Z
---

# theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/_proof|_proof]]: Proof for the non-convergent rational flat cycles: the cell and its
crossing, the word, the rational cycle with exact 2-adic exponents, the
bounds on the run-start spread, non-integrality from the repeated
prefix block, and the limits.

[[theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/evidence/_index|evidence/]]: Exact and certified checks for the family of rational flat cycles: the
continued fraction facts on thirty convergents, the first eight
members, exact replays of three cycles, one larger cycle in ball
arithmetic, and two controls.

***

## Statement

Extend the shortcut map `T(x) = x/2` (x even), `T(x) = (3x+1)/2` (x odd)
to the rationals with odd denominator, where x is even or odd as the
numerator of x in lowest terms is. Let `p_j/q_j` be the convergents of
`theta = log2 3`. Fix an odd `j >= 3`, so that `p/q = p_j/q_j` lies
above `theta`, and let `p'/q' = p_(j-1)/q_(j-1)` be the convergent
before it. Put

    phi(d) = (dq - q') (d (p - q theta) + q' theta - p')^2,

let d be the least integer `d >= 2` with `phi(d) >= 1`, and put

    n = dp - p',    K = dq - q',    eta = n - K theta,
    t = floor(log2 K),    L = K - 2t.

The exponent word `e_0, ..., e_(K-1)` is t copies of `1, 2`, followed by
the L differences `floor((i+1)(n-3t)/L) - floor(i(n-3t)/L)`,
`0 <= i < L`. Let

    x_0 = rho / (2^n - 3^K),
    rho = sum_{i=0}^{K-1} 3^(K-1-i) 2^(e_0 + ... + e_(i-1)).

A **run start** is an odd point of a cycle whose predecessor is even.

**Claim.**

- (i) `gcd(n, K) = 1`, `n/K > p/q`, `n/K` is not a convergent of
  `theta`, and `1 <= K eta^2 < 9/2`; so `0 < eta < 1` and
  `n = ceil(K theta)`.
- (ii) Every `e_i` is 1 or 2, `e_(K-1) = 2`, and the `e_i` sum to n.
  `x_0` is positive with odd numerator and denominator, and its T-orbit
  is a cycle of least period n which, from `x_0`, takes for
  `i = 0, ..., K-1` in turn one odd step and then `e_i - 1` halvings. So
  the cycle has K odd points and `m = n - K` run starts.
- (iii) With `M = (9/8)^t` and `Q = 3^K / 2^n`, the ratio R of the
  largest to the smallest run start satisfies `M <= R <= 2M/Q^2`, and
  `R < m`.
- (iv) No point of the cycle is an integer.
- (v) As j tends to infinity, `K eta^2` tends to 1 and R tends to
  infinity.

**The first members.** The evidence computes the first eight; the
decimals are truncated.

| j | `p/q` | d | `(n, K)` | `K eta^2` |
| --- | --- | --- | --- | --- |
| 3 | `8/5` | 3 | `(21, 13)` | 2.033... |
| 5 | `65/41` | 4 | `(241, 152)` | 1.116... |
| 7 | `485/306` | 11 | `(5251, 3313)` | 1.225... |
| 9 | `24727/15601` | 44 | `(1086934, 685779)` | 1.017... |
| 11 | `125743/79335` | 76 | `(9505960, 5997593)` | 1.019... |
| 13 | `301994/190537` | 810 | `(244438889, 154223768)` | 1.001... |
| 15 | `17087915/10781274` | 667 | `(11380853384, 7180519021)` | 1.003... |
| 17 | `272500658/171928773` | 955 | `(260152990809, 164138262382)` | 1.001... |

The first four cycles are replayed: the first three exactly, the fourth
in ball arithmetic.

| `(n, K)` | t | m | R | `2M/Q^2` | `x_0 + 5` | `8^t` |
| --- | --- | --- | --- | --- | --- | --- |
| `(21, 13)` | 3 | 8 | 1.9055... | 4.9271... | 14.9... | 512 |
| `(241, 152)` | 7 | 89 | 3.2735... | 5.1368... | 433.6... | 2097152 |
| `(5251, 3313)` | 11 | 1938 | 5.3453... | 7.5039... | 33584.5... | `8^11` |
| `(1086934, 685779)` | 19 | 401155 | 14.04... | 18.7785... | 77982534.3... | `8^19` |

The member at `j = 3` has `K eta^2` above 2; claim (v) concerns only
the limit.

**Standing and dependencies.** Proved, tier 0 (author-recorded). The
proof uses no claim of the corpus. It uses classical facts on continued
fractions, as
[[../library/khinchin_continued_fractions/_index|Khinchin's book]]
records them at read status claims checked, proof not read: the
determinant identity of consecutive convergents (Theorem 2), the
position and monotonicity of the convergents (Theorems 4 and 8), the
error bound `|q_k theta - p_k| < 1/q_(k+1)` (Theorem 9), and the growth
of the denominators (Theorem 12). Section 1 of the proof page checks
their hypotheses. No independent review and no Lean declaration cover
the claim.

**Relation to the corpus.** The construction has the shape of
[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/dense_family|the
dense family of the flat-cycle ruling]]: with the circuit words
`A = (1, 2)` and `B = (2)`, the word is t copies of A followed by a
balanced suffix of A and B, at a first-positive cell. That family takes
a number of copies of A of order `sqrt(K)`, so `log R` is of order
`sqrt(K)`; of its three computed instances one is flat, at `t = 64`;
and the page states that no nonintegrality of the whole family is
established there. Not on that page, and added here, are the choice `t = floor(log2 K)`, which
keeps every member flat (`R < m`) while R is unbounded; the
non-convergent cells, with `K eta^2` tending to 1; and the proof of
non-integrality for every member, from the repeated prefix block. For `j >= 5` every member also
satisfies each inequality that
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]]
proves for a flat integer cycle: `n = ceil(K theta)`, `eta < 1/4` and
`eta < B(K)`. The proof page shows this; it is a comparison, not an
input.

**Significance.** These cycles are positive, flat, primitive, at a
reduced cell `n/K` that is not a convergent of `theta`, with margin of
order `K^(-1/2)`. So flatness, a reduced cell and a margin of this size
do not force `n/K` to be a convergent: an argument that wants that
conclusion for integer cycles must use integrality, here the
divisibility `8^t | x_0 + 5` that an integer cycle with this prefix
would need.

**Relation to the literature.** Outside the corpus, neither the family
nor its non-integrality was found.

**What the result is not.** None of these cycles is an integer cycle,
and the claim says nothing about integer cycles of `3x+1`. Multiplying
a member by the common odd denominator D of its points gives an integer
cycle of `x -> (3x + D)/2`, `x -> x/2`; there `8^t` does divide
`D x_0 + 5D`, as the evidence checks, and the size bound fails.

**How to verify.** Read the [proof page](_proof.md). Then rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/evidence/main.py

The run takes about a second. It checks the first 30 convergents of
`theta` (increase, determinant, side of `theta`, error bound) from a
certified enclosure; the eight members of the table, with d certified
by `phi(d - 1) < 1 < phi(d)`, the determinant, `gcd(n, K) = 1`,
`n/K > p/q`, that `(n, K)` is no convergent, and `1 < K eta^2 < 9/2`;
the exact replay of the first three cycles, with the parity of every
point read from its numerator over the odd denominator `2^n - 3^K`,
closure, least period, run starts, R, non-integrality and the prefix
identity; the fourth cycle in ball arithmetic; and two controls: the
scaled integer cycle above, and the prefix length `t = 2` at
`(241, 152)`, for which `x_0 + 5 > 8^2` and the divisibility test
decides nothing. The [evidence program](evidence/main.py) states the
list in full. Its checks of single members accompany the proof; they do
not replace it.

## Roadmap

No mathematical gap remains in the claim. Its standing is
author-recorded, and no independent review is on file. The
non-integrality rests on the repeated prefix block; a flat integer cycle
need not have such a block, and nothing here excludes one.
