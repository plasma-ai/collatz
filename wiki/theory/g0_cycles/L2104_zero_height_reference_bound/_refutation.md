---
name: theory/g0_cycles/L2104_zero_height_reference_bound/_refutation
desc: "A compact 325-step zero-height witness refutes the reference-at-one return bound while its ordinary integer lift decreases. Argument and limits."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2104_zero_height_reference_bound/_refutation

***

## Exact witness

The retained compact input is
`wiki/research/g0_cycles/coupled_height_excursions/evidence/assets/zero_pump_witness.json`.
Its arrays expand by concatenation as

$$H=H_{\rm prefix}\Vert H_{\rm cycle}^{16}\Vert H_{\rm suffix},\qquad
\alpha=\alpha_{\rm prefix}\Vert\alpha_{\rm cycle}^{16}\Vert\alpha_{\rm suffix}.$$

The prefix and repeated height arrays omit their ending height; the suffix
includes the final height. Thus there is exactly one more height than exponent.
The input has $n=325$, $A=507$, $(H_0,r)=(3,1)$ and
$(H_n,s)=(13,2727)$. The small-endpoint inequalities are
$3<7$ and $8181<8191$.

At $(U,H)=(-46,0)$ a 17-step block returns to that same state. Its heights,
including both endpoints, and exponents are

$$
\begin{aligned}
H={}&(0,1,0,0,1,0,0,1,1,0,1,0,0,0,0,1,1,0),\\
\alpha={}&(1,2,1,1,3,1,1,1,5,1,2,1,1,1,1,2,2).
\end{aligned}
$$

This block has exponent total 27 and literal numerator $866006063$.
It acts on the affine reference $X$ by

$$X\longmapsto\frac{129140163X+866006063}{134217728}.$$

The fixed point is $866006063/5077565$, whose ratio to 46 is
$866006063/233567990>3$.
The 31-step prefix and 22-step suffix in the input connect this block to the
specified small endpoints. Direct rational evaluation gives

$$0<\nu<1,\qquad \nu+\eta>1,\qquad
1<\frac{\eta}{1-\nu}<3.$$

For orientation, $\nu+\eta\approx1.000550417$; the proof of its strict
inequality is the exact rational comparison in the executable witness check,
not the decimal. Every difference division, parity condition, positive
$\alpha,\beta$, and final reversal inequality is checked on the expanded
325 steps. The witness therefore meets every premise of the stated universal
assertion and contradicts its conclusion.

## Why zero changes the proof

At $H=0$, putting $z=-U>0$ gives the defect $T=X-3z$ the law
$T'=(3T+1)/2^\alpha$. The positive-height cone proof needs
$2^{H'}-1\ge1$. Its missing term cannot be set to zero around an arbitrary
zero-containing loop, as the repeated block demonstrates.

The same 325-step data admit exact positive odd integer paired trajectories.
The least positive starting light value has 518 binary digits and its endpoint
is smaller. The retained check constructs this value by its full inverse
congruence and replays both source words with their exact valuations.
Thus this is not a counterexample to descent of actual integer source values,
and it is not a closed positive integer source cycle.
It refutes only the universal real-reference bound in the card.

The stronger estimate $3\nu+\eta<3$, and the weaker least-admissible-integer
criterion in
[[theory/g0_cycles/L2105_local_integer_return_residue/_index|L2105]],
remain possible repairs. Their universal validity through zero is open.
The latter is a comparison and an application direction, not a premise of
the rational counterexample.
