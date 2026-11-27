---
name: theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_proof
desc: "Free closed transfer, exact substitution and minimum dip for L9130."
tags: []
sources: []
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T09:52:27Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_proof

***

Write $T_a(x)=(3x+1)/2^a$ and apply word letters from left to right.
For $w=(a_1,\ldots,a_n)$, put $A=\sum a_i$ and

$$
C_w=\sum_{i=1}^n3^{n-i}2^{a_1+\cdots+a_{i-1}},\qquad
D_w=2^A-3^n.
$$

Thus $T_w(x)=(3^nx+C_w)/2^A$. A positive ordinary nontrivial source
has every odd state at least 3, and its clock satisfies

$$
3^n<2^A=\prod_i(3+1/x_i)\le(10/3)^n<4^n.
$$

## Free closed transfer

Suppose affine maps $H_s(x)=\lambda_sx+\mu_s$, with nonzero slope and
coefficients in $\mathbb Z[1/6]$, accompany a cyclic source parse. Require
literal nonempty target words and exact identities
$T_vH_s=H_tT_u$. The state path must return to the same affine map at the
same source phase after a positive number of source periods. Multiplying
slopes around it gives

$$
3^{n_{\rm target}-n_{\rm source}}
=2^{A_{\rm target}-A_{\rm source}}.
$$

Unique factorization makes both clock differences zero. Every target phase
lies in $\mathbb Z[1/6]$, since the source is one integer orbit. The same
phase, by rotated closed-word evaluation, is $C_{\rm rot}/D$ with
$D=2^{A_{\rm target}}-3^{n_{\rm target}}>0$ coprime to 6. The two denominator
restrictions force integrality. Both numerator and denominator are positive
and odd, so every target phase is a positive odd integer. Each exponent is
therefore exact. The target cannot be the unit cycle: its clock ratio is
less than 2, whereas the unit cycle, even when repeated, has ratio 2.

This argument uses literal words, an actual integer source and closed state
joins. A formal word, native-offset cycle or ordinary open path does not
supply those hypotheses.

## The six substitutions

Use the same $H(x)=(121x+7)/384$ at every boundary.

| $t$ | Source | Target |
|---|---|---|
| 1 | 22221 | 11214 |
| 2 | 222211 | 111313 |
| 3 | 2222111 | 1111151 |
| 4 | 22221111 | 11113131 |
| 5 | 222211111 | 111121411 |
| 6 | 2222111111 | 1111222211 |

The two clocks agree in every row, and direct carry evaluation gives
$C_v=(121C_u+7D_u)/384$, equivalently $T_vH=HT_u$.
The free closed transfer argument therefore gives the stated ordinary
nontrivial target for any actual source of this language.

On odd source states greater than 1, $T_2$ decreases and $T_1$ increases.
The minimum in each source block is its phase immediately after the four
twos, $P_4(x)=(81x+175)/256$. The target has its boundary $H(x)$, and

$$
P_4(x)-H(x)=\frac{x+511}{768}>0.
$$

Choose the block containing the source's global minimum. This target
boundary lies below that minimum. If the source had the least minimum
among all nontrivial positive ordinary cycles, the target would contradict
that choice. The target need not belong to the source language; no descent
within a restricted language is being claimed.

## Verification record and controls

The proof is author-recorded, tier 0. The shared evidence checks all six
carry identities, the exact margin, and the closed native controls. There
is no independent whole-statement review. Scaling to offset $d$ changes
the margin to $(x+511d)/768$; its sign cannot be transferred unchanged to
negative offsets. The native cycles and multiplier-five controls retain
their actual offsets and multipliers. The positive unit cycle has no 1
and is outside this source language.
