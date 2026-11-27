---
name: theory/models_computation/burst_compression/L4463_bounded_gap_signed_merge/_refutation
title: "Positive finite counterexamples at a fixed gap"
desc: "A bounded real signed deposit makes the primitive merge cost grow exponentially in the following block length."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Positive finite counterexamples at a fixed gap

***

Write the local signed recurrences as

$$f_2(\rho)=(9\rho+1)/8,\qquad f_3(\rho)=(27\rho-1)/16.$$

Start at zero; choose branch 2 when $\rho\leq-1/3$ and branch 3 otherwise.
The interval $[-1,1/11]$ is invariant: the two images of the respective
parts are $[-1,-1/4]$ and $(-5/8,1/11]$. Thus the length-$r$ word has
$0<|E|\leq2^L$ and $3^N/2^L\geq(9/8)^r$.

Prepend one depth-two burst. Its local deposit is 1 and its binary length
is 3. The two separate primitive deposits have product $|E|$, whereas
their merged deposit is $3^N+8E$. Therefore the merge ratio is at least

$$\frac{|3^N+8E|}{|E|}\geq (9/8)^r-8,$$

which is unbounded at the fixed gap $g=3$. Each finite whole word is
realized by the least positive odd residue

$$u_0=(2^{L+3}-(3^N+8E))(3^{N+2})^{-1}\pmod{2^{L+4}}.$$

The residue is odd and nonzero. Reversing the affine recurrences from the
odd final endpoint shows that every intermediate u is odd and that each
original burst has the requested depth and complete even tail one.
The exact checker also verifies those bursts directly in the original
map, for lengths 16,32,64,128. Positivity follows from $u_0\geq1$ and
the two forward maps on positive integers.

The originals vary with the finite word. This counterexample refutes a
uniform merge-cost lemma, not L528 or a fixed-original infinite statement.
The signed budget does not require this false merge lemma: it uses
[[theory/models_computation/burst_compression/L4462_signed_p5_group_budget/_index|source dominance and the subsum theorem]] instead. The analogous adaptive-prefix deletion cost and
the valid fixed-prefix deletion formula are retained in [[theory/models_computation/burst_compression/L4462_signed_p5_group_budget/source_costs|the source-cost calculation]].
