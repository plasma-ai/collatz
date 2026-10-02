---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/small_m_exact_cvp_compressions
desc: |
  Closed (refuted): exact CVP via structured classes at small-m compressions.
  The monomial hope is exactly falsified — canonical Gauss reduction
  of the m = 3 kernel basis leaves the signed 2-3-monomial class in
  111/111 toy splits (first kill at (3,7): remainder primes 11, 17).
  The unreduced monomial basis formula itself is verified and kept.
  Reopen only with a non-monomial exact form (piecewise
  continued-fraction or symbolic-Gauss) proved at toys first.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-31T15:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/small_m_exact_cvp_compressions

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/small_m_exact_cvp_compressions/evidence/_index|evidence/]]: The monomial-reduction kill: exact Gauss reduction over all 111
three-block splits of four toy cells, 20 training + 91 held-out —
the reduced basis leaves the signed 2-3-monomial class in every
case; complete exact coset distance tables pass their checks.
Exit 0 = green.

***

**Status: dead.** Tier-0 throughout. The idea as posed: compress the
closure kernel to small block count m, where exact CVP over the
compressed 2D lattice might admit a closed form in signed 2-3
monomials that scales to the corner.

## What is verified and kept

For an m = 3 split the kernel 3^k2 z1 + 2^A1 z2 = 0 (mod N) has the
exact monomial basis b1 = (2^A1, -3^k2), b2 = (3^(K-k2), -2^(A-A1)),
with determinant |2^A - 3^K| — verified in all 111 positive
three-block splits of (3,7), (4,9), (4,11) and twin (7,11)
(`evidence/probe.py`, `evidence/assets/cvp_compression_census.json`). The coset (the phase) rides
the compression identically on the twin's 45 splits — the construction
is a twin-safe router, not an exclusion.

## The obstruction (why dead)

The scaling hope — that canonical Lagrange-Gauss reduction keeps every
nonzero coordinate a signed 2-3 monomial, so no non-monomial remainder
data are needed — fails in 111/111 cases, 20/20 training and 91/91
held-out. The first cell already kills it: (K,A) = (3,7),
k = (1,1,1), e = (1,1,2), basis ((4,-3),(9,-32)), Gauss quotient 5,
reduced basis ((4,-3),(-11,-17)) — the primes 11 and 17 are
non-monomial remainder data. Exact toy CVP exists algorithmically, but
its reduced data leave the claimed class, so nothing here scales past
enumeration; per-source use additionally hits the cover-pricing fence.

## Reopen condition

A non-monomial exact form — a piecewise continued-fraction formula, a
symbolic Gauss algorithm over the sparse product, or a uniform theorem
on the final carry set — proved at the same toy battery BEFORE any
corner spend. Those shapes are outside the probed claim and were not
tested; absent one of them, the path stays closed.

## Lens, twin, fences

The lattice basis alone is sign-blind; the phase enters only through
the chosen translated coset, and the probed version never reached a
phase-consuming decider. Twin: rides identically (recorded above), as
routing must. No divisor named, no expected count, no real relaxation
(L5/L118/L167 respected, tier 0 read live from `collatz/lemmas.md`).
