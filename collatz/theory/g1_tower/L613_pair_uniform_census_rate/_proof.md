---
name: theory/g1_tower/L613_pair_uniform_census_rate/_proof
title: Proof
desc: |
  Coefficient-uniformity deletes the bank hypothesis and L580's
  nondegeneracy argument deletes the orbit hypothesis, leaving an
  unconditional word count; divergence re-enters at exactly one step; the
  bounded-multiplicity pigeonhole gives the diversity and bank-record
  rates; an Eulerian circuit saturates the pigeonhole and caps the rate.
tags: []
sources: []
created: 2026-07-30T08:51:47Z
updated: 2026-07-30T08:51:47Z
---

# Proof

***

Notation is L612's throughout: L379 anchor coordinates, all-anchor index
`k`, mantissas \(m_k\), \(a_i=d_{i+1}+g_i\), \(A_i=\sum_{j<i}a_j\),
\(D_i=\sum_{j=i}^{W-1}d_j\), and
\(B_W=\exp((6(2W+1))^{3(2W+1)}(2W+2))\).

## (a) The count is orbit-free and bank-free

Fix \(W\ge1\) and odd \(a,b\ge1\). Let \(z=(d_0,\dots,d_W,g_0,\dots,g_{W-1})
\in\mathbb Z_{\ge1}^{2W+1}\) satisfy L580(b)'s bridge identity with
\(m_0=a\), \(m_W=b\), i.e. the \(2W+2\) terms

\[
b\,2^{A_W},\quad 2^{A_i}3^{D_{i+1}}\ (i<W),\quad -a\,3^{D_0},\quad
-2^{A_i+g_i}3^{D_{i+1}}\ (i<W)
\tag{1}
\]

sum to zero.

**Nondegeneracy, from the word alone.** Exactly two terms of (1) are odd:
\(+3^{D_1}\) (the \(i=0\) positive term, \(A_0=0\)) and \(-a\,3^{D_0}\).
Every other term has positive 2-adic valuation, and those \(2W\) valuations
are \(g_0<A_1<A_1+g_1<\dots<A_{W-1}+g_{W-1}<A_W\), strictly increasing
because every \(d_i\ge1\) and every \(g_i\ge1\). Now let \(S\) be a nonempty
proper subset of the terms with \(\sum_S=0\). If \(S\) contains exactly one
odd term, \(\sum_S\) is odd, so nonzero. If \(S\) contains no odd term, its
members have pairwise distinct 2-adic valuations, so \(v_2(\sum_S)\) is the
least of them and \(\sum_S\ne0\). If \(S\) contains both odd terms, its
complement is nonempty (properness), contains no odd term, and
\(\sum_{S^c}=-\sum_S=0\) — contradicting the previous case.

**The identity is load-bearing, at exactly that third case.** The step
\(\sum_{S^c}=-\sum_S\) uses \(\sum(1)=0\). For a word that does *not*
satisfy the identity the argument genuinely fails, and vanishing proper
subsums do occur: at \(W=1\), \(a=b=1\), \(z=(d_0,d_1,g_0)=(2,1,2)\) the
terms are \(8,\;1,\;-9,\;-4\) with total \(-4\ne0\), and the subsum
\(8+1-9\) vanishes. The evidence carries this as a control. So (a) is a
statement about solutions, not about arbitrary words — but it needs nothing
else.

**The ESS instance.** Divide (1) by \(a\,3^{D_0}\) and move that term to
the right; by L612 step 1 this gives

\[
\frac{b}{a}x_*+\frac1a\sum_{i<W}x_i^+-\frac1a\sum_{i<W}x_i^-=1,
\qquad x=\Phi_W(z),
\tag{2}
\]

with \(n=2W+1\) nonzero coefficients depending only on \((a,b)\). By L612
step 2, \(\Phi_W\) has no mantissa argument: every coordinate is
\(2^{\,\cdot}3^{\,\cdot}\) with exponents integer linear forms in \(z\) with
zero constant term, so \(\Gamma_W=\operatorname{im}\Phi_W\) depends on \(W\)
alone, and the ratio recovery (4) of L612 makes \(\Phi_W\) injective, so
\(\operatorname{rank}\Gamma_W=2W+1\) exactly. Nondegeneracy of (2) is
equivalent to nondegeneracy of (1) (L612 step 3, both directions), which we
just established from the word.

[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]]'s imported
bound \(\exp((6n)^{3n}(r+1))\) at \(n=r=2W+1\) is **uniform in the
coefficients** — the single feature the row was imported for — so it is
\(B_W\) whatever \((a,b)\) are. Since \(\Phi_W\) is injective, at most
\(B_W\) words \(z\) satisfy (1). Nothing above mentions an orbit.

**Dynamical form.** If \(d\ge1\) and the \(W\)-th anchor successor of
\(2^da-1\) has mantissa \(b\), then iterating THEOREM U produces a word
\(z\) with \(d_0=d\), \(m_0=a\), \(m_W=b\) satisfying (1); distinct \(d\)
give distinct \(z\). Hence at most \(B_W\) such \(d\).

**Vertical-family form.** Summing over the \(\lceil M/2\rceil\) odd
\(b\le M\): for every odd \(a\ge1\), at most
\(\lceil M/2\rceil B_W\) depths \(d\) send \(2^da-1\) to a mantissa
\(\le M\) after \(W\) hops. The bound does not depend on \(a\), so the
vertical family \(\{2^da-1:d\ge1\}\) meets any fixed bank finitely often
after any fixed number of hops, uniformly in its mantissa. ∎

## (b) The orbit census

Fix a divergent positive \(T\)-orbit and \((a,b)\), \(W\). Each index \(k\)
with \(m_k=a\), \(m_{k+W}=b\) yields the word \(z\) of the intervening
chain, which satisfies (1). If \(k\ne k'\) gave the same word then both
source anchors would equal \(2^{d_0}a-1\), i.e. one value would occur at two
positions; L29(i) (a divergent orbit has pairwise distinct values, carried
to the shortcut map by the \(C\to T\) transfer L580 already uses) forbids
this. So occurrences inject into words and (a) gives \(\le B_W\).
**This is the only step at which divergence is consumed.** Summing over the
\(\lceil M/2\rceil^2\) ordered pairs with \(a,b\le M\) returns L612(a). ∎

## (c) Diversity pigeonhole

Fix \(W,N,t\) and let \(S\) be the set of mantissa values among the \(N+W\)
anchors \(m_t,\dots,m_{t+N+W-1}\), \(D=|S|\). For \(k\in[t,t+N)\) the pair
\((m_k,m_{k+W})\) lies in \(S\times S\), so takes at most \(D^2\) values; by
(b) each value is taken by at most \(B_W\) indices \(k\) globally, a
fortiori inside the window. Hence \(N\le D^2B_W\). To specialize at
\(W=1\) (\(B_W\) increases in \(W\), so \(W=1\) is best), apply the
\(W=1\) bound to the first \(N+1\) anchors inside the stated \(N+W\)
window: their distinct-mantissa count \(D_1\) satisfies
\(N\le D_1^2B_1\), and \(D_1\le D\), so \(D\ge\sqrt{N/B_1}\). ∎

## (d) Record law

The elements of \(S\) are distinct odd positive integers, so
\(\max S\ge 2D-1\ge2\lceil\sqrt{N/B_1}\rceil-1\); at \(W=1\) the window is
\(N+1\) anchors. Uniformity in \(t\) is inherited from (b), whose bound is a
whole-orbit count. ∎

## (e) The pigeonhole is saturated, so the rate is a ceiling

Let \(D,B\ge1\) and take the directed multigraph on \(\{1,\dots,D\}\) with
exactly \(B\) parallel edges \(u\to v\) for every ordered pair, loops
included. Every vertex has in-degree and out-degree \(DB\) and the graph is
connected, so an Eulerian circuit exists; its vertex sequence is a word of
length \(D^2B+1\) over \(D\) symbols in which every ordered pair occurs
exactly \(B\) times. So \(N\le D^2B\) is attained, and no consequence of the
hypothesis "every ordered pair recurs at most \(B\) times" can force
\(D>\sqrt{N/B}\) or \(\max S>2\lceil\sqrt{N/B}\rceil-1\).

Two further observations follow from the same construction, both scoped
to the finite extremal word. The finite word may be rotated arbitrarily,
so within it the hypothesis constrains no ordinal position; and its
symbol multiplicities are near-equal: each symbol occurs \(DB\) times
among the word's first \(D^2B\) positions (outgoing-edge counts) and
\(DB\) times among its last \(D^2B\) positions (incoming-edge counts),
so the first and last symbols coincide, that symbol occurs \(DB+1\)
times, and every other symbol occurs exactly \(DB\) times — exact
equality is impossible for \(D>1\), the length \(D^2B+1\) being
\(\equiv1\pmod D\) — so within it the hypothesis forces no symbol to be
rare. These are facts about the finite object
only: no infinite word over \(D\) symbols obeys a finite global cap on
every ordered pair — among its infinitely many adjacent pairs some one
of the \(D^2\) pair types recurs infinitely often — so rotation of the
finite word is not a model of an infinite-sequence premise, and no
infinite-sequence onset or rarity no-go is asserted here. ∎

## (f) The price

\(\log B_1=(6\cdot3)^{9}\cdot4=4\cdot18^9=793\,437\,161\,472\), so
\(\log_2B_1=1.144688\times10^{12}\). Display (d) forces a mantissa
exceeding \(M\) exactly when \(2\lceil\sqrt{N/B_1}\rceil-1>M\). Writing
\(j=\lfloor(M+1)/2\rfloor\), that ceiling condition is
\(\lceil\sqrt{N/B_1}\rceil\ge j+1\), i.e. exactly when \(N/B_1>j^2\),
i.e. \(\log_2N>\log_2B_1+2\log_2 j\); the equality point \(N/B_1=j^2\)
is unattainable because \(B_1=\exp(4\cdot18^9)\) is irrational. For odd
\(M\), \(j=(M+1)/2\); for even \(M=2h\), \(j=h\), so the exact condition
is \(N/B_1>h^2\) — strictly below \(((M+1)/2)^2\), which is sufficient
but not necessary there. Over
\(M\in\{3,31,10^3,10^6,10^{12}\}\) the second term contributes at most
\(\approx80\) bits against \(1.14\times10^{12}\), so all five thresholds
agree to six significant figures. One astronomical entry fee, then almost
free scaling in the bank. ∎

## Scope of the constant, measured

The bound is uniform but enormously loose where it can be measured. An
exhaustive depth scan \(d\le260\) over odd \(a,b\) in
\(\{1,3,5,7,9,11,13,15,4097\}\) and \(W\le3\) finds a maximum realized
count of **4** against \(B_W\ge\exp(7.9\times10^{11})\); the histogram of
realized counts is \(\{1:36,\,2:1090,\,3:3,\,4:9\}\). Nothing is inferred
from that — it records how far the truth sits from the certificate.

## What is not proved

Nothing here bounds a height, locates an occurrence, transfers to the pd
substream, or forces a low landing to recur. (e) constrains this currency
only: a mechanism that is not a multiplicity bound is not fenced by it.
