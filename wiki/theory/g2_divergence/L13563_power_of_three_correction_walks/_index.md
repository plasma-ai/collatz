---
name: theory/g2_divergence/L13563_power_of_three_correction_walks
desc: |
  Scaled by 3 to the number of even steps, an orbit of the shortcut
  map is a walk 2 W' = 3 W + a whose j-th nonzero correction is
  exactly 3^j, and the linear floor for even steps says that such a
  walk with k corrections has length at most a multiple of k + log W_0.
  That bound fails for the walks whose j-th correction is only asked
  to be at most 3^j in absolute value, which reach the length
  0.79 k^2, and for those whose j-th correction is a signed power of
  3 with exponent at most j, which reach k log2 k - 0.45 k; with a
  free exponent it fails at one correction. So a proof of the floor
  in this form has to use the exact exponent of each correction.
tags: []
sources: []
id: L13563
statement: |
  T is the shortcut map on the positive integers. A walk is a finite
  sequence of positive integers W_0, ..., W_t with 2 W_(s+1) = 3 W_s +
  a_(s+1) for integers a_(s+1); t is its length, an edge is paid when
  its a is not zero, and the corrections are the nonzero a in order
  of time. (a) For n >= 1, with E_s the number of even terms among n,
  T(n), ..., T^(s-1)(n), the sequence W_s = 3^(E_s) (T^s(n) + 1) is a
  walk from W_0 = n + 1; its paid edges are the even steps of n, and
  its j-th correction is 3^j. (b) For every integer k >= 1 there is a
  walk from W_0 = 3^k with exactly k paid edges, whose j-th correction
  is an odd integer of absolute value at most 3^j, of length greater
  than log2(3) k (k + 1)/2 > 0.79 k^2. (c) For every integer k >= 1
  there is a walk from W_0 = 3^k with exactly k paid edges, whose j-th
  correction is 3^c or -3^c with 0 <= c <= j, of length at least
  k log2 k - 0.45 k. (d) For every integer g >= 1 there is c >= 1
  such that the walk from W_0 = 5 with the one correction 3^c, followed
  by every free edge, has length at least g + 2; for c = 12,
  15 + 3^12 = 2^10 * 519. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-03T10:32:41Z
updated: 2026-12-03T20:16:44Z
---

# theory/g2_divergence/L13563_power_of_three_correction_walks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13563_power_of_three_correction_walks/_proof|_proof]]: The proof of L13563. Scaled by 3 to the number of even steps, an
orbit of the shortcut map is a walk 2 W' = 3 W + a whose j-th
nonzero correction is 3^j. If the correction is only asked to be of
that size, or to be a signed power of 3 with exponent at most j, it
can be chosen so that the next state is divisible by a high power of
2, and the free edges that follow make the walk long. Complete on
the page.

[[theory/g2_divergence/L13563_power_of_three_correction_walks/evidence/_index|evidence/]]: Exact checks of L13563: the scaled orbit as a walk with the
corrections 3, 9, 27, ... on the starts up to 2000; the two walks
of the proof built with exact integers, with every property of the
claim checked at each round and the lengths 71987 at k = 300 and
10949 at k = 1000; and the exponent of the one correction for the
first fourteen cases.

***

**Three families of walks on which a linear bound fails. They are not
orbits; the claim says what a proof for orbits has to use.**

## Statement

$T$ is the shortcut map on the positive integers. A **walk** is a
finite sequence of positive integers $W_0,\dots,W_t$ with
$2W_{s+1}=3W_s+a_{s+1}$ for integers $a_{s+1}$. Its **length** is
$t$; an edge is **paid** when its $a$ is not zero; and its
**corrections** are the nonzero $a$ in order of time.

**Claim.**

- **(a) The orbit as a walk.** For $n\ge1$, with $E_s$ the number of
  even terms among $n,T(n),\dots,T^{s-1}(n)$, the sequence
  $W_s=3^{E_s}\,(T^s(n)+1)$ is a walk from $W_0=n+1$. Its paid edges
  are the even steps of $n$, and its $j$-th correction is $3^j$.
- **(b) Corrections of the same sizes.** For every integer $k\ge1$
  there is a walk from $W_0=3^k$ with exactly $k$ paid edges, whose
  $j$-th correction is an odd integer of absolute value at most
  $3^j$, of length greater than $\log_23\cdot k(k+1)/2>0.79\,k^2$.
- **(c) Signed powers of 3.** For every integer $k\ge1$ there is a
  walk from $W_0=3^k$ with exactly $k$ paid edges, whose $j$-th
  correction is $3^c$ or $-3^c$ with $0\le c\le j$, of length at least
  $k\log_2k-0.45\,k$.
- **(d) One correction with a free exponent.** For every integer
  $g\ge1$ there is $c\ge1$ such that the walk from $W_0=5$ with the
  one correction $3^c$, followed by every free edge, has length at
  least $g+2$. For $c=12$: $15+3^{12}=2^{10}\cdot519$.

## What it says

**The floor as a bound for one kind of walk.** By (a), an orbit with
$k$ even steps among its first $t$ is a walk of length $t$ from
$n+1$ with the corrections $3,9,\dots,3^k$, in this order. So the
uniform linear floor for even steps,
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|the statement (LF) of L13535 (tier 0)]],
is: there is $C$ such that every such walk has
$t\le C\,(1+k+\log_2W_0)$.

**The bound fails when the exponent is forgotten.** In (b) and (c),
$\log_2W_0=k\log_23$ and there are $k$ corrections, so a linear bound
would give $t\le C'k$. The walks of (b) have $t>0.79\,k^2$ and those
of (c) have $t\ge k\log_2k-0.45\,k$. In (d) there is one correction
and $W_0=5$, and the length is not bounded. So:

- a proof of (LF) that uses only the sizes of the corrections cannot
  give more than $\sqrt t$ even steps;
- a proof that charges one unit for a signed power of 3 with exponent
  at most the number of earlier corrections cannot give more than
  about $t/\log t$;
- a proof that charges one unit for any power of 3 gives nothing.

**Why the floor on file under (T) is a square root.**
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 (e) (tier 0) derives $E_t(n)\ge c'\sqrt t-C'\sqrt{1+\ln(n+2)}$ from its hypothesis (T)]],
and section 6 of its proof uses each correction $3^i$ only through
the bound $\ln(1+3^i)$ for what it adds. By (b), an argument that
uses only the sizes of the corrections cannot do better in order than
a square root: the square is not a loss of that proof.

**What keeps the exponent.**
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|The two-sided walks of L13555 (b) (tier 0) are, in this scaling, the walks whose $j$-th correction is $3^j$ or $-3^j$]]:
the sign is free and the exponent is not. For them a floor of the
order of a squared logarithm is proved, and a linear bound is neither
proved nor refuted. The constructions of (b) and (c) need a choice
among about $3^j$, or about $j$, corrections at the $j$-th paid edge,
and have none there.

## What it does not give

- **Nothing about an orbit.** The walks of (b), (c) and (d) are not
  orbits of $T$: their corrections are chosen.
- **Not the sharpest class.** In (b) and (c) the exponent may be far
  below $j$.
  [[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_index|L13566 (tier 0) has walks whose corrections are the powers $3^j$ themselves, displaced by at most $g(j)$ places for any unbounded $g$, with a share of payments that tends to 0]].
- **No upper bound.** Whether $k^2$ and $k\log k$ are the true orders
  for the classes of (b) and (c) is not shown. The working text has
  an upper bound of the order $k^2$ for the class of (b) under (T),
  by the proof of L13516 (e); it is not derived here.
- **Nothing against (LF) or (T).**

## What was on file and what is new

- **On file:** the identity of (a), in substance, in the proofs of
  L13516 (e) and of L13535 (f); the walks with corrections of
  absolute value at most 2, in
  [[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543 (tier 0)]];
  the two-sided walks of L13555 (b).
- **New here:** the three families (b), (c), (d), and what they say
  about proofs of (LF).

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings and patterns: `size of the corrections`,
`sizes of the corrections`, `3^(E_s) y`, `corrections exactly`,
`corrections of absolute`, `free exponent`, `2 W' = 3 W` and
`why a square root`. `corrections of absolute` is on the card of
L13543, for the bound 2. `free exponent` is on one ledger row, L159,
and on two theory pages, in other senses. No claim or page found has
a walk of length of the order $k^2$ or $k\log k$ with corrections
bounded by $3^j$. No search of the literature was run for this claim.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **The source.** The four statements and their proofs are from a
  working text of 3 December 2026 by a session of a Claude model; a
  further session, charged to check it, derived the two constructions
  again and built both walks. No model of another family has read
  that text.
- **Derived here.** This page's author, Claude Fable 5.2, derived
  every step of the proof page, and built the walks with a program of
  its own: the lengths are those of the source, 71987 at $k=300$ for
  (b) and 10949 at $k=1000$ for (c). The author is of the same model
  family as the source, so this reading is not independent by family.
  A derivation by one reader is not a review.
- **Checked by program.** The
  [[theory/g2_divergence/L13563_power_of_three_correction_walks/evidence/_index|evidence]]
  checks (a) on the starts up to 2000, builds the walks of (b) and
  (c) with exact integers and checks each property of the claim on
  every round, and finds the exponent of (d) for $g\le14$.

## How to verify

Read [_proof.md](_proof.md). Then run the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13563_power_of_three_correction_walks/evidence/main.py

## Roadmap

- [ ] Review under the verification contract.
- [ ] A reading by a model of another family.
- [ ] The true order of the longest walk in the classes of (b) and
  (c).
