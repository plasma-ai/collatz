---
name: theory/g0_cycles/literal_compensation/L10610_integer_clock_completion
desc: "Exact integer clocks give a complete finite height-cap search and a sharp rational-interval criterion for rounded source tubes."
tags: []
sources: []
id: L10610
statement: |
  Let m>=3 be odd, let b be odd, and let x be a positive ordinary primitive
  native cycle with 2^e_i x_(i+1)=m x_i+b, e_i>=1. A positive integer
  seed r_0 determines a partial clock by h_i=v2(r_i) and
  r_(i+1)=(m r_i+b*2^h_i)/2^e_i, rejecting nonintegral or nonpositive
  states. Closure r_K=r_0 gives an odd positive literal target
  y_i=r_i/2^h_i with exact exponents e_i+h_(i+1)-h_i>=1.
  For min h=0 and max h<=H every such clock satisfies x_i<=r_i<=2^H*x_i;
  enumerating the integer seeds in that interval and checking every row,
  height and seam is complete for this cap. For any positive integer x,r,
  the least integer R>=0 admitting r_i=floor(alpha*x_i)+epsilon_i with
  integer abs(epsilon_i)<=R is the maximum of 0 and
  floor((x_j*r_i-x_i*r_j-x_i)/(x_i+x_j))+1 over i,j.
  Replacing r by 2^q*r, q>=0 integral, cannot reduce this minimum radius.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10610_integer_clock_completion

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10610_integer_clock_completion/_proof|_proof]]: Exact integer clocks give a complete finite height-cap search and a sharp rational-interval criterion for rounded source tubes.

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
