---
name: theory/g1_tower/L10445_signed_block_debt/_proof
title: Nondegenerate signed blocks and the ternary estimate
desc: A unique least binary phase in every subsum removes the exceptional branch of the S-unit application.
created: 2026-10-28T18:08:00Z
updated: 2026-10-28T18:08:00Z
---

# Nondegenerate signed blocks and the ternary estimate

Let the maximal zero blocks start at positions $p_\ell$, have lengths
$r_\ell\geq1$, and have $n_\ell$ odd letters after them. Then
$n_1>\cdots>n_L=0$ and

$$
S=\sum_{\ell=1}^L3^{n_\ell}2^{p_\ell}(2^{r_\ell}-1).
$$

Expand each block into the two signed integers
$-2^{p_\ell}3^{n_\ell}$ and $2^{p_\ell+r_\ell}3^{n_\ell}$.
Their binary valuations are strictly ordered, because consecutive zero
blocks are separated by at least one odd letter:

$$
p_1<p_1+r_1<p_2<p_2+r_2<\cdots<p_L+r_L.
$$

Every nonempty subsum has a unique term of least binary valuation, and is
therefore nonzero. This includes subsums containing the last block. Each
positive monomial is at most twice its own positive block contribution,
so the largest absolute coordinate is at most $2S$.

Apply Theorem 2, displays (13)--(14), of
[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984)]] over
$\mathbb Q$, with places $\{\infty,2,3\}$, selected place $\{3\}$,
and these $2L$ coordinates. The product of their norms over those places
is one. The maximum ternary norm is one, since $n_L=0$. For each
$\delta>0$, the theorem gives a positive constant $C(\delta,L)$ with

$$
3^{-v_3(S)}\geq C(\delta,L)(2S)^{-\delta}.
$$

Taking logarithms gives the asserted bound, with
$F_\delta(L)=\max(0,\delta\log_3 2-\log_3 C(\delta,L))$.
Replacing it by its maximum over smaller positive $L$ makes it monotone.
This is a deduction from the published theorem, not a reproof of that theorem.

For a word of length $G$ and odd count $o$, direct expansion gives
$S<2^G(3/2)^o\leq3^G$. For a collection with total length at most $K$,
at most $t=o(K)$ words, and $L\leq L_0$ in each, the bound yields

$$
\sum_jv_3(S_j)\leq\delta K+tF_\delta(L_0).
$$

First let $K$ tend to infinity with $\delta$ fixed, then let
$\delta$ decrease to zero. This proves the consequence.

## Why a local minimum rule does not replace the theorem

Suppose an accumulated carry of ternary valuation $e$ is followed by
$b\geq1$ odd letters and $r\geq1$ even letters. The two contributions
to the new carry have valuations $e+b$ and $f(r)=v_3(2^r-1)$.
If these differ, the new valuation is their minimum. If the new valuation
exceeds $f(r)$, equality is necessary. Since $f(r)=0$ for odd $r$ and
$f(r)=1+v_3(r)$ for even $r$, equality requires
$2\cdot3^{b-1}\mid r$. It does not bound cancellation after a tie.

For example, the complete word $0000110000010000$ has carry
$67797=3^7\cdot31$. Its last odd run has length one and its last zero
block has length four, with $f(4)=1$. The final valuation is seven.
The finite census checks this witness and all boundary-zero words through
length sixteen. It proves no growth law for $F_\delta(L)$.

This estimate is sign-insensitive and does not exclude negative-map cycles.
Its use in the positive-orbit sketch requires the independent, original-source
consumer and its still-open upper charge.
