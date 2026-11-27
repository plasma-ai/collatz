---
name: theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality
desc: "Two grouped seed-return families, including a complete-block regrouping, have no positive integer fixed point under the qualified L328 bound."
tags: []
sources: []
id: L2107
statement: |
  Assume the irrationality estimate of L328:
  |log_2(3)-m/n|>1/(360 n^(143/10)) for all integers m and n>=1.
  Put A(Y)=(531441Y+607537)/131072 and
  B(Y)=(59049Y+70025)/65536. For every k,l>=1, if the affine map
  B^l composed with A^k has a positive fixed point Y, then Y is not
  an ordinary integer. More precisely, with
  D=2^(17k+16l)-3^(12k+10l)>0 and C=31976931744,
  D>C(531441^k-131072^k)/400369>0, whereas an integer fixed point
  would require D to divide C(531441^k-131072^k)/400369.
  The nonintegrality conclusion also holds for every positive fixed
  point of (B^14 composed with A)^l composed with (B^13 composed with A)^k.
  The displayed size inequality concerns the first pair of macros;
  the proof gives a separate tail and finite base for the regrouped pair.
  Neither assertion covers arbitrary interleavings of A and B.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T08:59:22Z
updated: 2026-10-26T10:22:00Z
---

# theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_proof|_proof]]: A fixed-point identity forces divisibility by the full conductor; L328 and an elementary exponential bound make that divisor larger than the positive numerator.

[[theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/evidence/_index|evidence/]]: Exact affine fixed-point identities, the integer tail certificate, and a bounded conductor comparison for the two-run macro theorem.

***

The [proof](_proof.md) uses full closed-return divisibility, then compares
its modulus with a numerator left after removing powers of three.
[[research/g0_cycles/coupled_height_excursions/two_run_macros|The literal paired macros]]
explain why these affine fixed points give a test family for the coupled
selector. They also locate the remaining arbitrary-interleaving gap.

**Standing.** Author-recorded conditional theorem, tier 0. The premise is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective irrationality estimate]],
whose derivation consumes Rhin's published proposition at claims-checked,
proof-unverified source standing. This result retains that qualification;
it does not verify the transcendence input or prove the full selector.

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/evidence/main.py`.
Its [specification](evidence/_index.md) distinguishes the exact arithmetic
certificate and finite identity checks from the source premise.

## Roadmap

Both conditional grouped-family assertions are proved. Unrestricted cyclic
cut size dominance is [[theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/_index|refuted by L2108]];
complete-block regrouping repairs that counterfamily.
[[theory/g0_cycles/L2109_recursive_pair_nonintegrality/_index|L2109 extends the exclusion to every recursively concatenated pair]],
with a uniform invariant and no finite exceptions. Coverage of arbitrary
source intervals remains open.
