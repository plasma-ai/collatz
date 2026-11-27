---
name: theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples/_proof
desc: "Complete head identities, positivity, native guards and an exhaustive finite absence check."
tags: []
sources: []
created: 2026-10-29T12:42:19Z
updated: 2026-10-29T12:42:19Z
---

# theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples/_proof

***

For a parity word W, let N, O, C be its length, number of odd letters and
carry, so that its formal affine map is (3^O x+C)/2^N. A head H with data
(s,h,c) meets its endpoint from the affine source

```text
b(n) = p n + v,
p = 3^O 2^s / (2^N 3^h),
v = (2^s C - 2^N c)/(2^N 3^h).
```

Here p is the complete original completion price. If n, b(n) and the
endpoint are integers, the full endpoint identity forces every parity of H:
a first wrong branch produces a denominator divisible by 2, and every
following shortcut branch increases its dyadic denominator exponent. Such a
denominator cannot disappear before the integral endpoint. Positivity of
b(n) gives an ordinary positive path throughout.

## The early source-dependent head

For W=1101 the data are (4,3,23). For H=1111011100 they are
(10,7,2363). Substitution gives

```text
b(n) = (64n-33)/81,       p = 64/81.
```

The exact odd guard is n=60 modulo 81. The input word has n=11 modulo 16,
so the least admitted positive n is 1275 and its donor is 1007. All other
admitted sources add a nonnegative multiple of 1296, and the corresponding
donors add the same multiple of 1024. Thus every admitted donor is positive
and smaller than the original. This guard includes multiples of 3. Although
a multiple of 3 has only even inverse ancestors into itself, that fact does
not describe ancestors into its later orbit points.

## A high zero-cell counterexample

Take W=111111101001100 and H=111111011011000101101. Direct composition
of their affine maps gives

```text
b(n) = 64n/81 - 1,       p = 64/81.
```

The odd guard is exactly 81|n. The least positive source satisfying the
complete input word and this guard is 1820799; its donor is 1438655.
Increasing n by its full cylinder modulus times 81 preserves admission and
positivity. Since p<1 and the constant is -1, every donor is smaller than n.

Each of W's fifteen prefix clocks is at least one. There is no profitable
head into its endpoint using at most O(W) odd steps. This last finite absence
statement is established by the exhaustive inverse check described next;
the declared exact input is W itself. Appending an actual suffix preserves a
head's original price and preserves the odd budget relative to that suffix.
Consequently no earlier target in this prefix has a profitable
word-determined head either.

This example refutes the assertion that removing prefix-clock dips and
word-determined heads makes a high ternary zero cell inaccessible to every
profitable head. It is not a word in {110,101}*, and no Z9-specific
all-length obstruction is refuted by it. Its initial odd run is 7, so it
also does not contradict the hypotheses of the deep-stretch classification.

## Why the finite absence check is exhaustive

Fix an incoming word of data (N,O,C), incoming clock A=3^O/2^N, and
an odd budget K. A profitable inverse head with h<=K odd and e even steps
has clock (3/2)^h 2^(-e)>A. Therefore

```text
3^K / 2^(K+e) > A
```

is necessary. This is an exact finite bound on e. Hence all possible head
lengths are bounded by K plus that even bound. From an integer endpoint v
the only inverse branches are 2v and, when v=2 modulo 3, (2v-1)/3. The
checker enumerates precisely these branches until it finds a profitable
head or exhausts the odd and even bounds. If 3|v, all further ancestors
are even and only decrease the clock, so that branch can be rejected.

When K=O, the whole input cylinder has the same endpoint residue modulo
3^K: increasing the source by 2^N increases the endpoint by 3^O. Every
branch-admission decision through K odd steps is therefore constant on
that cylinder. The representative used by the checker has endpoint
greater than (3/2)^K, so every formal inverse head inside the finite budget
is positive there. A null on that representative is consequently a null
on the entire cylinder; it is not an inference from sampled values.

The [[research/minimum_source_descent/evidence/_index|exact evidence]]
checks the two affine identities, the least admitted witnesses, shifted
literal realizations, all prefix clocks, and this complete zero-surplus
inverse search. The evidence is author-recorded, not independently reviewed.

## Native controls

Recomputing W=1101 and H=1111011100 for the shortcut 3x-1 map gives
carries -23 and -2363 and donor (64n+33)/81. For shortcut 5x+1 the
carries are 43 and 26623, and the donor is

```text
(64/625)n - 23871/78125.
```

Its constant has reduced denominator 5^7 while its slope has denominator
5^4, so it is never integral at an ordinary integer source. The listed
native cycles through 1, 5 and 17 for 3x-1, and through 1, 13 and 17 for
5x+1, are replayed with their own branches. None admits the early guarded
head. A minimum descent additionally requires a positive divergent common
future and finite positive completion; the controls have completion 0 for
the minus cycles or infinite completion for the five cycles.
