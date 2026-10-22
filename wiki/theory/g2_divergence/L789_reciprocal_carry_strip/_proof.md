---
name: theory/g2_divergence/L789_reciprocal_carry_strip/_proof
desc: |
  Self-contained digit-carry proof of the reciprocal strip, exact compatible
  anchor correction, and bounded-height division-free Toeplitz coding.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L789_reciprocal_carry_strip/_proof

**Verification record.** Complete author argument by Plasma AI, tier 0.
No external frame theorem or independent verification is consumed.

## The elementary cells

An addition cell has input bits u,h, carry e in {0,1}, output bit z and
next carry e', with

\[
 u+h+e=z+2e'.                                      \tag{1}
\]

Taking the residue modulo 2 gives the unique z, and the quotient gives
e' in {0,1}. A division-by-three cell has input bit z, carry c in
{0,1,2}, output bit w and next carry c', with

\[
 3w+c=z+2c'.                                       \tag{2}
\]

The unique bit is w=(z-c) mod 2. For c=0 the possible next carries are
0,1; for c=1 they are 2,0; for c=2 they are 1,2, in input order z=0,1.
Thus the same three-element carry alphabet is invariant.

With initial carries zero, summing (1) and (2) against 2^n through
n=N-1 telescopes. In particular, if Z and W are the two digit streams
of (2), then

\[
 3W_{<N}=Z_{<N}+2^N c_N.                           \tag{3}
\]

Passing to the 2-adic limit gives 3W=Z. The addition cell gives ordinary
2-adic addition. A delay cell copies a bit one column later. A chain of
a such cells, initially zero, represents multiplication by 2^a.
These statements hold for every input stream, including the eventually
constant digits of a negative integer.

## Closing the reciprocal strip

Join the delayed output and the external input by one addition cell, then
pass the result through k division-by-three cells. At column n the
feedback reads only x_(n-a), already computed since a>=1. Compute the
addition cell and then the division cells in their order. This proves
existence, uniqueness and causality of every finite prefix, without a
period or a target-modulus table.

Equation (3) and the addition identity give

\[
 3^kX=U+2^aX,\qquad (3^k-2^a)X=U.                 \tag{4}
\]

The coefficient is odd, hence a unit of the 2-adic integers. This proves
X=U/(3^k-2^a) and uniqueness also at the level of 2-adic numbers.

The local graph has an addition cell, k division cells and a length-a
delay chain. Each cell has a fixed number of ports and the above finite
alphabet; each relation reads incident wires and one previous-column
carry. Radius one here is graph distance in that supplied graph, not
distance between arbitrary number-wall entries. The same topology can be
drawn as a strip with a return wire, subdividing the wire into delay/copy
cells. The chain lengths are exponent coordinates, not multiplicative
orders. No cell stores an absolute column number.

When viewed instead as one horizontal machine, the complete register
contains a delay bits, one addition carry and k ternary carries. The
bound 2^(a+1)3^k is therefore a state-count upper bound. It explicitly
grows with the geometry; the theorem makes no bounded-total-state claim.

## Correcting the compatible anchor

Let P,Q,sigma,g be as in the statement. The integer gQ+sigma is divisible
by P. Since 1<=g<=P-1 and Q>=3,

\[
 0<gQ+\sigma<PQ.
\]

Consequently b=(gQ+sigma)/P is an integer in (0,Q), and bP=sigma mod Q.
It is the stated canonical target anchor. As ordinary rational numbers,

\[
 -\frac bQ=-\frac gP-\frac{\sigma}{PQ}.           \tag{5}
\]

Write E_0 E_1=eta P Q. Cascading (4) on U=-sigma eta produces

\[
 \frac{-\sigma\eta}{E_0E_1}=-\frac{\sigma}{PQ}.  \tag{6}
\]

One more addition cell adds (6) to the supplied source digit stream
-g/P. Equation (5) proves that its output is exactly -b/Q. All odd
denominators in this calculation are units in the 2-adic integers; no
even determinant is divided by. For an arbitrary integer h with
bP-gQ=h the same calculation replaces sigma by h. It does not say that
canonical anchors with a general three-power translate have h=+1 or -1.

If a separately proved within-modulus transport supplies the source
digits as theta_source_(n+ell), their source and target column coordinates
are n+ell and n. The strip itself does not prove such a transport or
choose a consumer's physical window. It starts at n=0. A negative
column requires an independently justified extension or boundary state.

## Bounded-height wall coding

Let d_n be the correction bit and f_n the incoming final addition carry.
The corrected digit is

\[
 \theta_n=(s_n+d_n+f_n)\bmod2.                    \tag{7}
\]

For 0<=m<=H, its Toeplitz determinant uses only the corrected bits with
indices n-m,...,n+m. Thus the augmented digit line, the bounded row
label m, and a horizontal radius H suffice. The labels form a fixed
alphabet of size H+1, independent of the rung. The condition n>=H
keeps every read inside the forward construction.

Evaluate the determinant by its signed permutation polynomial in
Z/(2^p). This is a division-free arithmetic circuit. For example, a
subset recurrence adds one column at a time to the selected columns;
its signs count inversions and its states are residues modulo 2^p.
Its size depends on H, never on P,Q or either multiplicative order.
It is a formula/circuit, not an enumerated table of target outputs.

For an N by N binary matrix the permutation formula also gives
|det|<=N!. With N=m+1<=H+1 and 2^(p-1)>(H+1)!, the signed representative
of the computed residue in [-2^(p-1),2^(p-1)) is the exact determinant.
It yields its exact-zero flag, its residue modulo 2^q, and its capped
valuation. Equivalently the capped valuation is read from the q low
bits, while the larger precision distinguishes exact zero.

This finite-height construction works when every familiar condensation
pivot is even or zero. It is not an unbounded-height fixed-radius
frame recurrence: its digit halo, internal precision and circuit size
depend on H. In particular a fixed q alone does not recover exact zero
at unbounded determinant size.
