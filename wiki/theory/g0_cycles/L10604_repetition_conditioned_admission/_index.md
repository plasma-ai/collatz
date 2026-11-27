---
name: theory/g0_cycles/L10604_repetition_conditioned_admission
desc: "Repetition changes the admission modulus in the primitive word count, and a unique full-length native class can descend to a shorter target at the same presented counts."
tags: []
sources: []
id: L10604
statement: |
  Fix an odd m>=3, positive integers K,A with A>=K, and a positive
  divisor d of abs(D), D=2^A-m^K. Let F(k,a;d') count positive
  words of length k and sum a whose carry C_m is divisible by d',
  and let H_d(K,A) count rotation classes of primitive length K
  words with d|C_m. For j|gcd(K,A) put
  E_j=D/(2^(A/j)-m^(K/j)). Then
  K H_d(K,A)=sum_(j|gcd(K,A)) mu(j) F(K/j,A/j;d/gcd(d,abs(E_j))).
  For ordinary 3x+13 and (K,A)=(15,24), there is exactly one admitted
  primitive full-length class and seven admitted primitive five-classes
  presented three times. The primitive source through 179 has maximum
  1853 and descends, by the minimum of its balanced rotations 0,5,10,
  to the ordinary five-cycle (421,319,485,367,557), maximum 557.
  Thus a second primitive full-length class is not necessary even for
  literal descent at the same presented counts.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:19:19Z
---

# theory/g0_cycles/L10604_repetition_conditioned_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10604_repetition_conditioned_admission/_proof|_proof]]: Repetition changes the admission modulus in the primitive word count, and a unique full-length native class can descend to a shorter target at the same presented counts.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent whole-statement review. No ordinary unit-source
existence theorem or solution of L526 is claimed.



The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/_index|discrete-correction sketch]] states how this result
enters a proposed descent and identifies the remaining ordinary-unit gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/_index|evidence contract]] specifies the exact finite
checks and their limits. Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/main.py` from the repository root.
The checks use exact arithmetic and remain active under Python optimization.
Finite checks do not establish the universal clauses of a theorem.

## Roadmap

The stated result has no open clause. The ordinary-source supplier in the
linked sketch remains open.
