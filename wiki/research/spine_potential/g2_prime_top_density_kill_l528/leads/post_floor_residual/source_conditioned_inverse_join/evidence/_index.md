---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/evidence
desc: |
  Exact joining words, shifted count/carry identities, integer-tail
  extraction, full guards, shortest-word minima, period reductions,
  incoming-prefix failures and positive/negative splices. Periodic
  and quadratic formal controls remain separate from integer sources.
  Finite corroboration only; no H2 supplier is certified.
tags: []
sources: []
created: 2026-10-21T12:07:34Z
updated: 2026-10-21T12:07:34Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/evidence/main.py
```

The default is the full deterministic exact-integer/Fraction check, normally
a few seconds. It uses `tools.Checker` and returns nonzero on failure,
including under `python -O`. No discovery search, cached success, external
program, or hypothetical divergent orbit is used.

The retained words and constants are in `main.py`. They check:

- The required 13-to-12 and 62739-to-34815 joins, with the latter's full
  18-step word and the parameter values 0, 1, 7. A changed source preserving
  its binary prefix fails the longer ternary guard.
- The signed 39-step two-insertion word, its retained shifts, both inserted
  count indices, carry state, and full-guard family at parameters 0, 1, 7.
  The source has no consecutive zeros and every displayed prefix multiplier
  is greater than one. The phase-free shorter family is checked at the same
  three parameter values, including the divisible-by-three source for which
  the original longer candidate is nonintegral. A wrong endpoint and an
  omitted insertion charge are rejected.
- Integer-tail extraction for every source seed from 2 through 96, every
  length from 2 through 7, and every candidate of that same length with two
  extra ones. Every candidate satisfying the first guard and nonnegative
  surplus is checked by actual iteration of its extracted integer tail.
- All six `D=2` predecessor cells, with state pairs ordered **`(E,s)`**.
  Their closure and the insertion numerators `7,10,16` are the inherited
  isolated-zero controls. The new nonnegative two-insertion terminal table
  is `3,5,8`; the subsequent source-zero residue is checked separately.
- The order of two modulo `3^k` for `1<=k<=10`; a source-27 prefix for
  which the first guard holds but the extra phase fails; and every remaining
  padding/prelude choice after the prose bounds reduce that named control
  to a finite box. The universal padding theorem is the written proof,
  not a conductor census.
- Nine exact convergent realizers of a fixed binary word, one in each
  ternary phase modulo nine, ending at powers of two and then at one.
  These are H2 controls that fail Div, NT and `(F)`, not residual enemies.
- The periodic real completions `110` and `1110`, their rounding defects,
  the negative plus and positive minus `110` cycles, and the failure of the
  positive remainder to obey the plus map. The `1110` affine cycle is
  rational and negative. The quadratic greedy word is checked for 256
  blocks with its exact band-induction constants. No positive integer
  realization of that formal word is asserted.
- Every one of the 2047 binary words of length at most ten: shortest-word
  recursion against exhaustive enumeration, complete normalized carry,
  monotonicity under extension, and the small-sequence period reduction.
  The recursion fails rather than returning an uncertified answer after
  200000 states per source.
- The exact length-34 optimum for the retained 39-symbol source, its carry
  deficit `-27*3^25` and actual positive join. The valid local shortening
  fails after a named actual incoming odd prefix. Changing the carried
  deficit rejects the full conductor.
- The all-order geodesic family's finite members `(1^d0)^j` for
  `2<=d<=6`, `1<=j<=4`; the period reduction's fixed isolated-zero
  controls; the actual rounded-shadow branch corrections; and the word
  `1` joining `3` to `5` while fixing `-1`. The negative connectivity
  controls are complete cycles or tails, not capped non-hit searches.

The added controls are in `util/inverse_efficiency.py`, called by
`main.py` in its default full run. They use only Python integers,
`Fraction`, finite memoization and `tools.Checker`. The infinite
periodic-geodesic theorem and both negative-height bounds are the
self-contained author proofs on their mathematical pages, not
conclusions of these finite checks.

The author's proofs, not these finite checks, carry the unbounded shift
obstruction, integer-tail lemma, padding bounds, and the complete H2
tail-invariance argument. The quadratic word's formal H2, NT and summable
clock follow from the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|quadratic band argument]],
not from 256 inspected blocks.
L786's bounded-local-storage conclusion under `(Z)` is a scope control
read from its statement and proof; this program claims no computation of
its universal theorem and no refutation of `(CB)`.
