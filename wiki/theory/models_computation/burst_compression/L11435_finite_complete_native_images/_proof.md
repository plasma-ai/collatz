---
name: theory/models_computation/burst_compression/L11435_finite_complete_native_images/_proof
title: Proof of L11435
desc: The complete argument, its exact finite inputs where needed, and its scope.
tags: []
sources: []
created: '2026-10-29T11:17:03Z'
updated: '2026-10-29T11:17:03Z'
---

# Proof of L11435

***

Define $C_j=\sum_{a<j}\epsilon_a$, $u_h=\binom h2+C_{M+h}-C_M$,
$A_{ik}(Y)=Y^{u_{i-k}}$, and

$$\Lambda=\ker A(8/9)\cap\mathbb Z^{2n-c+1},\qquad
J_L=\{9^LR(8/9):R\in\mathbb Z[Y]^{2n-c+1},\ AR=0,\deg R\le L\}.$$

Every displayed terminal start satisfies
$\epsilon_{M+1-c}\ge\epsilon_{M-c}$. The exact input files in the
shared evidence retain the original bit strings, integer vectors, pivots,
all complete scalars, Bezout coefficients and degree certificates. Three
pivots are used: the first $n$ columns, the last $n$ columns, and a
maximum-weight assignment pivot, omitting repeats.

For each pivot the checker recomputes the integer determinant at $8/9$,
the common monomial factor, the complete degree, the simultaneous degree
correction, and the common factor at $-1$. It verifies the full Bezout
identity. L11433 then applies to **every** vector in $\Lambda$, not just
the retained short vector. The results are:

| Word, order | $M,c$ | Raw scalar gcd | Common order at infinity | Common factor at $-1$ | Corrected gcd | $L$ |
| --- | --- | --- | --- | --- | --- | --- |
| Thue-Morse, 6 | $108,5$ | $1$ | $0$ | $1$ | $1$ | 75 |
| Thue-Morse, 12 | $216,7$ | $9$ | $1$ | $1$ | $1$ | 568 |
| Thue-Morse, 24 | $432,14$ | $3^{10}$ | $5$ | $1$ | $1$ | 3673 |
| Thue-Morse, 36 | $648,19$ | $3^{12}17^2$ | $6$ | $(Y+1)^2$ | $1$ | 11667 |
| Period ten, 9 | $162,6$ | $11$ | unused | unused | $11$ | 238 |

Thus the first four images equal $\Lambda$. The final row proves only
$11\Lambda\subseteq J_{238}$; it does not identify $J_{238}$ with
$11\Lambda$ or with $\Lambda$. The permanent index-eleven restriction
in L11431 is preserved. Its derivative form

$$(0,6,0,4,5,7,0,9,10,9,10,10,0)\cdot r=0\pmod{11}$$

is checked on the new image.

The selected original vectors are verified directly in every integer
gap row. For each full image $gr$, its coordinate $c+n$ is odd and its
height satisfies $H(gr)\le R_n$ by exact integer comparison. The following
strict integer upper bounds are also checked:

| Word, order | $H(gr)$ is less than | First-tail floor | Valid source bound $\lvert w\rvert\le$ |
| --- | --- | --- | --- |
| Thue-Morse, 6 | $2^{140}$ | 24 | $2^{541}$ |
| Thue-Morse, 12 | $2^{495}$ | 54 | $2^{2312}$ |
| Thue-Morse, 24 | $2^{2091}$ | 252 | $2^{9318}$ |
| Thue-Morse, 36 | $2^{4507}$ | 486 | $2^{21301}$ |
| Period ten, 9 | $2^{296}$ | 36 | $2^{1267}$ |

The last two columns are additional finite checks for the existing
source consumer, not new whole-orbit conclusions. Every first-tail
summand respects the displayed floor, and their sum has exactly that
valuation. The source column means

$$5(|w|+1)H(gr)3^E<2^V,\quad
E=M^2+4n^2+6M-2n,\quad
V=\frac{3M(M-1)}2+3M(n+1)+7(M+n+1).$$

These are conditional exclusions for the corresponding fixed ramp
source, not verification of all Collatz orbits up to the displayed bounds.

The coefficient-height bound in L11433 retains every large Bezout
coefficient. Exact polynomial reconstruction is additionally performed
at orders six and twelve, period-ten order nine, and the denominator-25
order-six control. At orders 24 and 36 the adjugate formula and certified
degree bounds provide the preimage without materializing all coefficients.
This is not a coefficient-kernel saturation computation. The degree-170
Thue-Morse order-twelve input and the incomplete degree-200 saturation
remain different objects from the degree-568 certificate here.

For the same local word with only $\epsilon_{105}=\epsilon_{106}=1$,
$M=108$, $c=4$, and columns $4,\ldots,12$, the checker reconstructs all
six stage systems, with rows $1,\ldots,r$ and target $4+r$. The complete
scalar gcd is one at every stage; the degrees are respectively
$60,60,62,66,73,85$. Every polynomial row and full evaluation is checked.
Only the final stage is the full order-six gap system. These are global
Bezout constructions, not products of independently chosen local lifts.

All assertions are finite. No induction, cofinal price, or conclusion
about arbitrary positive bounded-depth orbits follows from this table.
