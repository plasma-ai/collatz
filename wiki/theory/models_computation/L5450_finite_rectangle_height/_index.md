---
name: theory/models_computation/L5450_finite_rectangle_height
title: "Finite rectangle relations have bounded well-founded height"
desc: |
  A well-founded union of m Cartesian products has no path longer than m
  edges. This excludes product-recognizable Collatz orders but does not
  exclude synchronous automatic orders.
tags: []
sources: []
id: L5450
statement: |
  Let X be a set and R = union_{i=1}^m A_i x B_i, where A_i,B_i are
  nonempty subsets of X and m is finite, possibly zero. Use x R y for an
  edge directed from x to y, and call R well founded if there is no
  infinite sequence x_0 R x_1 R x_2 R ... . Form the finite directed
  graph G on {1,...,m} with i -> j iff B_i intersects A_j. Then R is
  well founded iff G is acyclic. In that case every R-path has at most
  m edges. Consequently no well-founded finite union of global Cartesian
  products on the positive integers contains every nonterminal edge of
  the shortcut Collatz map, or even every odd edge with source greater
  than 1. This conclusion does not extend to all synchronous binary
  automatic relations: ordinary numerical greater-than is automatic,
  well founded, and has finite paths of unbounded length.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T14:39:55Z
---

# Finite rectangle relations have bounded well-founded height

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5450_finite_rectangle_height/_proof|_proof]]: Rectangle repetition closes a directed cycle; numerical order separates product recognizability from synchronous recognizability.

***

The obstruction concerns a fixed finite union of products on the whole
domain. The factors need not be regular. It does not concern a separate
decomposition at each word length, a synchronous product automaton, or
arbitrary regular languages of paired digits.

The distinction is decisive for the
[[research/models_computation/automatic_order_exploration/_index|automatic-order route]]:
the finite-product class cannot orient the required chains, whereas its
extension to all automatic relations already fails on numerical order.

**Standing and verification.** The elementary argument in
[the proof](_proof.md) is author-recorded, tier 0, with no independent review
or Lean warrant. It uses no computational premise. The separate research
evidence checks its numerical-order and odd-run calibrations; those finite
checks do not replace the proof.

## Roadmap

The stated finite-product obstruction is closed at author-recorded standing.
The existence of an unrestricted synchronous automatic Collatz order remains
open in the linked research page.
