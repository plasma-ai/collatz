---
name: theory/models_computation/sparse_transport/L5179_repeated_return_reserve/_proof
title: "Proof: Repetition reserve on one original integer"
desc: "Equal guarded factors force a binary reserve at the same positive source; full language complexity does not determine this reserve."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Repetition reserve on one original integer

***

Write C=16679 and a_k=3^k/2^(k+11). For k>=19, a_k>1 and

\[
100(3^{19}-2^{30})>C2^{19},\qquad
F_k(Z)+100<a_k(Z+100).
\tag{1}
\]

The second inequality follows at 19 from the first and persists because
a_k increases. Thus Z_j+100<=2^g_j(Z_0+100), strictly when j>0.

Composition along any word W gives
F_W(Z)=(3^K(W) Z+C_W)/2^M(W) with integral C_W and odd coefficient
3^K(W). Two integral inputs executing W are therefore congruent modulo
2^M(W). All the given macros strictly expand, so Z_j>Z_i. Consequently

\[
2^{M(W)}\le Z_j-Z_i<Z_j+100
\le 2^{g_j}(Z_0+100).
\tag{2}
\]

This proves the reserve, including overlapping occurrences. The two
states are taken from the same integer orbit; choosing different CRT
representatives for the two factors would not give (2).

If the alphabet is contained in [19,K], the first p(n)+1 factors contain
a repeated pair with j<=p(n). Since M(W)>=30n and g_j<=g_K j,
the stated complexity bound follows. Thus any code for which
30n-g_K p(n) is unbounded cannot be an infinite positive integer execution.
For example, p(n)=n+1 suffices when K<=70, because
3^70<2^111, whereas 3^71>2^112. This is a sufficient criterion only.

To see why positive entropy is not its complement, construct a word on
{19,20} by stages. At stage m append all binary words of length m in
lexicographic order; let S be the resulting total length, and append
2S copies of19. Every finite binary word appears, hence p(n)=2^n.
But within the constant block there are equal factors of length S at
i=S and j=S+1. Since g_20<1, their score is greater than
30S-(S+1)=29S-1, which tends to infinity. This full-language code is
excluded by (2).

For the other direction, use independent fair letters19,20. A specified
length-n repeat at i<j has probability 2^-n, also when overlapping:
the equality constraints join n edges in disjoint chains, so exactly n
independent binary choices are lost. Also M(W)<=31n and g_j>j/10,
using 3^190>2^301. A union bound over i<j and n gives, for B>=0,

\[
\Pr\{\sup_{i<j,n}(M(W)-g_j)\ge B\}
\le 2\,2^{-B/31}\sum_{j\ge1}j\,2^{-j/310}
<2\cdot620^2\,2^{-B/31}.
\tag{3}
\]

Indeed 620^310<2*619^310 implies 2^(-1/310)<619/620.
The right side of (3) tends to zero, so the score is finite almost
surely. Every finite binary word also occurs almost surely: test its
occurrence on disjoint blocks, then intersect the countably many
probability-one events. Therefore full-language words occur on both
sides of the score criterion. No probability statement here selects an
ordinary integer seed.

The general repeated-parity mechanism is also recorded as L1017; the
argument here gives its explicit guarded-macro and original-height form.
It remains consistent with native cycle controls: (2) uses strict
growth of the actual 3,+1 macros. A repeated state on a control cycle
has zero difference and does not satisfy that premise.
