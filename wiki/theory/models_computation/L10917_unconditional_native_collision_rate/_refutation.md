---
name: theory/models_computation/L10917_unconditional_native_collision_rate/_refutation
title: "Unconditional native collision rate \u2014 refutation"
desc: "Complete-root bounded-run de Bruijn histories defeat every additive constant in the proposed finite collision leverage."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# Unconditional native collision rate — refutation

***

Put p=243,q=128 and ell=log2(p/q). For each h take a binary de Bruijn
cycle of order h and append its first h-1 symbols. Its 2^h length-h
factors are distinct. Encode 0 by 01 and 1 by 10. The resulting word
has B=2(2^h+h-1) and run cap two.

Such a cycle exists for every h: take vertices the binary (h-1)-words
and edges the binary h-words, joining their prefix and suffix vertices.
Each vertex has two incoming and two outgoing edges, and appending the
symbols of any target vertex gives a directed path to it. Splicing closed
edge walks therefore gives an Euler tour, which lists each h-word once.

It has no repeated factor of length 2h+2. If two occurrences start in
the same parity, the complete aligned pairs contain two copies of an
h-factor in the original word. If they start in opposite parity,
the straddling pairs must all have complementary symbols, forcing a
constant original run of length at least h+1. Such a run repeats an
h-factor. Both cases contradict the de Bruijn property.

Every repeated factor therefore has m<=2h+1 and leverage
7m-ell*j<=7(2h+1). Convert the word to digits d=9-epsilon and solve
the exact endpoint congruence for s modulo q^B. Its positive least
representative gives every integral positive endpoint. If necessary
add q^B to avoid an incoming predecessor. This succeeds among three
successive lifts: modulo p there are at most two predecessor classes,
and q^B is invertible modulo p. The digits and their guards are unchanged.
The final endpoint thus has exactly this complete inverse history.
Indeed, reducing the final congruence modulo q^k and canceling the unit
p^(B-k) gives the k-th prefix congruence. Positivity follows at each
step from (243t-9)/128>t for every positive integer t.

The integer comparison 243^40<2^317 gives ell<37/40. Since r<=B-1,

```text
(2-ell)B-(21/20)r > B/40+21/20.
```

The right side grows exponentially in h, whereas the largest possible
collision leverage is at most 7(2h+1). For any fixed C0 and B0, large
h violates the proposed inequality at B>=B0. The statement is refuted
even after any fixed finite initial range is excluded.

The exact h=8,12,14 witnesses and native endpoints are reconstructed
by the shared evidence. Their excess lower bounds are 1184/40,
87272/40 and 368780/40. The roots change with h, and their large heights
pay the absence of repetitions. This does not refute a source-conditioned
rate, L10916, L10908 or the Collatz conjecture.
