---
name: theory/models_computation/L10899_quadratic_binary_recurrence_rigidity/_proof
title: "Quadratic binary recurrence rigidity: proof"
desc: "The symmetric-square representation forces a sufficiently long binary recurrence prefix to extend as a binary eventually periodic sequence."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-10-28T22:54:28Z
---

# Quadratic binary recurrence rigidity: proof

***

Normalize the leading coefficient to one and realize the recurrence
in a rational vector space V of dimension h.
The sequence `b_n^2-b_n` is a matrix coefficient on `Sym^2(V) direct-sum V`,
of dimension `h(h+1)/2+h=D(h)`. Cayley--Hamilton gives a monic rational
recurrence of order at most D(h) for that sequence. The first D(h) values
are zero because the retained prefix is binary, so all values are zero.
Every b_n is therefore 0 or 1. The h-bit recurrence state has only finitely
many possibilities, and its update is deterministic. The extension is
eventually periodic. Its minimal polynomial divides `X^a(X^b-1)` for some
a,b, proving the asserted form. This uses neither an infinite ordinary
source nor a premise that the actual orbit terminates.
