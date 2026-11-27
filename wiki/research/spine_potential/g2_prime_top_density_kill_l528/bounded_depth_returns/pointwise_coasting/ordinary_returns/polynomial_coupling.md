---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/polynomial_coupling
title: "Polynomial relations on unchanged ordinary source pairs"
desc: "Every selected shared-odd-part prefix has an exact quadratic initialization; finite transported polynomial families fail by their critical points, and unrestricted transport leaves actual merger occurrence open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Polynomial relations on unchanged ordinary source pairs

***

This is an author-recorded attempted repair of the
[paid merger or exit link](_index.md). A polynomial relation is
available on the unchanged ordinary pair; forcing that relation to
meet the diagonal remains open. No form nonvanishing theorem is used.

## Initialization and complete-clock transport

Fix $n=u2^e-1$ with $u$ odd and $e\ge2$, and choose $1\le k<e$.
The single fixed output $m=u2^k-1=n\mathbin{\gg}(e-k)$ has strictly
smaller original price. After $e+1$ and $k+1$ actual steps, respectively,

$$
X=(3^eu-1)/2,\qquad Y=(3^ku-1)/2,
$$

and

$$
X=P(Y),\qquad P(Y)=\frac{3^{e-2k}}{2u}(2Y+1)^2-\frac12.
\tag{1}
$$

These clocks are past both bit lengths when $u=1$. For other $u$,
continue the two actual histories beyond their bit lengths. If their
additional word maps are $Ax+B$ and $Cy+D$, their relation becomes

$$
P_{U,V}(Y)=A P((Y-D)/C)+B. \tag{2}
$$

No parity is freely chosen after the bits end. The initialization and
transport apply to the required fixed 270271/8445 pair as well.

For the sharper price-one specialization $e=2k-1$, set
$r=v_2(3^k-1)$. Actual odd and even runs give

$$
\begin{aligned}
t_0&=2k+2+v_2(k),& A_k&=(9^k-1)/2^{3+v_2(k)},\\
s_0&=k+r,& B_k&=(3^k-1)/2^r.
\end{aligned}
$$

Both clocks are strictly past the original bit lengths. Factoring
$9^k-1$ yields

$$
A_k=\begin{cases}
B_k(B_k+1)/2,&k\text{ odd},\\
B_k(2^{r-1}B_k+1),&k\text{ even}.
\end{cases} \tag{3}
$$

For the clock formula, after the initial $2k-1$ odd steps the input
takes one even and one odd step to $(9^k-1)/4$. Since
$v_2(9^k-1)=3+v_2(k)$, a further $1+v_2(k)$ halvings give $A_k$.
The output takes its $k$ odd steps and $r$ halvings. For odd $k$,
$r=1$ and $v_2(3^k+1)=2$; for even $k$, $r=2+v_2(k)$ and that
last valuation is one. These establish (3).

No GE entry is assumed at these clocks. A later actual GE entry
requires transporting the intervening complete input word too.

## A fixed two-block test and its whole output future

The domain of $M_0M_1$ is 5211 modulo 16384. Solving
$9^k\equiv1+8\cdot5211\pmod{2^{17}}$ gives $k=1027$ modulo 16384.
Choose once

$$
n=2^{2053}-1,\qquad m=2^{1027}-1=n\mathbin{\gg}1026,
$$

with prices $(1,2053),(1,1027)$. At clocks 2056/1028 the states in
(3) have bit lengths 3253/1627. The input follows $M_0M_1$ and then
has letters 0110100 at clock 2070. The output's actual seven letters
at 1028 are 1001000.

The complete output future has maximum bit length 1628 and reaches
1 at 9147. Every partial input state during these two GE blocks is
at least the 3253-bit entry. Thus this episode has no common state
with any point of the complete output future. The fixed originals
nevertheless first meet at 20 at clocks 17621/9141, after the GE
episode. The input first reaches 1, and first loses its source price,
at 17627. This is a finite failed return, not an infinite-GE source.

Even the all-odd upper bound
$T^h(Y)\le(3/2)^h(Y+1)-1$ requires 2780 further output steps after
1028 to reach the input entry height. The actual output never reaches
that height. Advancing its clock by seven cannot stand for an
unrestricted return supplier.

Smaller complete examples retain the same distinction:

| k | original pair | entry clocks | entry states | first common point (t,s,value) |
| --- | --- | --- | --- | --- |
| 3 | 31/7 | 8/4 | 91/13 | (61,5,20) |
| 4 | 127/15 | 12/8 | 205/5 | (25,6,20) |
| 5 | 511/31 | 12/6 | 7381/121 | (35,61,20) |
| 7 | 8191/127 | 16/8 | 597871/1093 | (71,0,127) |
| 11 | 2097151/2047 | 24/12 | 3922632451/88573 | (188,94,20) |

The first common point minimizes the input clock, then takes the
first output occurrence. The [evidence](evidence/_index.md) also
records cuts after both initial entries and all complete futures.

## The finite-family repair fails at a precise scope

A vertex $v$ of $P$ becomes $Cv+D$ under (2).
[[theory/g2_divergence/L9350_polynomial_transport_critical_point/_index|L9350 proves that a critical point of valuation -r has valuation -r-s after s output steps]].
Consequently an unbounded output clock cannot remain in a fixed finite
family of these exact polynomial transports. This is not a theorem
about arbitrary pointwise gates or inequalities.

All eight formal trials with two input GE blocks and one output GE
block fail to preserve $P(Y)=Y(Y+1)/2$. The leading coefficient stays
$1/2$, but the vertex is $331/256$ for output $M_0$ and $259/256$
for output $M_1$. For three labels zero the new polynomial is

$$
P_{U,V}(Y)=Y^2/2-(331/256)Y+112791/16384.
$$

The higher-degree repair has the same specific obstruction. Sources
$n=2^{dk}-1$, $m=2^k-1$ give
$P_d(Y)=((2Y+1)^d-1)/2$ after $dk+1,k+1$ steps. Its critical point
$-1/2$ has multiplicity $d-1$ and is transported by the same law.
The cubic test fixes 511/7, prices $(1,9),(1,3)$: at 10/4 its states
are 9841/13. It first meets at 7 at 30/0, and with an advanced output
at 20 at 35/5, where the critical point is $-1/4$.

## Unbounded transport retains the occurrence gap

Allowing every polynomial (2) is algebraically valid. Put
$H(Y)=P_{U,V}(Y)-Y$. At an actual pair state it is exactly $X-Y$.
For $P_{U,V}(Y)=aY^2+bY+c$,

$$
\Delta=(b-1)^2-4ac=(2aY+b-1)^2-4a(X-Y).
$$

A merger makes the discriminant a rational square and the actual
output a root, but neither relaxation supplies the occurrence:

- At 31/7's entry 8/4, $H(Y)=Y(Y-1)/2$ has roots 0,1 and square
  discriminant, whereas the actual output is 13.
- For unchanged 270271/8445 at 146/65 the states are
  57834163/75248 and the discriminant is not a rational square.
  At its true merger 250/104, state 20, it is a square. The vertex
  valuations are respectively -64 and -103.
- For the 1027 pair, actual input/output advances 14/7 give a negative
  discriminant at 2070/1035. At the eventual merger the vertex
  valuation is -8114, and the input has already left the GE episode.

Recentering does not remove the history: if $Y=CY_0+D$ and
$v'=Cv_0+D$, then $(Y-v')/C=Y_0-v_0$ is constant. Discarding $C,D$
hides the full output clock; keeping them restores the unresolved
pair history. No new forcing estimate for these unbounded
coefficients has been obtained.

Thus an actual-root occurrence under an infinite GE hypothesis remains
unknown. The finite-family obstruction does not refute the supplier,
and unrestricted transport does not prove it. The input still needs
a source-dependent paid merger or exit; arbitrary H2 coverage is a
further separate gap.

## Controls, integrality and form domains

Initialization uses the positive-three identity
$T^e(n)+1=3^e(n+1)/2^e$ on its actual initial odd run. The same
prescribed runs do not hold on the native controls. At 31/7 clocks
8/4 their states are 82/10 for signed three and 77/58 for native five;
neither satisfies the triangular relation. The larger and cubic
examples also fail their positive-three identities on both controls.
L9350 itself holds for every odd multiplier, so it proves no control
exclusion. No ternary full-depth cutoff is applied to native five.

All source pairs are unchanged positive ordinary integers and literal
prefixes. The [auxiliary-form account](auxiliary_forms.md) distinguishes
original-coordinate residuals from current-output collision polynomials,
records all three required evaluations, and shows an explicit failed
word-preserving lift. No new CRT representative is counted as a
return of the original pair.
