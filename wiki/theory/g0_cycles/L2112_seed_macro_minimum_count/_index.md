---
name: theory/g0_cycles/L2112_seed_macro_minimum_count
desc: "L2112: ordinary closure of an arbitrary A/B macro word forces a minimum divisible by 3^140 and at least 52993280844451350647418443999010 A occurrences."
tags: []
sources: []
id: L2112
statement: |
  Define A(Y)=(531441Y+607537)/131072 and
  B(Y)=(59049Y+70025)/65536. If a finite mixed word containing m>=1
  occurrences of A and n>=1 occurrences of B has a positive ordinary
  integer fixed point, every cyclic macro boundary is an ordinary integer.
  Number the boundaries immediately before A cyclically and let l_i>=0 be
  the B-run after the i-th A. Then W_i=(6487Y_i-70025)/288 is a positive
  odd integer with v_3(W_i)=10*l_(i-1). Its minimum is at least 3^140.
  With K=111031013 and theta=log(3^12/2^17)/log(2^16/3^10),
  theta < n/m < theta+10*K/3^152. Consequently
  m >= 52993280844451350647418443999010, with no restriction on the
  lengths or arrangement of the B-runs. The claim uses no external
  convergence computation or effective irrationality measure.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:05:52Z
updated: 2026-10-26T12:05:52Z
---

# theory/g0_cycles/L2112_seed_macro_minimum_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2112_seed_macro_minimum_count/_proof|_proof]]: Exact boundary valuations give an integer minimum; a logarithmic product and adjacent Farey fractions give the count bound.

[[theory/g0_cycles/L2112_seed_macro_minimum_count/evidence/_index|evidence/]]: Exact logarithm enclosures, a Farey determinant, macro coefficient checks, and finite ordinary-lift valuation controls for L2112.

***

The [proof](_proof.md) uses ordinary integrality at every boundary, an
exact valuation at each A, and the global minimum of a closed word. A
four-integer Farey certificate turns the resulting narrow slope interval
into the stated count bound. This excludes every A/B word with fewer than
the displayed number of A occurrences, for arbitrary B-run lengths and
arbitrary ordering.

These are the two complete seed-return maps in the
[[research/g0_cycles/coupled_height_excursions/two_run_macros|coupled-height argument]].
Their literal realization is context for this self-contained affine
statement, not an extra premise. The theorem does not cover arbitrary
source seed intervals, bound m above, or construct a half-length target.
The [minimum arithmetic analysis](../../../research/g0_cycles/coupled_height_excursions/minimum_arithmetic.md)
keeps the unbounded-count gap and a rational control above the minimum.

**Standing.** Author-recorded, tier 0. The argument and its exact arithmetic
have no independent review. No published logarithm estimate or
computational convergence floor is assumed.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2112_seed_macro_minimum_count/evidence/main.py
```

The deterministic evidence checks the exact logarithm enclosures and Farey
certificate, coefficient identities, finite ordinary lifts, and the rational
boundary controls. It does not enumerate hypothetical integer cycles.

## Roadmap

The stated minimum and count bounds are proved. Unbounded A count and
coverage beyond the two seed-return maps remain separate research questions.
