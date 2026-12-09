---
name: theory/g1_tower/L3298_bounded_source_height_obstruction
desc: |
  A bounded integral series has nonrational reduction and an integer bank, obstructing generic short-character bounds.
tags: []
sources: []
id: L3298
statement: |
  Define c_0=1, y_0=2, c_n=y_(n-1) mod 2 and
  y_n=(3y_(n-1)+c_n)/2 for n>=1, and Phi(z)=sum c_n z^n.
  Then c_n is in {0,1}, the reduction of Phi modulo 3 is not
  rational, and Phi(2/3)=-3 in Q_2. For all integers L>D>=0 and
  A,B in Z[z] of degrees at most D with B Phi-A=0 mod z^L and
  3 not dividing A_D, one has ||B||_1 >= 2^L/(6*3^D).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3298_bounded_source_height_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3298_bounded_source_height_obstruction/_proof|_proof]]: An exact integer carry gives the bank, nonperiodicity, and the necessary coefficient price.

***

**Standing.** Author-recorded, tier 0, with [complete proof](_proof.md).
This refutes the proposed quantitative inference from bounded coefficients
and nonrational reduction alone. It does not refute the bound for actual
reset sources, and is not a counterexample to Collatz.

For fixed $\log_2 3<t<2$, the bound
$\log_2\|B\|_1\le(t-\log_2 3-\epsilon)D$ is impossible cofinally
on this source at $L=\lfloor tD\rfloor+1$, for any $\epsilon>0$,
when $3\nmid A_D$. Nevertheless
[[theory/g1_tower/L3297_cofinal_numerator_character/_index|L3297]] supplies
such a character cofinally. This separates arithmetic existence from size.

The coefficients do not satisfy the exact reset rule: the next nonzero
coefficient after $c_0=1$ is again 1, whereas that rule requires the next
coefficient to be divisible by 2. The [source argument](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/_index.md)
therefore retains the dyadic reset clock in its open quantitative input.

## Roadmap

The stated obstruction to inferring short-character bounds from bounded coefficients and nonrational reduction alone is closed at author standing (tier 0; no independent review or Lean formalization). Exploiting the exact dyadic reset clock to obtain a quantitative height bound remains open in the linked integral-sources argument.
