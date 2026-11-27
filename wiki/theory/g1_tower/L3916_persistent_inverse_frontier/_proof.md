---
name: theory/g1_tower/L3916_persistent_inverse_frontier/_proof
desc: Nested finite inverse closures retain every cut edge and eventually contain any fixed existing merger.
tags: []
sources: []
created: 2026-10-28T04:10:31Z
updated: 2026-10-28T04:10:31Z
---

# theory/g1_tower/L3916_persistent_inverse_frontier/_proof

***

A fixed V_t is a subset of the finite integer interval [1,H_t]. If a
source u has a path inside this interval to x_t, append the actual next
step x_t -> x_(t+1). The old vertices and the new endpoint are at most
H_(t+1). Hence u belongs to V_(t+1).

Every positive predecessor of x is either 2x or, when x=2 modulo 3,
(2x-1)/3. Start from x_t and exhaust these edges inside [1,H_t], using
a visited set for vertices. Every accepted vertex has a literal path to
the root. Conversely, reverse any path inside the interval: induction
over its finite length shows that its source is accepted. The algorithm
therefore enumerates exactly V_t, even when inverse paths contain cycles.

For an incremental implementation, retain a word from each accepted vertex
to a recorded original contact and save every cut child above the bound.
A stored word can always append the actual original suffix. Thus all old
accepted vertices and their recorded cut children remain relevant at the
new endpoint. Seed x_(t+1), raise the bound, and resume every pending child
now below it. Exhausting the new inverse edges gives V_(t+1). Old internal
edges require no re-expansion; all former omitted edges were saved.
Deduplication by source value loses no existence witness. It chooses a
representative word and does not claim to enumerate all cycle traversals.

Now let T^L(u)=x_r be any existing merger and let M be the maximum of
its finite donor path. Choose t>=r with H_t>=M. The donor path followed
by x_r,...,x_t stays at most H_t: its donor portion is bounded by M,
and its original portion by the assumed running-path envelope. Hence
u belongs to V_t. The same argument works at every later time and along
any cofinal subsequence. Conversely every member of every V_t has a
common future by definition. This proves the union equality.

On a divergent positive orbit the running maximum tends to infinity,
so H_t=8*max_{j<=t} x_j satisfies the hypotheses. The factor eight has
no special mathematical role; it does not turn the separate fixed-height
search at an individual endpoint into a complete all-head search.

For shifted source Y=n+1, store a complete incoming word v with length L,
odd count S and carry C_v, together with its original contact t. If the
original prefix w has odd count s and carry C_w, then

```text
U=[2^(L-t)*(3^s*Y+C_w)-C_v]/3^S,
lambda=2^(L-t)*3^(s-S).
```

These are computed from the literal words, not substituted for the inverse
guards. Appending a common suffix preserves U and lambda. A newly opened
boundary branch may provide a different source and word. The theorem
does not require one of them to satisfy 2<=U<Y.
