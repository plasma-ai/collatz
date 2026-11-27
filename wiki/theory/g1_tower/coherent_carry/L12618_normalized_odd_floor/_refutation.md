---
name: theory/g1_tower/coherent_carry/L12618_normalized_odd_floor/_refutation
desc: The normalized odd endpoint-difference quotient can be below one on an expanding late consecutive-pd cell.
tags: []
sources: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:24:49Z
---

# theory/g1_tower/coherent_carry/L12618_normalized_odd_floor/_refutation

***

## Counterexample to the statement

Take $M=27$, $B=5$. Its first eleven parity letters are
11011111010, with complete relation
$2^{11}x_{11}=3^8\cdot27+9221$.
Thus $x_{11}=91$ and $\mu_{11}=6561/2048>1$.

The next block is
$91\mapsto137\mapsto206\mapsto103$, with word 110,
$K=3$, $a=2$, carry 5, and $3^a/2^K=9/8>1$.
Its endpoint difference is $12$, whose odd part is 3.
Consequently
$$
\frac{\operatorname{odd}(103-91)}{\mu_{11}}
=\frac{2048}{2187}<1.
$$
The block begins at $11>B$, so source-lift stabilization has
already occurred.

For completeness, iterate the ordinary integer map from 27
through its first arrival at 1, at clock 70. Set the terminal
envelope to 3, its exact value on the future $1,2$ cycle,
and propagate $E_i=\max(3v_2(x_i+1),E_{i+1}-2)$ backward.
This finite exact calculation gives
$E_{11}=6=3v_2(92)$ and $E_{14}=9=3v_2(104)$.
There is no intervening odd-run head.
The shared evidence reconstructs all seventy transitions,
checks the prefix carry and both full-future envelopes.
It therefore establishes the claimed genuine consecutive-pd
status, rather than a truncated-future approximation.

The primitive odd quotient is $3=3^1\cdot1$, so its reduced
normalization denominator $3^{8-1}$ is sharp.
An actual integer odd part does not make its source-normalized
value an integer.
