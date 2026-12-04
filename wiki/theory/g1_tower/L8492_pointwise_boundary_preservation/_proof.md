---
name: theory/g1_tower/L8492_pointwise_boundary_preservation/_proof
desc: The canonical closing edge of a legal finite growing-path prefix need not preserve its pointwise toll floor.
tags: []
sources: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# theory/g1_tower/L8492_pointwise_boundary_preservation/_proof

***

Take the one-edge path
$$
2^{21}\cdot294529627=3^{31}+38357.
$$
Every bank and toll is positive and prime to six; both exponents are at
least two. Since $38357<2^{16}$ and $16000<951\cdot21=19971$,
the original toll satisfies the floor. Its growth envelope with constant
$20$ is equivalent to $2\cdot294529627\le3^{21}$, which holds.

The canonical closer has $k=32$ and
$$
c=2^{32}-9\cdot294529627=1644200653.
$$
It is a positive unit modulo six and defines a legal generalized edge.
But $c>2^{30}\cdot3/2>2^{30+1/2}$, because $(3/2)^2>2$.
Hence $c^{1000}>2^{30500}>2^{951\cdot32}=2^{30432}$.
This is an exact counterexample to the proposed floor preservation.

The same issue affects the canonical entry into a new bank: at floor
two, entry into $5$ is $2^4\cdot5=3^2+71$, and its toll fails the
floor. These facts refute the specified operations. They do not exclude
another floor-preserving access or return construction.

A 256-edge path with the stated fixed source, floor and growth constant
is retained as finite evidence. Exactly six of its canonical closers pass
the floor and 250 fail. Its length does not imply an infinite extension.
