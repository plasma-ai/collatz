---
name: theory/g2_divergence/L11094_integer_annihilator_length/_proof
title: "Exact length of a rational-root integer annihilator \u2014 argument"
desc: "Complete author argument, exact dependencies and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact length of a rational-root integer annihilator — argument

***

Remove an initial power of $X$ from $P$ without changing its norm or
its nonzero rational root. By Gauss's lemma
$P=(bX-a)T$ for an integral polynomial $T$ with nonzero constant and
leading coefficients. The constant coefficient of $P$ has magnitude at
least $a$, and the distinct leading coefficient has magnitude at least $b$.
Their sum is a lower bound for the full coefficient norm. Equality is
attained by $P=bX-a$.

For a real multiplier with $T(0)=1$, the constant term is $-a$, giving
the lower bound $a$. With $x=b/a$ the polynomials
$T_N=\sum_{j=0}^N x^jX^j$ satisfy

$$(bX-a)T_N=-a+ax^{N+1}X^{N+1},$$

whose norms tend to $a$. This proves the infimum without a height theorem.
Such real coefficients do not preserve an integer linear form on an
integer sequence. For an integral annihilator the simple estimate
$|P(E)\epsilon_n|\le\delta\|P\|_1$ can force magnitude below one only
under the stated strict sufficient inequality. An error relation or a
different norm might improve a particular certificate; no theorem here
exhausts real, nonlinear or coupled arithmetic methods.

The exact evidence checks 15,620 small nonzero integer multiples over
the three sparse parameter pairs and the complete affine three/five
controls. The endpoint-coefficient proof, not that finite grid, proves
the universal bound.


**Verification record.** Author-recorded complete argument with the finite checks specified on the shared evidence page. No external theorem, independent review or Lean proof is used beyond the dependencies explicitly named above.
