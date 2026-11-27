---
name: theory/g0_cycles/L2441_standard_pair_literal_descent
desc: "Standard-pair determinants are units away from two and three, giving integer literal descent for every coded primitive source."
tags: []
sources: []
id: L2441
statement: |
  A standard pair starts at ((1),(2)) and is obtained by finitely many
  operations (W,V)->(W,WV) or (W,V)->(WV,V). For a positive exponent
  word w put K=|w|, A=sum(w), N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i),
  D(w)=2^A-3^K and f_w(x)=(3^K x+N(w))/2^A. Then
  delta=N(W)D(V)-N(V)D(W) is a positive product of powers of two
  and three. For any positive target words T,T' with the respective
  lengths and exponent sums of W,V, the formulas
  u=(N(T)D(V)-N(T')D(W))/delta and
  v=(N(W)N(T')-N(V)N(T))/delta lie in Z[1/6] and give
  H f_W=f_T H and H f_V=f_T' H for H(x)=ux+v.
  If one primitive turn of a nontrivial positive ordinary odd cycle
  is a word over W,V with an occurring block having at least two
  exponents above one, choosing each target as
  (1^(k-1),a-k+1) gives a nontrivial positive ordinary target cycle
  with strictly fewer primitive exits. Here an exit is an exponent
  above one. No source-language coverage outside these codings is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:56:00Z
updated: 2026-10-27T13:56:00Z
---

# theory/g0_cycles/L2441_standard_pair_literal_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2441_standard_pair_literal_descent/_proof|_proof]]: Determinant induction, exact affine composition, conductor integrality and the primitive exit comparison.

[[theory/g0_cycles/L2441_standard_pair_literal_descent/evidence/_index|evidence/]]: Exact determinant induction tests, target identities and ordinary comparison cycles.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
algebraic construction on a whole source. The target has the same
presented length and exponent sum; its primitive period may be shorter.
No independent review or solution of L526 is claimed.

For a least-exit countercycle, the conclusion excludes any one-turn
standard-pair coding with an occurring block having at least two exits.
It does not exclude a word merely because a repeated presentation has
such a coding. Arbitrary exponent words need not have the coding.
The [[research/g0_cycles/integral_return_folding/_index|whole-source
folding sketch]] retains that coverage obligation.

Run the exact algebra and comparison-map controls from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2441_standard_pair_literal_descent/evidence/main.py
```

## Roadmap

The stated construction is complete at author standing. Coverage of
arbitrary ordinary sources, including defects and old suffixes, is open.
