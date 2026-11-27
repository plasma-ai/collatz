---
name: theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence
desc: "Exact rational analytic certificates, elementary least-common-multiple guards and symmetric partial-fraction tests."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T00:24:47Z
---

# theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|..]]

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/lcm.py|lcm.py]]: ...

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/verify/_index|verify/]]: Independent assessments and retained checks of the explicit one-sided logarithm bound.

***

From the repository root run

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/main.py
```

The driver uses exact Python integers and fractions. It certifies every
rational logarithm, critical-point bracket, tangent bound and fixed-interval
lower bound in the proof. It checks the entire thirty-cell factorial kernel,
259 prime-power factorial identities and the explicit least-common-multiple
threshold comparisons. Fifteen small even-exponent instances with P from
4 to 64 independently reconstruct the polynomial quotient, all partial
fractions, endpoint denominator clearing, integral rational parts and
positive residue. These finite instances test the algebra; the uniform
denominator and residue arguments are the written proof.

The same exact comparisons include the exponent inequalities used in
L2920's infinite tail. The proof, not a sampling assertion, supplies their
induction. Every failed check produces a nonzero exit, also under `python -O`.
The complete run passes 54138 checks in less than a second on a typical
workstation. It reads no private path, source PDF, cached success or network
input. Decimal displays are output only. No external logarithm theorem or
independent verification tier is supplied by the executable.
