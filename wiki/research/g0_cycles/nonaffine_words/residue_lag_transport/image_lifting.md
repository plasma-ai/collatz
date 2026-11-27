---
name: research/g0_cycles/nonaffine_words/residue_lag_transport/image_lifting
desc: "Residue matching before carry selection, higher-prime-power lifts, and signed proper-period controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/residue_lag_transport/image_lifting

***

For the cell K=20,A=32 over {1,5}, source prefixes obey S_j=j modulo 4.
Thus M_(j,t)=2^S_(j-t)=2^(j-t) modulo 5 has rank one. A carry row
b_j=3^c_j 2^H_(j-c_j) is in that image exactly when b_j/2^j is
constant modulo 5.

Choose f=(3,1,1,3,1,1,3,1,1,1)^2. All its letters are odd, and its
labels i fall into two classes by (H_i+i)/2 modulo 2, with ten labels
in each class. If label i is assigned to source row j, then

\[
 b_j/2^j=(-1)^{j+(H_i+i)/2}\pmod5.
\]

Matching the two target classes to source parity classes, with either
common offset, imposes the image condition **before** choosing whole
laps or solving coefficients. Adding a whole lap does not alter it.

For the clustered source (5,5,5,1^17), the inverse matrix has v5(L)=1
and gcd(L,D)=5. Hence this image condition is sufficient for full
D-unit coefficients. The following nonnegative certificate uses genuinely
nonconstant carries:

```text
(0,107,67,27,52,94,119,14,39,81,106,1,26,68,93,53,13,120,80,40)
```

Solving M beta=b gives the exact coefficients. The replay checks the
whole conductor and every literal row. The target unit-rational conductor
is 6487, versus 161636579 for the source. At the same native forcing its
maximum is 10402025239 and its actual primitive period is ten. This
repairs the complete lag failure on this control.

The optional finite proposal generator uses logarithmic ordering only to
suggest permutations and laps. In its declared seven families it produces
27323 distinct proposals for this source, all with D-unit coefficients;
4000 have nonnegative coefficients. These are bounded discovery counts,
not a completeness claim about carries. Exact certificate replay proves
the displayed construction without requiring floating point discovery.

## Higher inverse powers and signed rows

[[theory/g0_cycles/L11650_carry_lap_image_criterion/_index|The carry-lap image theorem]]
replaces unbounded lap search with a finite image condition and a
constructive prime-power lift. The source with 5s at positions 15,18,19
has v5(L)=2 while v5(D)=1. A base proposal can therefore pass the first
digit and fail coefficient admission. The retained lift input exhibits
this failure and constructs the missing digit exactly.

The source with 5s at positions 11,12,19 has N=gcd(L,D)=65. A signed
certificate uses carries

```text
(0,127,127,127,212,274,359,359,424,424,489,554,274,0,65,65,130,195,195,260)
```

Its coefficients have D-unit denominators and include negative entries.
The target is the same actual period-ten orbit. The
[[theory/g0_cycles/L11651_signed_convolution_period_descent/_index|signed transport theorem]]
pays rank with that proper period, so a convex maximum bound is unnecessary.
The replay also removes the existing whole laps and reconstructs suitable
ones from an image witness modulo 65, checking both primes and all
additional inverse-denominator powers. A search finding no positive
certificate in its 27687 proposals is only a bounded observation; the
signed witness itself is exact.

These constructions and lag interpolation cover the complete 57-necklace
cell in [[theory/g0_cycles/L11653_native_residue_descent_cell/_index|L11653]].
All these words have no equal-count half, since a ten-letter clock is
2 modulo 4. This demonstrates an actual no-half repair at noncoprime
counts, without treating even-even totals as an equal half.

## Controls which retain their obstruction

For the rational source w=(1^12,2,3,7), take f=(1,2,1,2,2)^3 and
zero carries. Here gcd(L,D)=1. Exact signed coefficients preserve the
full conductor and reduce actual period 15 to 5. The reduced denominator
falls from 2428309=13*186793 to 13, removing the entire prime 186793.
This is still a rational/native control, not an ordinary source.

For native forcing 11, w=(1,5) and target (3,3), N=5. Both possible
label permutations fail the image test, exhaustively checked against all
25 coefficient vectors modulo 5. The proposed target is 11/5. By the
image theorem no amount of lap adjustment can admit it.

For multiplier five, signed zero-carry beta=(1,2,-16) transports the
integer source (17,43,27), word (1,3,3), to (13,33,83), word (1,1,5).
Both primitive periods are three and the maximum increases. This is an
exact failure of signed **same-period** descent, not of conductor transport.
The 3x-1 and corresponding negative-unit controls have coprime counts,
which preclude a proper same-count repeated target. They are not excluded.

For an ordinarily admitted source the image modulus is N=D. Weighted
summation of any proposed image rows forces the whole target admission
equation D|C(f). The theorem therefore does not reduce ordinary admission
to one prime, or prove that target admission suffices for an image. The
remaining [[research/g0_cycles/nonaffine_words/residue_lag_transport/_index|GAP8 and GAP5 suppliers]]
must select both the target and phase image from the original source.
