---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/formulation
title: Probed formulation
desc: |
  The probed formulation, verbatim: signed 2-3-monomial expansion of
  every exact toy closure, exhaustive zero-subsum enumeration, optimal
  maximum block length, and the binary-expansion-of-3^k length
  calibration; the bound-6 proxy is falsifier-sized.
tags: []
sources: []
created: 2026-07-31T16:10:51Z
updated: 2026-07-31T16:10:51Z
---

# Probed formulation

***

Expand each exact closure as a signed multiset of 2^a 3^b monomials:
on the forward side S + x*3^K - x*2^A = 0, and on the twin side
S + x*2^A - x*3^K = 0, with x expanded in binary. Enumerate every zero
subsum and compute the smallest possible maximum block length in an
exact partition of the whole lift. The crude bounded-family
instantiation tested: every toy lift partitions into zero blocks of
length at most 6. Separately, for k <= 20, record the minimal length
1 + s_2(3^k) of 3^k = sum over bits. Length 6 is a falsifier-sized
proxy, not the unspecified bound in the open lead; its failure kills
only this instantiation.
