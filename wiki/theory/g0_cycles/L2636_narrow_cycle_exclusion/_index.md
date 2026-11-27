---
name: theory/g0_cycles/L2636_narrow_cycle_exclusion
desc: "A positive ordinary nontrivial cycle has maximum odd state greater than twice its minimum; narrow rational words have coprime mechanical carries."
tags: []
sources: []
id: L2636
statement: |
  Let e be a primitive positive exponent word of length K with
  3^K < 2^A < 4^K, where A=sum(e), D=2^A-3^K and
  rho_e=sum_i 2^(sum_(j<i)e_j) 3^(K-1-i). Let x_i=rho_(e rotated i)/D.
  If max(x_i)<=2 min(x_i), then e is a mechanical word in {1,2},
  gcd(K,A)=1, and gcd(D,rho_e)=1. Consequently every nontrivial
  positive integer 3x+1 cycle has max(x_i)>2 min(x_i).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/g0_cycles/L2636_narrow_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2636_narrow_cycle_exclusion/_proof|_proof]]: A positive ordinary nontrivial cycle has maximum odd state greater than twice its minimum; narrow rational words have coprime mechanical carries. Proof and scope.

***

A positive ordinary nontrivial cycle has maximum odd state greater than twice its minimum; narrow rational words have coprime mechanical carries.

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The general ordinary-source descent remains open.

**Prior art.** The non-integrality step is the mechanism of Kevin Knight,
"Collatz High Cycles Do Not Exist", preprint HAL hal-04261183v1 (2023),
catalogued as Discrete Mathematics 349(3) (2026), an edition not held or
inspected here:
[[../library/knight_2026_high_cycles/theorem_5_4|the proof of Theorem 5.4
and the remark after Example 5.5 in the held HAL v1 preprint take two
rotations of the parity vector of Definition 4.1, which the source calls
the upper Christoffel word, that differ by one adjacent swap]], and an
integer combination of their cycle members and 1, in the remark their
plain difference, is a power of two over 2^k-3^x. Read as gaps between its
ones, with k=A and x=K, that vector is the intercept-0 exponent word of this
card, and the source's numerator g of Equation (2.2) is rho_e. The printed
proof leaves the denominator one open, which is the trivial cycle at
(k,x)=(2,1); here the density range 3^K<2^A<4^K and the mod-8 step of
[_proof.md](_proof.md) exclude it. Within the corpus, coprimality at every
rotation and the integer exclusion are
[[theory/g0_cycles/L375_c1_kernel/_index|L375 (i) and (iii), whose card
bounds their novelty by Knight]]. This card's word is a rotation of
mech(A,K), so once the word is shown mechanical with gcd(K,A)=1, its gcd
clause is L375 (i) at p=A, q=K, and its integer clause follows from L375
(iii) with the density range. What this card adds is the reduction from a
word whose rational orbit has max(x_i)<=2 min(x_i) to a rotation of a
mechanical word. It adapts
[[theory/g0_cycles/L368_locked_block_exclusion/_index|L368's reduction for
an orbit inside one dyadic block]] to an arbitrary ratio-two interval. No
literature search for that reduction is recorded. Knight and L375 are
prior-art and comparison citations, not dependencies.

**Verification.** Read [_proof.md](_proof.md). The
[[research/g0_cycles/trace_integrality/source_descent/evidence/_index|shared exact evidence]] states its finite
domains, controls and limitations. From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_descent/evidence/main.py`.
The written argument carries the uniform statement; finite counts do not.

## Roadmap

The stated proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_descent/_index|source-conditioned construction sketch]] records the
remaining existence problem and the tested failures of broader implications.
