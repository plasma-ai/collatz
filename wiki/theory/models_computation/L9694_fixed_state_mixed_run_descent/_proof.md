---
name: theory/models_computation/L9694_fixed_state_mixed_run_descent/_proof
title: "Proof of L9694"
desc: "Eight exact word identities, one charged production per long run, and a forced numerator recurrence prove the fixed-state classification and descent."
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Proof of L9694

Use $F_w(x)=(3^{|w|}x+N_w)/2^{E(w)}$, with the numerator convention
of [[theory/models_computation/L9693_parametric_native_inverse_descent/_index|L9693's four-rule theorem]].
Here $A=(1,2)$, $B=(1,2,2)$, $H=AB$ and $L_j=A^jB$.
Their coefficients are $F_A(x)=(9x+5)/8$ and $F_B(x)=(27x+23)/32$.
The r=2 state maps from that theorem are

$$
H_0(x)=\frac{62377x-43027}{69984},\qquad
H_1(x)=\frac{62377x-48859}{52488}.
$$

## Exact positive words

The H rules are $0\xrightarrow{H/AA}1$ and
$1\xrightarrow{H/BA}1$. Each L rule goes to state zero:

| j | Output from state 0 | Output from state 1 |
|---|---|---|
| 2 | $(1,1,2,2,1,2,2)$ | $(1,2,1,2,2,1,2,2)$ |
| 3 | $(1,1,2,1,2,2,2,1,2)$ | $(1,2,1,2,1,2,2,2,1,2)$ |
| 4 | $(1,1,2,1,2,1,3,1,2,1,2)$ | $(1,2,1,2,1,2,1,3,1,2,1,2)$ |

For each row t, direct branch composition gives
$F_tH_s=H_0F_{L_j}$. The H rules obey $F_tH_s=H_1F_H$.
All letters are positive. State zero means the preceding input was an
L block, and state one means it was H. Thus every cyclic word in the
specified alphabet has a closed state path. The slope cancellation
argument of L9693 gives equality of the total input and output types;
both rational cycles are positive if the conductor is positive.

## Every long run charges the complete input maximum

The fixed point of H is $f=319/13$. For every $j\geq2$ and $x>0$,
$F_{L_j}(x)>F_H(x)$. The minimum-cut argument of L9693 applies with
different L blocks: all cuts in a mixed positive closed word exceed f.
H decreases its input, so the greatest cut U follows some $L_j$, with
$U=F_{L_j}(x)$ and $x>f$.

Every input block has form $A^jB=A^{j+1}(2)$. The last A dominates
all earlier copies phase by phase. For the final $A(2)=B$ segment,
write its endpoint as u. Its three productions, as functions of u,
are

$$
\frac{32u-14}{9},\qquad\frac{16u-4}{3},\qquad4u.
$$

For $u>f>1$ the middle one is greatest. These functions increase
strictly with u, so the complete input maximum is $(16U-4)/3$.

On the L transition that ends at U, express the state-s image's start
as $H_sF_{L_j}^{-1}(U)$. Composing the indicated prefix of its listed
output word gives its production number $2j-1+s$, counted from one:

$$
\frac{16U-4}{3}
+\frac{53248}{177147}\bigl(U-F_{L_j}(f)\bigr).
$$

This identity is an equality between two affine functions of U;
the six finite word compositions verify both their slope and constant.
Because $x>f$, the second term is positive. One actual image
production already exceeds the complete input maximum. This proves
strict whole-height expansion for all mixed words, without bounding
their lengths or replacing whole maxima by cut maxima.

## Exactly which single-B runs decode

For a positive word of length m, the front recursion is

$$
N=3^{m-1}+2^eN_{\mathrm{tail}}.
$$

The tail numerator is positive odd. Thus, when $m>1$, one must have
$N>3^{m-1}$, $e=v_2(N-3^{m-1})\geq1$, and replace N by
$(N-3^{m-1})/2^e$. At length one the numerator must be one and
the remaining exponent budget must be positive. This is a unique
positive-word decoder for the specified type.

For $H_0F_{L_j}H_0^{-1}$, slope comparison forces type
$(2j+3,3j+5)$, and the numerator is

$$
N_j=3697\,3^{2j-3}-239\,2^{3j-1}.
$$

For $H_0F_{L_j}H_1^{-1}$, the type is $(2j+4,3j+7)$ and the
numerator is $4N_j+3^{2j+2}$. Its first two peels, when admissible,
are $(1,2)$ and reach the same residual as the first peel 1 of
$N_j$. The remaining lengths and exponent budgets agree. Conversely
an admissible state-zero first peel implies both state-one prefix
peels are admissible. Thus success is equivalent for the two states.

For $j\geq5$, if positivity has not already failed, the first seven
state-zero exponents are $(1,1,2,1,2,1,5)$. The following table gives
the residuals, making all valuation claims explicit. In the first six
rows use $T=3^{2j-3}$.

| Number peeled | Residual numerator | Remaining length |
|---|---|---|
| 1 | $1727T-239\,2^{3j-2}$ | $2j+2$ |
| 2 | $823T-239\,2^{3j-3}$ | $2j+1$ |
| 3 | $199T-239\,2^{3j-5}$ | $2j$ |
| 4 | $95T-239\,2^{3j-6}$ | $2j-1$ |
| 5 | $23T-239\,2^{3j-8}$ | $2j-2$ |
| 6 | $11T-239\,2^{3j-9}$ | $2j-3$ |
| 7 | $3^{2j-4}-239\,2^{3j-14}$ | $2j-4$ |

Now a residual $R=3^m-239\,2^e$, with $e\geq2$ and $m>1$,
has

$$
R-3^{m-1}=2(3^{m-1}-239\,2^{e-1}).
$$

The parenthesis is odd. Any successful next peel therefore has
exponent one and sends $(m,e)$ to $(m-1,e-1)$. For $j\geq11$,
the condition $e\geq2$ persists at every such peel until length one.
If no earlier positivity check failed, the last numerator would be
$3-239\,2^{j-9}<0$, a contradiction.

The six remaining cases fail at the following exact residuals:

| j | Remaining length | Residual numerator |
|---|---|---|
| 5 | 5 | 1 |
| 6 | 7 | 275 |
| 7 | 9 | 4387 |
| 8 | 11 | 54779 |
| 9 | 12 | 41969 |
| 10 | 14 | 867193 |

Each residual is at most $3^{m-1}$, so positive peeling is impossible.
The six displayed successful words handle $j=2,3,4$. This proves the
all-j classification for these fixed maps.

## Ordinary inverse and strict language enlargement

The inverse maps are

$$
G_0(y)=\frac{69984y+43027}{62377},\qquad
G_1(y)=\frac{52488y+48859}{62377}.
$$

Apply L9693's closure argument to these coefficients: a reduced
preimage denominator divides both 62377 and the full decoded
conductor. A decoded ordinary cycle is nonterminal, since every input
block has exponent sum strictly less than twice its length. If a parse
takes multiple source laps, use that multiplied type in its conductor.

Two exact rational words show that the mixed language is larger than
the fixed $j=2$ image language. The preimage $L_2HL_3H^5$ has type
$(46,73)$ and conductor $D=581794846086789331463$; its preimage and
image maxima are respectively

$$
651842050833686334259004/D,\qquad
683029837850455526576540/D.
$$

Its image contains $(2,2,2)$. The preimage $L_2HL_4H^8$ has type
$(63,100)$ and $D=123089326797391906610753508949$, with maxima

$$
126685265894640682360328384992948/D,\qquad
132486918261188604592333736673976/D.
$$

Its image contains exponent three. Both conductors are coprime to
62377. Every fixed $j=2$ output is binary, begins with one, and has
no internal run of three twos, so neither feature can occur even across
its cyclic boundaries. These are rational witnesses of strict language
extension. They do not supply an ordinary nonterminal cycle.
