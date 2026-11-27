---
name: theory/g0_cycles/L2109_recursive_pair_nonintegrality
desc: "A cross-difference invariant and two centered closure conditions exclude every grouped power of a recursively concatenated seed-block pair, under L328."
tags: []
sources: []
id: L2109
statement: |
  Assume the L328 estimate |log_2(3)-m/n|>1/(360 n^(143/10)).
  The estimate is assumed for all integers m and n>=1.
  Let A(Y)=(531441Y+607537)/131072 and B(Y)=(59049Y+70025)/65536.
  Starting with the word pair (A,B), apply any finite sequence of
  (U,V)->(U,UV), (U,V)->(U,VU), (U,V)->(UV,V), (U,V)->(VU,V),
  where word concatenation means chronological composition.
  For every resulting pair (U,V) and every k,l>=1, a positive fixed
  point of the chronological word U^k V^l is not an ordinary integer.
  The invariant is the absolute cross-difference after removing all
  factors of 2 and 3, which equals 111031013. The proof has no
  exceptional pair or power left to enumerate. No claim that every
  source word admits this representation is made.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T10:22:00Z
updated: 2026-10-26T10:22:00Z
---

# theory/g0_cycles/L2109_recursive_pair_nonintegrality

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2109_recursive_pair_nonintegrality/_proof|_proof]]: Four concatenations preserve a fixed 2/3-free cross-difference; two necessary divisibilities and an exact exponential tail eliminate all positive integer closures.

[[theory/g0_cycles/L2109_recursive_pair_nonintegrality/evidence/_index|evidence/]]: Exact cross-difference identities, both exponential-tail certificates and finite recursive-pair tests below the qualified L328 input.

***

The [proof](_proof.md) uses two centered coordinates, both integral whenever
the closed starting value is integral. The recursive block operations retain
a fixed divisor bound after removing powers of two and three. Combining the
two necessary divisibilities supplies the uniform numerator saving.

**Standing.** Author-recorded conditional theorem, tier 0. The L328 premise
retains Rhin's published-source qualification: claims checked, proof
unverified. The argument does not verify that transcendence input.

The result covers both grouped families of
[[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_index|L2107]],
and arbitrarily many further block concatenations. It closes the finite-case
problem within this grammar. The
[[theory/g0_cycles/L2110_recursive_pair_coverage/_index|coverage assertion is refuted on rational sources]]
even after allowing block powers; ordinary-source coverage and the original
changed-value selector remain open.

**Evidence.** Run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2109_recursive_pair_nonintegrality/evidence/main.py`.
The [evidence specification](evidence/_index.md) separates exact arithmetic
certificates from the L328 premise and the universal prose induction.

## Roadmap

The stated recursive-family exclusion is proved conditionally. A global
application needs an integer-aware coverage argument or a bound for the
cross-difference when the pair lies outside the preserved grammar.
