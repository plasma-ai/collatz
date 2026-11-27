---
name: research/g2_original_source_carry/run_clearing/evidence
title: "Exact run-clearing evidence"
desc: "Deterministic replay of paid first-run sources, retained clocks and carries, cofactor depth families, rational-reference scans and binary congruence counterexamples."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T02:46:39Z
---

# Exact run-clearing evidence

[[research/g2_original_source_carry/run_clearing/_index|..]]

[[research/g2_original_source_carry/run_clearing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/run_clearing/evidence/main.py
```

The default run is full. It uses Python integers and Fraction, the shared
Checker, and z3 for the explicitly bounded context system. It takes under
three minutes on one thread and below 2 GiB. A solver timeout or unknown
is a failed obligation, never an infeasibility certificate. All exact inputs
are formulas and constants in util/ and the retained original-bank input in
assets/original_bank.json; no external data is needed.
Products are recomputed in order under ignored output/.

The main entry point declares the complete domains. They include the native
signed/quinary controls, the seventeen paid delay inequalities, the literal
fixed-original continuations, the convergent floor family, 24 consecutive-run
fixtures, a twelve-run original, six unbounded-depth samples, 32768 complete
rational future scores, and the exponential congruence witnesses. All checks
remain active under python -O. Generated boundary-score input is regenerated
by the earlier growing-guards stage on every entry-point invocation.

The checks support L4936--L4939, L11541--L11542 and the stated finite
research observations. The added reference and bank checks cover 4096 formal
paths (four initial exponents, five run lengths each in 1..4), 32 seeded
literal pairs, the retained 80-run pair, four fixed-precision schedules,
four three-member bank fixtures and one 33-member census. The fixture
records the exact ordinary input and its complete run list; the census
recomputes its lift, all 32 absorption times, six future classes, complete
original D=6, complete endpoint depth range and bank-potential monotonicity.
The literal reference samples use seed 5107, eight 16-run sequences with
lengths 1..12 for each initial exponent 0..3. The no-loss tests enumerate
lengths 1..12 after the stated zero, ten and twenty-run transients.
They do not independently verify the written proofs, produce an ordinary
infinite path, supply arbitrary-H2 guards, or close the entire source future.
The large binary exponent witnesses certify initial depth only; complete
rational-depth scans are explicitly bounded in q.


The complete-D cutoff has an elementary proof. If B=bit_length(z), then
z_t<2^B(3/2)^t and (3/2)^5<8 imply
3d(z_t)-2t<3B-t/5. Every score after 15B is negative. At a rational
reference, first clear its finite ternary denominator and apply this bound
to the resulting shifted integer, retaining the elapsed-clock penalty.
