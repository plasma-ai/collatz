---
name: theory/g2_divergence/L4920_balanced_deep_original_transducers/_proof
title: "Proof of L4920"
desc: "Two guarded languages admit a fixed positive cheaper original source and a complete future-depth envelope, even when their input depths are unbounded."
tags: []
sources: []
created: 2026-10-28T18:20:16Z
updated: 2026-10-28T18:20:16Z
---

# Proof of L4920

***

## Coordinates and literal words

Set $z=x+1$. The literal branches are $F_1(z)=3z/2$ and
$F_0(z)=(z+1)/2$, with bit 1 exactly when $z$ is even. For a word $w$,

$$
F_w(z)=\frac{3^{o(w)}z+e(w)}{2^{|w|}},\qquad
 e(w1)=3e(w),\quad e(w0)=e(w)+2^{|w|}.
$$

If an integral start and the formal endpoint $F_w(z)$ are integral, every
intermediate branch is literal. Indeed a nonintegral half-integer first
created by the wrong bit has odd numerator and dyadic denominator; each
later branch doubles that denominator. It cannot become integral again.
For affine states $\phi(z)=az+b$ and $\psi(z)=cz+f$, checking
$\psi F_u=F_v\phi$ is therefore enough once both endpoint guards are supplied.

## The 73/81 language

Put $A(z)=-4+(73/81)(z+4)$ and $Z(z)=73z/729$. Exact composition gives

$$
Z F_{1^7}=F_{1111100}A,\qquad
A F_{0^8 I^2}=F_{00001111100100}Z.
$$

The zero-centred state commutes with an additional odd letter. Consequently,
for every $d\ge7$ the output of $R_d$ is

$$
R'_d=1111100\,1^{d-7}\,00001111100100.
$$

Both words have length $d+14$ and odd count $d+4$. Also $AF_I=F_IA$.
The entry adds two even letters and the exit removes two, so a universal
positive even-count-deficit obstruction to such returns would be false.

For the original acquisition define

$$
H(z)=\frac{1971}{2048}z-\frac{77}{512},\qquad
M(z)=\frac{5913}{16384}z+\frac{2841}{4096}.
$$

The exact identities are

$$
AF_U=F_{10011101}H=F_{11101}M,\qquad M=F_{100}H.
$$

The literal binary cylinder of $U$ supplies the integrality of $M$ and
$v_2(M(z))=3$. These are finite congruence statements: substitute
$z=-e(U)3^{-o(U)}=110588\pmod {2^{19}}$ in the displayed formula;
the least representative gives $M(z)=39912=8\cdot4989$; adding
$2^{19}$ changes $M$ by $5913\cdot32$, preserving its depth. The final
$I^2$ supplies $F_U(z)+4=0\pmod {81}$. Thus both endpoints of the
source prefix are integral and its five letters are literal. This gives
$m=M(n+1)-1=(5913n+893)/16384$. Its numerator is positive and
$893<10471n$ for $n\ge1$, so $0<m<n$. Since $d(n)=2$ and $d(m)=3$,
the original J9 price is strictly smaller.

Every later boundary is still $-4$ modulo 81: $I$ preserves this class
and each $R_d$ ends in $I^2$, which supplies it regardless of the earlier
residue. Thus the full continuation is literal on this same original.
No new integer is chosen at any later cut.

In corresponding tiles every source odd run outside the long middle run
has length at most five. The middle run starts at relative time seven;
there its remaining odd length equals the input's remaining odd length.
Both output tiles end in 0, so joining tiles creates no additional run.
At every synchronized tail time,

$$
d(T^{5+t}m)\le\max\{5,d(T^{19+t}n)\}.
$$

Taking the maximum over the **whole future** proves the asserted D bound:
$\sup_{s\ge0}(\max\{15,3d_x(t+s)\}-2s)
\le\max\{15,D_x(t)\}$.

## The binary 119/128 language

Put $B(z)=-4+(119/128)(z+4)$ and $Z_*(z)=119z/2187$.
The required identities, all checked by the same deposit formula, are

$$
BF_I=F_IB,\qquad BF_{W_r}=F_{I^{r-3}1111001100}B,
$$

$$
Z_*F_{I^2 1^7}=F_{101110}B,\qquad
BF_{0^{10}1I^2}=F_{001010011111000011110010}Z_*.
$$

The $W_r$ identity reduces to $r=3$ by commutation with $I$.
The deep output is

$$
V'_d=101110\,1^{d-7}\,001010011111000011110010.
$$

It has the same length $d+23$ and odd count as $V_d$.
Every boundary of the permitted infinite language begins with the seven
bits 1101101. An isolated $I$ has this property because the following tiles
start with $I^2$, or successive $I$ tiles continue the same prefix. Those
bits say $z+4=0\pmod {128}$ and supply the complete guard of $B$.
Thus integrality at the boundaries makes every displayed output literal.
The boundary guards make the initial source $I^3$ literal, so
$v_2(B(n+1))=d(n)=2$. The initial input $I^3$ gives $n+1\ge508$,
which supplies positivity. Also
$B(n+1)<(119/128)(n+1)<n+1$. This is exactly
$m=(119n-45)/128$, paid once at the original.

Every output tile ends in 0. Its bounded odd runs have length at most five;
the only unbounded run starts at relative time six, alongside the input's
deep run, and is shorter by seven. The initial $I^3$ is copied literally.
The same pointwise depth and full-D argument proves case (b).

## Divergence, H2, and controls

At the synchronized boundaries $y+5=a(x+5)$ with $a=73/81$ or $119/128$.
If the input diverges, these source values tend to infinity. A positive
integer orbit with an unbounded subsequence must diverge: any infinitely
revisited finite interval would force a repeated state and then a bounded
periodic tail. The D bound and
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's full-envelope characterization of H2]]
therefore transfer H2 as well.

This proves descent on the two specified whole languages, including words
of unbounded depth. It does not put an arbitrary minimum into either language.
The original binary and ternary guards use ordinary integer endpoints;
rational shadows and separately chosen finite lifts are not substituted.
The numerical identities are ternary. In the native signed or quinary
coordinate the same $-4$-centred state does not commute with $I$; the native
control cycles are retained by the evidence. The argument asserts no descent
for those maps.
