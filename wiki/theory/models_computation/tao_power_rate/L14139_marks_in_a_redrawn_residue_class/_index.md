---
name: theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class
desc: |
  Redrawing a uniform integer in its observed residue class gives
  a mixture of one common mark vector and two independent ones.
  The common weight is min(1,Q/X) up to vanishing error, uniformly
  over all moduli. The class is sampled in proportion to its size.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14139
statement: |
  Assume the finite-place rational Subspace Theorem. For shortcut
  T(2n)=n, T(2n+1)=3n+2 on positive integers, a mark is a bounded
  real function f with f(Tx)=f(x) except at finitely many positive
  integers, extended by zero at nonpositive integers. Fix any mark
  f and any finite vector G of marks. Write mu for the limiting law
  of G in total variation and d(f), d(f^2) for the limiting means
  on uniform integers in [1,X]. These limits exist. Take x uniform
  on the integers in [X,2X) and, given x mod Q, draw x' independently
  and uniformly from its class in that interval, allowing x'=x.
  As real X tends to infinity, uniformly for integers Q>=1, the law
  of (G(x),G(x')) is within o(1) in total variation of the mixture
  using a common mu draw with probability w=min(1,Q/X) and two
  independent mu draws otherwise. Uniformly in the same range,
  E[(E[f(x) | x mod Q]-d(f))^2]=w (d(f^2)-d(f)^2)+o(1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14137]
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_proof|_proof]]: Weight each ordered pair by the reciprocal class size.
Sum the large shifts by the uniform translate law, control
the diagonal exactly and recover the vector law by polarization.

***

**The chance of redrawing the original integer gives the
weight of a common draw in the joint law of the marks.**

## Statement

Assume the finite-place rational Subspace Theorem. Use the
shortcut $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers.
A mark is a bounded real function $f$ with $f(Tx)=f(x)$
except at finitely many positive integers. Extend it by zero
on nonpositive integers.

Fix a mark $f$ and any finite vector $\mathbf f$ of marks.
On the uniform integers of $[1,X]$ the vector has a limiting
law $\mu$ in total variation, and $f,f^2$ have limiting means
$d(f),d(f^2)$. Put $\operatorname{Var}_d(f)=d(f^2)-d(f)^2$.
Write $\Delta_\mu$ for the law of $(Z,Z)$ with $Z\sim\mu$.

Take $x$ uniform on the integers in $[X,2X)$. Given $x\bmod Q$,
sample $x'$ independently and uniformly in the same class
in this interval, allowing $x'=x$. Put $w=\min(1,Q/X)$.
As real $X\to\infty$, uniformly in all integers $Q\ge1$,
$$
 \begin{aligned}
 d_{\rm TV}\bigl(\mathcal L(\mathbf f(x),\mathbf f(x')),
            w\Delta_\mu+(1-w)\mu\otimes\mu\bigr)&=o(1),\\
 \mathbb E\bigl[(\mathbb E[f(x)\mid x\bmod Q]-d(f))^2\bigr]
                  &=w\operatorname{Var}_d(f)+o(1).
 \end{aligned}
$$
Total variation takes the supremum of the absolute difference
of event probabilities, including on a countably infinite range.

## What it says

For $L$ integers in the sample the exact probability of
redrawing $x$ is $\min(1,Q/L)$. For $Q=o(X)$ the two
vectors become independent in the limit. When $Q\ge L$
every occupied class contains just one site. Both formulas
include the range where class sizes differ by one.

## What it does not give

The experiment weights a class by its size. There is no
guarantee for a prescribed residue, and the error in the
mean square is additive even when $Q/X$ tends to zero.

## What was on file and what is new

L13794 gives means in prescribed classes for restricted
moduli. L14121 treats repeated draws of component labels
under additional smoothing and cube hypotheses. The present
pair law allows defects of the marks and all positive moduli.

## Standing

Proved, tier 0. The statement is Theorem D(4) in
`paper/parts/front_matter/introduction.tex`,
`theorem_d_mark_at_related_starts`. The [proof](_proof.md)
derives the two estimates from the uniform shift law and
the exact sampling weights.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
controls the products at shifts comparable to the interval
length. Its proof uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ with fixed dimension and
forms. The library checked the statement against the print
and imports the theorem without verifying its proof.

## How to verify

Sum the diagonal weight class by class. Check the uniform
error for moving intervals before summing over shifts.
For two distinct vector values, expand the variance of
the sum of their indicators and use exchangeability.

## Roadmap

Both estimates are proved for every modulus. Independent
verification remains open.
