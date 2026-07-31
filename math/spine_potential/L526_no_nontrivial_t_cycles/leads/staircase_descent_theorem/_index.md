---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem
desc: |
  Open lead (designed, missing mathematics): a descent theorem for
  vanishing sums of the closure lift's staircase shape — every
  vanishing signed 2-3-monomial sum of the step-2 shape decomposes
  into cell-relation applications plus relations from an explicitly
  bounded family. The naive form (no staircase constraint) is FALSE
  by the binary-expansion-of-3^k counterexample; the theorem must
  consume the staircase. The toy-cell decomposition census is done:
  no fixed tiny block bound is natural — nine of the inhabited twin's
  eleven lifts are minimal zero relations of length 11–17 with no
  proper zero subsum. The next step is definitional: fix the allowed
  cell-relation application and a cell-dependent bound before any
  further census.
tags: []
sources: []
status: open
created: 2026-07-31T15:05:00Z
updated: 2026-07-31T16:10:51Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem/evidence/_index|evidence/]]: The toy-cell decomposition census. probe.py expands every exact
closure on the toy battery (exhaustive through the 203,490 words of
(13,21)) as a signed 2-3-monomial multiset, enumerates all zero
subsums, computes optimal maximum block lengths, and records the
binary-expansion-of-3^k length calibration for k <= 20. Exit 0 from
this location; run.log ends PROBE_OK.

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

## First construction step — done, with a decisive output

The toy-cell decomposition census is executed (`evidence/probe.py`,
`evidence/run.log`): every exact closure on the toy battery expanded
as a signed multiset of 2^a·3^b monomials (x in binary), every zero
subsum enumerated, and the smallest possible maximum block length of
an exact partition computed — exhaustive through the 203,490 words of
(13,21). The falsifier-sized proxy "every toy lift partitions into
zero blocks of length at most 6" is FALSE on the inhabited twin: nine
of (7,11)'s eleven lifts have NO proper zero subsum at all — they are
minimal zero relations of length 11, 13, or 17 — and the other two
have optimal maximum block length 11; the (2,3) controls need at most
6, the trivial forward controls (1,2), (2,4) need 3 and 4. The
binary-expansion calibration reaches minimal length 18 by k = 19, 20,
non-monotonically: no fixed tiny bound is natural even before the
staircase constraint. The twin is not a counterexample to the
unrestricted designed statement — a true theorem may route inhabited
lifts into an explicit exceptional family or carry a cell-dependent
bound — but the census fixes the earliest unsupported joint: the
allowed "cell-relation application" and the quantitative meaning of
"bounded family" must be DEFINED before any further census, since
absent the definition any finite relation can be declared an
exceptional family post hoc. That definition task is now the lead's
next step.

## Lens, twin, fences

Sign-site: the +1 enters as the carry monomials of the lift (the
staircase exists because each odd step adds +1); the descent, if it
lands, is a router — twin fibers transport as correctness controls,
never as exclusions (the twin's inhabited cells must decompose
honestly). Names no divisor, consumes no expected count, makes no real
relaxation (L5/L118/L167 respected, tier 1 read live). Not a carry
form; no cover constructed.
