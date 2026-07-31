---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem
desc: |
  Open lead (designed, missing mathematics): a descent theorem for
  vanishing sums of the closure lift's staircase shape — every
  vanishing signed 2-3-monomial sum of the step-2 shape decomposes
  into cell-relation applications plus relations from an explicitly
  bounded family. The naive form (no staircase constraint) is FALSE
  by the binary-expansion-of-3^k counterexample; the theorem must
  consume the staircase. First step: the toy-cell decomposition
  census.
tags: []
sources: []
status: open
created: 2026-07-31T15:05:00Z
updated: 2026-07-31T15:05:00Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

***

**Status: open.** Tier-0 throughout; a designed lead — it names missing
mathematics in the anatomy contract's form, never asserts it exists.

## What must exist

Via L2 (tier 2, read live from `math/lemmas.md`) the corner closure
demand is exactly a char-0 vanishing-sum event: the signed
2-3-monomial lift S(w) - x·2^A + x·3^K = 0, with the window rows
(L371 tier 1; the corner caps at their stated tier and hypotheses)
bounding the x-side to O(150) monomials beside the K-term staircase.
The missing theorem: every vanishing sum of this step-2 staircase
shape decomposes into (i) applications of the cell relation
2^A <-> 3^K and (ii) relations drawn from an explicitly bounded family
(bounded determinant strip, bounded order, or bounded height).

## What it delivers, and why it is priced as new mathematics

Delivered, the hit event at the distinguished phase t = 0 routes into
enumerable strata — and both flanks already stand in-tree: the
small_order_strata_sieve's corner scan (orders through 100000 empty at
the full modulus) and the exact determinant-strip corollary kill the
bounded families the descent would route to, factorization-free. The
naive descent (no staircase constraint) is FALSE: the binary expansion
of 3^k yields vanishing configurations of unbounded minimal length
outside any bounded family, so the theorem must consume the staircase
constraint itself. No published parent exists — the
Mann/Conway-Jones/Lam-Leung/Dvornicich-Zannier classification is
char-0 cyclotomic at small length (dozens of terms), against a
staircase demand of length ~2·10^20 — so the gap is genuinely new
mathematics, priced as the mountain of its chain.

## First construction step

The toy-cell decomposition census: at cells small enough for
exhaustion, enumerate every vanishing sum of the staircase shape and
test whether it decomposes into cell-relation applications plus
bounded-family relations — a toy-priced falsifier of the weakest
joint before any general attempt.

## Lens, twin, fences

Sign-site: the +1 enters as the carry monomials of the lift (the
staircase exists because each odd step adds +1); the descent, if it
lands, is a router — twin fibers transport as correctness controls,
never as exclusions (the twin's inhabited cells must decompose
honestly). Names no divisor, consumes no expected count, makes no real
relaxation (L5/L118/L167 respected, tier 1 read live). Not a carry
form; no cover constructed.
