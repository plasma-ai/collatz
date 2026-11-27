---
name: theory/g0_cycles/L2680_sparse_carry_seed_completeness
desc: "An occupied ordinary forcing strip defeats translated folds, ternary splits and every bounded two-term smooth carry seed at every cut."
tags: []
sources: []
id: L2680
statement: |
  Let d be positive odd and let a primitive positive ordinary 3x+d
  cycle have length 2t, exponent total 2a, 3^t<2^a<4^t and
  nonconstant absolute half-height. Use the normalized strip
  coordinates P,Q,S=P+Q,U=P-Q and alpha,H of L2100. If that strip
  has an ordinary periodic literal forcing-d target, then at some
  cut it has such a target whose initial normalized value R is in
  at least one of these seed families: (S-epsilon*z_b(U)-k*2^b)/2,
  where z_b(U)=min(U mod 2^b,2^b-(U mod 2^b)), b>=1,
  epsilon in {-1,1}, k in {-1,0,1}; an integral 2^b*S/3^c with
  b>=0,c>=1; or V+u+v, where V is P or Q and each of u,v is
  zero or a signed monomial 2^b*3^c with b,c>=0 and absolute
  value strictly below the S of that cut. All seeds must satisfy
  0<R<S and v_2(R)<=H, and all subsequent phases are transported
  literally with the periodic target seam.
status: refuted
tier: 0
depends_on: [L2100]
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T09:28:50Z
---

# theory/g0_cycles/L2680_sparse_carry_seed_completeness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2680_sparse_carry_seed_completeness/_refutation|_refutation]]: A complete 27-target counterexample to the stated seed union, with an explicit three-term repair and exact seam.

***

The [refutation](_refutation.md) gives a primitive ordinary forcing-62167915
source with exactly 27 legal integral targets. None meets the stated seed
families at any source cut. A three-term signed correction supplies one of
those targets, so this is a restriction on the construction, not emptiness
of its target set.

**Dependency role.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 defines the common-source strip coordinates]].
All arithmetic of the counterexample is recomputed directly in the evidence.

**Standing.** Author-recorded refutation, tier 0. Both unit-normalized
coordinates of the counterexample are nonintegral. The ordinary unit-source
specialization, including leastness, is not refuted.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

## Roadmap

The stated general-forcing coverage claim is refuted. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/_index|integer carry construction]]
retains unrestricted carry transport; the complete residue join still
requires a unit-source nonemptiness argument.
