---
name: theory/g2_divergence/L1310_exit_deletion_automaton_mask/evidence
desc: |
  Exact reconstruction of all labelled rules and the two scalar
  removal stages, the dimension-33 matrix witness, finite matched
  segments, guarded-chain identities and sign-correct cycle controls.
created: 2026-10-24T10:50:44Z
updated: 2026-10-24T10:50:44Z
---

# theory/g2_divergence/L1310_exit_deletion_automaton_mask/evidence

[[theory/g2_divergence/L1310_exit_deletion_automaton_mask/_index|..]]

[[theory/g2_divergence/L1310_exit_deletion_automaton_mask/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L1310_exit_deletion_automaton_mask/evidence/main.py
```

The deterministic checker uses exact integers and normally takes seconds.
It reconstructs all 163 labelled rules, checks both scalar stages,
and compares every entry of the explicit homogeneous matrices.
All 161 residual rules are equalities; precisely the two omitted
rules fail in the full catalogue. It checks the homogeneous last
row, monotonicity and the relevant loop of weight 2.

Finite controls comprise canonical values for 1<=n<=2048,
the exponential family for 0<=k<20, the masked and residual
numerical inequalities for 9<=n<=32768, and halt-layer periods and
closure for k<=6. The dynamic-label enumeration covers all 38
block-pair windows, so it is exhaustive for the seven-bit window
reduction stated in the proof. Separately, 62 matched positive
segments give 3,629 steps and remain outside H12.

Additional arithmetic checks cover 5,456 guarded backward chains
and 576 guarded shrinking chains. They support elementary identities
useful for comparing a proposed growth argument; they do not prove
the source's automaton rigidity or small-value lemmas. The numerical
control cycles are 5,7,10 for 3n-1 and 17,43,108,54,27,68,34 for
5n+1. The seven-step mixed-base 3n-1 rewrite cycle is checked with
the correct guard and its small boundary numerals.

The universal masking statement has a written product-automaton
and comparison proof. No finite sample is used to establish its
universal quantifiers. No asymptotic barrier, termination result,
source Lean proof or solver assertion is checked by this program.
