---
name: theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_proof
desc: |
  Proof of L9753, with its precise native scope and remaining limitations.
tags: []
sources: ["../library/matveev_2000_linear_forms/_index"]
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_proof

***

## Native count bound

Write h=floor(log2 x). Bound successive block bit lengths by

\[
K_1=h+1,\quad K_{i+1}=\lceil8K_i/5\rceil,\quad
N(h)=\sum_{i=1}^{16}K_i.
\]

L9733 gives each endpoint at most 3^t-2 and at most its starting bit
length in odd edges. Since 3^5<2^8, these K_i dominate all actual block
bit lengths. Every edge through the sixteenth boundary has T<=N(h).
Moreover K_(i+1)+2<=(8/5)(K_i+2), and
sum_(i=0)^15(8/5)^i<3073. Hence

\[
N(h)<3073(h+3)<4000(h+1)\quad(h\ge7).
\]

Absorption only shortens the word. This is a bound on the actual changing
heights of one positive integer, not on independently selected words.

## Two upper bounds at a hypothetical unpaid crossing

Put Lambda=A ln(2)-T ln(3)>0. Suppose first that an examined boundary
j<=16 and every preceding boundary are unpaid. Let
L(x)=min{l:3^l>=x+2}. L9733 gives

\[
e^\Lambda\le\beta(x)^j,\qquad
0<\Lambda\le16\left(\frac1{3x}+\frac4{3\,2^{L(x)}}\right),       \tag{1}
\]

where beta(x)<=32/27. The endpoint cap gives T>=L(x). Since
(32/27)^16<16 and 16*3^T<8^T for T>=4, this also gives A<3T on
all source heights considered below.

Now consider the first crossing at any odd edge. At every earlier
edge i the power ratio P_i=3^i/2^A_i is at least 1. The exact carry sum
therefore gives

\[
q_T=C_T/3^T=\frac13\sum_{i=0}^{T-1}P_i^{-1}\le T/3.
\]

If this edge were unpaid, its affine identity would imply

\[
0<\Lambda\le T/(3x).                                      \tag{2}
\]

Here A<3T as well, because e^Lambda<=1+T/3 and
3^T(1+T/3)<8^T for T>=1. The latter follows, for example, from
(8/3)^T>1+T/3 by the binomial inequality. Positive carry means ordinary
descent cannot precede the first power crossing; similarly, boundary
descent cannot precede the first contracting-power boundary.

## Published premise and the unbounded height tail

Use [[../library/matveev_2000_linear_forms/_index|Matveev (2000), Corollary 2.3]],
display (2.6), printed page 1219. In its notation, if Lambda is a nonzero
linear form in n logarithms, each height parameter A_i is at least
max{D h(alpha_i),|ln alpha_i|,0.16}, Omega is their product, and
B*=max_i |b_i|, the corollary permits

\[
\ln|\Lambda|>-C_1(n,\kappa)D^2\Omega\ln(eD)\ln(eB^*),
\qquad C_1(n,\kappa)\le2^{6n+20}.
\]

Specialize to Q, D=1, kappa=1, n=2, alpha_1=2, alpha_2=3 and
coefficients A,-T. Choose the theorem's height parameters A_1=1,A_2=2;
they dominate the absolute logarithmic heights ln2 and ln3 and the
floor 0.16. Then Omega=2, and unique factorization ensures Lambda!=0.
With M=2^33 the corollary gives

\[
\ln|\Lambda|>-M(1+\ln B^*),\qquad
B^*=\max(A,T)<3T<12000(h+1).                              \tag{3}
\]

Let H=2^41. From 3^5<2^8 we have L(x)>5h/8. The upper bound (1) is
less than 32*2^(-5h/8). Using 1/2<ln2<1 therefore yields
ln Lambda<5-5h/16. At h=H,

\[
12000(H+1)<2^{56},\qquad 5H/16-5>57M.
\]

The function 5h/16-5-M(1+ln(12000(h+1))) increases for h>=H,
since its derivative is 5/16-M/(h+1)>0. Thus (1) contradicts (3) for
every h>=H.

For the ordinary-edge bound (2), a hypothetical unpaid crossing instead
implies

\[
h\ln2<\ln(4000(h+1)/3)+M(1+\ln(12000(h+1))).
\]

At H the right side is less than 53+57M<H/2. The difference with h/2
in place of h ln2 increases thereafter, with derivative
1/2-(M+1)/(h+1)>0. Thus (2) also contradicts (3) on the entire tail.
H is a source height, not an original integer cutoff.

## Exact finite height bridge

Set alpha=ln3/ln2. To bound A/T just above alpha with T<=N, choose
fractions l=p_-/q_- and u=p_+/q_+ such that

\[
l<\alpha_{lo}<\alpha<\alpha_{hi}<u,\quad
p_+q_--p_-q_+=1,\quad q_-+q_+>N.
\]

A reduced rational strictly between l and u has denominator at least
q_-+q_+: express its numerator/denominator vector in the unimodular
basis of the endpoints, whose two coefficients are positive integers.
Hence A/T>alpha and T<=N imply A/T>=u. With delta=u-alpha_hi,

\[
\Lambda>T\,\delta\ln2.                                   \tag{4}
\]

The logarithm bounds are exact rationals from
ln r=2 sum_(i>=0) v^(2i+1)/(2i+1), v=(r-1)/(r+1). After m terms
the absolute remainder is at most
2|v|^(2m+1)/((2m+1)(1-v^2)), with its known sign. The evidence uses
m=160. It checks the enclosures, determinant, denominator sum and every
comparison below by rational arithmetic.

For boundary crossings take N=N(h_max), T>=L(2^h_min), and compare
(4) against (1) at h_min:

| Heights | N | l | u | Minimum T | Lower/upper ratio |
| --- | ---: | --- | --- | ---: | ---: |
| 64..256 | 792691 | 1082233/682813 | 301994/190537 | 41 | >1.430 |
| 256..2^41 | 6757138162462277 | 9881527843552324/6234549927241963 | 9115015689657667/5750934602875680 | 162 | >820990924561215346 |

The upper bound decreases with h. Thus each row excludes every source
height in its interval, including endpoints.

For ordinary-edge crossings, (2) and (4) cancel T and force
x<1/(3 delta ln2). The following exact ceilings are below 2^h_min:

| Heights | N | l | u | Ceiling of forced source bound |
| --- | ---: | --- | --- | ---: |
| 40..128 | 399900 | 478245/301739 | 301994/190537 | 984572810981 |
| 128..2^41 | 6757138162462277 | 9881527843552324/6234549927241963 | 9115015689657667/5750934602875680 | 18024199336776023559735515108702 |

These intervals and the unbounded tail exclude unpaid first crossings
at all the heights claimed. The displayed ratios are rounded down and
the source bounds rounded up; the evidence uses strict exact comparisons.

## Consequences, controls and verification scope

At the first contracting-power boundary, all earlier boundaries are
unpaid by positivity of carry. The boundary exclusion therefore forces
payment at that boundary. Conversely boundary payment implies power
contraction, proving the stated equivalence with D16 on h>=64. The
ordinary-edge version follows in exactly the same way using (2).

For h>=40, an ordinary history with no descent through this horizon
can have no power crossing. Conversely, if every P_i>=1, the positive
carry identity makes every iterate at least the original. Its carry
satisfies q_T<=T/3, so an unpaid endpoint z has the necessary interval

\[
\left\lceil 2^A z/3^T-T/3\right\rceil\le x\le
\left\lfloor(2^A z-1)/3^T\right\rfloor.
\]

No denominator-size restriction is needed for this narrower window.

For native 5x+1 at 13 the first block has T=3,A=7,C=39 and returns
to 13 although 5^3<2^7; 17 and 27 also return at a contracting first
block. They violate the map and height hypotheses here. The native
3x-1 cycles at 5 and 17 have negative carry and no contracting boundary
in the retained panel. This argument does not falsely exclude them.

The evidence checks the bridge and tail constants, the first crossings
of all 131071 odd target originals below 2^18, and the full unchanged-source
panel of 21 target originals plus five native controls. The sample is
not the proof of the height ranges. The source's Corollary 2.3, conditions
(2.4), coefficient parameter (1.4), and rational-integer height definition
were checked against printed pages 1218,1219,1226. The published theorem
is an external premise; its proof and the present argument have not been
independently reverified here. All standing is author-recorded.
