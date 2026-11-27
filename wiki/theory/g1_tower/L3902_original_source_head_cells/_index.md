---
name: theory/g1_tower/L3902_original_source_head_cells
desc: Exact ternary source cells, ordinary price and their transport distinguish a newly admitted inverse head from a common suffix on an old head.
tags: []
sources: []
id: L3902
statement: |
  For shortcut T in y=x+1 coordinates, fix a parity word w of length t
  and odd count s, with least positive integer realizer n0. Write its
  positive realizers as n=n0+2^t R, R>=0. Every inverse-word prefix
  with p odd and e even letters has either an empty guard or exactly
  the guard R=r mod 3^k, where k=max(p-s,0) and 0<=r<3^k.
  On R=r+3^k q its shifted source is a*q+b, with positive integer b
  and a=2^(p+e)*3^max(s-p,0). Every q>=0 satisfies the entire
  inverse word legally. Its relative slope is lambda=a/(2^t*3^k),
  and strict original descent is exactly
  b-(n0+1+2^t*r)+(a-2^t*3^k)*q<0.
  If w is extended by a length-ell word, write its new least realizer
  as n0'=n0+2^t*j. Appending that same word to a competing head
  carries its guard to R'=2^(-ell)*(r-j) mod 3^k, preserves k and
  lambda, and leaves the actual original and donor unchanged.
  For a fixed original n and 2^t>n, n0=n and R=0; every further
  extension has j=0. Such transport cannot make a nonzero guard
  contain that original. The statement asserts no new-head supplier.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:20:00Z
updated: 2026-10-27T17:20:00Z
---

# theory/g1_tower/L3902_original_source_head_cells

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3902_original_source_head_cells/_proof|_proof]]: The exact inverse update, full source price and affine reparametrization prove the source-cell transport.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the exact transitions and a complete finite search at a specified excess
odd-count bound. No independent review or formal verification is claimed.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/source_cells/_index|source-cell construction]]
uses these states for mixed inverse words, without imposing an excursion
bound. Its finite tests include a fully integral three-block contraction,
unchanged survivor sets across good windows, and native control cycles.
They do not assert that any infinite formal word has a positive integer
realizer or that conductor growth forces the actual source into a gain cell.

## Roadmap

The state and its transport are closed at author standing. A construction
must still admit a new head on the same fixed source and pay its strict
ordinary price, or justify a different well-founded consumer.
