---
name: theory/g0_cycles/L8569_one_drop_literal_sources
desc: "Literal one-drop product sources and their exact virtual boundary orbit."
tags: []
sources: []
id: "L8569"
statement: "For the one-drop product law defined in the linked conventions, every sufficiently large upper-convergent pair E/K gives literal positive rational 3x+1 cycles of primitive period K with denominator D=2^E-3^K prime to six. With rho=3^K/2^E, 1/6<=x0(1-rho)<=64 and xmin>=3x0/8. A floor-height band of width W occupies at most 16W+128 consecutive nonclosing rows. The virtual orbit a_(K-1)=-1/3, a_i=(2^e_i*a_(i+1)-1)/3 satisfies |a_i|<64 and x_i-a_i=2^(k+A_(i,K-1))*x0/3^(K-i). Every nonzero aligned integer-coefficient form T has N(T)=x0*strip23(M) for a nonzero integer M; distinct aligned norms differ by at least 2x0."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8569_one_drop_literal_sources

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8569_one_drop_literal_sources/_proof|_proof]]: Literal one-drop product sources and their exact virtual boundary orbit.

***

For the one-drop product law defined in the linked conventions, every sufficiently large upper-convergent pair E/K gives literal positive rational 3x+1 cycles of primitive period K with denominator D=2^E-3^K prime to six. With rho=3^K/2^E, 1/6<=x0(1-rho)<=64 and xmin>=3x0/8. A floor-height band of width W occupies at most 16W+128 consecutive nonclosing rows. The virtual orbit a_(K-1)=-1/3, a_i=(2^e_i*a_(i+1)-1)/3 satisfies |a_i|<64 and x_i-a_i=2^(k+A_(i,K-1))*x0/3^(K-i). Every nonzero aligned integer-coefficient form T has N(T)=x0*strip23(M) for a nonzero integer M; distinct aligned norms differ by at least 2x0.

[[theory/g0_cycles/L8569_one_drop_literal_sources/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```
