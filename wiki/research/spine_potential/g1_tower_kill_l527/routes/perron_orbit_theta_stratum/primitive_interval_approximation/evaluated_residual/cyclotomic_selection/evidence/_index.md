---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence
desc: |
  Exact signed-orbit and cyclotomic estimates, one reconstructed
  binary trace word, its modular degree-branch certificate and
  its failed first recurrence lift, with feedback and Bernstein controls.
tags: []
sources: []
created: 2026-10-21T02:51:44Z
updated: 2026-10-21T02:51:44Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed
growth consumer]] and the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/trace_obstruction|trace-word
obstruction]]. Run from the repository root:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/main.py
```

Default and --quick have the same fixed domain and should finish
within one minute on one thread. No binary words or field polynomials
are searched. The program writes no output files and reads no cached
success. The unbounded conclusions are proved on the owning pages;
these finite checks do not replace those proofs or Matveev's theorem.

## Exact inputs and import closure

The retained input assets/trace_word.json contains the single field
polynomial X^17+2X+1, the 1927 bits determining H_M for M=1928,
its numerator and denominator over F_3, and the unique attempted
lift digits. The checker reconstructs every one of these objects.
It verifies field irreducibility and primitivity directly, so its
construction does not depend on a finite-field database or a search
transcript. The remaining mathematical inputs are explicit constants
in main.py, except assets/bernstein_row.json. That second asset
contains a nonnegative integer Bernstein vector and its 63-bit
word, checked against the trace word's prefix. Its integer
denominator and numerator are reconstructed directly; no
discovery solver or floating-point output is consumed.

The complete local implementation is main.py and
util/finite_field.py. Runtime imports are Python standard-library
modules, NumPy, and tools.Checker and tools.evidence_parser with
ordinary package initialization. Dependency versions are specified
by the repository lockfile. NumPy is used for exact Gaussian
elimination modulo 3 and 5, not numerical linear algebra: entries
are reduced after each operation and products are below 25, well
within the signed integer type.

## Signed orbits and elementary value bounds

Three finite depth profiles and bit words are encoded directly:
depths 6,6,7,7,8,8 with bits 011010 and denominator 1;
depths 10,11,11,12,12,13,13 with bits 1011010 and denominator 5;
and depths 16,17,17,18 with bits 0101 and denominator 7.
A 2-adic cylinder congruence supplies one positive and one
negative integer numerator for each profile. Every transition,
exact depth, one-step distance expansion and iterated product
bound is checked by integer and Fraction arithmetic. These
finite cylinders are not claimed to meet an asymptotic moving
height bound. The fixed value -665/601 checks the necessity of
the escape premise at bounded depth.

Cyclotomic polynomials are constructed from their exact divisor
product identities. Orders 2,3,4,5,6,8,12,15 are evaluated at
1/8,1/2,99/100,1,101/100,2,8 to check the elementary lower
bound. Phi_1 at 1 is a negative control for that bound. The
composition estimate uses depths 6 and 17, dyadic exponents
-3,0,4,15 and strides 1,2,5. Four binomials at each depth
are checked for exact nonvanishing. The infinite binomial
separation estimate is the stated external logarithmic-form
input, not a numerical inference from these cases.

## Binary trace witness and lift

Small complete periods over fields of degrees 2 and 3 check
normalization, the flip count 2*3^(e-2), and its gcd with
(3^e-1)/2. Direct traces at eight specified indices provide
separate checks on the recurrence-generated large word.

For the main instance, n=11 gives d=17, k=2048, M=1928,
L_0=1205 and enlarged degree L=1673. The exact powers of
two c_j are regenerated from the bits, and their reductions
modulo 3,5,9 are compared with the residue streams used by
the linear algebra. The F_3 rational function has reduced
denominator degree 154 and a noncancelled pole of exact
order 64570081. The inequalities L+154<M and N>8L^2
are checked. Full column rank 723 modulo 5 rules out a
degree-722 integer row, placing phase zero in the supplied
lambda_1<=1205 branch.

The normalized mod9 lift solves the 154 equations at
indices 155 through 308 exactly. Its retained digit vector
is regenerated and checked against every equation. The
first failure is at index 309, with residue 6. A constant
coefficient mutation of the modular denominator is required
to break its mod3 contact. These checks establish the
specified failed lift, not the cost of all higher-degree
lifts or the absence of a useful general row.

## Feedback and Bernstein controls

The feedback test checks that the enlarged-degree trace word has
no matching lag. Four specified periodic or empty-tail controls
construct the extracted binomial row and verify its contact,
height and relative width at depths 6 and 17. A mixed-sign row
with no matching tail checks the exact scope of the sign
restriction; the average of (1,1) and (1,2) checks why the
binary endpoint argument does not hold for continuous ratios.

The Bernstein tests check all degree-five denominators for one
11-coefficient word using a rank-five matrix modulo 5. Its
unique denominator has mixed Bernstein coordinates. At degree
six the same word has a stated height-two cone row. The
retained 64-coefficient trace prefix has a degree-32 cone row
of 90-bit actual height. The checker verifies the basis change,
exact contact, primitive content, mixed feedback signs and
the edge-coefficient ratio that excludes the cyclotomic class.
Both feasible rows satisfy the width inequality at depths 6
and 17. A coefficient mutation must break contact. These are
fixed controls; no universal feasibility or coefficient price
is inferred from them.

## Standing

All checks are author checks and confer no independent tier.
No formal proof, source audit, acceptance of the whole
nonvanishing link, or solution of L527 is asserted.
