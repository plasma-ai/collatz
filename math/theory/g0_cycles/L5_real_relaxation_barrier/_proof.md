---
name: theory/g0_cycles/L5_real_relaxation_barrier/_proof
desc: |
  Proof of L5: irrationality of log_2 3, upper convergents, the
  equal-elements real witness, the floor bound, and the barrier
  consequences with the exact list of relaxed constraints.
tags: []
sources: []
created: 2026-07-23T17:10:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L5_real_relaxation_barrier/_proof

[[theory/g0_cycles/L5_real_relaxation_barrier/_index|..]]

***

Conventions as in
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] and
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]]. Margin convention:
δ below is the natural-log margin δ_nat := n log 2 − k log 3; the
log_2 margin δ_2 = n − k·log_2 3 used elsewhere satisfies
δ_nat = δ_2 · log 2.

## Lemma (real-relaxation satisfiability)

Let B ≥ 1 be arbitrary (a "verification floor"). There are infinitely
many pairs (n, k) of positive integers with 2^n > 3^k admitting real
numbers x_1, ..., x_k ≥ B with

prod_{j=1}^{k} (1 + 1/(3 x_j)) = 2^n / 3^k.

In fact one may take x_1 = ... = x_k, and every sufficiently large
continued-fraction convergent n/k of log_2 3 with n/k > log_2 3
works.

## Proof

**Step 1 (irrationality).** log_2 3 is irrational: 2^a = 3^b with
positive integers a, b is impossible (left side even, right side
odd).

**Step 2 (upper convergents).** Let p_j/q_j be the continued-fraction
convergents of α := log_2 3. Classically (Khinchin, *Continued
Fractions*, ch. I: [[../library/khinchin_continued_fractions/theorem_9|Theorem 9]],
[[../library/khinchin_continued_fractions/theorem_8|Theorem 8]] and
[[../library/khinchin_continued_fractions/theorem_12|Theorem 12]]): convergents
satisfy |q_j α − p_j| < 1/q_{j+1},
they alternate around α, and q_j → ∞. So there are infinitely many j
with p_j/q_j > α ("upper" convergents), and for these
0 < p_j − q_j α < 1/q_{j+1} ≤ 1.

**Step 3 (witnesses).** For an upper convergent set
(n, k) := (p_j, q_j) and δ := n log 2 − k log 3 =
(p_j − q_j α) · log 2 ∈ (0, log 2). Then 2^n / 3^k = e^δ > 1. Define
x* > 0 by 1 + 1/(3 x*) = e^{δ/k}, i.e. x* = 1 / (3 (e^{δ/k} − 1)).
With x_1 = ... = x_k = x*, the product equals (e^{δ/k})^k = e^δ =
2^n / 3^k exactly.

**Step 4 (floor).** x* ≥ B ⟺ e^{δ/k} − 1 ≤ 1/(3B) ⟺
δ ≤ k log(1 + 1/(3B)). Since 0 < 1/(3B) ≤ 1/3, the classical bound
log(1 + t) ≥ t/2 for 0 ≤ t ≤ 1 gives k log(1 + 1/(3B)) ≥ k/(6B). As
δ < log 2 < 1, the condition holds whenever k = q_j ≥ 6B. Since
q_j → ∞, all sufficiently large upper convergents qualify; there are
infinitely many. ∎

Equivalent finite form (used by the evidence): with all x_j equal,
a real solution with x* ≥ B exists at (n, k) if and only if
(1 + 1/(3B))^k ≥ 2^n / 3^k — the map B ↦ x*(B) is monotone, so the
boundary inequality decides. At B = 1 this is (4/3)^k ≥ 2^n / 3^k,
i.e. n ≤ 2k, automatic for every convergent (α < 2).

## Consequences (the barrier)

**(1) No proof from {cycle identity over R} + {floor x_j ≥ B} +
{true Archimedean size bounds} alone.** Suppose an argument derives a
contradiction using only: the product identity treated as a
constraint on k reals; the floor; and any family of *true* lower
bounds |2^n 3^{−k} − 1| ≥ f(k) or |n log 2 − k log 3| ≥ g(k) (Baker,
Rhin, or hypothetical — any bound that actually holds for all integer
pairs). The witnesses (n, k) are actual integer pairs, so they
*satisfy* every true bound, and they carry real solutions above the
floor: the constraint system is consistent, so no such contradiction
exists at those (n, k). In particular an effective uniform lower
bound on |2^n − 3^k| cannot by itself close the cycles problem,
however strong.

**(2) Where the exclusion must live.** Uniform-in-m (equivalently
uniform-in-k) exclusion must consume at least one of the dropped
constraints: integrality/divisibility ((2^n − 3^k) | rho(v)),
positional structure of rho, or orbit parity-consistency. This
matches how the per-m frontier actually works: the per-m machinery's
inputs are a 2-adic realizability constraint (b consecutive odd steps
force x ≡ −1 mod 2^b) and a denominator-integrality constraint.
Position-using arguments are not barred — the barrier is silent about
them.

**(3) Quantitative profile of the witnesses.** At the witnesses,
x* ≈ k/(3δ), and δ < (log 2)/q_{j+1}, so x* ≳ q_j q_{j+1}/3: the
"ideal" real cycle elements at an upper convergent are enormous and
*equal*. Genuine near-misses (integer approximate solutions) are
measured against this flat profile: the deviation-from-flat of ranked
near-misses at fixed (n, k), as k grows, measures how strongly
integrality resists the real solution.

## Scope checks

- The lemma neither asserts a cycle exists nor excludes any: it is a
  consistency statement about real constraint systems, proved
  completely. B is an abstract parameter; no finite verification is
  cited as more than a hypothesis.
- Cousin test: the lemma is map-generic in the harmless direction —
  for the 3x−1 cousins the analogous relaxation is *also*
  satisfiable, and cousins DO have cycles; no contradiction, since
  the lemma excludes nothing.
