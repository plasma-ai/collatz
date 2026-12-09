---
name: theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion
desc: "A source-qualified height bound makes quarter-modulus residues, half-modulus residues, and zero canonical carries equivalent to integer closure for every N>=3."
tags: []
sources: []
id: L1141
statement: |
  Let w be any binary word of length N>=3 with K>=1 ones and
  d=2^N-3^K>0. Put M=2^N and rho_i=rho(rot_i(w)), where
  rho(w)=sum_j 3^(K-1-j)*2^(p_j) at the ordered one positions p_j.
  Let r_i=[-rho_i*3^(-K)]_M be the least residues and let
  q_i=(3^(w_i)*r_i+w_i-2*r_(i+1))/M. The following are equivalent:
  d divides rho_0; every r_i<M/4; every r_i<M/2; every q_i>=0;
  every q_i=0. The implication from divisibility to quarter-modulus
  residues consumes L328's published-source-qualified effective measure.
  No primitivity is required. The period-two word is excluded from the
  statement because its residues 1,2 are not both below M/2.
status: proved
tier: 0
depends_on: [L1140, L328]
created: 2026-10-24T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_proof|_proof]]: Proof of the dyadic criterion using the exact numerator window, L328, and the complete ten-word exception set.

[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/evidence/_index|evidence/]]: The L1141 entry point reruns the exact large-K tail comparisons, every small-K window test, and all ten exceptional necklaces.

***

The equivalent tests retain full integrality. They are a reformulation of
closure, not an obstruction proving that closure is impossible.
The complete derivation is in [_proof.md](_proof.md).

## Standing and source qualification

Author-recorded proof, tier 0. The elementary implication from nonnegative
carries to closure is [[theory/g0_cycles/L1140_nonnegative_carry_closure/_index|L1140]].
The forward height estimate consumes the exact interface of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]:

\[
 \left|\log_2 3-\frac pq\right|>
       \frac{1}{360q^{143/10}}
 \quad(p\in\mathbb Z,\ q\ge1).
\]

L328's derivation has its own tier-1 warrant. Its underlying published
Rhin proposition is recorded as claims checked, proof unverified. That
qualification is inherited here; neither the source theorem nor the
present unbounded argument has been independently reverified here.

## Evidence and remaining distance

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/evidence/main.py
```

Exact tenth-power comparisons prove the numerical tail thresholds. The
finite exception set contains ten necklaces in three cells; every one is
checked by exact numerator divisibility. This computation does not certify
Rhin's theorem.

On primitive words of length at least three, the missing assertion that
some canonical carry is negative is equivalent, with the stated input, to
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]. It is not
a strictly weaker keystone. The
[[research/g0_cycles/integer_root_arithmetic/_index|whole argument]] records
the failed suppliers and the precise remaining gap.

## Roadmap

The stated equivalence of integer closure with quarter-modulus, half-modulus, and zero-carry tests is closed at author standing (tier 0, inheriting L328's published-source qualification; no independent review or Lean formalization). Proving that every primitive word of length at least three has a negative canonical carry in [[research/g0_cycles/integer_root_arithmetic/_index|the integer-root sketch]] remains open.
