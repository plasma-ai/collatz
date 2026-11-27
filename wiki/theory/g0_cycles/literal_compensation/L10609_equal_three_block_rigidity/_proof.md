---
name: theory/g0_cycles/literal_compensation/L10609_equal_three_block_rigidity/_proof
desc: "Equal-count three-block permutations cannot change a word while preserving its complete third cyclotomic carry factor."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10609_equal_three_block_rigidity/_proof

***

Write c_V=C(V), c_W=C(W). Composition of the block affine maps gives

    C(UWV)-C(UVW)=X(X-Y)(c_V-c_W).

Since X is a power of 2 and Y odd with gcd(X,Y)=1, gcd(P,X)=1 and
gcd(P,X-Y) divides3. The hypotheses therefore imply that
P/gcd(P,X-Y) divides c_V-c_W.

For a positive k-letter word v of total a, its prefixes satisfy
S_i<=a-k+i. Thus

    0<C(v)<=2^(a-k)*(m^k-2^k)/(m-2)<XY.

Also P/3>=XY by X^2+Y^2>=2XY. The absolute difference of the two
carries is strictly below XY, so the divisibility forces c_V=c_W.

At fixed counts the carry determines the word. If k>1,
C(v)-m^(k-1)=2^v_0 C(tail(v)), and the tail carry is odd. Its exact
2-adic valuation recovers v_0; division then recovers the tail carry.
Continue until the final letter, which is determined by the total a.
For k=1 the total already determines the word. Hence V=W.

If gcd(K,A)=3, a common-height level with three arcs has three positive
lap lengths summing to3. Each is one, so this lemma applies. The
unequal lap lengths 6,5,1 in L10608 are outside its hypotheses.
The finite evidence enumerates11626 triples in five small block slices
for m=3 and m=5, including an overlapping factor 3. No changed pair is
admitted; the universal result follows from the argument above.
