---
name: theory/models_computation/L9538_unbounded_mechanical_piece_count/_proof
desc: "Author-recorded proof of L9538, including its hypotheses, exact scope and limitations."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9538_unbounded_mechanical_piece_count/_proof

***

**Verification record.** Author-recorded proof, tier 0; no independent examination or formal verification.

## Proof

For a parity segment define its pure height after $j$ steps as
$H_j=K_j\log_2(3)-j$, where $K_j$ counts odd steps in that prefix.
Its width is $\max H_j-\min H_j$, including $H_0=0$.
A mechanical piece parses into blocks with one odd step each, of length
one ($A$) or two ($B$), whose block-length word is critical mechanical.

At the boundaries of the three-step blocks the values are

$$x_j=2^{3(N-j)+1}9^j-10,\qquad 0\le j\le N.$$

Before the last boundary they are $6\pmod8$, giving parity $011$ and
the block map $(9x+10)/8$. The two intermediate values are below the
preceding boundary (the smallest such boundary is six); the boundaries
strictly increase. Therefore the final endpoint is a strict maximum.
A repetition on this deterministic path would force that final endpoint
to occur earlier, so all values are distinct.

In any substring of the periodic parity word, length $\ell$ and odd
count $K$ satisfy $|K-2\ell/3|\le2/3$. Put $L=\log_2(3)$ and
$\delta=2L/3-1>1/18$, the latter following from $3^{12}>2^{19}$.
Also $L<8/5$ since $3^5<2^8$.

A critical block piece has $K$ blocks and
$|\ell-KL|<1$. Thus
$\delta\ell<1+2L/3<31/15$, whence $\ell<48$.
A narrow-height piece instead has $|\ell-KL|<L$, and therefore
$\delta\ell<5L/3<8/3$, again giving $\ell<48$.
Each integral piece length is at most 47, proving the claim.

## Scope

This refutes a bounded number of such pieces for all literal sub-record
paths. It does not refute a logarithmic total-depth bound: the displayed
family itself has length $O(\log y)$. Nor does it refute a coverage claim
restricted to divergent endpoints. A cumulative endpoint charge, rather
than a constant piece count, is still possible and unproved.

The [local evidence](evidence/_index.md) replays the positive-integer family
and exactly minimizes the permitted piece count in finite instances.
