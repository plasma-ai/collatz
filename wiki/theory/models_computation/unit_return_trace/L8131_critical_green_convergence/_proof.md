---
name: theory/models_computation/unit_return_trace/L8131_critical_green_convergence/_proof
title: "Unconditional convergence at the critical discount — proof"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Unconditional convergence at the critical discount — proof

***

## 7. Critical-discount repair: unconditional convergence, failed boundary sign

The failure of the elementary estimate led to one more repair. At
beta=lambda^(-1), the Green weight of a length-k inverse word is exactly

    (3^k/2^A)^s.

This critical series is finite at every positive odd integer, **without
assuming that cycles are absent**. More generally fix s>1, a positive production
m, and an integer deterministic odd map with transitions Q(n)T(n)=mn+1,
Q(n)>=2. Its thresholds may include the threshold-ten control. Let alpha be the
product of m/Q along a finite word. At its endpoint y the affine identity is
y=alpha n+b, b>=0, and b>0 for a nonempty word. Thus alpha<=y/n. If y is not
periodic, a starting integer n reaches it at most once, and the sum of alpha^s
over all such words is at most

    y^s sum_{n>=1, n odd}n^(-s).

If y has a primitive cycle, visits to it repeat with slope

    gamma=product_{v in the cycle} (mv)/(mv+1) <= my/(my+1)<1.

Each first visit's sum is multiplied by 1/(1-gamma^s). In either case the
critical Green series is bounded by

    y^s sum_{n>=1, n odd}n^(-s) / (1-(my/(my+1))^s),          (10)

which is finite by the elementary integral test. This proof classifies visits,
not cycles, and remains valid if a nonterminal cycle exists. On a fixed-denominator positive rational lattice the same proof applies to the series restricted to paths that stay positive, with its rational lattice sum. It does not identify this restricted series with the full residue-density Green function, which can include negative predecessors.
For minus sign a known cycle has gamma>1, so that conclusion does not transfer.

## Identification with the arithmetic Green series

For m=3 and s=log_2(3), write lambda=3^s/6. The inverse word of length k and total exponent A contributes lambda^k*6^k/3^A=(3^k/2^A)^s. Hence the series just proved finite is G_c(y)=sum_{k>=0}lambda^k h_k(y). Nonnegative summation gives P G_c=lambda^(-1)(G_c-1). This assertion remains valid on positive cycles; it is not an acyclicity argument.

The words begin at ordinary positive odd integers. Fixed-denominator rational lattices give an analogous convergent positive-path sum with a different constant. Equality with the full arithmetic Green series was used only for positive integer inputs, where every inverse branch is positive. The critical theorem still retains the production-five and threshold-ten integer cycles, so it cannot itself be the separator.
