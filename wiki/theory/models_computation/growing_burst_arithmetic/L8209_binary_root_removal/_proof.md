---
name: theory/models_computation/growing_burst_arithmetic/L8209_binary_root_removal/_proof
title: "Removing exact native-point factors from a binary kernel row"
desc: "The proof at the stated finite or conditional scope."
tags: []
sources: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# Removing exact native-point factors from a binary kernel row

***

Suppose A(beta)=0. The primitive polynomial pX-q divides A over Z[X]. To see integrality directly, reduce the integer equation p^d A(q/p)=0 modulo p: p divides its leading coefficient because q is a unit modulo p. Remove that leading term's multiple of pX-q and repeat.

Write A=(pX-q)B. Comparing coefficients and summing the triangle inequality gives

    (p-q)||B||_1 <= ||A||_1.

Put c_k=(B.epsilon)_k. The original kernel equations imply q c_k=p c_(k-1) for L consecutive indices. Hence q^L divides c_(b-1), but

    |c_(b-1)| <= ||B||_1 < q^L.

Thus c_(b-1)=0 and all c_k through b+L-1 vanish. In particular B remains in the same kernel, with one extra predecessor equation. The norm does not increase, and the degree strictly decreases. Repeating terminates at a nonzero polynomial not divisible by pX-q. The degree hypothesis ensures no negative digit index is used.

For the existence clause write n=N+1, H=(n+1)^3. The L-row binary matrix maps {0,...,H}^n into {0,...,nH}^L. Since 3n>4L,

    (H+1)^n > (nH+1)^L.

Indeed (H+1)^n>H^n and (nH+1)^L<=((n+1)H)^L, while H^(n-L)>(n+1)^L. Two distinct integer inputs therefore give a nonzero kernel row of height at most H and l1 norm at most nH. For fixed p,q the required conductor inequality eventually holds. Root removal preserves this norm bound.

This proves nonvanishing only. The rational value can still be exponentially small. It is not the source functional sum a_i y_(b-i), nor the full native Gamma=sum a_i g_(b-i). The linked repair sketch supplies exact counterexamples to both stronger inferences.
