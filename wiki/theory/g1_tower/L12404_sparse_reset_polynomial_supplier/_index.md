---
name: theory/g1_tower/L12404_sparse_reset_polynomial_supplier
desc: Exact Taylor orders and complete translated ternary content exclude every sparse reset source with infinitely many support ratios at least three.
tags: []
sources: []
id: L12404
statement: |
  Put q=243/64, alpha1=512/6561, alpha2=128/2187 and
  T(x)=sum_(n>=0)x^n q^(-n(n-1)/2) in Q_2. Let
  C0=(1-4T(alpha1/q)+3T(alpha2/q))/2 and, for any binary sequence
  epsilon, Cepsilon=C0-(1/4)sum_(k>=1)epsilon_k alpha1^k
  q^(-k(k+1)/2). If the support of epsilon is finite, or has
  infinitely many consecutive support points M<m' with m'>=3M,
  then Cepsilon is irrational. In the infinite case set
  h=floor(3M/4), c_M=(1/4)sum_(k<=M)epsilon_k alpha1^k
  q^(-k(k+1)/2), v_0(C)=2C, v_n(C)=q^n v_(n-1)(C)
  +4alpha1^n-3alpha2^n, and D_(M,h)(C)=det(v_(M+i+j)(C)) for
  0<=i,j<h. For every such M>=2 the primitive integer polynomial
  W_M of D_(M,h)(C+c_M) has degree h and W_M(Cepsilon)!=0.
  Uniformly over epsilon, its surplus
  v2(W_M(Cepsilon))-log2||W_M||_1 is at least
  [2223/256-(345/64)log2(3)]M^3-O(M^2+M log M), whose cubic
  coefficient exceeds 15/256. Thus its surplus per degree tends
  to infinity along the stated support pairs. These are full
  original-coordinate polynomials, with all denominators and
  coefficient content paid; the statement assumes no actual
  integer realization and does not assert an arbitrary-H1 supplier.
status: proved
tier: 0
depends_on: [L12399, L12400]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T06:24:34Z
---

# theory/g1_tower/L12404_sparse_reset_polynomial_supplier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12404_sparse_reset_polynomial_supplier/_proof|_proof]]: A unique mixed minor gives every binary Taylor order and translated finite annihilators retain a positive cubic primitive surplus.

[[theory/g1_tower/L12404_sparse_reset_polynomial_supplier/evidence/_index|evidence/]]: Exact mixed-minor Taylor orders, translated annihilator boundary checks and primitive sparse-reset polynomial prices.

***

Author-recorded proof, with no independent or formal verification claim.
The complete argument is in [_proof.md](_proof.md).

**Dependency roles.**
[[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399 supplies the convergent binary moment expansion, finite ternary annihilators and the formal H1 swap family]].
[[theory/g1_tower/L12400_translated_reset_obligations/_index|L12400 supplies the full original-coordinate reset identity and primitive-normalization convention]].
Both translated estimates needed here are proved, rather than inferred
from the untranslated determinant.

The proof identifies every divided-derivative order through a unique
mixed minor. Its ternary row operation explicitly pays the largest
past denominator. One fixed rational seed would then violate the
degree-paid nonzero integer consumer. In particular no ordinary
positive orbit has a parity tail in this family.

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/_index|nonstationary selection sketch]] retains the arbitrary actual-H1 problem and the complete weighted-class alternative.
This result supplies no clock or sparse-support acquisition theorem for
that problem. Signed and quinary cycle controls are not excluded by
the generic algebra; the positive cubic estimate uses this particular
multiplier-three clock.

Run the exact finite checks from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L12404_sparse_reset_polynomial_supplier/evidence/main.py
```

The [[theory/g1_tower/L12404_sparse_reset_polynomial_supplier/evidence/_index|evidence contract]] separates the finite checks from the general proof.

## Roadmap

The stated sparse-source theorem is closed at author scope. The linked
sketch keeps dense forcing and arbitrary actual-H1 acquisition open.
