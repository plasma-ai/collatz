---
name: theory/models_computation/tao_power_rate/L15066_sparse_residue_tests_at_arrival
desc: |
  One terminal residue tests the conjecture. A list from
  strict records still works at the entropy threshold.
  Long parity windows retain the full odd frequency bound.
tags: []
sources: []
id: L15066
statement: |
  Sample x uniformly through X=(4/3)^(t/2). For the
  shortcut T the probability of T^t x=8 modulo nine
  has lower limit at least 11/63+delta/12 and upper
  limit at most 11/63+delta/2, where delta is the
  density of starts missing one. The binary and ternary
  lists below occupy a vanishing fraction of residues
  and detect any positive delta.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15063, L15065]
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# theory/models_computation/tao_power_rate/L15066_sparse_residue_tests_at_arrival

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15066_sparse_residue_tests_at_arrival/_proof|_proof]]: Count adjacent odd steps and rearrange the phase integral.
At strict records cut the last specified number of ones.
For moving windows average away the phase.

***

**At the central scale the comparison value is $11/63$ for
one class modulo nine. Both growing lists have comparison
value zero.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$, $\theta=\log_2 3$,
$\gamma=1-\theta/2$, $\lambda=\log_3 2$. Sample $x$
uniformly up to $X$, with $X,t\to\infty$ and
$(\log_2 X-\gamma t)/(\theta\sqrt t/2)\to b\in[0,\infty)$.
Let $R=\Phi(-b)$ for the standard normal law, and write
$\delta=\delta_c+\delta_e$ for the densities of starts
reaching other cycles and escaping. Put $F(r)=(3^r-1)/2$
and $p_t(A)=\Pr(T^t x\in A)$. For $A=\{y:y\equiv8\bmod9\}$,
$$
 R\delta/6\le\liminf(p_t(A)-(1-R)22/63)
 \le\limsup(p_t(A)-(1-R)22/63)\le R\delta.
$$

Let $H_2$ be binary entropy in bits, $p_*$ the positive
root of $H_2(p)=\theta p$, and fix $p_*\le\beta<\lambda$.
Take integers $a\to\infty$, $a=o(\sqrt t)$. Include the
classes $3,\ldots,a$ modulo $3^a$ and the affine offsets
of words beginning with one, with exactly $a$ ones and a
proportion strictly above $\beta$ in every nonempty suffix.
The offset is the result of applying the prescribed affine
branches to zero. Reduce its power of two denominator modulo
$3^a$. This list has size $O_\beta(2^{aH_2(\beta)/\beta}/a^{3/2})$.
The number of words before reduction has this order.
For its union $A$,
$$
 R(\delta_c+F((\lambda-\beta)/(1-\beta))\delta_e)
 \le\liminf p_t(A)\le\limsup p_t(A)\le R\delta .
$$

Take $h\to\infty$, $h=o(\sqrt t)$, $u_h\to0$ and
$u_h\sqrt h\to\infty$. For $A=\{y:J_h(y)/h>1/2+u_h\}$
with $J_h$ counting odd departures,
$$
 R(\delta_c+(2\lambda-1)\delta_e)
 \le\liminf p_t(A)\le\limsup p_t(A)\le R\delta.
$$
This is a union of classes modulo $2^h$.

## What it says

In each test an upper bound at the comparison value up
to $o(1)$ on some sequence suffices for all starts to
reach one. Every component has positive density.

## Standing

[[../library/freund_2026_delayed_parity/records|Freund]]
gives the single class in `local/SAMPLING` and the record
list at $5/8$ and a parity block test in `local/RECORDS`. The bounds use
[[theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_index|L15063]] and the phase integral of [[theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs/_index|L15065]].

## How to verify

Read `terminal_nine`, `terminal_list` and `terminal_binary`
in `paper/parts/p04_backward_tree/inverse_mass.tex`.
At $\beta=p_*$ the fraction of listed classes still
decays at least as fast as $a^{-3/2}$.

## Roadmap

The remaining question is an upper bound on the measured
probability without a hypothesis about exceptional orbits.
