---
name: theory/g0_cycles/L11063_inverse_lattice_resets/_proof
desc: "An inverse three-adic lattice admits a complete two-state reset table; its periodic target pays ordinary admission before leastness."
tags: []
sources: []
created: 2026-10-29T04:58:58Z
updated: 2026-10-29T04:58:58Z
---

# theory/g0_cycles/L11063_inverse_lattice_resets/_proof

## Both ordinary boundary lattices

Put $g_*=1004872583$, $L=848g_*$ and $X=S+5$. A block with l fixed
edges has n=21+l odd steps, clock b=36+l and

$$
2^bX'=3^nX+2^lL.
$$

The whole source equation is $DX=LT$, with integer T and
$D=2^a-3^t$. L11060 proves $53\nmid D$ when J is odd. Since D is
odd and $848=16\cdot53$, ordinary X implies $848\mid X$ at every
boundary. Thus $N=X/848$ is an integer and

$$
2^{36+l}N'=3^{21+l}N+2^lg_*.                         \tag{1}
$$

Reduction modulo $2^{l+1}$ gives $v_2(N)=l$. In particular $16\mid N$.
Write $N=2^lu$ in (1). At the next boundary,

$$
2^{36}N'=3^{21+l}u+g_*.
$$

Since l is at least four and every boundary has a predecessor, this gives
$2^{36}N\equiv g_*\pmod{3^{25}}$ at every boundary. The identity
$251g_*=2^{40}-3^{25}$ then gives $251N\equiv16\pmod{3^{25}}$.
Both divisibilities are simultaneous, on the same ordinary source. Hence

$$
V=\frac{251N-16}{16\cdot3^{25}}\in\mathbb Z,
\qquad V>0,\qquad V\equiv-3^{-25}\equiv231\pmod{251}.       \tag{2}
$$

Positivity follows from the positive integer $N\ge16$.
For r=l-4, substituting into (1) gives the exact equation

$$
2^{40+r}V'=3^{25+r}V+3^r-2^r.                       \tag{3}
$$

For r=0 this is homogeneous. An all-four cyclic path would require
$V=(3^{25}/2^{40})^JV$ and hence V=0, contradicting (2). Thus an
ordinary source in the stated alphabet contains a five, six or seven.
Equations (2)--(3) hold for any source in this literal language with
all l at least four, not just for the four-letter alphabet.

## A complete reset table

Set

$$
K=33143374183477518,\qquad Y_0=27781,\quad Y_1=29287,
\qquad z=\frac{KV+Y}{251}.
$$

Here K is positive and even, $K\equiv498\pmod{502}$, and
$Y_0\equiv Y_1\equiv171\pmod{251}$. Equation (2) implies
$KV+Y\equiv0\pmod{251}$. Its numerator is odd, so z is a positive
odd integer at either state.

For a positive exponent word w, write

$$
\rho(w)=\sum_{i=0}^{|w|-1}3^{|w|-1-i}2^{w_0+\cdots+w_{i-1}}.
$$

A word of length 25+r and clock 40+r realizes $Y\to Y'$ if

$$
251\rho(w)=K(3^r-2^r)+2^{40+r}Y'-3^{25+r}Y.          \tag{4}
$$

Indeed (3) and (4) give $2^{40+r}z'=3^{25+r}z+\rho(w)$.
The [eight exact words](evidence/assets/targets.json) satisfy (4) and
the following complete table:

| l | From 27781 | From 29287 | Length | Clock |
| --- | --- | --- | --- | --- |
| 4 | 29287 | 27781 | 25 | 40 |
| 5 | 27781 | 27781 | 26 | 41 |
| 6 | 27781 | 27781 | 27 | 42 |
| 7 | 27781 | 27781 | 28 | 43 |

Every word is a finite explicit positive composition; its identity is
checked by integer arithmetic in the evidence. No numerical search
completeness is needed: these eight witnesses prove the whole table.

## Cyclic selection and ordinary admission

Compose the table along the actual cyclic order. There is a reset
letter, so the composite map on the two states is constant. It therefore
has a fixed point. Start at that state and concatenate the selected
words. The state seam closes, and (3)--(4) close the target with exactly
the half totals (t,a).

The source lattice already makes each selected boundary z an ordinary
odd integer. Every internal target phase is also ordinary: forward
transport from such a boundary gives a dyadic denominator, while the
rotated closed positive-word formula gives the odd denominator
$D=2^a-3^t$. These two denominator conditions force integrality.
Each rotated numerator and D are odd, so the phases are odd and all
prescribed valuations are exact. Positivity follows either from forward
transport or from the closed formula $z_0=\rho(v)/D>0$.
In particular $D\mid\rho(v)$.

The clock satisfies

$$
2t-a=6J+\sum_jl_j>0.
$$

The target is therefore not the positive unit fixed cycle, whose every
exponent is two. Its primitive odd period is at most t. Only after this
ordinary nonfixed target is admitted does global leastness contradict
a primitive source of odd period 2t.

## Scope and controls

No height box for the selected word is asserted. A positive ordinary
nonfixed word with the half totals suffices for the leastness contradiction.
The argument uses no period cutoff, source census or minimum upper bound.

The forcing-251 all-four control has $N=16/251$, hence V=0. It fails
the ordinary residue in (2), and its displayed target boundaries are
$27781/251$ and $29287/251$, not ordinary integers. Retaining merely
integer V would therefore lose an essential hypothesis. Local CRT
blocks used by the evidence have ordinary endpoints but are not asserted
to form a cyclic ordinary source.

The construction is tied to the stated multiplier-three literal template.
No sign or multiplier separation follows from the absence of that
template in native $3x-1$ or $5x+1$ control cycles. Those controls retain
their cycles. The complete same-source ordinary S/full-U implication
for arbitrary source words remains open.
