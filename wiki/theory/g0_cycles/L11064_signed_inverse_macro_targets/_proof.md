---
name: theory/g0_cycles/L11064_signed_inverse_macro_targets/_proof
desc: "The ordinary inverse lattice without a lower bound on fixed-edge counts, and six exact words closing three target patterns."
tags: []
sources: []
created: 2026-10-29T05:25:07Z
updated: 2026-10-29T05:25:07Z
---

# theory/g0_cycles/L11064_signed_inverse_macro_targets/_proof

## Ordinary signed inverse coordinate

Put $g_*=1004872583$, $L=848g_*$ and $X=S+5$. For a block with
l fixed edges the source equation is

$$
2^{36+l}X'=3^{21+l}X+2^lL.
$$

Whole-cycle closure gives $DX=LT$ for integer T and
$D=2^a-3^t$. L11060 proves $53\nmid D$ when the number J of
anticycles is odd. Since D is odd and $848=16\cdot53$, ordinary X
therefore satisfies $848\mid X$ at every boundary. Write $N=X/848$.
Then

$$
N\in\mathbb Z_{>0},\qquad
2^{36+l}N'=3^{21+l}N+2^lg_* .                         \tag{1}
$$

Reduction modulo $2^{l+1}$ gives $v_2(N)=l$. Substituting $N=2^lu$
in (1) gives $2^{36}N'=3^{21+l}u+g_*$. Every boundary has a
predecessor, so $2^{36}N\equiv g_*\pmod{3^{21}}$ at every boundary,
without a lower bound on l. Since $251g_*=2^{40}-3^{25}$,

$$
Z=\frac{251N-16}{3^{21}}\in\mathbb Z_{>0},\qquad
Z\equiv-16\cdot3^{-21}\equiv184\pmod{251}.            \tag{2}
$$

Positivity uses the ordinary lower bound $N\ge1$. Substitution in
(1), retaining both signs, gives

$$
2^{36+l}Z'=3^{21+l}Z+F_l,
\qquad F_l=16\cdot3^l-81\cdot2^l.                    \tag{3}
$$

The forcing $F_l$ is negative for $0\le l<4$, zero at four and
positive above four. Conversely, an integer Z satisfying (2)
reconstructs the positive integer $N=(3^{21}Z+16)/251$; equation
(3) then recovers (1). This is an equivalence of boundary data, not
an existence theorem for ordinary cyclic sources.

## Six target words

Set

$$
H=200053244096182,\qquad z=\frac{HZ+Y}{251},
\qquad Y\in\{27781,29287,194947,109105\}.
$$

H is positive and even, $184H+171\equiv0\pmod{251}$, and each Y
is positive, odd and congruent to 171 modulo 251. Thus (2) makes z
a positive ordinary odd integer at each selected boundary.

For a positive exponent word w, let
$\rho(w)=\sum_{i=0}^{|w|-1}3^{|w|-1-i}2^{w_0+\cdots+w_{i-1}}$.
A word of length $21+l$ and clock $36+l$ realizes a transition
$Y\to Y'$ precisely when

$$
251\rho(w)=HF_l+2^{36+l}Y'-3^{21+l}Y.                \tag{4}
$$

Equations (3)--(4) give $2^{36+l}z'=3^{21+l}z+\rho(w)$.
The [six explicit words](evidence/assets/targets.json) have positive
entries and satisfy the following exact identities:

| l | Y | Y' | Length | Clock | rho(w) |
| --- | --- | --- | --- | --- | --- |
| 5 | 27781 | 27781 | 26 | 41 | 994997987387785 |
| 4 | 27781 | 29287 | 25 | 40 | 34513434994979 |
| 5 | 29287 | 27781 | 26 | 41 | 979746792417811 |
| 0 | 29287 | 194947 | 21 | 36 | 345986457151 |
| 5 | 194947 | 109105 | 26 | 41 | 14598880519519 |
| 5 | 109105 | 27781 | 26 | 41 | 171433459009189 |

The displayed finite witnesses establish (4); no search completeness is
needed. Starting at Y=27781, each of the patterns $(5)$, $(4,5)$,
and $(4,0,5,5)$ returns to the same state. Their respective totals are
$(26,41)$, $(51,81)$, and $(98,158)$.

## Closure and leastness

Rotate to a pattern boundary and concatenate its returning target paths.
Every pattern returns to 27781, so the chosen state sequence is periodic
for every order and number of the stated patterns. Equations (3)--(4)
then close the target with the same half totals (t,a).

The ordinary source lattice has already made all target boundaries
positive odd integers. An internal phase reached from a boundary has
dyadic denominator. The closed positive-word formula at that phase
has odd denominator D. Hence every internal phase is integral.
Each rotated numerator is odd, so every phase is odd and every
prescribed positive exponent is the exact two-valuation. Positivity
also follows directly from the closed formula, since $D>0$.
Consequently $D\mid\rho(v)$ for the concatenated word v.

Moreover $2t-a=6J+\sum_jl_j>0$. A positive unit fixed cycle has
exponent two at every phase, and cannot have these totals. The target
is thus nonfixed, and its primitive odd period is at most t. Only
after this ordinary admission does global leastness exclude a source
of primitive odd period 2t. No height box for the target is asserted.

## Scope and controls

For p occurrences of $(5)$, b of $(4,5)$ and q of $(4,0,5,5)$,

$$
J=p+2b+4q,\qquad L_f-4J=p+b-2q.
$$

Odd J does not exclude the positive conductor resonance of L11060:
p and b may both be odd. Thus retaining all three patterns matters.
There is no claim that an ordinary source in that resonance exists.

The forcing-251 fixed source has $N=16/251$ and Z=0, which fails
the residue in (2). Requiring integer Z alone would admit that
rational control incorrectly. The evidence checks ordinary local
blocks for both signs of $F_l$; these finite windows are not cyclic
ordinary sources. Its closed controls are explicitly rational.

The construction uses the stated positive multiplier-three literal
template. Native $3x-1$ and $5x+1$ cycles retain their exact integer
transitions. Their lack of this particular source template does not
supply sign or multiplier separation. Arbitrary source words still
require a global selection or decomposition theorem.
