---
name: theory/g1_tower/L11053_distinct_odd_source_price
desc: "Distinct positive odd states give a one-sixth-power source bound and an exact degree-four scalar consumer with a separate selected-value requirement."
tags: []
sources: []
id: L11053
statement: |
  Let x_t be one divergent positive shortcut Collatz orbit, x_0>=1,
  and C=x_0+1. At each odd-count l let a complete even block of length r
  following E earlier even steps contribute c_l=2^E(2^r-1), or c_l=0
  when absent, and put F(z)=sum c_l z^l. Every finite prefix satisfies
  C+F_prefix(2/3)=2^t(x_t+1)/3^O_t
  <=(8x_0/3)(O_t+1)^(1/6), and F(2/3)=-C in Q_2.
  Put alpha=log2(3), beta=alpha-1. Fix 1<t<5 and N=floor(t n).
  In the integer degree-four contact system deg Q_j<=n-2 for j=1..4,
  [z^l]sum Q_j F^j=0 for n<=l<N, set Q_0 to minus its part below n,
  A_j=3^(n-1)Q_j(2/3), J(X)=sum_(j=0..4)(-1)^j A_j X^j,
  and ||q||_1=sum_(j=1..4,a)|[z^a]Q_j|. For all sufficiently large n,
  a nonzero coefficient vector exists with
  log2||q||_1<=beta(t^2-1)n/(2(5-t))+O_C(log n).
  Every vector has 2^N dividing J(C) and
  |J(C)|<=O_C(n^(2/3))3^(n-1)||q||_1. Therefore cofinally having
  J(C)!=0 and log2||q||_1<=(t-alpha-epsilon)n for fixed epsilon>0
  is impossible. The homogeneous existence bound does not establish
  the nonzero-value condition. A head [z^(n-1)]sum Q_jF^j nonzero
  modulo3 is sufficient for that condition for every integer C.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T02:20:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11053_distinct_odd_source_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11053_distinct_odd_source_price/_proof|_proof]]: Complete author proof and its exact scope.

***

**Standing.** Author-recorded, tier 0. No independent whole-statement review
or formal verification is claimed.

**Proof and scope.** [[theory/g1_tower/L11053_distinct_odd_source_price/_proof|The proof record]] identifies the complete
argument and its exact limitations. The proof multiplies the exact odd-step factors, bounds them by the factors at the smallest distinct odd positive integers, proves the one-sixth exponent by an explicit positive polynomial, and counts all integer row images. The whole Q_0 term and the original source are paid. The head congruence and the nonliteral all-order price control are proved in the scalar source page. This is a conditional consumer and homogeneous estimate, with no selected-head theorem or no-divergence conclusion.

**Integrality and controls.** An eventual integer contradiction requires one
fixed positive ordinary source, a nonzero value, every coefficient and content
factor, and the same cofinal orders. A formal word or changing finite
realizers do not supply it. [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_source|The controls]] retain the
bounded nonliteral source, signed and quinary cycles, and the seed-seven root.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/evidence/_index|portable evidence scope]]. From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/evidence/main.py
```

Finite evidence checks the stated constructions; it supplies no cofinal
selected-height bound and no proof of L527.

## Roadmap

The stated one-sixth-power source bound and degree-four scalar consumer are closed at author standing (tier 0; no independent review or Lean formalization). Proving a cofinal selected-head bound for one fixed positive ordinary source toward [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] remains open.
