---
name: theory/g0_cycles/L2546_nearest_crt_seed_bound
desc: "Nearest CRT corrections over all dyadic heights form explicit finite residue orbits; ordinary source seeds are bounded by half the source diameter."
tags: []
sources: []
id: L2546
statement: |
  Let A,B be nonzero integers and p a positive odd integer coprime to B.
  For every h>=0 with solutions to p*2^h dividing A+kB, choose the two
  neighboring lattice values around zero (when zero occurs, include zero
  and one adjacent value), discard zero, and take absolute odd parts.
  Their union is the finite residue-orbit set specified in the proof:
  a fixed pair if v2(A)<v2(B), and the inverse-doubling orbit modulo
  (|B|/2^v2(B))/gcd(A/2^v2(B),|B|/2^v2(B)) otherwise.
  For p=1 and nonzero product difference A=x_i*x_j-x_k*x_l and phase
  gap B=x_r-x_s from a finite same-sign set of odd ordinary integers,
  every resulting seed has absolute value at most half the source
  diameter. If M is the source maximum absolute value, its first
  unit-forcing 3x+1 or 3x-1 odd successor has absolute value below M.
  If the odd gcd of all source phase gaps is delta>1, every seed is
  divisible by delta and every unit-forcing odd-map successor leaves
  that divisibility class. No subsequent trapping or return is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:31:59Z
---

# theory/g0_cycles/L2546_nearest_crt_seed_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2546_nearest_crt_seed_bound/_proof|_proof]]: Solving nearest congruence lattices gives a finite doubling orbit and a half-diameter bound, with explicit limits on its dynamic consequence.

***

**Standing.** Author-recorded proof, tier 0. The exact finite-orbit formula
and ordinary seed estimate are proved in [_proof.md](_proof.md). They do
not produce a periodic target.

**Conventions.** The odd part of a nonzero integer is its absolute value
divided by its largest power of two. A seed is assigned the common sign
of the source. The odd map divides `m*y+b` by its exact power of two.
The source set need not itself be periodic for the estimate.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py --only seed-orbits`.
The check compares the formula to direct CRT on 6156 signed parameter
triples, saturates all heights on the native controls, and verifies the
sharp diameter example and literal failures. The general result is the
written proof, not an extrapolation of that finite check.

## Roadmap

The stated arithmetic result is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/arithmetic_seeds|source-seed construction]]
still needs trapping, nontriviality and a bound on the returned primitive
period on a least hypothetical ordinary source.
