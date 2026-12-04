---
name: theory/models_computation/ordered_phase_cover/L11002_ordinary_gap_chains/_proof
desc: Proof with exact scope, original-unit arithmetic, and control checks.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# theory/models_computation/ordered_phase_cover/L11002_ordinary_gap_chains/_proof

***

## Original phases and monotone pieces

Let sigma_q be the exponent at sorted input rank q, tau_q the incoming
exponent at sorted target rank q, and pi the successor permutation.
Each fixed-exponent affine map is strictly increasing, so pi matches the
nth occurrence of each exponent in sigma to its nth occurrence in tau.
Cut whenever sigma changes or pi(q+1) differs from pi(q)+1. The resulting
B intervals are the maximal pieces in the statement. A permutation with
B=1 is the identity and constant exponent; it cannot be an r>=2 primitive
cycle. No bounded alphabet or bounded B is assumed. If runs(sigma) and runs(tau)
count their consecutive constant runs and k is the number of distinct letters,
then B-1<=runs(sigma)-1+runs(tau)-k. Every image-adjacency break inside an
input run identifies, injectively, a nonfinal output run of the same letter;
there are runs(tau)-k such runs. This proves the bound without making the
same-letter subsequences contiguous.

On an uncut adjacent gap g_q define beta(q)=pi(q). Subtracting the two
native equations gives g_beta(q)=3g_q/2^{sigma_q}. Beta is a partial
injection on r-1 gaps, defined at exactly r-B of them. It has no directed
cycle, since a cycle of ell edges would give 3^ell=2^S. Therefore its
components are paths, in number (r-1)-(r-B)=B-1.

## Exact integer spacing

All ordinary gaps are positive even integers. A chain of ell edges obeys
g_i=3^i g_0/2^{S_i}. Integrality and evenness of its last gap force
2^{S+1} to divide g_0, because three is odd. Thus g_0=2^{S+1}u
for a positive integer u, giving the displayed chain formula.
Its final gap is at least 2*3^ell and at most W. Consequently each chain
has at most floor(log_3(W/2))+1 vertices, proving the first bound.
The chain edge counts sum to r-B. Summing the final gaps over the B-1
chains and applying the arithmetic-geometric mean inequality gives
W>=2(B-1)3^{(r-B)/(B-1)}.

For the factor bound, a boundary between different n-step exponent words
is either an original piece boundary or the pullback of an (n-1)-step
boundary through the within-piece adjacent-gap injection. Thus its count
is at most n(B-1). The number of distinct words is at most one plus this
boundary count.

## Limits and controls

Even spacing is an ordinary constraint on x, not on dyadic normalized
phases or rational floors. The same chain mechanism with the native
multiplier works for the negative-offset and multiplier-five controls;
it is therefore only a necessary bound. Unbounded B can absorb it.
The integer u in a gap chain must not be identified with an unrelated
compressed signed numerator: for word (1,1,3) the rational chain factor
is 3/5, whereas a compressed jump representative is -13/5 after division
by D. This distinction prevents a false divisibility inference.
