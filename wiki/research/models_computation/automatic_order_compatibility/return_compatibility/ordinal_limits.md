---
name: research/models_computation/automatic_order_compatibility/return_compatibility/ordinal_limits
title: "The exact limit gap after sparse finite deletion"
desc: "A same-integer avoidance argument proves every finite peel sparse; an automatic halving order shows why the countable union needs new input."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# The exact limit gap after sparse finite deletion

***

[[theory/models_computation/L7724_sparse_deletion_finite_fibres/_index|Sparse deletion]]
repairs the obstruction that an expanding segment might pass through the
already deleted set. After \(M\) prescribed low bits it leaves
\(L=\lceil cM\rceil\) free bits with \(c(1-\alpha)>2\alpha\).
Among at least \(2^L\) accepted ordinary candidates, only
\(O(M)2^{\alpha(L+2M+O(1))}=o(2^L)\) can meet the sparse set during
the first \(K\le M\) native steps. One fixed integer therefore avoids
it throughout the entire expanding segment. The proof preserves the
original realizer; it does not count only endpoints or switch integers.

For \(S_0=\varnothing\) and successive finite-fibre deletion sets
\(S_{j+1}\), every fixed finite stage is regular, downward closed and
power saving. No finite number of these strata covers the domain. If the
comparison is well founded, its element-rank supremum is at least
\(\omega\cdot2\). This is not a bound of \(\omega^2\), still less
\(\omega^\omega\).

Finite-fibre peeling is not identical to cuts below \(\omega j\) for
arbitrary partial orders. Take a chain of type \(\omega\), infinitely
many incomparable points above the whole chain, and one last point above
all of them. The first peel removes the chain. The second removes the
incomparable points but leaves the last point, whose rank is
\(\omega+1<\omega\cdot2\). The third removes it. A three-tag unary
presentation makes this example automatic, so automaticity alone does
not repair that inference.

The stronger
[[theory/models_computation/L7725_automatic_halving_sparse_peels/_index|direct LSB halving control]]
has order type \(\omega^2\), includes all even edges, and has regular
peels \(S_k=\{n:A(n)\le k\}\) with
\(|S_k\cap[1,X]|\le4k\sqrt X\). Their union is the entire domain.
Even a regular limit and a uniform exponent do not control the constants.
The example fails \(3\to5\), locating the missing use of odd edges.

The open input is a structural or quantitative control on escape to later
strata derived from the fixed comparison automaton and actual odd edges.
The finite counting argument supplies none. External ceilings on automatic
ordinal ranks are not used as premises and cannot turn the retained finite
iteration into a contradiction by themselves.

The first avoidance calibration uses the regular set of integers with at
most two binary ones. Exact EOO segments with 2, 8, 32, 128 and 512 blocks
avoid this set at every native intermediate. The largest segment has 1536
steps and binary length gain 87; every value has at least 1478 one bits.
Its integer source parameters are reconstructed by the portable evidence.
The general theorem rests on the counting proof, not this finite check.
