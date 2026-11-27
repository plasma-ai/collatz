---
name: theory/g0_cycles/L12772_weighted_past_localization_failure
desc: "Large normalized minimum and low mean do not localize the low-mass pasts near the minimum."
tags: []
sources: []
id: L12772
statement: |
  For a native primitive positive cycle define m=min X_i, low cuts
  by X_i<=2m, and good cuts by a preceding cyclic length16 exponent sum
  at most26. The word1^17 2^24 has K=41,A=65,G=1,174<m/c<175,
  22 good cuts,4 low cuts and no cut of both kinds. The two-swap word
  of L12768 has K=15601,A=24727,G=1,260220<m/c<260221,
  7949 good cuts,10 low cuts and again no cut of both kinds.
  Both have A/K<8/5 and m>33c. Thus these native hypotheses do not
  force any low-mass length16 past in[m,2m].
status: proved
tier: 0
depends_on: ["L12768"]
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:34:41Z
---

# theory/g0_cycles/L12772_weighted_past_localization_failure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12772_weighted_past_localization_failure/_proof|_proof]]: Large normalized minimum and low mean do not localize the low-mass pasts near the minimum.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
retained exact evidence support the stated scope. No independent review
or arbitrary ordinary-source supplier is asserted.

**Conventions.** For a positive exponent word, $K$ is its length,
$A$ its sum, $N$ the numerator of $(3^K x+N)/2^A$, and
$D=2^A-3^K$. When $D>0$, put $G=\gcd(N,D)$ and $c=D/G$;
native odd phases are the rotated numerators divided by $G$.
Ordinarity means actual $c=1$. A primitive word is not a proper power.

**Role in the argument.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|The complete-source selection sketch]]
uses these paid-orbit and counting results at their exact scopes.
The binary and independent nonbinary ordinary selectors remain open.

**Dependency roles.** [[theory/g0_cycles/L12768_large_raw_seed_excursion/_index|L12768 supplies the exact long source and its complete primitive native parameters]].

**How to verify.** Read the proof and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/main.py --section excursions
```

The [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|shared evidence account]]
states its exact input paths, finite coverage, runtime and limitations.
Finite checks do not replace the written proof of a universal statement.

## Roadmap

The stated supporting result is complete at author standing. No arbitrary
ordinary-source exclusion follows without the selector in the linked sketch.
