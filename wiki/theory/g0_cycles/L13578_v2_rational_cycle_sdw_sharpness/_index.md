---
name: theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness
desc: |
  Sharpness and asymptotic exactness of Simons-de Weger's ceiling K <= S_m
  log2(x_min + 1) on primitive (V2) positive rational cycles: unconditional
  ratio > 0.28 for all m >= 1, and ratio >= 1 - 100/m -> 1 for m >= 650
  under L328.
tags: []
sources: []
id: L13578
statement: |
  T is the shortcut map on positive rationals with odd denominator:
  T(x) = x/2 for even numerator and (3x + 1)/2 for odd numerator. Write a
  positive rational cycle of T as m >= 1 maximal odd runs and even gaps
  O^(k_1) E^(l_1) ... O^(k_m) E^(l_m) (k_i, l_i >= 1), with K = sum k_i,
  period n = K + sum l_i, Delta = 2^n - 3^K > 0, alpha = log2 3, and
  S_m = (alpha^m - 1)/(alpha - 1). At head i, write y_i = x_i + 1 =
  2^(k_i) a_i with v_2(a_i) = 0; condition (V2) (y >= 2^(v_2(y)) at every
  cycle point) holds iff a_i >= 1 for all 1 <= i <= m, and x_min = min_i x_i
  is the least cycle element. Every (V2) positive rational cycle satisfies
  K <= S_m log2(x_min + 1).
  (a) Unconditional uniform sharpness: for every integer m >= 1, there
  exists a primitive m-run positive rational cycle satisfying (V2) at every
  point with K / (S_m log2(x_min + 1)) > 0.28. (No Diophantine irrationality
  measure is used; only the single convergent 1054/665 of log2 3 for
  m >= 14 and explicit cycles for 1 <= m <= 13.)
  (b) Asymptotic exactness of Simons-de Weger's constant 1 (under L328):
  for every integer m >= 650, there exists a primitive m-run positive
  rational cycle satisfying (V2) at every point with
  K / (S_m log2(x_min + 1)) >= 1 - 100/m. Consequently, the supremum over
  primitive m-run (V2) rational cycles of K / (S_m log2(x_min + 1)) tends
  to 1 as m -> infinity.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-07T08:18:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_proof|_proof]]: Proof of L13578: exact head formula on single-big-gap words, inductive
(V2) criterion for greedy run sequences, convergent Weyl-gap lemma,
unconditional sharpness for all m >= 1, and effective asymptotic
exactness >= 1 - 100/m for m >= 650 under L328.

[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence/_index|evidence/]]: Exact integer cycle verification and 100-digit Decimal constant checks for
L13578: uniform sharpness constants, explicit primitive (V2) witnesses for
m = 1..13 (plus m = 14, 16, 18, 20, 22), and effective asymptotic exactness
checks across m in [650, 1500].

***

**Simons–de Weger's ceiling $K\le S_m\log_2(x_{\min}+1)$ is attained
above $0.28$ unconditionally for every $m\ge1$ and approaches constant
$1$ asymptotically as $m\to\infty$ on primitive `(V2)` rational cycles.**

## Statement

$T$ is the shortcut map on positive rationals with odd denominator:
$T(x)=x/2$ when the numerator is even and $T(x)=(3x+1)/2$ when the
numerator is odd. Write the parity word of a positive rational cycle of
$T$ as $m\ge1$ maximal odd runs and even gaps
$O^{k_1}E^{l_1}\cdots O^{k_m}E^{l_m}$ ($k_i,l_i\ge1$), with
$K=\sum_{i=1}^m k_i$, period $n=K+\sum_{i=1}^m l_i$,
$\Delta=2^n-3^K>0$, $\alpha=\log_2 3$, and
$S_m=(\alpha^m-1)/(\alpha-1)$. At head $i$ (the start of odd run $i$),
write $y_i=x_i+1=2^{k_i}a_i$ with $v_2(a_i)=0$; condition `(V2)`
($y\ge 2^{v_2(y)}$ at every cycle point) holds if and only if $a_i\ge1$
for all $1\le i\le m$. Put $x_{\min}=\min_i x_i$. Every `(V2)` positive
rational cycle satisfies the Simons–de Weger ceiling
$K\le S_m\log_2(x_{\min}+1)$.

**Claim.**

- **(a) Unconditional uniform sharpness.** For every integer $m\ge1$,
  there exists a primitive $m$-run positive rational cycle satisfying
  `(V2)` at every point ($a_i\ge1$ for all $1\le i\le m$) such that

  $$
  \frac{K}{S_m\log_2(x_{\min}+1)}>0.28.
  $$

  This clause uses no Diophantine irrationality measure: only the single
  continued-fraction convergent $1054/665$ of $\log_2 3$ for $m\ge14$
  and explicit cycles for $1\le m\le 13$.

- **(b) Asymptotic exactness of constant $1$ (under L328).** Assume
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]].
  For every integer $m\ge650$, there exists a primitive $m$-run positive
  rational cycle satisfying `(V2)` at every point such that

  $$
  \frac{K}{S_m\log_2(x_{\min}+1)}\ge 1-\frac{100}{m}.
  $$

  Consequently,

  $$
  \lim_{m\to\infty}
  \sup_{\substack{m\text{-run primitive (V2)}\\ \text{rational cycles}}}
  \frac{K}{S_m\log_2(x_{\min}+1)}=1.
  $$

## What it says

**Barrier against improving Simons–de Weger from `(V2)` alone.**
Simons–de Weger's `m`-cycle ceiling
([[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116]]) holds for
every positive rational cycle satisfying `(V2)` ($a_i\ge1$ at every
head), not only integer cycles. Clause (b) proves that the constant $1$
in $K\le S_m\log_2(x_{\min}+1)$ is asymptotically sharp on primitive
`(V2)` rational cycles: no proof whose sole arithmetic input is `(V2)`
can tighten the ceiling by any constant factor below $1$, even for
arbitrarily large $m$.

**Why the single-big-gap greedy construction works.** Setting
$l_1=\dots=l_{m-1}=1$ and $l_m=G\ge2$ automatically forces primitivity
and yields an exact closed form for $\delta y_1$, where
$\delta=1-3^K/2^n=1-2^{-\gamma}$. Starting with $k_1=b$ and choosing
greedy runs $k_{j+1}=\lfloor\alpha k_j-1\rfloor$ guarantees
$y_j\ge2^{k_j}$ inductively for all $j\le m$ from the single condition
$y_1\ge2^b$. Adjusting only the last run $k_m$ moves $K$ across an
interval of length $k_m$, and an elementary Weyl-gap lemma for
convergents of $\alpha=\log_2 3$ places $\gamma=\{-K\alpha\}$ inside a
narrow target window $I(b,\eta)$ where $y_1$ sits just above $2^b$.

## What it does not give

- **No construction of integer cycles.** All constructed cycles for
  $m\ge2$ are rational cycles with reduced denominator $q>1$; nothing
  here touches
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
- **No exclusion of `(V2)` rational cycles.** Sharpness shows that `(V2)`
  cycles exist near the ceiling; finite classification at small $m$ is
  treated separately in
  [[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_index|L13579]].
- **No explicit $1-100/m$ bound below $m=650$.** Clause (b) uses
  $b=\lfloor m/25\rfloor\ge26$ so that `L328`'s convergent gap bound
  drops below $|I(b,1/b)|$; for $1\le m<650$, clause (a) supplies the
  unconditional floor $>0.28$.

## What was on file and what is new

- **On file:**
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|the rational-twins research page]]
  proved the ceiling $K\le S_m\log_2(x_{\min}+1)$ for all `(V2)`
  rational cycles and left open whether primitive `(V2)` rational cycles
  exist for every $m$ with ratio bounded away from $0$, and whether the
  constant $1$ can be approached as $m\to\infty$.
- **New here:** unconditional existence with ratio $>0.28$ for every
  $m\ge1$, and effective asymptotic exactness $\ge1-100/m\to1$ for all
  $m\ge650$ under `L328`.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/research/g2_divergence/growth_ceiling_l984/`,
`wiki/research/kills_and_linear_floor/`, and `wiki/theory/g0_cycles/`
for `S_m log_2`, `1054/665`, `1 - 100/m`, and `asymptotic exactness`.
No claim card established sharpness or asymptotic exactness of the
Simons–de Weger ceiling on `(V2)` rational cycles.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof line by line on 2026-12-07 and verified
all constants and exact witnesses in 60-digit arithmetic
(`refutation-failed`).

**Dependency roles.** Clause (a) has no claim dependencies. Clause (b)
consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
through its continued-fraction denominator control form
$q_{r+1}<360 q_r^{133/10}$ for all $r\ge0$.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (`L328` is already tier 1).
- [ ] Determine whether adding a stronger arithmetic condition beyond
  `(V2)` strictly lowers the asymptotic constant below $1$ on rational
  cycles.
