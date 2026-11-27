---
name: theory/g0_cycles/literal_compensation/L10607_full_d_twisted_carry
desc: "Twisted carry identities retain the full determinant; separate cyclotomic zero tests can lose shared prime powers."
tags: []
sources: []
id: L10607
statement: |
  Let m>=3 be odd and e a positive K-letter word of total A, with
  D=2^A-m^K, g=gcd(K,A), k=K/g, a=A/g, X=2^a, Y=m^k, and uk-va=1.
  For any d>1 dividing abs(D), put rho=X/Y and t=2^u m^(-v) modulo d.
  With S_i=sum_(j<i)e_j, H_i=ai-kS_i, J_i=ui-vS_i and
  C(e)=sum_i m^(K-1-i)2^S_i, one has
  C(e)=t^(a(K-1)) rho^(-u(K-1)) sum_i t^(-H_i)rho^J_i modulo d.
  If d divides abs(Phi_delta(X,Y)), then rho^delta=1 without requiring
  gcd(d,delta)=1. Divisibility by each cyclotomic factor separately need
  not imply divisibility by D: e=(1,1,3)^5 is an explicit counterexample.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10607_full_d_twisted_carry

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10607_full_d_twisted_carry/_proof|_proof]]: Twisted carry identities retain the full determinant; separate cyclotomic zero tests can lose shared prime powers.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not received independent whole-statement review. No ordinary-unit
existence theorem or solution of L526 is claimed.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/_index|literal-compensation sketch]] explains this result's
place in the descent attempt and the remaining ordinary-source gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence/_index|evidence contract]] states the exact finite
domains, retained witnesses and limitations. Run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence/main.py`
from the repository root. The checks remain active under optimization;
finite checks do not prove the universal clauses of an algebraic statement.

## Roadmap

The stated result has no open clause.
The source-forced lower-rank ordinary return in the linked sketch remains open.
