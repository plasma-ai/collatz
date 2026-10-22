---
name: theory/g0_cycles/L905_coarse_negative_cycle_burden
desc: |
  A uniform coarse kernel bound on positive conductor cells imposes a
  necessary exponent on every negative cycle. At exponent 1/25 it would
  classify negative cycles as the known three. The implication is proved
  at author standing; its uniform-bound antecedent remains open.
tags: []
sources: []
id: L905
statement: |
  Use T(n)=n/2 for even integers and T(n)=(3n+1)/2 for odd integers.
  Put p=ln(2)/(ln(3)+1/600000), pc=ln(2)/ln(3),
  h2(t)=-t log2(t)-(1-t)log2(1-t), and
  alpha=1-h2(p)/(p log2(3)). For a binary word w of length A and
  weight K, put S(w)=sum_{i:w_i=1}2^i 3^(sum_{j>i}w_j).
  For D=2^A-3^K>0 and q=3^m, put
  theta_q(w)=(S(w)*q^(-1) mod D)/D, with the representative in [0,1).
  Let n_q=floor(q/4) and
  J_q(t)=sin(pi(n_q+1)t)^8/((n_q+1)^7 sin(pi t)^8), with continuous
  values at integers, including J_3=1. Let G_q(A,K) be the average
  of J_q(theta_q(w)) over all binom(A,K) words, repetitions included.
  Suppose there are constants C>=1, d>=0 and 0<=epsilon<alpha such
  that G_(3^m)(A,K)<=C A^d 3^(epsilon m) for every integer cell
  2^A>=2*3^K, K/A>=p, 1<=m<=sqrt(K). Then every negative integer
  T-cycle, with shortcut length a, odd-step count k and minimum absolute
  value M, satisfies epsilon>=e_v-9 gamma, where
  gamma=1-(a/k)pc>0 and e_v=1+log3(p)+(a/k-1)log3(1-p).
  In particular every such cycle has M<=1600000. If the stated
  uniform estimate holds with epsilon=1/25, the only negative cycles
  are the cycles through -1, -5 and -17. The uniform estimate is an
  explicit unproved hypothesis; no unconditional negative-cycle
  classification or positive-cycle exclusion is asserted here.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T06:29:54Z
updated: 2026-10-21T06:29:54Z
---

# theory/g0_cycles/L905_coarse_negative_cycle_burden

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L905_coarse_negative_cycle_burden/_proof|_proof]]: Negative suffixes keep their original word mass. A finite rotation
and divisibility argument escapes all kernel zeros, yielding the
necessary exponent and explicit negative minimum consequences.

[[theory/g0_cycles/L905_coarse_negative_cycle_burden/evidence/_index|evidence/]]: Fresh negative trajectories through absolute value 267, rational
exponent margins and exact finite controls of the rotation that
escapes kernel zeros. The infinite implication rests on the proof.

***

**Standing.** Author-recorded conditional proof by Plasma AI, tier 0.
The implication and its finite negative minimum check are established
at that standing. The uniform kernel estimate in the statement is
unproved. No independent review is claimed.

**Scope.** All averaged cells have positive conductor. Negative cycles
enter through expanding suffixes of positive words. The proof retains
their original probabilities, actual ternary residues and the kernel's
oscillating numerator. It does not infer sign information from an
absolute Fourier bound.

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden|negative-shadow
construction]] identifies this additional obligation of the broad
coarse phase approach. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase|bounded
real refinement]] removes the exhibited family and preserves the full
positive-cycle consumer. This claim does not apply its broad upper-bound
hypothesis to that restricted average.

**Verification.** Run
`uv run --no-sync python wiki/theory/g0_cycles/L905_coarse_negative_cycle_burden/evidence/main.py`.
The entry point recomputes rational logarithm margins, literal negative
orbits through absolute value 267 and exact finite rotation controls.
The all-cycle exponent statement rests on the written proof.

## Roadmap

The conditional burden is proved at author standing. The broad kernel
hypothesis and the restricted quantitative phase bound remain open;
neither is supplied by this result.
