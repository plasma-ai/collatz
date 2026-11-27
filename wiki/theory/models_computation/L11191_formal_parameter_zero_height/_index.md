---
name: theory/models_computation/L11191_formal_parameter_zero_height
title: "Small formal-parameter kernels with identically zero source pairs"
desc: "Polynomial kernel vectors have small coefficient height and affordable specialization, even when both full source coordinates vanish identically."
tags: []
sources: []
id: L11191
statement: |
  Use the complete quadratic source h_k and q=2^10/3^8 of L11178.
  Fix c>1, beta>=0 and epsilon>0. For each positive integer n put
  d=ceil(cn), J=floor(beta n), k=d+1-n,
  delta0=n(n-1)(3d-2n+4)/6 and
  D=ceil(delta0/k+epsilon*n^2). Write e_j=binom(j,2)+Jj,
  H_m(X)=sum_(i<m)h_i*X^binom(i,2), and h=8log_2(3), w=h-10.
  For every sufficiently large n and every binary tape there are
  integer polynomials lambda_0,...,lambda_d of degree at most D,
  with coefficient sup norm at most 2^(C(n+log_2(n+1))), such that
  sum_j h_(J+t+j)X^(tj)lambda_j(X)=0 for 0<=t<n and
  sum_j X^(e_d-e_j)lambda_j(X)=
  sum_j X^(e_d-e_j)lambda_j(X)H_(J+j)(X)=0 identically.
  The integer vector u_j=3^(8D)lambda_j(q) is nonzero. Dividing
  u by its entire coordinate gcd gives a primitive vector v in
  Gamma(n,d,J) with U(v)=V(v)=0 and
  log_2 ||Wv||_infinity <=
  [h*((c/2-1/3)/(c-1)+epsilon)+w*(c^2/2+beta*c)]n^2
  + C'(n+log_2(n+1)).
  The constants and the threshold for n depend only on c,beta,epsilon,
  not on the binary tape.
status: proved
tier: 0
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:37:53Z
---

# Small formal-parameter kernels with identically zero source pairs

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11191_formal_parameter_zero_height/_proof|_proof]]: A minimal polynomial basis bounds the number of coefficient equations; imposing both source identities leaves the same leading height.

***

**Standing.** Author-recorded, tier 0. The argument is uniform in the
finite binary prefixes needed at each order. No independent review or
native-orbit transfer is claimed.

**Conventions.** The weighted kernel, its source coordinates and its
full original affine pair are those of
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178]].
Here X replaces q only in the quadratic powers; the rational numbers
h_k retain their complete original values. The coefficient sup norm
includes every coefficient of every polynomial.

**Consequence for the attempted selection step.** At c=5/3, beta=12/5,
epsilon=1/10, the leading height is less than the available complete
source allowance 10beta+10-w*beta^2/2. Nevertheless the entire original
pair is (0,0). There is no nonzero pair content to divide. The vector
v is outside the distinguished odd coset. Small polynomial degree,
small coefficient height, nonzero specialization and complete clearing
therefore do not by themselves supply a useful source value. This
strengthens the
[[theory/models_computation/L11179_rectangular_weighted_height/_index|unrestricted zero-direction observation]]
to a structured formal-parameter family; it does not rule out a
source-sensitive choice of another vector.

The proof also supplies the same polynomial degree and coefficient
bounds without imposing U=V=0. Their specialization is an affordable
construction, whose missing property is the useful direction. A
separate exact rational-base construction in the proof shows why
bounded polynomial coefficients alone cannot give that direction a
degree-independent lower bound at q.

**How to verify.** From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part formal_parameter
```

The finite evidence replays an exact degree-24 polynomial vector at
(n,d,J)=(3,5,7), its formal identities, nonzero specialization and full
zero pair, together with five bounded-coefficient evaluation examples.
The uniform height statement uses the written proof.

## Roadmap

The useful odd-coset, rank-two image and real-slab selection problems
remain open. The identities here exclude no positive integer orbit,
including the signed and quinary cycle controls.
