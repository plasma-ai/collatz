---
name: theory/models_computation/moving_height_blocks/L9761_twenty_one_power_crossing_guard/_proof
desc: |
  Argument for L9761, with exact native guards and its stated limitations.
tags: []
sources: []
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T12:55:00Z
---

# theory/models_computation/moving_height_blocks/L9761_twenty_one_power_crossing_guard/_proof

***

## Bounds at a hypothetical unpaid crossing

The native count argument and published logarithm premise are those of
[[theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_index|L9753, which proves the sixteen-block guard]].
Here the horizon is J=21. Put

\[
K_1=h+1,\quad K_{i+1}=\lceil8K_i/5\rceil,\quad
N(h)=\sum_{i=1}^{21}K_i<32237(h+3).
\]

The coefficient follows from sum_(i=0)^20 (8/5)^i<32237. Every actual
odd count through boundary 21 is at most N(h); absorption only shortens
the path. Let Lambda=A ln2-T ln3>0.

At the first boundary power crossing, if that boundary were unpaid,
all preceding boundaries would be unpaid too, since the carry is
positive. With L(x)=min{l:3^l>=x+2}, the reserve and endpoint cap give

\[
T\ge L(x),\qquad
0<\Lambda\le21\left(\frac1{3x}+\frac4{3\,2^{L(x)}}\right).       \tag{1}
\]

At the first odd-edge crossing all earlier power ratios are at least 1,
so q=C/3^T<=T/3. Non-descent at this edge would instead imply

\[
0<\Lambda\le T/(3x).                                       \tag{2}
\]

On the boundary range T>=41, the exact inequality
(32/27)^21*3^41<8^41 gives A<3T. For (2), the inequality
3^T(1+T/3)<8^T gives the same conclusion for every T>=1.

L9753's specialization of the published Matveev (2000), Corollary 2.3,
printed page 1219, has n=2,D=1, height parameters 1 and 2, and gives

\[
\ln|\Lambda|>-M(1+\ln B^*),\qquad
M=2^{33},\quad B^*=\max(A,T)<3\cdot32237(h+3).                \tag{3}
\]

Unique factorization makes Lambda nonzero. This proof consumes that
published premise through L9753; it is not an independent audit of the
source theorem.

## Exact bridge over finite height intervals

Use the exact logarithm series and Farey separation argument in L9753,
with 160 rational series terms. If l<alpha_lo<ln3/ln2<alpha_hi<u,
the fraction pair is unimodular and its denominator sum exceeds N,
then every rational A/T>ln3/ln2 with T<=N is at least u. Setting
delta=u-alpha_hi gives Lambda>T*delta*ln2.

The complete rational comparisons are:

| Mode and heights | N | Lower fraction | Upper fraction | Lower/upper ratio |
| --- | ---: | --- | --- | ---: |
| Boundary, 64..256 | 8316160 | 13161993/8304293 | 301994/190537 | >1.090150 |
| Boundary, 256..2^41 | 70888494736481523 | 9881527843552324/6234549927241963 | 107930294125180907/68096433875295310 | >26858683601635387 |
| Ordinary, 40..128 | 4195434 | 6518125/4112479 | 301994/190537 | >1.116739 |
| Ordinary, 128..2^41 | 70888494736481523 | 9881527843552324/6234549927241963 | 107930294125180907/68096433875295310 | >810642 |

For a boundary row the ratio is
L(2^h_min)*delta*ln2 divided by the right side of (1) at x=2^h_min.
For an ordinary row it is 3*2^h_min*delta*ln2, after cancelling T
in (2). Both increase with source height within the row; N uses its
upper height. Every strict lower bound in the table is checked with
rational arithmetic, including the logarithm remainder, determinant
and denominator-sum conditions.

## Unbounded height tail

Set H=2^41. Since L(x)>5h/8 and ln2>1/2, (1) gives

\[
\ln\Lambda<7-5h/16.
\]

At H, ln(3*32237*(H+3))<58 and ln(32237*(H+3))<56, using
integer bit lengths and ln2<1. The evidence verifies

\[
\begin{aligned}
5H/16-7&>59M,& 5/16&>M/(H+3),\\
H/2&>56+59M,& 1/2&>(M+1)/(H+3).
\end{aligned}
\]

The first line contradicts (3) for the boundary upper bound at H;
the derivative of the difference is positive thereafter. For (2),
taking logarithms would force
h ln2<ln(32237(h+3))+M(1+ln(3*32237(h+3))).
The second line contradicts this at H and makes the difference
increasing for all larger heights.

Together with the bridge, these contradictions pay the full positive
carry whenever the specified first crossing occurs. Positive carry also
prevents descent before that crossing, proving the equality of the first
crossing and first descent in the stated ranges. The argument proves no
crossing exists, and no conclusion for the native control maps follows
without re-establishing its multiplier-specific inequalities.
