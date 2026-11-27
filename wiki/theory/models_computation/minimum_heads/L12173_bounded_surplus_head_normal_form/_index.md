---
name: theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form
desc: "A finite normal form for every profitable head with a bounded odd surplus."
tags: []
sources: []
id: L12173
statement: |
  Use shortcut Collatz and D(W)=C(W)-3^O(W)+2^|W|. Let R start with 0,
  l=|R|, o=O(R), E=l-o, Q>=1, d>=3E+2Q, and
  max{O(U): |U|=l, D(U)=D(R)}=o. All profitable positive integer heads
  into 1^d R with at most d+o+Q odd steps are precisely the admitted forms
  H=V 1^k U described in the proof, with E(V)=|V|-O(V):
  1<=q<=Q, |U|=l, D(U)=D(R),
  delta=o-O(U)>=0, V first reaches -1 natively from b0 in Z[1/3],
  denominator(b0) divides 3^q, k=d+delta+q-O(V), and
  p=2^(q+E(V)+delta)/3^q<1. For nonempty V,
  O(V)<=floor(log2(9^q-1))-q-1-2delta; for all V,
  E(V)<=floor(log2(3^q-1))-q-delta. Here empty V has b0=-1.
  The exact donor is b(n)=p(n+1)+b0 and its native guard is
  n=-1-(3^q b0)2^(-q-E(V)-delta) modulo 3^q.
  On the input cylinder and this guard, 0<b(n)<n, the complete head is
  literal, and its original completion price is p. This is a finite
  classification independent of d within the stated lower bound.
status: proved
tier: 0
depends_on: [L12172]
created: 2026-10-29T12:23:46Z
updated: 2026-10-29T12:42:19Z
---

# theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form/_proof|_proof]]: Complete author proof with exact native guards and scope.

***

This closes a bounded-surplus classification problem. It does not state that
all source residues are certified or allow Q to grow without respecting the
fixed source's actual d.

[[theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form/_proof|The proof]]
uses [[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_index|L12172's zero-surplus decomposition and native minus potential]].
It pays the rational prehistory before enumerating the finite forms. In
particular, the proof counts denominator-clearing odd steps before treating
any formal intermediate value as an ordinary integer.

For the 3765 previously uncertified length-14 words, Q=4 certifies 38/81
native cells on each word. At Q=6, exactly 3437 words have 349/729 cells
certified and 328 have 350/729. No unchanged minimum is forced into one of
those cells.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/evidence/_index|The shared exact evidence]]
checks finite cases and the declared compiler comparisons; the mathematical
reduction remains part of the proof.

```sh
uv run --no-sync python wiki/research/minimum_source_descent/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/_index|The descent sketch]] retains the open
ordinary-source incidence and domain obligations.
