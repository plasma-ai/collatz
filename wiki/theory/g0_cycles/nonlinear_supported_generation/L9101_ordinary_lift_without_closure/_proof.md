---
name: theory/g0_cycles/nonlinear_supported_generation/L9101_ordinary_lift_without_closure/_proof
desc: "Proof and exact scope of L9101."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:28:51Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9101_ordinary_lift_without_closure/_proof

***

Define w exactly as in the statement. The explicit tile list has 58 twos
and 61 threes, giving K=714, A=1132 and $\delta=58$.
Compute $C=C(w)$ and $D=2^A-3^K$ in integers. The exact evidence
checks $D>0$, $v_{59}(C)=v_{59}(D)=1$ and that the reduced
fraction $p=C/D$ has denominator d>1 coprime to 3 and 59. Its
rotated rational states are positive, with global minimum greater than
477. No decimal value is used in a check.

Set $M=3^8 59^2$ and $B=2^{2A+1}$. The two congruences

$$
n\equiv p\pmod M,\qquad
n\equiv(2^{2A}-C(ww))3^{-2K}\pmod B
$$

are meaningful because d is coprime to M and 3 to B. Since B and M
are coprime, the Chinese remainder theorem supplies an arithmetic
progression modulo BM. For all sufficiently large positive members,
the full word ww is an ordinary positive path. Indeed the second
congruence makes its final state odd integral. The whole carry identity
then proves divisibility at every prefix, and backward parity proves
that each intermediate state is odd with the stated exact exponent.
Their residues modulo 3 agree with those of the rational periodic path
by the first congruence and are nonzero. Every state grows linearly with
n with positive coefficient, so their common minimum is arbitrarily large.

As rational affine maps, $F_w(x)=p+(3^K/2^A)(x-p)$ and its iterates.
Since the multiplier is less than 1, choosing n>p gives
$n>F_w(n)>F_w^2(n)$ and

$$
2^A(F_w(n)-n)=C-Dn\ne0.
$$

Thus the integer path is not closed, regardless of its size or repeated
word. Modulo M it follows the rational fixed path, so all states
separated by K steps agree modulo M, including each U-boundary.

At phase i, let $C_i=C(\operatorname{rot}_{6i}w)$ and let j_i be
the canonical even representative of $-35n_{6i}$ modulo 59. Its value
is constant on the progression, and it is the same at both endpoints
of the K-step window. Rounding them gives positive odd integers y,y'.
Their required carry is independent of the chosen integer lift:

$$
2^A y'-3^K y=\frac{35C_i+D j_i}{59}.
$$

The checker computes and decodes this integer for **all 119 phases**;
none passes the prescribed (K,A) decoder. For each sufficiently large
lift the incoming boundary is at least 7, so the elementary comparison
$(473n-2591)/1888>0$ puts its rounded value below every internal state
of the initial U-tile. This local comparison supplies no missing target
word. The concrete representative used in the checker is the least CRT
residue plus BM. It has 1428 rows and minimum with 689 decimal digits;
79 of the 119 rounded endpoint pairs are also prime to 3.

The companion rational control checks every additional odd boundary
shift whose proposed start lies strictly between 0 and the rational
source global minimum: 28420 candidates across all phases, and none
decodes. This finite restriction does not cover targets starting above
the source minimum and descending later.

The construction refutes replacing whole ordinary closure by an
arbitrarily large ordinary path with the displayed finite congruences.
It is not a counterexample to a constructor conditioned on one positive
periodic integer source. No assertion of target support is made.
