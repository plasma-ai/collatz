---
name: research/wall/wallk/mirror_calculus_package_l563/leads/nk_departure_chain_naming
desc: |
  Open lead: the source calls L563 clause (e)'s law "the departure
  chain's one-step renewal kernel", but nothing accessible defines
  the chain, a maximal depth-two run, or the class names L/X/x/S;
  the clause is filed as a self-contained 2-adic lemma with the
  names as labels. The uniformity hypothesis is load-bearing: the
  law fails on the displayed mod-32 refinements, though some proper
  2-adic refinements preserve it.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T12:55:00Z
updated: 2026-10-07T21:08:15Z
---

# research/wall/wallk/mirror_calculus_package_l563/leads/nk_departure_chain_naming

[[research/wall/wallk/mirror_calculus_package_l563/leads/_index|..]]

***

**Status: open.**

**Where it points.** L563 clause (e) proves the exact class law
`(4/7, 1/7, 1/7, 1/7)` for entries `x == 3 (mod 8)` under 2-adically uniform
entries, with `P(k >= j) = 4 * 2^(-3j)` for `j >= 1`. The source package L563
reconstructs names this "the departure chain's one-step renewal kernel" —
but no accessible material defines the departure chain, "a maximal depth-two
run", or what the class names `L`, `X`, `x`, `S` departure INTO. The clause
is filed as the self-contained 2-adic lemma it provably is, the class names
retained only as labels.

**What it rests on.** The lemma itself is proved and machine-checked in L563
(clause (e), proof section (e), evidence `section_nk`); only the chain-level
interpretation is missing.

**The uniformity hypothesis, the sharp edge.** The law does not survive the
displayed mod-32 refinements of the stratum: on `x == 11 (mod 32)` the class
is `L` with probability 1, on `x == 27 (mod 32)` the `k = 1` law is `(0, 1/3, 1/3, 1/3)`,
and `x == 3, 19 (mod 32)` admit no `k >= 1` entries at all. Pointwise use of
NK, or use on those sub-strata, is therefore barred. No stronger
irreducibility holds: L563 records proper 2-adic refinements that preserve
the kernel (refining by the normalized odd part mod 8 halves every
`(k, class)` cylinder), so a sub-stratum use must check its refinement.

**What would upgrade it.** A definition of the departure chain — recovered
from outside this tree, or designed fresh and said to be fresh: the state
space the entries depart from, why `x == 3 (mod 8)` is the entry stratum, and
what renewal structure makes the kernel "one-step". With the chain on paper,
clause (e) upgrades from a labeled lemma to the source's named kernel, and the
renewal consequences (departure-time laws, stratum occupancies) become
statable claims.
