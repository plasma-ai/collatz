---
name: theory/g1_tower/L1464_three_phase_hankel_valuation/evidence
desc: |
  Exact primitive Hankel certificates, generic coefficient gcds, sparse
  operator identities and rational deficit bounds for L1464-L1466.
tags: []
sources: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:19:08Z
---

# theory/g1_tower/L1464_three_phase_hankel_valuation/evidence

[[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|..]]

[[theory/g1_tower/L1464_three_phase_hankel_valuation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L1464_three_phase_hankel_valuation/evidence/main.py
```

The full run normally takes two to four minutes and less than 6 GiB.
Use `--quick` for a subsecond comparison that omits unshifted certificate
orders above 14, shifted orders above 14, and generic gcds above 7.
The full operator, arithmetic-dividend checks through order 21, and
rational sign certificates remain in quick mode. Adding `-O` to the
Python invocation keeps every obligation active. Dependencies are the
prepared project and python-flint. No source PDF or private input is used.

`util/pencil.py` constructs the exact rational pencil via a characteristic
polynomial, with a finite-difference interpolation fallback when needed;
checks evaluations at 0 and 1 against direct determinants; divides the
full integer coefficient gcd; and independently evaluates the resulting
polynomial at the compatible seed modulo a power of 2 exceeding the
claimed valuation. The full mode recomputes every table row in L1464,
including n=70 and its finite M>2^70 consequence.

`util/symbolic.py` recomputes the full generic coefficient gcds at n=7,14,21
by n+1 polynomial evaluations and exact Bareiss divisions. The interpolation
argument in L1465 justifies coefficient completeness. `util/divisors.py`
checks the sparse operator identity at d=1,2,3, three X values, both offset
signs, negative and positive indices, and five operator levels; checks the
specialization dividends at n=7,14,21; and proves all rational comparisons
used to certify the signs in L1466.

All decisions use integer, rational or polynomial arithmetic. The evidence
writes no files and propagates every failed named check. The asymptotic
valuation and divisibility results depend on the written proofs, not on
finite testing. The open primitive-margin supplier is not checked by a
success banner.
