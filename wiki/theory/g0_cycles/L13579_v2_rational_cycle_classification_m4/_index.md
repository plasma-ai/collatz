---
name: theory/g0_cycles/L13579_v2_rational_cycle_classification_m4
desc: |
  Complete certified classification of all primitive (V2) positive rational
  cycles across all periods n >= 1 for m = 1, 2, 3, 4 under L328: exactly
  1, 5, 35, and 1833 primitive cycles, with max realized (K, n) = (1, 2),
  (5, 8), (17, 27), and (41, 65).
tags: []
sources: []
id: L13579
statement: |
  T is the shortcut map on positive rationals with odd denominator. Write a
  positive rational cycle of T up to cyclic rotation as m >= 1 maximal odd
  runs and even gaps O^(k_1) E^(l_1) ... O^(k_m) E^(l_m) (k_i, l_i >= 1),
  with K = sum k_i, period n = K + sum l_i, Delta = 2^n - 3^K > 0,
  Lambda = n ln 2 - K ln 3 > 0, alpha = log2 3, and
  S_m = (alpha^m - 1)/(alpha - 1). Condition (V2) holds at every cycle point
  iff a_i >= 1 for all 1 <= i <= m, where y_i = x_i + 1 = 2^(k_i) a_i and
  v_2(a_i) = 0.
  Assume L328. Across ALL periods n >= 1, the set of primitive (V2)
  positive rational cycles with m in {1, 2, 3, 4} runs (up to cyclic
  rotation) is finite and satisfies:
  - L328 forces K <= 96, 310, 693, 1356 for m = 1, 2, 3, 4 respectively;
  - the joint constraint 0 < Lambda < m and K <= S_m log2(1 + m/Lambda)
    leaves exactly 2, 11, 33, 84 surviving (K, n) pairs with maximum
    surviving K = 1, 10, 29, 46 for m = 1, 2, 3, 4 respectively;
  - the exact number of primitive (V2) positive rational cycles across all
    n >= 1 is 1 (for m = 1), 5 (for m = 2), 35 (for m = 3), and 1833
    (for m = 4), with maximum realized (K, n) equal to (1, 2), (5, 8),
    (17, 27), and (41, 65) respectively.
  For m = 2, the 5 primitive cycles lie at (K, n) = (3, 5) (1 cycle) and
  (5, 8) (4 cycles), plus 1 non-primitive double of {1, 2} at (2, 4). For
  m = 4, the 1833 primitive cycles lie across 9 cells: (6, 10): 1,
  (8, 13): 11, (10, 16): 83, (13, 21): 1, (15, 24): 26, (17, 27): 1435,
  (22, 35): 1, (29, 46): 219, and (41, 65): 56 (with 122 primitive cycles
  at n <= 25), plus 6 non-primitive cycles.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-07T08:22:00Z
updated: 2026-12-07T08:23:06Z
---

# theory/g0_cycles/L13579_v2_rational_cycle_classification_m4

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_proof|_proof]]: Proof of L13579: derivation of the Lambda and Simons-de Weger bounds on
(V2) rational cycles, L328 upper bounds on K for m = 1..4, sound
recursive head pruning, and exact finite integer enumeration.

[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/evidence/_index|evidence/]]: Pure-Python exact integer classification of all primitive (V2) positive
rational cycles for m = 1, 2, 3, 4 across all surviving (K, n) pairs under
L328, with explicit divisibility, closure, oddness, and a_j >= 1 checks.

***

**Under `L328`, all primitive `(V2)` positive rational cycles across all
periods $n\ge1$ for $m=1,2,3,4$ number exactly `1, 5, 35, 1833`, ending
at $(K,n)=(1,2)$, $(5,8)$, $(17,27)$, and $(41,65)$.**

## Statement

$T$ is the shortcut map on positive rationals with odd denominator.
Write a positive rational cycle of $T$ up to cyclic rotation as $m\ge1$
maximal odd runs and even gaps
$O^{k_1}E^{l_1}\cdots O^{k_m}E^{l_m}$ ($k_i,l_i\ge1$), with
$K=\sum_{i=1}^m k_i$, period $n=K+\sum_{i=1}^m l_i$,
$\Delta=2^n-3^K>0$, $\Lambda=n\ln 2-K\ln 3>0$, $\alpha=\log_2 3$, and
$S_m=(\alpha^m-1)/(\alpha-1)$. At head $i$, write
$y_i=x_i+1=2^{k_i}a_i$ with $v_2(a_i)=0$; condition `(V2)` holds at
every cycle point if and only if $a_i\ge1$ for all $1\le i\le m$.

**Claim.** Assume
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]].
Up to cyclic rotation, the complete set of primitive `(V2)` positive
rational cycles with $m\in\{1,2,3,4\}$ runs across **all** periods
$n\ge1$ is finite and satisfies:

| $m$ | `L328` upper bound on $K$ | Surviving $(K,n)$ pairs | Max surviving $K$ | Primitive `(V2)` cycles (all $n$) | Non-primitive `(V2)` cycles | Max realized $(K,n)$ |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 96 | 2 | 1 | **1** | 0 | $(1,2)$ |
| 2 | 310 | 11 | 10 | **5** | 1 | $(5,8)$ |
| 3 | 693 | 33 | 29 | **35** | 1 | $(17,27)$ |
| 4 | 1356 | 84 | 46 | **1,833** | 6 | $(41,65)$ |

Specifically:

- For $m=1$, the unique `(V2)` cycle is $\{1,2\}$ at $(1,2)$.
- For $m=2$, the $5$ primitive cycles lie at $(3,5)$ ($1$ cycle) and
  $(5,8)$ ($4$ cycles); the unique non-primitive cycle is the double of
  $\{1,2\}$ at $(2,4)$.
- For $m=3$, all $35$ primitive cycles have $n\le27$ and $K\le17$; the
  unique non-primitive cycle is the triple of $\{1,2\}$ at $(3,6)$.
- For $m=4$, all $1{,}833$ primitive cycles have $n\le65$ and $K\le41$,
  distributed across exactly $9$ cells:
  $(6,10):1$, $(8,13):11$, $(10,16):83$, $(13,21):1$, $(15,24):26$,
  $(17,27):1435$, $(22,35):1$, $(29,46):219$, and $(41,65):56$
  (of which $122$ have $n\le25$), plus $6$ non-primitive cycles (the
  quadruple of $\{1,2\}$ and the doubles of the $5$ primitive $m=2$
  cycles).

## What it says

**Completes the finite census of `(V2)` rational cycles for $m\le4$.**
Every `(V2)` cycle satisfies both $\Lambda<m/x_{\min}$ and
$K\le S_m\log_2(x_{\min}+1)$. Combined with `L328`, this yields a
finite ceiling on $K$ for every fixed $m$, and the tighter joint bound
$K\le S_m\log_2(1+m/\Lambda)$ eliminates almost all $(K,n)$ pairs
below that ceiling: only `2, 11, 33, 84` pairs survive for
$m=1,2,3,4$, with maximum surviving $K$ dropping from `96, 310, 693, 1356`
down to `1, 10, 29, 46`. Rotating to place the minimal head at index $1$
then bounds $(k_1,l_1,\dots,k_m,l_m)$ inductively without losing any
solution, allowing complete exact-integer enumeration in under a second.

**Closes open finite gaps on record.** For $m=2$, the previous search
stopped at $n\le120$ while `L328` required $n\le494$; no cycles exist
past $n=8$. For $m=3$ and $m=4$, the previously unverified counts of
$35$ ($n\le34$) and $122$ ($n\le25$) are confirmed in exact integer
arithmetic and extended to all $n\ge1$.

## What it does not give

- **Nothing for $m\ge5$.** For every $m\ge1$,
  [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]
  proves that primitive `(V2)` rational cycles exist near the
  Simons–de Weger ceiling; finiteness still holds for each fixed $m$
  under `L328`, but exact counts for $m\ge5$ are not computed here.
- **Nothing for rational cycles that violate `(V2)`.** Removing `(V2)`
  admits infinitely many cycles even at $m=1$.
- **Unconditional without `L328` only up to the scanned range.** The
  exhaustion over all $n\ge1$ relies on `L328` to cap $K$.

## What was on file and what is new

- **On file:**
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|the rational-twins research page]]
  and
  [[research/kills_and_linear_floor/next_steps|the next-steps page (Step 4)]]
  established finiteness for every fixed $m$ under `L328`, classified
  $m=1$, searched $m=2$ only to $n\le120$ (leaving $121\le n\le494$
  open), and recorded unverified small-$n$ counts for $m=3$ ($n\le34$)
  and $m=4$ ($n\le25$).
- **New here:** complete certified classification across all $n\ge1$
  for $m=1,2,3,4$ (`1, 5, 35, 1833` primitive cycles) with exact
  surviving-pair counts (`2, 11, 33, 84`), full $m=4$ cell breakdown,
  and exact integer verification of divisibility, closure, oddness, and
  $a_j\ge1$.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/research/g2_divergence/growth_ceiling_l984/`,
`wiki/research/kills_and_linear_floor/`, and `wiki/theory/g0_cycles/`
for `1833`, `(41, 65)`, `84` surviving pairs, and `m = 4` `(V2)`
classification. No claim card completed the $m\le4$ classification.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof and pruning bounds on 2026-12-07,
independently confirmed `1, 5, 35` by unpruned full-orbit enumeration
for $m=1,2,3$, and verified exact closure and oddness of all `1833`
primitive $m=4$ cycles (`122` at $n\le25$) (`refutation-failed`).

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
provides $|n/K-\log_2 3|>1/(360 K^{143/10})$, capping $K$ at
`96, 310, 693, 1356`.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (`L328` is already tier 1).
- [ ] Extend the certified classification to $m=5$ if an explicit
  small-$m$ benchmark is needed for future cycle filters.
