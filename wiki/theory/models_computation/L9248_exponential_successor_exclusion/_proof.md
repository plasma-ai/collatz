---
name: theory/models_computation/L9248_exponential_successor_exclusion/_proof
title: "Proof: Exponential cofactors are not closed under boundary successors"
desc: "A ternary valuation excludes every exponential-cofactor successor once the current boundary exponent is at least two."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Proof: Exponential cofactors are not closed under boundary successors

***

For the native even branch, its value plus one is
\((3^{s+\epsilon}w+1)/4\). The following odd run has length
\(t=v_2(3^{s+\epsilon}w+1)-2\), and its endpoint plus one is
\(3^t w'\) with the stated odd \(w'\). Moreover

\[
1+2^{t+3}w'=3+2\cdot3^{s+\epsilon}w
=3(1+2\cdot3^{s+\epsilon-1}w).
\]

If \(s+\epsilon\ge2\), the parenthesis is one modulo three. But an
exponential successor would give
\(1+2^{t+3}w'=9^{2^t v}\), whose ternary valuation
\(2^{t+1}v\) is at least two. This is a contradiction.
Every initial normalized boundary has \(s=H\ge4\), so its first
successor is excluded. Any later return to this exponential family must
come from a boundary with \(s+\epsilon\le1\); occurrence of such a
return is not proved.
