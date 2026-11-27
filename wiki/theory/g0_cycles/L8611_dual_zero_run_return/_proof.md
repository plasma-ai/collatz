---
name: theory/g0_cycles/L8611_dual_zero_run_return/_proof
desc: "Exact zero absorption, native endpoint integrality, next-event domains and the remaining clock debt."
tags: []
sources: []
created: 2026-10-27T23:56:00Z
updated: 2026-10-28T00:07:39Z
---

# theory/g0_cycles/L8611_dual_zero_run_return/_proof

***

For a positive exponent word v of length k and sum t, put

$$
F_v(Y)=\frac{3^kY+\rho(v)}{2^t},\qquad
\rho(v)=\sum_{i=0}^{k-1}3^{k-1-i}2^{v_0+\cdots+v_{i-1}}.
$$

The source maps are

$$
2^{s+4}w'=3^{s+2}w+d_s,\qquad(d_0,d_1,d_2)=(0,1,5).
$$

The initial source coordinate w is a positive integer. On an ordinary
paired cycle this follows from the preceding two exponent-two steps,
which put the current odd value at $x=1\pmod {18}$. For an isolated
ordinary source prefix it is an explicit hypothesis. It makes the
initial target $34w+3$ an odd integer; ordinary x alone at an arbitrary
cut would not suffice.

Write a chart as $Y=17\,2^h3^j w+b$. A source segment with counts
K,A and offset D, and a target word with counts k,t, gives an identity
between charts precisely when

$$
k=K+j'-j,\qquad t=A+h-h',\qquad
\rho(v)=2^t b'-3^k b+17\,2^h3^{j'}D.
$$

## The complete ordinary prefix

Set $U=(1,0,3)$ and, for a>=1, define

$$
V_a=\begin{cases}
(1,6,1,1,1),&a=1,\\
(1,4,2)\,(2)^{2a-4}\,(4,1,1,1),&a\ge2.
\end{cases}
$$

Here superscripts on words mean repetition. The exact source/target
identities, each checked by the preceding numerator equation, are

$$
U\xrightarrow{\,0^a2\,/\,V_a\,}
(1,-1,7/3),
$$

$$
(1,-1,7/3)\xrightarrow{\,22\,/\,1^8\,}
(5,-1,157/3),
$$

$$
(5,-1,157/3)\xrightarrow{\,0^6\,/\,
1^4\,3\,4\,1\,3\,1\,2\,3\,4\,}
(4,-1,1).
$$

In the last row, the initial chunk $1^4,3$ takes the intercept to 101.
Its subsequent native exponents are $(4,1,3,1,2,3,4)$, taking 101
to 1 in seven odd steps and eighteen divisions. The whole row has
twelve odd steps and twenty-five divisions; it is a finite identity,
not an assumption about convergence of an unbounded intercept family.

Finally, for every c>=1,

$$
(4,-1,1)\xrightarrow{\,2\,0^c\,/\,
(2,3,2,1,2+4c)\,}(0,-2c,0).
$$

The source row has $K=4+2c$, $A=6+4c$, $D=5\,9^c$.
The target numerator is the constant

$$
\rho(2,3,2,1,2+4c)=1117
=-3^5+17\cdot16\cdot5.
$$

Its last exponent absorbs the whole subsequent zero run. Thus the
complete target word is

$$
V_a\,1^8\,1^4\,3\,4\,1\,3\,1\,2\,3\,4\,
2\,3\,2\,1\,(2+4c).
$$

The complete source counts are $(2a+28+2c,4a+48+4c)$ and the
target counts are $(2a+28,4a+49+4c)$, ending at

$$
Z_c(w)=\frac{17w}{9^c}.
$$

To justify native rather than merely formal exponents, use the actual
ordinary source. Over its last zero run, $w=9^c w_*/16^c$.
Both source endpoints are integers, so $16^c$ divides $w_*$ and
$9^c$ divides w. The next label is one or two, whose source domains
are respectively $w=13\pmod {32}$ and $w=11\pmod {64}$.
Consequently w and $w/9^c$ are odd. The target starts and ends at
positive odd integers.

For completeness, a prescribed positive exponent word between two
odd integer endpoints is native at every intermediate point. Forward
substitution puts each intermediate denominator among powers of two;
backward substitution from the final endpoint puts it among powers
of three. Their intersection gives integrality, and backward
substitution gives oddness. Forward positive forcing gives positivity.
Each prescribed division therefore has the exact native valuation.
This argument uses the actual source's integer endpoints and its
actual zero-run divisor, not independent residue choices.

## The next non-one event and the internal source cut

For any positive odd Y, put $\ell=v_2(Y+1)$. Its next non-one chunk is
$1^{\ell-1},e$, where

$$
e=1+v_2\!\left(\frac{3^\ell(Y+1)}{2^\ell}-1\right).
$$

Apply this to $Y=17w/9^c$. If the next source label is one, its
actual residue $w=13\pmod {32}$ gives

$$
\ell=1,\qquad e=v_2(51w+9^c).
$$

| c | Exact information about e |
|---|---|
| even | 3 |
| 3 modulo 4 | 4 |
| 1 modulo 4 | at least 5; use the displayed valuation |

If the next label is two, $w=11\pmod {64}$ instead gives

$$
\ell=2,\qquad e=v_2(153w+5\,9^c)-1.
$$

| c | Exact information about e |
|---|---|
| even | 2 |
| 3 modulo 4 | 3 |
| 5 modulo 8 | 4 |
| 1 modulo 8 | at least 5; use the displayed valuation |

These tables follow respectively from $9^c=1+8c\pmod {32}$ and
$9^c=1+8c\pmod {64}$. In each last row the remaining precision is
an actual source residue; replacing it by the intercept's valuation
would discard information.

Advance the source by exactly ell individual odd steps. For label one
this stops after its first exponent one; for label two it stops after
its two exponent-one steps. The source coordinate at an internal cut
is still $(x-1)/18$, and satisfies

$$
2w'=3w+1/9\quad(\ell=1),\qquad
4w'=9w+5/9\quad(\ell=2).
$$

Both next-event charts have

$$
h'=1-e,\qquad j'=-2c,
$$

and their intercepts are respectively

$$
b'=\frac{1-17/9^{c+1}}{2^e},\qquad
b'=\frac{5(1-17/9^{c+1})}{2^{e+1}}.
$$

These follow by direct substitution in the complete affine event.
They are positive fractional intercepts. Neither event repays the
ternary debt, and neither internal cut is a complete source block.

## Why a one-run repair does not follow from virtual convergence

The particular state $Z_1=(0,-2,0)$ cannot return to U over any
nonempty source-one run, with literal exponent words and the stated
charts. Evaluate a proposed affine identity at the source-one fixed
point $w=1/5$. The initial target value is $17/45$, and the final
one would be $49/5$. The former has the native path

$$
(5,1,1,1,2,1,1,1)
$$

to $49/5$, with counts (8,13). Thereafter it follows the cycle
$(3,1,1)$, so every later visit to $49/5$ has counts
$(8+3t,13+5t)$, t>=0. The dyadic endpoint argument above also works
with the common odd denominator 45, so any positive-word identity
between these fixed-point values must use this native path.

A source-one run of length r would require target counts
$(3r+2,5r-1)$ to return both phases to U. The odd counts force
$r=2+t$, but the division counts then differ by four. Equivalently
the source-one clock combination $3h+5j$ reaches -9, whereas U
has value 3; both stay invariant on later complete virtual cycles.
Thus this specific proposed repair is false for all r. Mixed-source
repayment is not excluded.

## Scope and controls

The source offsets, the integer 101, the numerator 1117 and the
next-event constants use multiplier three and positive unit forcing.
They change for $3x-1$ or $5x+1$. No strict descent is inferred from
this open prefix. Negative $3x+1$ cycles are compatible with the
argument and can occur in auxiliary intercept calculations.
The evidence replays the positive $3x-1$ cycles through 5 and 17,
the positive $5x+1$ cycles through 13 and 17, and the negative
$3x+1$ cycles through -1, -5 and -17.

The remaining selection problem needs one ordinary **closed** source,
its full conductor, and a complete target return with the required
primitive rank. The unbounded divisor $9^c$ is valid here because the
same ordinary source supplies it. This local fact alone gives no
complete cyclic closure and no rank descent.
