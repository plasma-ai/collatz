---
name: theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor
desc: |
  Full-period logarithmic gap floor (GF+) for all (V2) positive rational
  cycles under L328: K < 100 m S_m, n < 273 m alpha^m, and for every
  N >= max(n, 4) and every starting phase,
  rho_N > (log2 N - 2 log2(log2 N) - 11.1) / log2 alpha.
tags: []
sources: []
id: L13581
statement: |
  T is the shortcut map on positive rationals with odd denominator, alpha =
  log2 3, and S_m = (alpha^m - 1)/(alpha - 1). Assume L328. Let C be any
  positive rational cycle of T (arbitrary period n >= 2, arbitrary reduced
  odd denominator q >= 1, arbitrary number of maximal odd runs m >= 1, and
  K odd elements) that satisfies (V2) at every point (y >= 2^(v_2(y)), where
  y = x + 1). Then:
  (1) K < 100 m S_m and n < 273 m alpha^m;
  (2) for every integer N >= max(n, 4) and every starting point on C, the
  number rho_N of gaps (maximal blocks of consecutive even terms) among the
  first N terms satisfies
  rho_N > (1 / log2 alpha) (log2 N - 2 log2(log2 N) - 11.1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-07T08:30:00Z
updated: 2026-12-07T08:23:06Z
---

# theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_proof|_proof]]: Proof of L13581: explicit L328 upper bounds K < 100 m S_m and
n < 273 m alpha^m for all m >= 1, and full-period gap lower bound across
all starting phases for N >= max(n, 4).

[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/evidence/_index|evidence/]]: 100-digit Decimal verification of every constant in L13581, direct
fixed-point checks for m = 1..500, and exact phase-by-phase gap counts
on sample (V2) positive rational cycles.

***

**Under `L328`, every `(V2)` positive rational cycle of arbitrary
denominator satisfies $n<273\,m\alpha^m$ and obeys the full-period
logarithmic gap floor `(GF+)` with leading slope $1/\log_2\alpha\approx 1.505$
from every starting phase.**

## Statement

$T$ is the shortcut map on positive rationals with odd denominator,
$\alpha=\log_2 3$, and $S_m=(\alpha^m-1)/(\alpha-1)$.

**Claim.** Assume
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]].
Let $C$ be any positive rational cycle of $T$ of arbitrary period
$n\ge2$, arbitrary reduced odd denominator $q\ge1$, arbitrary number of
maximal odd runs $m\ge1$, and $K$ odd elements, such that `(V2)` holds
at every point of $C$ ($y\ge 2^{v_2(y)}$ where $y=x+1$). Then:

1. $K<100\,m S_m$ and $n<273\,m\alpha^m$.
2. For every integer $N\ge\max(n,4)$ and every starting point on $C$,
   the number $\rho_N$ of gaps (maximal blocks of consecutive even
   terms) among the first $N$ terms satisfies

   $$
   \rho_N>\frac{1}{\log_2\alpha}\bigl(\log_2 N-2\log_2\log_2 N-11.1\bigr).
   $$

## What it says

**Eliminates all `(V2)` rational cycles as full-period counterexamples
to `(GF+)`.** Even though `(V2)` rational cycles exist for every $m$
with $K$ asymptotically attaining Simons–de Weger's ceiling
([[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]),
combining Simons–de Weger with `L328` bounds the period $n$ by
$273\,m\alpha^m$ uniformly in $m\ge1$ and independently of the reduced
denominator $q$. Once a window covers at least one full period
($N\ge\max(n,4)$), splitting on $n\le N/(4\log_2 N)$ versus
$n>N/(4\log_2 N)$ proves $\rho_N>(\log_2\alpha)^{-1}(\log_2 N-2\log_2\log_2 N-11.1)$
with no factor-$1/2$ slope loss.

**No hypothesis on the starting phase or the denominator $q$.** Because
$n<273\,m\alpha^m$ depends only on $m$ and because every $k=\lfloor N/n\rfloor$
full periods contribute at least $km$ gaps from any starting phase,
neither large denominators $q$ nor unfavorable cycle rotations can
suppress the full-period gap count.

## What it does not give

- **Nothing for sub-period prefixes $N<n$.** If a window stops before
  completing one full period of a large-period `(V2)` rational cycle,
  clause (2) does not apply; sub-period windows with sub-exponential
  real value are covered instead by
  [[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]].
- **Nothing for rational cycles violating `(V2)`.** Without `(V2)`,
  $m=1$ cycles of arbitrarily large period $n$ exist and violate both
  clauses.
- **No exclusion of integer cycles.** Clause (1) bounds $K$ and $n$ in
  terms of $m$, which does not rule out nontrivial integer cycles.

## What was on file and what is new

- **On file:**
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|the rational-twins research page]]
  recorded the implicit `L328` inequality
  $K<S_m\log_2(1+(360/\ln 2)m K^{133/10})$ proving finiteness for each
  fixed $m$, without deriving an explicit closed-form period ceiling in
  $m$ or a full-period gap floor for all $N\ge n$.
- **New here:** the explicit uniform bounds $K<100\,m S_m$ and
  $n<273\,m\alpha^m$ for all $m\ge1$, and the full-period `(GF+)`
  floor $\rho_N>(\log_2\alpha)^{-1}(\log_2 N-2\log_2\log_2 N-11.1)$
  for every $N\ge\max(n,4)$ and every starting phase.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g2_divergence/`,
`wiki/theory/g0_cycles/`, and
`wiki/research/g2_divergence/growth_ceiling_l984/` for `273 m`,
`100 m S_m`, `11.1`, and `full-period` `(GF+)` gap floors. No claim
card proved these explicit bounds.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof line by line on 2026-12-07 and verified
all constants for $m=1$ and $m\ge2$ in 60-digit arithmetic
(`refutation-failed`).

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
provides $|n/K-\log_2 3|>1/(360 K^{143/10})$, yielding the implicit
ceiling $K<S_m\log_2(1+(360/\ln 2)m K^{133/10})$.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (`L328` is already tier 1).
- [ ] Investigate whether sub-period prefixes ($N<n$) of `(V2)` cycles
  satisfy a matching logarithmic gap floor when $\log_2(P_0/q)\asymp N$.
