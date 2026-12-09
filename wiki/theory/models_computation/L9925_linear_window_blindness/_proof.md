---
name: theory/models_computation/L9925_linear_window_blindness/_proof
title: "A linear binary window cannot be uniformly invisible: proof"
desc: "Uniform approximate blindness to a linear binary window, even with the actual reset-machine state fixed, is incompatible with natural weighted core descent."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-12-09T08:21:53Z
---

# A linear binary window cannot be uniformly invisible: proof

***

Let T be the halted shortcut 3x+1 map and U its complete odd/even
core map. Put h=bitlen. Fix beta in (0,1), an integer c0>=0 and a finite
integer centre set A. A scalar natural F is approximately blind if, for
all sufficiently large h, any two odd units m,m' of height h have
F(m')<=F(m)+delta(h) whenever their binary digits differ only in
[c0,c0+ceil(beta*h)) and all v2(m+a), a in A, agree. Zero-centre inputs
may have any total convention; the construction avoids them. Exact
blindness is delta=0. Assume delta(h)<=beta*h/2 eventually.

The theorem also holds with the additional requirement q(2m)=q(2m')
in this definition, for the machine of
[[theory/models_computation/L9883_local_feature_circulation/_index|L9883]].
It suffices to prove this weaker blindness hypothesis. The retained
machine has 20916 states and the word 22222222 sends every state to 41;
the evidence checks this finite table fact in full.

The parity map x mod2^t to the first t shortcut parities is a bijection.
Indeed on a fixed i-step parity cylinder, T^i(x)=(3^s*x+c)/2^i.
Adding 2^i to x changes that iterate by the odd integer 3^s, so the
two lifts have opposite next parities. Induction proves the assertion. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
This calculation uses the unhalted affine expression only to prescribe
bits; all constructed large positive paths are checked to avoid 1.

Choose a fixed C>=c0 with 2^(C-1)>|A|. Among the odd residues mod2^C
at least one avoids every forbidden class -a. Put M=3^8, b=13, and
let R(h) consist of odd positive integers m of height h with
v2(m+a)<C for all a in A and 2m=-1 mod M. There are such integers
at every sufficiently large h, by combining an allowed binary residue
with the one ternary residue in an ordinary positive interval. Every
member is a ternary unit and has q(2m)=41. Let Psi(h) be the minimum
of F on the finite set R(h), and choose a minimizer m.

Keep the original window fixed. Set

```text
J=c0+ceil(beta*h), g=J-2C-b-1, D=C+g+1=J-C-b.
```

For large h, g>=8 and J<h. Preserve m mod2^C. In the next bits,
prescribe the parity segment 1^g,0 followed by the first C parity bits
of m. It uses all bits below W=2C+g+1=J-b. In the remaining b bits
choose the unique z in [0,M) making the resulting m' satisfy
2m'=-1 mod M; the coefficient 2^W is invertible mod M and M<2^b.
Keep all bits at J or above from m. The actual changed bits lie in
[C,J), a subset of the original window, so the listed valuations agree,
h(m')=h, q(2m')=41, and F(m')<=Psi(h)+delta(h).

Put y=T^D(m'). The repeated parity prefix implies y=m mod2^C. The
last prescribed 0 followed by the repeated first 1 makes y an actual
core boundary. If x=T^C(m'), its preceding even peak is exactly
(3^g*(x+1))/2^g-1. Thus 2y=-1 mod M and q(2y)=41. Moreover

```text
y >= m'*(3/2)^g / 2^(C+1).
```

Consequently h'=h(y)>h and y belongs to R(h') for all sufficiently
large h. Every path value is at least m'/2^(C+1); no halt occurs, and
all intervening core heights tend to infinity with h.

If weighted core payment held on every sufficiently large source, it
would telescope on this one literal path to give

```text
Psi(h)+delta(h) >= F(m') >= F(y)+D >= Psi(h')+D.
D-delta(h) >= beta*h/3
```

eventually. Iterating gives an infinite descent of natural minima,
which is impossible. Therefore failures occur at unbounded source
heights. No independent endpoint or valuation choices have been used.

The evidence also replays the simpler version without the ternary
constraint, leaving one free binary bit to choose a unit, at 36 native
and control-map inputs. For signed 3x-1 the long odd-run formula is
(3/2)^g*(x-1)+1; the native inequality with x+1 is not transported
unchanged. The finite q-preserving replay has 24 native source/path/
landing triples. The mathematical construction proves the stated
all-height result; finite examples alone would not do so.

The quantifiers are essential. A hypothetically paying F cannot be
uniformly blind at all sufficiently large heights. This does not force
a violating pair at every height, classify the algorithm computing F,
or prove that every symbolic certificate must simulate a linear number
of iterates. Complete transition counts, full Q2 profiles and arbitrary
paired observations need not be preserved by this construction.
