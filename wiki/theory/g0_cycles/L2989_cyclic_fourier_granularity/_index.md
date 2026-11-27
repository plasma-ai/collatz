---
name: theory/g0_cycles/L2989_cyclic_fourier_granularity
desc: "Coprime binary totals give a rotation-count granularity that can make a Fourier bound above one decisive."
tags: []
sources: []
id: L2989
statement: >-
  Let A>=1, 0<=K<=A, gcd(A,K)=1, mu an odd prime and c an integer, with D=|2^A-mu^K|>0. For all N=binom(A,K) binary words of length A and weight K let S_w be their affine numerator for shortcut rows (mu^epsilon x+c epsilon)/2. Let n_r count S_w modulo D, E=sum n_r^2, Z=n_0, and F(t)=sum_r n_r exp(2 pi i rt/D). Then A divides Z, Z<=(sum_t |F(t)|)/D<=sqrt(E), and (sum_t |F(t)|)/D>=E/N>=1. In particular E<A^2 implies Z=0 despite the absolute-value lower bound of one. No uniform estimate E<A^2 is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:06:04Z
---

# theory/g0_cycles/L2989_cyclic_fourier_granularity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2989_cyclic_fourier_granularity/_proof|_proof]]: Coprime binary totals give a rotation-count granularity that can make a Fourier bound above one decisive.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies
the stated implication. No independent examination or resolution of the
full positive-cycle target is asserted.

**Conventions.** A unit odd row is \(2^{a_i}x_{i+1}=3x_i+1\), with
\(a_i\ge1\). Shortcut phases also include the intervening divisions by two.
Ordinary labels are integers. All phases and both cyclic seams belong to
the same source.

## How to verify

Read the proof and run, from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/evidence/_index|The evidence owner states the exact finite coverage and inputs]].
The finite replay tests the formulas and controls; the written argument
supplies the universal deduction.

## Roadmap

The stated implication has no open mathematical obligation at author
standing. [[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/_index|The closed-source selection sketch]] retains the exact gap to L526.
