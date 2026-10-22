---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/evidence
desc: |
  Exact moment separation after evaluation-factor cancellation,
  finite price bounds, and an endpoint-factor inflation family.
  All witness inputs and reconstruction code are retained here.
tags: []
sources: []
created: 2026-10-21T06:26:04Z
updated: 2026-10-21T06:26:04Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/_index|moment
construction]] and the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/inflation|inflated
positive family]]. Run from the repository root:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/evidence/main.py
```

Default and --quick run the same fixed controls on one thread and normally
finish within a few seconds. The checker uses integers and fractions only
and writes no files. Its complete exact
inputs and reconstruction are in main.py. Runtime imports consist of the
Python standard library and tools.Checker and tools.evidence_parser, with
ordinary package initialization. It needs no discovery solver, search
output, private witness, symbolic algebra package, or cached success.

## Domain and what the checks decide

For one specified 20-coefficient binary word, the checker starts from two
degree-ten contact rows with a nonzero determinant proportional to z^20.
It adds the actual depth-six factor 729z-128 to one row and computes a
degree-four multiplier for each by exact four-by-four cofactors. The
resulting denominators have moments zero through degree three. Their
opposite signs are also witnessed at explicit rational points. The
checker removes every common factor 729z-128, verifies the exact orders
one and zero, the height decrease, preserved contact, and formal
independence. The normalized denominators and their degree-one shifts
have zero integral against (729z-128)^2. This verifies a finite instance
of the weighted separating identity, not the asymptotic existence count.
The pair A,A+(729z-128)B checks the collapsed variant: its evaluations
coincide with a nonzero denominator, its formal determinant gains the
actual linear factor, and its scalar span retains the weighted separator.
Subtraction and division recover B exactly. This finite check asserts only
the scalar-span separator for the collapsed pair; the eventual shifted
statement is proved by the general moment count.

The integer matrix formulas and their row bounds are checked for this
word. The lcm estimate and binomial divisibility are checked at integers
1 through 96. Five specified logarithmic-family parameters
n=64,256,1024,4096,16384 check exact integer upper bounds for the
counting exponent, height logarithm and possible common-factor order.
The sufficient weighted-moment inequality fails for the first two
of these conservative finite bounds and holds for the last three.
Only logarithms and integer parameters are constructed at large n;
no matrix with exponentially many entries is allocated. These finite
checks do not prove the eventual inequality; its proof is on the
owning page.

The fixed 22-coefficient word and the complete integer row from the
inflation page are checked directly for contact and Bernstein
coordinates. For t=1,2,3,4,8,16,32 the program checks the coefficient
decomposition, exact denominator cancellation, contact through 22t,
both degrees and both height bounds, cone membership at row degree,
and truncation by zero through 21 final coefficients whenever contact
still exceeds degree. Exact evaluations at the actual depth-six and
depth-seventeen points check the relative-width inequality. Coefficient,
word and endpoint mutations must break their specified identities.

The general counting argument, survival under normalization, and all-t
inflation theorem are proved in prose. These controls confer no
independent tier. They prove no uniform Bernstein feasibility, no
arbitrary-word row price, and no solution of L527.
