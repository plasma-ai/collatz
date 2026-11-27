---
name: theory/g0_cycles/L11062_two_state_half_targets/_proof
desc: "The ordinary boundary lattice admits two exact affine state systems; a reset gives a periodic state path and hence an ordinary nonfixed half target."
tags: []
sources: []
created: 2026-10-29T03:57:39Z
updated: 2026-10-29T03:57:39Z
---

# theory/g0_cycles/L11062_two_state_half_targets/_proof

## The ordinary boundary lattice

Use the twenty-one-edge template of L11060. Set

$$
g_*=1004872583,\quad L=852131950384=848g_*,\quad X=S+5.
$$

A block with l fixed edges has n=21+l odd steps, clock b=36+l and

$$
2^b X'=3^n X+2^l L.                                      \tag{1}
$$

For a closed source, unrolling gives $DX=LT$, with T an integer and
$D=2^a-3^t>0$. Since J is odd, L11060 proves $53\nmid D$.
Also D is odd. Thus $\gcd(D,848)=1$, so ordinary X implies
$848\mid X$ at every boundary. Write $N=X/848\in\mathbb Z$.
Equation (1) becomes

$$
2^{36+l}N'=3^{21+l}N+2^l g_*.
$$

Reducing modulo $2^{l+1}$ proves $v_2(N)=l$. In particular every
boundary N is divisible by 16 when $l\in\{4,5,6\}$.
This uses the complete ordinary cyclic S equation; rational full U
does not pay this lattice.

If every l is four, (1) is repeated application of one strict affine
contraction. Its only periodic value is its fixed point

$$
X=\frac{16L}{2^{40}-3^{25}}=\frac{13568}{251},
$$

which is not an integer. Hence an ordinary source contains a five or six.

## Two exact state systems

For a positive exponent word w define

$$
\rho(w)=\sum_{i=0}^{|w|-1}3^{|w|-1-i}2^{w_0+\cdots+w_{i-1}}.
$$

Seek a target boundary value $z=\gamma X+\delta-1$. A transition
$\delta\to\delta'$ on a block with l fixed edges is realized by w
of length n=21+l and clock b=36+l exactly when

$$
\rho(w)=\gamma 2^lL+2^b(\delta'-1)-3^n(\delta-1).          \tag{2}
$$

Indeed, multiplying $z'=\gamma X'+\delta'-1$ by $2^b$ and
using (1) gives $2^b z'=3^n z+\rho(w)$.

The [exact target words](evidence/assets/targets.json) realize every row
of the following two tables. Their entries are the new offset for the
indicated current offset; each row uses a positive word of the displayed
length and clock. The evidence recomputes (2) for every word.

For $\gamma=15271/6784$, use offsets $\{-10,-4\}$:

| l | From -10 | From -4 | Length | Clock |
| --- | --- | --- | --- | --- |
| 4 | -4 | -10 | 25 | 40 |
| 5 | -10 | -10 | 26 | 41 |

For $\gamma=14769/6784$, use offsets $\{-6,0\}$:

| l | From -6 | From 0 | Length | Clock |
| --- | --- | --- | --- | --- |
| 4 | 0 | -6 | 25 | 40 |
| 5 | 0 | -6 | 26 | 41 |
| 6 | -6 | -6 | 27 | 42 |

The two l=4 words are shared by the systems. Explicitly they are

$$
\begin{aligned}
w_{01}={}&(1,1,1,1,1,1,2,5,3,1,3,3,2,1,1,1,1,3,1,1,1,2,1,1,1),\\
w_{10}={}&(4,2,1,3,1,1,1,1,1,1,3,2,2,1,1,1,1,1,1,3,2,1,1,1,3).
\end{aligned}
$$

Their numerators are respectively 34513434994979 and 22832633571665.
They are the two equal-clock halves of the forcing-251 source at its
zero-height cut. That origin supplies words, not ordinary source admission.

## Periodic selection and admission

If the order contains no six, use the first system. It contains a five,
whose transition maps both states to -10. The composition around the
actual order is therefore a constant map on the two states, and hence
has a fixed point. Starting at that fixed point gives a periodic state
sequence. If the order contains a six, use the second system; the six
resets both states to -6, so the same argument applies. This works for
the actual order without sorting or changing any source block.

At an ordinary boundary, the two values of $\gamma X$ are respectively
$15271N/8$ and $14769N/8$. Since $16\mid N$, these are even integers.
Every offset in either table is even. Thus every selected z is an odd
integer. Concatenate the selected words along the periodic state path.
Equation (2) closes this target with the same half totals (t,a).

The closed positive-word equation gives

$$
z_0=\frac{\rho(v)}{2^a-3^t}>0.
$$

All internal phases are ordinary: forward transport from an integer
boundary gives a dyadic denominator, while the rotated closed-word
formula has an odd denominator. The intersection is integral. Every
rotated numerator and D is odd, so all phases are odd and the prescribed
valuations are exact. This also proves positivity at every phase.
In particular $D\mid\rho(v)$.

Here $a=36J+\sum l_j<2(21J+\sum l_j)=2t$. Hence the target is not
the fixed positive unit cycle, whose exponent is always two. Its primitive
odd period is at most t. Only now does a source's global leastness give
a contradiction with its primitive odd period 2t.

## Scope and controls

No height-box bound for the target is claimed. A positive ordinary word
with the half totals suffices for the leastness contradiction, as the
half-target sketch explains. No count cutoff, minimum bound, occupancy
assumption or claim about arbitrary source decomposition is used.

The forcing-251 control has the nonordinary value $X=13568/251$ and
four fixed edges. It supplies the alternating words but does not satisfy
the ordinary lattice premise; no ordinary half target is inferred for it.
With general forcing f the same identities use $X=S+5f$ and
$z=\gamma X+(\delta-1)f$. Thus this affine mechanism alone is not
sign separation. Native $3x-1$ and $5x+1$ cycles do not satisfy the
literal template hypotheses, and their absence is not multiplier or
sign separation. The general same-source S/U implication remains open.
