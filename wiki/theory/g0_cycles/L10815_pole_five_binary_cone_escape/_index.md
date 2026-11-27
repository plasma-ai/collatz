---
name: theory/g0_cycles/L10815_pole_five_binary_cone_escape
desc: "Pole five escapes the entire binary literal cone, forcing strict primitive-rank descent from any fully admitted literal mixture."
tags: []
sources: []
id: L10815
statement: |
  Let e be a cyclic word of length K on {1,2}, containing both letters,
  with A=sum e_i and D=2^A-3^K>0. Put B_i=sum_(j<i)e_j, W_i=2^B_i,
  E=2^(A-K)-1, (Yv)_i=v_(i+1) for i<K-1 and (Yv)_(K-1)=2^A v_0.
  Set H=sum_(j=0)^(K-1)2^(-j-1)Y^j W and Z=2(5-Y)H.
  Then Z is a positive integer vector and (YZ)_j>4Z_j at some phase j.
  If positive odd integers x_i and c satisfy 3x_i+c=2^e_i x_(i+1),
  put C_i=W_i*x_i. Then Q=4EC-6cH is a positive integer vector and
  (Y-3)Q=cZ. Every nonnegative rational decomposition
  Z=sum_f alpha_f T(f), where f has K positive integer letters, sum f_i=A,
  and T(f)_i=2^(sum_(h<i)f_h), contains a positive-weight term with f_j>=3.
  If e is primitive, this term has smaller primitive lexicographic rank
  (A_primitive-K_primitive, number of primitive letters greater than one).
  If every term additionally satisfies D|c*rho(f), where
  rho(f)=sum_i 3^(K-1-i)T(f)_i, every term is an actual positive odd integer
  cycle at forcing c. In particular, for c=1 the forced term is a
  nontrivial ordinary cycle with smaller primitive rank. Existence of an
  admitted decomposition is a hypothesis, not a conclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:49:45Z
updated: 2026-10-28T23:49:45Z
---

# theory/g0_cycles/L10815_pole_five_binary_cone_escape

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10815_pole_five_binary_cone_escape/_proof|_proof]]: A cyclic carry product forces a violated binary-cone facet, while full determinant admission supplies integer target cycles.

***

**Standing.** Author-recorded proof, tier 0. The conditional consumer does
not establish its ordinary literal-mixture premise or exclude a new class
of ordinary cycles.

The [_proof.md](_proof.md) derives positivity, integrality and a uniform
violated binary-cone facet, then proves the primitive-rank conclusion.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/pole_five|literal-cone construction]]
retains exact finite mixture tests and the still-open full-admission supplier.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/source_modules|complete module counterexamples]]
explain why source rotations alone do not supply that hypothesis uniformly
in positive forcing.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence/main.py
```

The general conclusion follows from the written argument. The replay checks
the declared finite instances, full target rows and native controls.

## Roadmap

The stated conditional consumer is complete at author standing. The ordinary
source-to-literal-cone supplier and nonbinary source coverage remain open.
