---
name: theory/g2_divergence/pole_excursions/L4629_zero_root_and_reset_termination/_proof
title: "Zero-root reduction and formal positive-pole reset termination \u2014 argument"
desc: "Zero-root reduction and formal positive-pole reset termination."
tags: []
sources: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Zero-root reduction and formal positive-pole reset termination — argument

Use $a=(17/32)3^J$ and a pole $c$ of odd denominator. The exact pole
update under an output zero is
$c'=T_e(c)-3^e/(2a)$, $a'=a/3^e$.
Set $\beta=c+1/a$ and let $A_i$ count its first $i$ input odd steps.
Since $v_2(1/a_i)=5$, $c_i$ and $T^i(\beta)$ have the same parity.
Induction gives the literal formal input and endpoint identities

$$
a_i=a/3^{A_i},\qquad
c_i=T^i(\beta)-1/a_i.
$$

## The exact zero root at a pole

For $c=-1$, set

$$
\beta_J=-1+1/a,\qquad
q_{J,N}=-1-(2^N-1)/a=\beta_J-2^N/a.
$$

Their initial difference has valuation $N+5$, so their first $N$ input
bits agree. Applying those same branches to the difference gives
$T^N(\beta_J)-T^N(q_{J,N})=3^{A_N}/a$; hence
$c_N=T^N(q_{J,N})$. During a following output odd coast the pole follows
its own literal shortcut orbit. A return after $r$ further steps is
therefore exactly $T^{N+r}(q_{J,N})=-1$.

The denominator factor seventeen cancels exactly when $8\mid N$, since
two has order eight modulo seventeen. This specifies a rational orbit,
without proving that an actual positive output has $N$ zeros to spend.
For $J=0$ and $8\mid N$, the root is the negative integer
$-(2^{N+5}-15)/17$. Sign conjugation turns its orbit into the positive
$3x-1$ orbit of that integer. A blanket negative-cycle classification
would therefore be an additional and unjustified premise.

The owned finite word gives
$T^{168}(\beta_{81})=15/17$ with $81$ input ones. The next step gives
$31/17$ and the literal cycle

$$
1111010101110001100101110110100,
\qquad |V_0|=31,\quad O(V_0)=18.
$$

Because $3^{18}<2^{31}$, an actual block of $169+31h$ output zeros at
an original input time $t$ with $P_n\ge1$ throughout must satisfy

$$
P_n(t)\frac{3^{82}}{2^{169}}
\left(\frac{3^{18}}{2^{31}}\right)^h\ge1.
$$

This bounds $h$ for that one entry. A family with increasing original
prefix budgets is outside the assertion.

## Formal zero resets from positive poles terminate

Suppose $c>0$. Then $\beta=c+1/a>0$ has odd denominator. Its own
literal orbit has infinitely many odd steps: after any last odd step,
a nonzero numerator could not be divided by arbitrarily high powers of
two while the denominator stays odd. Thus $A_N\to\infty$. The exact
branch formula is

$$
\frac{T^N(\beta)}{3^{A_N}}
=2^{-N}\beta+
\sum_{i<N:e_i=1}\frac{2^{i-N}}{3^{A_i+1}}.
$$

Fix a late index $i_0$. The finitely many earlier terms tend to zero;
the later terms have sum at most $3^{-A_{i_0}-1}$, since
$\sum_{i<N}2^{i-N}<1$. Letting $i_0$ tend to infinity proves the
whole expression tends to zero. Therefore

$$
c_N=3^{A_N}\left(\frac{T^N(\beta)}{3^{A_N}}-\frac1a\right)
\longrightarrow-\infty.
$$

The first $c_N\le-1$ exists. At it, $T^N(\beta)>0$ implies
$1/a_N>1$, and $a_N=(17/32)3^{J-A_N}$ forces $J-A_N\le0$.
This uses no rational-orbit convergence theorem. It is a theorem about
a prescribed formal zero continuation, not its occurrence on an actual
output. A positive output integer can have only finitely many initial
zeros, and may stop before the formal crossing.

## Positive poles alone do not pay a reset tax

Take an integer $J\ge0$, put $D=17\,3^J$, and suppose an integer $R$
satisfies $D+32<2^R<2D+32$. Set

$$
c=\frac{2^R-D-32}{D}\in(0,1),\qquad N=R-5.
$$

Here $N>0$ and $\beta=2^R/D-1$. For $0\le i\le N$, all input
steps before $i$ are odd, and direct substitution gives

$$
c_i=\frac{3^i(2^{R-i}-32)}D-1.
$$

It is greater than $-1$ for $i<N$ and equals $-1$ at $i=N$.
The exponent is $J'=J-N$ and the input multiplier is $(3/2)^N>1$.
These are positive ordinary local histories: take
$x=2^R-1$, $y=2^N(D-1)$. Then
$y+1=(D/32)(x-c)$, the input has $N$ initial ones and the output
has at least $N$ initial zeros. The pairs need not have $y<x$, and
no paid original entrance is claimed. Their long input runs supply no
shallow-depth hypothesis. They refute a tax inferred from positivity and
denominator size alone. The evidence checks $J=17,81,113,458$, with
$N=27,128,179,726$; it does not assert the displayed interval contains
a power of two for every $J$.

## Exact input still needed

The positive phase reached in
[[theory/g2_divergence/pole_excursions/L4628_paid_resonance_full_depth_obstructions/_index|L4628]]
has $c=10/17$ and $J=113+5k$. Its root retains the full binomial
$(10\,3^J+32)/(17\,3^J)$. The expanding family above is not that root.
The proposed unit-dependent inequality is
[[theory/g2_divergence/pole_excursions/L4630_binomial_reset_tax/_index|L4630]],
which is open. Zero-root transport has cousin versions; the specific
positive and negative cycle identities fail their unchanged controls
as L4628 computes. Formal termination by itself excludes no ordinary
positive source for any map.
