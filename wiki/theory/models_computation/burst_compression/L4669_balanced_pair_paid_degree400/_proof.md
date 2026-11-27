---
name: theory/models_computation/burst_compression/L4669_balanced_pair_paid_degree400/_proof
title: "Paid degree-400 inputs for two balanced words: proof"
desc: "Literal original-matrix witnesses, complete prices and partial constant frames."
tags: []
sources: []
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:30:00Z
---

# Paid degree-400 inputs for two balanced words: proof

***

Define the words globally by
$\epsilon_j=\operatorname{popcount}(j)\bmod2$ and by repetition of
$1010010101$. Both satisfy $\epsilon_{2j}+\epsilon_{2j+1}=1$.
Use $C_j=\sum_{a<j}\epsilon_a$, $M=18n$, and

$$
 u_h=\binom h2+C_{M+h}-C_M,\qquad A(Y)_{i,k}=Y^{u_{i-k}}.
$$

Here $n=18$, $i=1,\ldots,18$, and the terminal columns are
$k=c,\ldots,36$, with $c=11$ for Thue--Morse and $c=10$ for
period ten. The first $18$ columns are the terminal pivots, so the
specified character is the constant term at column $c+18$.

The literal vectors are the zero-indexed frame inputs in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence/_index|the evidence assets]]. Polynomial
coefficients are listed in increasing degree; coordinate lists are in
increasing terminal-column order. The checker regenerates every exponent
from the fixed global word and verifies

$$
 \sum_{k=c}^{36}Y^{u_{i-k}}R_k(Y)=0\quad(1\le i\le18),
 \qquad R_{c+18}(0)\equiv1\pmod2.
$$

It computes the maximum degree over all coordinates and $H_f$ over the
terminal free coordinates $c+18,\ldots,36$. Bit length is
$\lfloor\log_2 H\rfloor+1$ for a positive integer $H$.

| word | degree | $H_f$ bits | $576\,72^L H_f$ bits | $\|9^LR(8/9)\|_\infty$ bits | $R_{18}$ bits |
|---|---:|---:|---:|---:|---:|
| Thue--Morse | 400 | 299 | 2777 | 1565 | 6215 |
| period ten | 400 | 265 | 2743 | 1530 | 6215 |

The entire specialization is calculated as
$\sum_j R_{k,j}8^j9^{400-j}$ for each coordinate. No common scalar
is divided out. The checker verifies the exact inequalities, not just
the rounded bit lengths. In particular $400\le810$ and
$H_f\le2^{1134}$ for both inputs.

The odd character gives zero first-tail excess by
[[theory/models_computation/burst_compression/L4486_terminal_block_parity/_index|the terminal parity criterion]]. The checker also
computes that excess directly: for
$m_{19}(r)=\sum_k r_kq^{u_{19-k}}$ it verifies

$$
 v_2(m_{19}(r))=\min_k\{v_2(r_k)+3u_{19-k}\}=3u_{1-c}.
$$

The positive tolerance in
[[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_index|the entire-tail estimate]] then proves that the
whole formal remainder is nonzero. This is an identity for each fixed
formal word, not a statement that either word comes from an ordinary
positive source.

The remaining assets give five and seven paid relations whose terminal
constant vectors are independent over $\mathbb F_2$. Their free-height
bit lengths are, respectively,

$$
 (299,304,300,301,301),\qquad(265,271,270,270,270,270,268).
$$

Every original row, degree and full graph price is checked for every
vector; exact binary elimination verifies the constant independence.
These dimensions are lower bounds for witnessed subspaces of the
constant image, not a computation of its full dimension. The chosen
odd input is included in each set. Independence of constants is not
being substituted for two independent evaluated source-pair directions.

The discovery method uses integral unit elimination, an exact rational
solve in a selected parameter subspace, saturation, an integral basis
change and full reconstruction. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/constant_image|saturation identity and its quantitative limitation]]
explain that method. None of its intermediate checkpoints is needed to
verify these literal finite witnesses.
