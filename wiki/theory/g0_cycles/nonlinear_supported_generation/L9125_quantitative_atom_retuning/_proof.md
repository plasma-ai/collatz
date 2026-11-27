---
name: theory/g0_cycles/nonlinear_supported_generation/L9125_quantitative_atom_retuning/_proof
desc: "Exact joins, all-prefix peak guards, and the modulo-19 condition prove the quantitative consumer."
tags: []
sources: []
created: 2026-10-29T03:47:02Z
updated: 2026-10-29T03:47:02Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9125_quantitative_atom_retuning/_proof

***

For a word u of n positive exponents and total A, let

\[
C_u=\sum_{i=0}^{n-1}3^{n-1-i}2^{s_i},\quad D_u=2^A-3^n,
\quad T_u(x)=\frac{3^nx+C_u}{2^A}.
\]

An ordinary cycle consists of positive odd integer states with these exact source recurrences. The complete maximum includes every odd phase, not just the atom boundaries.

## Joins and positivity

For U=121 and V=131 the pairs (C,D) are (23,-11) and (31,5). The replacement carries for 112 and 122 are respectively 19 and 23, and both identities

\[
C_{u'}=\frac{29C_u-5D_u}{38},\qquad T_{u'}H=HT_u,
\quad H(x)=\frac{29x-5}{38}
\]

hold. Hence every endpoint joins exactly, and a closed source gives a closed target with the same full clock.

The map T_U strictly increases every positive input. The map T_V(x)=(27x+31)/32 contracts toward 31/5. Choose a minimum boundary in the positive source cycle. Its predecessor cannot be a U boundary, and if the minimum were below 31/5, applying V to any predecessor at least that minimum would give a strictly larger value. Thus every boundary is at least 31/5. It follows that every target boundary is at least H(31/5)=23/5. All intervening phases are positive too. An integral target is therefore nontrivial.

Every source atom ends in exponent one. At any boundary x the actual preceding phase is P=(2x-1)/3. Moreover

\[
H(x)-P=\frac{11x+23}{114}>0,\qquad
x-H(x)=\frac{9x+5}{38}>0.
\]

The target boundary lies strictly between two actual source phases. These are pointwise positive scalar combinations. The construction does not assert a fixed-weight mixture of their three-letter carries.

## Complete peak bound

At an atom boundary x the three target phases before the next boundary are as follows.

| Source atom | Target phases |
|---|---|
| U | (29x-5)/38, (87x+23)/76, (261x+145)/152 |
| V | (29x-5)/38, (87x+23)/76, (261x+145)/304 |

For U, use the first phase of the next source atom as guard G_U=(81x+85)/32. For V use the current first phase G_V=(3x+1)/2. Both are actual phases and are at most M. The three affine slacks ((29G-3)/38)-y, in order, are

| Atom | Slacks |
|---|---|
| U | (1421x+2529)/1216, (957x+2001)/1216, (261x+1209)/1216 |
| V | (29x+33)/76, 0, (87x-53)/304 |

They are nonnegative for x at least one. Every source boundary is at least 31/5, so this covers all target phases. The endpoint omitted from each row is the next atom's first phase. Therefore

\[
M_{\rm target}\le\frac{29M-3}{38}.
\]

For native positive offset k the scaled estimate is (29M-3k)/38. The native offset-five cycle 131 has maximum 49 and retunes to 122 with maximum 37, exactly (29*49-15)/38. It gives no contradiction for that control.

## Ordinary integrality and the exceptional residue

A closed positive-exponent target has each rational denominator dividing its odd full conductor D. The boundary H(x) for an integral source has denominator dividing 38. If 19 does not divide D, the one-anchor argument of L9120 makes every target state integral. Equivalently, forward propagation introduces only powers of two in addition to the anchor's odd denominator, and cyclic closure removes the powers of two.

If 19 divides D, an ordinary source boundary x gives integral H(x) exactly when 29x-5 vanishes modulo 19, namely x=10 modulo 19; its numerator is already even because x is odd. One such integer anchor and closure imply integrality at every phase. Necessity follows by inspecting the same boundary. Integer cyclic states are odd automatically: 2^a y_next=3y+1 and a positive imply y odd. Thus the prescribed exponents are the exact valuations.

Modulo 19 the two atom maps are x maps to 10x+5 and x maps to 5x+17. They share the fixed point 10 and have nonzero slopes, so the residue condition holds at every boundary or at none. The element 10 has order 18 modulo 19 and 5=10^2. With r U atoms and s V atoms the full slope is 10^(r+2s). Hence

\[
19\mid 2^{4r+5s}-3^{3r+3s}
\quad\Longleftrightarrow\quad r+2s\equiv0\pmod{18}.
\]

A least-maximum ordinary source in this language must consequently have resonant counts and fail the residue 10 at every boundary. Without the least-maximum hypothesis the construction only supplies a smaller cycle; it does not exclude all ordinary cycles in the language by itself.

## Composition with the least-maximum consumer

Assume a nontrivial positive ordinary source with least complete maximum M_0. Suppose a source-conditioned construction supplies a positive closed ordinary intermediate cycle Z parsed into U,V, with the stated 19 payment and

\[
29M_Z-3<38M_0.
\]

Retuning Z gives an ordinary closed target with a boundary greater than one and every phase below M_0. Primitive reduction preserves those properties. This contradicts least maximality. Support, fixed donor occupation, and primitive-rank conclusions do not enter this consumer.

Producing such Z from every hypothetical source is still missing. The universal supplier is equivalent to L526 by least maximum and vacuity; the conditional calculation is not such a supplier. The positivity, unit offset and ordinary integer closure are essential in the conclusion. Native 3x-1, negative 3x+1 and multiplier-five control cycles therefore receive no false exclusion.
