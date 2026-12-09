---
name: theory/models_computation/L9930_power_family_continuation/_proof
title: "Exact finite continuations of a power-linked creation family: proof"
desc: "An ordinary Mersenne source has a forced second core but can realize every finite odd-start suffix after it."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-12-09T08:21:53Z
---

# Exact finite continuations of a power-linked creation family: proof

***

Use the complete odd/even core convention of
[[theory/models_computation/L9916_odd_core_rank_normalization/_index|L9916]].
For odd k>=3, m+1=2^k and its odd run ends at 3^k-1. Its even
length is one, giving z=(3^k-1)/2 and weight k+1. Since
v2(3^k+1)=2, the next odd length is one. With r=v2(k+1), LTE gives
v2(3^(k+1)-1)=r+2, and hence

```text
U(z)=(3^(k+1)-1)/2^(r+2)=(3z+1)/2^(r+1)<z.
```

For r>=2 its binary length strictly decreases. This pays that second
edge for L9927, not the first creation edge. If k=2s-1 with s odd,
r=1 and v=(9^s-1)/8. All sources and images are ternary units.

## Exact finite-word transport

For a<b, LTE gives v2(9^(b-a)-1)=3+v2(b-a). Factoring
f(b)-f(a)=9^a(9^(b-a)-1)/8 proves the stated isometry. It makes f
well-defined and injective on each finite residue ring, hence bijective.
Also f(s)=s modulo 2, so odd residues correspond.

A length L parity word specifies exactly one residue modulo 2^L.
Inductively, adding 2^j to a source preserving j parities adds
3^o to its j-th iterate, toggling that parity without changing the
earlier ones. This is the usual affine parity-cylinder argument,
applied to one source, not separately chosen endpoints. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Let the word begin with 1 and let s_0 in [0,2^L) be the unique
exponent residue whose f value has that word. Then s_0 is odd.
Choose s=s_0+2^L. The integer v=f(s)>2^(L+1), and T^j(v)>=v/2^j
keeps the entire prefix above 1. The displayed m,z,v are therefore
one ordinary positive source and its literal quotients. The word
1^K 0^A 1 realizes exactly K odd and A even steps, for arbitrary
K,A>=1. Taking a different word can change s; no infinite word is
asserted to have an ordinary integer exponent.

## Creation and contraction witnesses

The next odd depth is v2(9^s+7)-3. For each K>=2 one can choose
odd 0<s<2^(K+1) with precisely v2(9^s+7)=K+3: 9 generates the
subgroup 1 modulo 8 in the units modulo 2^(K+3), and exactly one
of the two exponent lifts fails the next bit. Examples are
(K,s)=(2,3),(4,7),(6,23),(8,343),(12,4695).

When the next even length is A=1, its image w satisfies

```text
2^(K+3)w=3^(K+1)z+5*3^K-2^(K+2).
```

For K>=3 this is an ascent above z. At s=7 the actual path is
797161->597871->1513363. Alternatively, B successive (2,1) cores
after v have 8^B(x_B+5)=9^B(v+5). At B=3,

```text
2048x_3=2187z+5069>2048z.
```

The exact three-core prefix occurs at s=291, and in its positive
residue class modulo 1024. The associated word from z is
10110110110, distinct from the two other eleven-step block words.
These witnesses refute forced compensation from the second core.
They do not refute a height-dependent window or the full conjecture.
The [[research/models_computation/nonlinear_divisibility_reserves/finite_windows/creation_domain|original F_2 tail inequality]]
remains open on this family and on the wider unit domain.
