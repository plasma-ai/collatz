---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/evidence
title: Exact evidence for simultaneous integral outputs
desc: |
  Replays four polynomial repairs and the exceptional-five control,
  saturates two entire normal-degree output planes, and verifies
  full short spans in larger degree slices of the same literal sources.
tags: []
sources: []
created: 2026-10-21T17:15:01Z
updated: 2026-10-21T17:15:01Z
---

# Exact evidence for simultaneous integral outputs

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/evidence/main.py|main.py]]: ...

***

**Standing and domain.** Author checks by Plasma AI, not independent
verification. The driver uses exact integers and rationals with one
FLINT thread. The two literal prefixes and every retained spanning
row are in `assets/`. Polynomial-repair inputs and the
exceptional-five prefix and rational identity are literal constants
in `main.py`. No private file, moving source, cached verdict or
other research driver's implementation is an input.

From the repository root, run

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/evidence/main.py
~~~

The full run takes about five seconds in the prepared repository
environment and reports 43 checks. `--quick` has the same coverage.
Dependencies are the standard library, python-flint, and the shared
`tools.Checker` and `tools.evidence_parser`. Every failed obligation
raises or exits nonzero, including under `python -O`. The run writes
no result files. Lattice reduction proposes a basis; exact
transformation, primitive splitting and Gauss inequalities certify
the properties used in the proof.

## The polynomial repairs run first

At r=129,s=194 the source has its sole one at index s-1. Set

~~~text
B_1=(3(1-X),3-X^s),
B_2=(2X^s-3,-3 sum_(j<s) X^j), det(B_1,B_2)=2X^N,
J=2C, M=floor(H_mid/(8*3211^(e+1))),
R_0=M B_1+J^e B_2,
R_1=(MJ-1)B_1+J^e X B_2.
~~~

For each e=1,2,4,8 the program verifies the original centered
integrality, degree at most 226, order N and H_mid bound of
these same two inputs. The exact output identity is

~~~text
-2M R_1+2(MJ-1)R_0
 = C^e [-2^(e+1)(1+M(X-J))B_2].
~~~

The bracketed quotient has actual degree 195, leaves the B_1
evaluation line, and has centered norm exactly
`2^(e+1)*1457*M`. Its total scalar-map bound is
`B=2(3211M+1)`, with
`2 H_mid B<=H_4(217*729)^e`. Joint division contracts by
at least 217^e, and the actual output fits
`729^(d-195)H_4`. Input/output bit lengths are respectively
(400,401), (388,390), (365,369), (318,326). These are checks
of a selected-pair mechanism, not of a forced-line whole short
family. A charge of M^e for constant presentations is inapplicable.

The physical-Q alternative is also checked on these actual pairs.
It gives `(0,det(R_0,R_1))`, of degree at least N; stripping
X^N leaves a nonzero constant term and loses the order condition.

## Complete finite integral output lattices

`assets/lower_degree_prefix.json` contains 387 binary symbols
and 66 centered integer rows in the degree-226 slice at r=129,
s=194. The driver reconstructs and checks all rows. This closes
the literal data used for direct comparison with the scalar-map
control; no scalar-map obstruction is assumed or recomputed.

`assets/degree_freedom_prefix.json` contains 513 binary symbols
and 84 centered integer rows in degree 298 at r=171,s=257.
The prefix extends the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/normal_index_height|normal-plane
control]] by two zero symbols;
its new normality is recomputed, not inherited. The rows were
obtained by integer lattice reduction and are retained as exact
witnesses. Replaying their discovery is unnecessary: reconstruction,
all order equations, rank, height and evaluation are checked afresh.
One way to discover this latter family is to form the normalized
215 by 299 integer order matrix A and reduce the row lattice
`[I_299 | 2^800 A^T]`. The rows whose last 215 coordinates
vanish give candidate centered outputs. Only the subsequent exact
checks, not the embedding scale or reduction heuristic, certify
the retained 84 rows.

For both sources the checker independently reconstructs a complete
rational normal-degree basis, then intersects its centered plane
with the integers using a primitive vector, an integral Bezout
covector and a primitive complementary vector. This describes the
entire lattice at every prime. Exact Gauss inequalities give its
squared Euclidean first minimum and therefore the sup-norm bounds
in [[theory/g2_divergence/L966_output_degree_separation/_index|L966]].

The r=129 plane has an escaping integral output within its
actual-degree allowance. The r=171 plane has no nonzero output
within its allowance at K=1,c=0, whereas its degree-298 slice
has a full spanning family of norms below 2^50 and evaluated
rank two. The proof of L966 explains why these finite controls
do not satisfy the rank-one forcing hypothesis and do not bound
the larger J_e from below.

## The exceptional prime is an all-pair check

The literal r=21,s=32 prefix in `main.py` has a degree-21
denominator q and degree-20 numerator p modulo 5. The driver
checks the full identity

~~~text
q sum_(j=0..40) chi_j X^j = p(1-X^41) mod 5,
q(3)=p(3)!=0 mod 5,
~~~

and checks that the first 64 source coefficients agree with this
periodic series modulo 5. For every order-64 pair of degree at
most 42, `qP-pQ` has order 64 and degree at most 63, hence
vanishes identically modulo 5. Since x=3 modulo 5, this gives
`P(x)=Q(x)` modulo 5 for every such pair.

The exact positive finite cylinder anchor is reconstructed and
equals the literal integer in the driver. Its A is zero modulo 5,
while 217 is not. A pair on that seed line consequently has
both evaluations zero modulo 5. Thus support-only clearing can
omit an actual prime cost. This is an exhaustive implication for
that specified finite evaluation lattice, not a prime inventory
or a lower bound on the uniform escaping output.

## Failure cases and limits

A changed source bit can break normality or an order equation;
a changed witness coordinate can break numerator integrality,
order or the height bound; a deficient row family fails the full
rank test. A nonsaturated plane basis fails the primitive splitting
certificate, and invalid lattice reduction fails its exact
transformation or Gauss inequalities. The two allowance comparisons
test opposite outcomes. The polynomial output and physical-Q
tests check the actual constructed pairs. The mod-5 claim fails
if its polynomial identity, nonzero q(3), seed congruence or degree
gap fails.

No finite run proves the unbounded theorem
[[theory/g2_divergence/L965_simultaneous_output_quotient/_index|L965]],
the uniform Gamma minimum, a fixed positive infinite source,
the original-sign selection obligations or L528. The evidence
supplies the specified algebraic controls and the finite route
comparison, with those limits.
