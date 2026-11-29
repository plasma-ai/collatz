---
name: theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling
desc: |
  A positive cycle whose circuits all have k >= 13 odd steps and one of
  the two gap lengths nearest the critical one must be long: its number K
  of odd steps satisfies an explicit inequality that fails once k passes
  about five times the square root of log2 K. The proof sets the kernel
  floor of L13484 against the ceiling that L3 and L328 give for the least
  element, and uses L13483 with Hercher's count of at least 92 local
  minima where the numbers of circuits and of long gaps share a large
  factor.
tags: []
sources: []
id: L13485
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, fix an integer k >= 13 and put lam = floor(k log2 3),
  l = lam - k and eps = k log2 3 - lam. Let a positive T-cycle have, over
  one least period, a parity word that is a concatenation of m circuits,
  each circuit being k odd steps followed by l or l+1 even steps, and let
  K = m k be its number of odd steps. Then for every integer r >= 1 with
  (2r+1)^2 16^r <= 2^lam:
  (143/10) log2 K + 15/2 > (lam - 2 - 2 eps) r - eps - 2 log2(2r+1) - 1.
  The order of the two gap lengths along the cycle is arbitrary.
  [map: T]
status: proved
tier: 0
depends_on:
  - L3
  - L328
  - L13483
  - L13484
created: 2026-11-29T07:02:49Z
updated: 2026-11-29T08:16:58Z
---

# theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/_proof|_proof]]: Proof of the run-length ceiling: the ceiling for the least element from
L3 and L328, the main case from the kernel floor of L13484, the
remaining case excluded by the occupancy floor of L13483 at level 6
with Hercher's count of local minima, and the reading of the bound at
the largest admissible level.

[[theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/evidence/_index|evidence/]]: Certified interval arithmetic for the run-length ceiling: the constant
of the ceiling, the inequality that excludes the remaining case, the
monotonicity of the bound in its level, and the thresholds the claim
page tabulates.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. In a cycle, a **circuit** is a maximal
run of odd steps followed by the maximal run of even steps after it. Fix
an integer `k >= 13` and put

    lam = floor(k log2 3),    l = lam - k,    eps = k log2 3 - lam.

The claim concerns the positive cycles in which every circuit has
exactly k odd steps and either l or l+1 even steps. Let m be the number
of circuits in one least period and `K = m k` the number of odd steps.

**Claim.** For every integer `r >= 1` with `(2r+1)^2 16^r <= 2^lam`,

    (143/10) log2 K + 15/2
        > (lam - 2 - 2 eps) r - eps - 2 log2(2r+1) - 1.

Nothing is assumed about the order in which the two gap lengths occur.

**Reading.** The right side, at the largest allowed r, is
`lam^2 / 4 - O(lam log lam)`. So a cycle of this shape with run length k
has `log2 K` of order `k^2`; equivalently, for a given K the family is
empty once k passes about five times the square root of `log2 K`. The
evidence computes exact thresholds. If `log2 K <= X`, no such cycle
exists with `k >= k_0`:

| X | `k_0` |
| --- | --- |
| 36 | 35 |
| 50 | 40 |
| 100 | 53 |
| 300 | 89 |
| 1000 | 158 |
| 10000 | 486 |

In the other direction the claim forces `log2 K > 63` at `k = 43`,
`log2 K > 388` at `k = 100` and `log2 K > 1634` at `k = 200`.

**Standing and dependencies.** Proved, tier 0 (author-recorded). The
proof composes four claims and one published theorem, each read live at
its own standing.

**Dependency roles.**
[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_index|L13484 supplies the floor for the least element]],
at tier 1, when `2r < m / gcd(m, m1)`.
[[theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_index|L13483 supplies a second floor]],
at tier 1, used at level 1 to compare the least element with
`(2r+1) 4^r` and at level 6 in the remaining case.
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 supplies the approximation form of the cycle identity]],
at tier 0, and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective irrationality measure of log2 3]],
at tier 1; together they bound the least element from above.
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23 supplies at least 92 local minima]],
consumed as published at the library card's standing; the proof needs
only more than 64, and uses it in the remaining case alone.

This composition carries no independent-verification or Lean warrant.

**Significance.** A uniform exclusion, in the number of circuits and in
the order of the gaps, on a family with up to `2^m` gap words for each
pair (k, m). It does not reach a fixed k: for each k it leaves all
sufficiently long cycles. It is a statement about this family only;
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] is
context, not an input or a conclusion.

**How to verify.** Read [_proof.md](_proof.md). Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/evidence/main.py

The [[theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/evidence/_index|evidence index]]
states what the run checks: the constants of the proof and the table
above, in certified interval arithmetic. It does not rerun the evidence
of the four claims or Hercher's computation.

## Roadmap

No mathematical gap remains in this composition on the stated inputs.
Its standing is author-recorded: L3 is consumed at tier 0, so a review
of this composition could not give it a higher tier while L3 stands
there. It also inherits the source qualifications of Hercher's theorem.
The bound says nothing for a fixed run length and all cycle lengths;
the [L13484 proof page](../L13484_equal_run_cycle_kernel_floor/_proof.md)
states where its argument stops.
